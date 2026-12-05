"""Rebuild local da silver e da gold a partir do raw imutável."""
from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import asdict, dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any


GROUP_ID = 23651
RAW_PREFIXES = (
    f"raw/tcgplayer/group_id={GROUP_ID}/",
    f"raw/bcb_ptax/group_id={GROUP_ID}/",
    f"raw/bcb_cdi/group_id={GROUP_ID}/",
)
SILVER_TABLES = (
    "colecao",
    "produto",
    "preco_diario",
    "cambio_diario",
    "cdi_diario",
)
DERIVED_PREFIXES = tuple(
    f"silver/{table}/group_id={GROUP_ID}/" for table in SILVER_TABLES
) + (
    f"gold/group_id={GROUP_ID}/",
)
JANELA_LACUNAS = (
    "hipótese, validação pendente: lacunas entre a primeira e a última "
    "data com prices.json no raw"
)


class PipelineError(RuntimeError):
    """Falha explícita em uma etapa do pipeline ou em uma opção insegura."""

    def __init__(self, message: str, report: PipelineReport | None = None) -> None:
        super().__init__(message)
        self.report = report


@dataclass(frozen=True)
class PipelineReport:
    modo: str
    etapas_executadas: tuple[str, ...]
    etapas_puladas: tuple[dict[str, str], ...]
    particoes_lidas: tuple[str, ...]
    particoes_gravadas: tuple[str, ...]
    particoes_previstas: tuple[str, ...]
    lacunas: tuple[str, ...]
    janela_lacunas: str
    particoes_orfas: tuple[str, ...]
    contagens: dict[str, dict[str, Any]]
    falha: dict[str, str] | None = None


class _MemoryLake:
    def __init__(self) -> None:
        self.objects: dict[str, bytes] = {}

    def get(self, key: str) -> bytes | None:
        return self.objects.get(key)

    def put(self, key: str, data: bytes) -> None:
        self.objects[key] = data

    def datas(self, prefix: str) -> list[date]:
        found: set[date] = set()
        for key in self.objects:
            if not key.startswith(prefix):
                continue
            for segment in key.split("/"):
                if segment.startswith("data="):
                    try:
                        found.add(date.fromisoformat(segment[5:]))
                    except ValueError:
                        continue
        return sorted(found)


class _RecordingLake:
    def __init__(self, backend: Any, *, read_only: bool = False) -> None:
        self.backend = backend
        self.read_only = read_only
        self.read_keys: set[str] = set()
        self.write_keys: set[str] = set()
        self._get_cache: dict[str, bytes | None] = {}

    def get(self, key: str) -> bytes | None:
        if key not in self._get_cache:
            self._get_cache[key] = self.backend.get(key)
        value = self._get_cache[key]
        if value is not None:
            self.read_keys.add(key)
        return value

    def put(self, key: str, data: bytes) -> None:
        if self.read_only:
            raise PipelineError(f"escrita recusada no raw: {key}")
        self.backend.put(key, data)
        self.write_keys.add(key)

    def datas(self, prefix: str) -> list[date]:
        return self.backend.datas(prefix)


class _S3RawLake:
    def __init__(self, backend: Any) -> None:
        self.backend = backend

    def get(self, key: str) -> bytes | None:
        if not any(key.startswith(prefix) for prefix in RAW_PREFIXES):
            raise PipelineError(f"leitura S3 recusada fora do raw próprio: {key}")
        return self.backend.get(key)

    def datas(self, prefix: str) -> list[date]:
        if prefix not in RAW_PREFIXES:
            raise PipelineError(f"listagem S3 recusada fora do raw próprio: {prefix}")
        return self.backend.datas(prefix)


def validar_chave_destino_s3(key: str) -> None:
    """Recusa destinos fora das camadas derivadas da coleção própria."""
    if not isinstance(key, str):
        raise PipelineError(f"chave de destino S3 inválida: {key}")
    parts = key.split("/")
    if (
        not key
        or key.startswith("/")
        or "\\" in key
        or any(part in ("", ".", "..") for part in parts)
    ):
        raise PipelineError(f"chave de destino S3 fora do prefixo próprio: {key}")
    own_group = f"group_id={GROUP_ID}"
    if parts[0] == "silver":
        valid = (
            len(parts) >= 4
            and parts[1] in SILVER_TABLES
            and parts[2] == own_group
        )
    elif parts[0] == "gold":
        _, gold = _load_stages()
        gold_tables = tuple(gold.SCHEMAS)
        valid = (
            len(parts) == 3
            and parts[1] == own_group
            and parts[2].endswith(".parquet")
            and parts[2][: -len(".parquet")] in gold_tables
        )
    else:
        valid = False
    if not valid:
        raise PipelineError(f"chave de destino S3 fora do prefixo próprio: {key}")


def _s3_keys(storage: Any, prefix: str) -> set[str]:
    keys: set[str] = set()
    cursor = None
    while True:
        request = {"Bucket": storage.bucket, "Prefix": prefix}
        if cursor is not None:
            request["ContinuationToken"] = cursor
        response = storage.client.list_objects_v2(**request)
        keys.update(item["Key"] for item in response.get("Contents", []))
        if not response.get("IsTruncated"):
            return keys
        cursor = response.get("NextContinuationToken")
        if not cursor:
            raise PipelineError(f"listagem S3 incompleta sob {prefix}")


def _s3_derived_keys(storage: Any) -> set[str]:
    found: set[str] = set()
    for prefix in DERIVED_PREFIXES:
        found.update(_s3_keys(storage, prefix))
    return found


def _s3_storage() -> Any:
    _ensure_dotenv_disabled()
    from src.collector import get_s3

    return get_s3()


def _ensure_dotenv_disabled() -> None:
    os.environ["PYTHON_DOTENV_DISABLED"] = "true"


def _load_stages():
    _ensure_dotenv_disabled()
    from src import gold, silver

    return silver, gold


def _price_dates(raw: _RecordingLake) -> tuple[date, ...]:
    prefix = f"raw/tcgplayer/group_id={GROUP_ID}/"
    dates = raw.datas(prefix)
    available = []
    for day in dates:
        key = f"{prefix}data={day.isoformat()}/prices.json"
        if raw.get(key) is not None:
            available.append(day)
    return tuple(available)


def _find_gaps(price_dates: tuple[date, ...]) -> tuple[str, ...]:
    if not price_dates:
        return ()
    observed = set(price_dates)
    day = min(observed)
    last = max(observed)
    gaps = []
    while day <= last:
        if day not in observed:
            gaps.append(day.isoformat())
        day += timedelta(days=1)
    return tuple(gaps)


def _existing_derived_keys(root: Path) -> set[str]:
    keys: set[str] = set()
    for layer in ("silver", "gold", "quarentena"):
        directory = root / layer
        if directory.is_dir():
            keys.update(
                path.relative_to(root).as_posix()
                for path in directory.rglob("*")
                if path.is_file()
            )
    return keys


def run_pipeline(
    raiz: str | Path = Path("data_local"),
    *,
    fonte: str = "local",
    destino: str = "local",
    gravar: bool = False,
    confirmar_escrita_s3: bool = False,
) -> PipelineReport:
    if fonte not in ("local", "s3") or destino not in ("local", "s3"):
        raise PipelineError("fonte e destino devem ser local ou s3")
    if destino == "s3" and gravar and not confirmar_escrita_s3:
        raise PipelineError(
            "gravação S3 requer --gravar e confirmação explícita "
            "(--confirmar-escrita-s3)"
        )
    if destino == "s3" and fonte != "s3":
        raise PipelineError("destino S3 exige fonte S3")

    _ensure_dotenv_disabled()
    root = Path(raiz)
    silver, gold = _load_stages()
    storage = _s3_storage() if fonte == "s3" or destino == "s3" else None
    raw_backend = (
        _S3RawLake(silver.S3Lake(storage))
        if fonte == "s3"
        else silver.LocalLake(root)
    )
    raw = _RecordingLake(raw_backend, read_only=True)
    price_dates = _price_dates(raw)
    gaps = _find_gaps(price_dates)
    existing_derived = (
        _existing_derived_keys(root) if destino == "local" else set()
    )

    fresh_silver = _RecordingLake(_MemoryLake())
    if gravar and destino == "local":
        silver_disk = _RecordingLake(silver.LocalLake(root))
        gold_output = silver_disk
    else:
        silver_disk = None
        gold_output = _RecordingLake(_MemoryLake())
    mode = destino if gravar else "simulação"

    counts: dict[str, dict[str, Any]] = {}
    executed: list[str] = []
    s3_written: set[str] = set()
    s3_staged_keys: set[str] = set()
    skipped = [
        {
            "etapa": "coleta",
            "motivo": "T-27 reconstrói as camadas a partir do raw existente; não coleta.",
        }
    ]
    if not gravar:
        skipped.append(
            {
                "etapa": "gravação",
                "motivo": "modo seguro de simulação; use --gravar para gravar.",
            }
        )

    def report(failure: dict[str, str] | None = None) -> PipelineReport:
        staged_keys = fresh_silver.write_keys | gold_output.write_keys
        if destino == "s3":
            written_keys = s3_written
            written = tuple(sorted(written_keys))
            planned = () if s3_written else tuple(sorted(s3_staged_keys))
        else:
            if gravar:
                written_keys = silver_disk.write_keys | gold_output.write_keys
                written = tuple(sorted(written_keys))
                planned = ()
            else:
                written_keys = staged_keys
                written = ()
                planned = tuple(sorted(written_keys))
        return PipelineReport(
            modo=mode,
            etapas_executadas=tuple(executed),
            etapas_puladas=tuple(skipped),
            particoes_lidas=tuple(
                sorted(raw.read_keys | fresh_silver.read_keys | gold_output.read_keys)
            ),
            particoes_gravadas=written,
            particoes_previstas=planned,
            lacunas=gaps,
            janela_lacunas=JANELA_LACUNAS,
            particoes_orfas=tuple(
                sorted(
                    existing_derived
                    - written_keys
                    - (s3_staged_keys if destino == "s3" else set())
                )
            ),
            contagens=counts.copy(),
            falha=failure,
        )

    try:
        counts["silver"] = silver.rebuild(raw, fresh_silver, group_id=GROUP_ID)
        if silver_disk is not None:
            for key, data in sorted(fresh_silver.backend.objects.items()):
                silver_disk.put(key, data)
    except Exception as exc:
        skipped.append(
            {
                "etapa": "gold.build",
                "motivo": "interrompida porque silver.rebuild falhou.",
            }
        )
        raise PipelineError(
            f"falha em silver.rebuild: {exc}",
            report({"etapa": "silver.rebuild", "erro": str(exc)}),
        ) from exc
    executed.append("silver.rebuild")

    try:
        counts["gold"] = gold.build(fresh_silver, gold_output, group_id=GROUP_ID)
    except Exception as exc:
        raise PipelineError(
            f"falha em gold.build: {exc}",
            report({"etapa": "gold.build", "erro": str(exc)}),
        ) from exc
    executed.append("gold.build")

    if destino == "s3":
        candidate_objects = {
            **fresh_silver.backend.objects,
            **gold_output.backend.objects,
        }
        staged_objects = {
            key: data
            for key, data in candidate_objects.items()
            if not key.startswith("quarentena/")
        }
        s3_staged_keys.update(staged_objects)
        if any(key.startswith("quarentena/") for key in candidate_objects):
            skipped.append(
                {
                    "etapa": "quarentena",
                    "motivo": "quarentena não é gravada no bucket nesta tarefa.",
                }
            )
        for key in staged_objects:
            validar_chave_destino_s3(key)
        try:
            existing_derived = _s3_derived_keys(storage)
        except Exception as exc:
            raise PipelineError(
                f"falha ao listar destinos S3: {type(exc).__name__}",
                report({"etapa": "listagem_destinos_s3", "erro": type(exc).__name__}),
            ) from exc

        collisions = sorted(set(staged_objects) & existing_derived)
        if collisions:
            raise PipelineError(
                f"destinos S3 já existem; gravação interrompida: {collisions}",
                report({"etapa": "validacao_destinos_s3", "erro": "destino existente"}),
            )

        if gravar:
            try:
                for key, data in sorted(staged_objects.items()):
                    validar_chave_destino_s3(key)
                    storage.client.put_object(
                        Bucket=storage.bucket,
                        Key=key,
                        Body=data,
                    )
                    s3_written.add(key)
            except Exception as exc:
                raise PipelineError(
                    f"falha ao gravar destino S3: {type(exc).__name__}",
                    report({"etapa": "gravacao_s3", "erro": type(exc).__name__}),
                ) from exc

    return report()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comando", choices=["rebuild"])
    parser.add_argument("--fonte", choices=["local", "s3"], default="local")
    parser.add_argument("--destino", choices=["local", "s3"], default="local")
    parser.add_argument(
        "--raiz-local",
        type=Path,
        default=Path(os.getenv("LOCAL_ROOT", "data_local")),
        help="raiz local que contém raw/ e recebe silver/ e gold/",
    )
    parser.add_argument(
        "--gravar",
        action="store_true",
        help="grava as camadas derivadas no destino selecionado; sem esta flag, apenas simula",
    )
    parser.add_argument(
        "--confirmar-escrita-s3",
        action="store_true",
        help="confirma explicitamente a gravação no S3 junto com --gravar",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        report = run_pipeline(
            args.raiz_local,
            fonte=args.fonte,
            destino=args.destino,
            gravar=args.gravar,
            confirmar_escrita_s3=args.confirmar_escrita_s3,
        )
    except PipelineError as exc:
        if exc.report is not None:
            print(
                json.dumps(asdict(exc.report), ensure_ascii=False, sort_keys=True, indent=2),
                file=sys.stderr,
            )
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(asdict(report), ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
