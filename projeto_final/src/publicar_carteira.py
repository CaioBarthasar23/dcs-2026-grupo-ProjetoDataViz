"""Publica a carteira própria no contrato comum da turma."""
from __future__ import annotations

import argparse
import io
import json
import math
import os
import sys
from dataclasses import asdict, dataclass
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Any, Mapping, Sequence

import pyarrow as pa
import pyarrow.parquet as pq

from src import carteiras_turma


GROUP_ID = 23651
PREFIXO_TURMA = "gold_turma/carteira/"
CHAVE_DESTINO = (
    f"{PREFIXO_TURMA}group_id={GROUP_ID}/carteira.parquet"
)
CARTEIRAS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
TAXAS = (0.0, 0.15)
COLUNAS = (
    "data",
    "group_id",
    "carteira",
    "valor_brl",
    "retorno_acumulado",
    "taxa_venda",
)
SCHEMA = pa.schema(
    [
        ("data", pa.date32()),
        ("group_id", pa.int32()),
        ("carteira", pa.string()),
        ("valor_brl", pa.float64()),
        ("retorno_acumulado", pa.float64()),
        ("taxa_venda", pa.float64()),
    ]
)
RAIZ_LOCAL_PADRAO = Path("data_local")


class PublicacaoError(RuntimeError):
    """Falha explícita ao validar ou publicar a carteira própria."""


@dataclass(frozen=True)
class RelatorioPublicacao:
    modo: str
    chave: str
    linhas: int
    criadas: int = 0
    substituidas: int = 0
    inalteradas: int = 0
    datas_publicadas: int = 0
    datas_novas: int = 0
    datas_cobertas: int = 0


def _data_contrato(value: Any) -> date:
    if isinstance(value, datetime):
        raise PublicacaoError("data deve ser date, não datetime")
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            parsed = date.fromisoformat(value)
        except ValueError as error:
            raise PublicacaoError("data inválida no contrato da carteira") from error
        if parsed.isoformat() != value:
            raise PublicacaoError("data deve usar o formato ISO AAAA-MM-DD")
        return parsed
    raise PublicacaoError("data deve ser date ou texto ISO")


def _numero_contrato(value: Any, campo: str, *, anulavel: bool) -> float | None:
    if value is None:
        if anulavel:
            return None
        raise PublicacaoError(f"{campo} não permite nulo")
    if isinstance(value, bool) or not isinstance(value, (int, float, Decimal)):
        raise PublicacaoError(f"{campo} deve ser numérico")
    number = float(value)
    if not math.isfinite(number):
        raise PublicacaoError(f"{campo} deve ser um número finito")
    return number


def montar_tabela_contrato(
    linhas: Sequence[Mapping[str, Any]],
) -> pa.Table:
    """Projeta linhas já calculadas no schema fixo, sem alterar a entrada."""
    if not linhas:
        raise PublicacaoError("a carteira não contém linhas")

    normalized: list[dict[str, Any]] = []
    for index, row in enumerate(linhas, start=1):
        if not isinstance(row, Mapping):
            raise PublicacaoError(f"linha {index} não é um mapping")
        if set(row) != set(COLUNAS):
            raise PublicacaoError(
                f"linha {index}: colunas devem ser exatamente {list(COLUNAS)}"
            )
        group_id = row["group_id"]
        if isinstance(group_id, bool) or not isinstance(group_id, int):
            raise PublicacaoError(f"linha {index}: group_id deve ser inteiro")
        wallet = row["carteira"]
        if not isinstance(wallet, str):
            raise PublicacaoError(f"linha {index}: carteira deve ser texto")

        normalized.append(
            {
                "data": _data_contrato(row["data"]),
                "group_id": group_id,
                "carteira": wallet,
                "valor_brl": _numero_contrato(
                    row["valor_brl"], "valor_brl", anulavel=True
                ),
                "retorno_acumulado": _numero_contrato(
                    row["retorno_acumulado"],
                    "retorno_acumulado",
                    anulavel=True,
                ),
                "taxa_venda": _numero_contrato(
                    row["taxa_venda"], "taxa_venda", anulavel=False
                ),
            }
        )

    normalized.sort(
        key=lambda row: (row["data"], row["carteira"], row["taxa_venda"])
    )
    wallets_found = {row["carteira"] for row in normalized}
    rates_found = {row["taxa_venda"] for row in normalized}
    if not set(CARTEIRAS).issubset(wallets_found):
        raise PublicacaoError("a carteira não contém os cinco nomes do contrato")
    if rates_found != set(TAXAS):
        raise PublicacaoError("a carteira deve conter as taxas 0 e 0,15")

    return pa.Table.from_pylist(normalized, schema=SCHEMA)


def serializar_parquet(tabela: pa.Table) -> bytes:
    """Serializa uma tabela contratual com opções determinísticas."""
    if tabela.schema != SCHEMA:
        raise PublicacaoError("schema Parquet diferente do contrato")
    buffer = io.BytesIO()
    pq.write_table(
        tabela,
        buffer,
        compression="NONE",
        use_dictionary=False,
        version="2.6",
    )
    return buffer.getvalue()


def validar_antes_de_publicar(payload: bytes) -> carteiras_turma.ResultadoValidacao:
    """Valida o Parquet serializado e suas linhas com a regra da T-42."""
    if not isinstance(payload, bytes):
        raise PublicacaoError("payload do Parquet deve ser bytes")
    try:
        table = pq.read_table(io.BytesIO(payload))
    except pa.ArrowInvalid as error:
        raise PublicacaoError("arquivo Parquet inválido") from error
    if table.column_names != list(COLUNAS) or table.schema != SCHEMA:
        raise PublicacaoError("schema Parquet diferente do contrato")
    for field in ("data", "group_id", "carteira", "taxa_venda"):
        if table.column(field).null_count:
            raise PublicacaoError(f"{field} não permite nulo")

    result = carteiras_turma.validar_colecao(
        table.to_pylist(),
        group_id_caminho=GROUP_ID,
    )
    if not result.valida:
        raise PublicacaoError(
            "validação T-42 recusou a coleção: " + "; ".join(result.motivos)
        )
    wallets_found = {row["carteira"] for row in result.linhas}
    rates_found = {row["taxa_venda"] for row in result.linhas}
    if not set(CARTEIRAS).issubset(wallets_found):
        raise PublicacaoError("a coleção validada não contém as cinco carteiras")
    if rates_found != set(TAXAS):
        raise PublicacaoError("a coleção validada não contém as duas taxas")
    return result


def chave_destino(group_id: int = GROUP_ID) -> str:
    if isinstance(group_id, bool) or not isinstance(group_id, int):
        raise PublicacaoError("group_id de destino deve ser inteiro")
    if group_id != GROUP_ID:
        raise PublicacaoError("group_id de destino fora da coleção própria")
    return CHAVE_DESTINO


def validar_chave_destino(chave: str) -> None:
    if not isinstance(chave, str) or chave != CHAVE_DESTINO:
        raise PublicacaoError("chave fora do destino fixo autorizado")
    if not chave.startswith(PREFIXO_TURMA):
        raise PublicacaoError("chave fora do prefixo da turma")


def _listar_destino(storage: Any, chave: str) -> bool:
    cursor: str | None = None
    encontrado = False
    while True:
        request: dict[str, Any] = {
            "Bucket": storage.bucket,
            "Prefix": chave,
        }
        if cursor is not None:
            request["ContinuationToken"] = cursor
        response = storage.client.list_objects_v2(**request)
        for item in response.get("Contents", []):
            listed_key = item.get("Key")
            if not isinstance(listed_key, str) or listed_key != chave:
                raise PublicacaoError("listagem retornou chave fora do destino")
            encontrado = True
        if not response.get("IsTruncated"):
            return encontrado
        cursor = response.get("NextContinuationToken")
        if not cursor:
            raise PublicacaoError("listagem do destino incompleta")


def publicar(
    payload: bytes,
    storage: Any,
    *,
    gravar: bool = False,
    confirmar_escrita_s3: bool = False,
    substituir_proprios: bool = False,
    raiz_local: str | Path = RAIZ_LOCAL_PADRAO,
    instante_backup: datetime | None = None,
) -> RelatorioPublicacao:
    if substituir_proprios and (not gravar or not confirmar_escrita_s3):
        raise PublicacaoError(
            "--substituir-proprios requer --gravar e --confirmar-escrita-s3"
        )
    if gravar and not confirmar_escrita_s3:
        raise PublicacaoError(
            "gravação S3 requer --gravar e --confirmar-escrita-s3"
        )

    validated = validar_antes_de_publicar(payload)
    chave = chave_destino(GROUP_ID)
    validar_chave_destino(chave)
    from src import gold, pipeline

    try:
        pipeline.validar_escopo_substituicao(
            [chave],
            gold_tables=gold.SCHEMAS,
            carteira_key=CHAVE_DESTINO,
        )
        encontrado = _listar_destino(storage, chave)
        if encontrado and gravar and not substituir_proprios:
            raise PublicacaoError(f"objeto de destino já existe: {chave}")

        plano = pipeline.planejar_substituicao(
            {chave: payload},
            {chave} if encontrado else set(),
        )
        progress = {
            "datas_publicadas": 0,
            "datas_novas": len({row["data"] for row in validated.linhas}),
            "datas_cobertas": 0,
        }
        backup_paths: dict[str, Path] = {}
        if encontrado:
            anterior = pipeline.ler_objeto_s3(storage, chave)
            progress = _validar_progressao_carteira(payload, anterior)
            if gravar:
                backup_paths = pipeline.fazer_backup_local(
                    {chave: anterior},
                    raiz_local,
                    instante_backup,
                )

        written = pipeline.aplicar(
            storage,
            {chave: payload},
            plano,
            gravar=gravar,
            confirmar_escrita_s3=confirmar_escrita_s3,
            substituir_proprios=substituir_proprios,
            backups=backup_paths,
            gold_tables=gold.SCHEMAS,
            carteira_key=CHAVE_DESTINO,
        )
    except PublicacaoError:
        raise
    except Exception as error:
        raise PublicacaoError(
            "falha ao validar, fazer backup ou aplicar a publicação"
        ) from error

    return RelatorioPublicacao(
        modo="gravado" if written else "simulação",
        chave=chave,
        linhas=len(validated.linhas),
        criadas=len(plano.criados),
        substituidas=len(plano.substituidos),
        inalteradas=len(plano.inalterados),
        **progress,
    )


def _validar_progressao_carteira(
    payload_novo: bytes,
    payload_publicado: bytes,
) -> dict[str, int]:
    nova = validar_antes_de_publicar(payload_novo).linhas
    publicada = validar_antes_de_publicar(payload_publicado).linhas
    datas_novas = {row["data"] for row in nova}
    datas_publicadas = {row["data"] for row in publicada}
    cobertas = datas_novas & datas_publicadas
    if max(row["data"] for row in nova) < max(
        row["data"] for row in publicada
    ):
        raise PublicacaoError("regressão da carteira: data final anterior")
    if len(nova) < len(publicada):
        raise PublicacaoError("regressão da carteira: menos linhas")
    if not datas_publicadas.issubset(datas_novas):
        raise PublicacaoError(
            "regressão da carteira: cobertura diária insuficiente "
            f"(datas preservadas={len(cobertas)}/{len(datas_publicadas)})"
        )
    return {
        "datas_publicadas": len(datas_publicadas),
        "datas_novas": len(datas_novas),
        "datas_cobertas": len(cobertas),
    }


def decodificar_cdi_parquet(payload: bytes) -> list[dict[str, Any]]:
    """Decodifica bytes de um Parquet CDI sem alterar os dados."""
    try:
        return pq.read_table(io.BytesIO(payload)).to_pylist()
    except pa.ArrowInvalid as error:
        raise PublicacaoError("Parquet CDI local inválido") from error


def carregar_cdi_local(raiz_silver: str | Path) -> list[dict[str, Any]]:
    path = (
        Path(raiz_silver)
        / "cdi_diario"
        / f"group_id={GROUP_ID}"
        / "cdi.parquet"
    )
    if not path.is_file():
        raise FileNotFoundError(f"silver de CDI ausente: {path}")
    return decodificar_cdi_parquet(path.read_bytes())


def preparar_linhas_locais(raiz_local: str | Path = RAIZ_LOCAL_PADRAO) -> list[dict[str, Any]]:
    from dashboard.common import carregar_silver
    from dashboard.p_placar import preparar_dados_locais

    raiz_silver = Path(raiz_local) / "silver"
    dados = carregar_silver(raiz_silver)
    cdi_diario = carregar_cdi_local(raiz_silver)
    painel = preparar_dados_locais(
        dados["precos"],
        dados["produtos"],
        dados["cambios"],
        cdi_diario,
    )
    return painel["linhas_contrato"]


def _gravar_parquet_local(raiz_local: Path, payload: bytes) -> Path:
    path = (
        raiz_local
        / "turma"
        / "carteira"
        / "gerada"
        / f"group_id={GROUP_ID}"
        / "carteira.parquet"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return path


def _s3_storage() -> Any:
    os.environ["PYTHON_DOTENV_DISABLED"] = "true"
    from src.collector import get_s3

    return get_s3()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comando", choices=["publicar"])
    parser.add_argument(
        "--raiz-local",
        type=Path,
        default=RAIZ_LOCAL_PADRAO,
        help="raiz local que contém silver/ e recebe o Parquet gerado",
    )
    parser.add_argument(
        "--gravar",
        action="store_true",
        help="grava no S3; sem esta flag, apenas simula",
    )
    parser.add_argument(
        "--confirmar-escrita-s3",
        action="store_true",
        help="confirma explicitamente a gravação no S3 junto com --gravar",
    )
    parser.add_argument(
        "--substituir-proprios",
        action="store_true",
        help=(
            "permite substituir somente a carteira própria existente; "
            "exige --gravar e --confirmar-escrita-s3"
        ),
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.substituir_proprios and (
            not args.gravar or not args.confirmar_escrita_s3
        ):
            raise PublicacaoError(
                "--substituir-proprios requer --gravar e --confirmar-escrita-s3"
            )
        if args.gravar and not args.confirmar_escrita_s3:
            raise PublicacaoError(
                "gravação S3 requer --gravar e --confirmar-escrita-s3"
            )
        linhas = preparar_linhas_locais(args.raiz_local)
        tabela = montar_tabela_contrato(linhas)
        payload = serializar_parquet(tabela)
        validated = validar_antes_de_publicar(payload)
        local_path = _gravar_parquet_local(args.raiz_local, payload)
        storage = _s3_storage()
        report = publicar(
            payload,
            storage,
            gravar=args.gravar,
            confirmar_escrita_s3=args.confirmar_escrita_s3,
            substituir_proprios=args.substituir_proprios,
            raiz_local=args.raiz_local,
        )
    except (PublicacaoError, FileNotFoundError) as error:
        print(f"ERRO: {error}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                **asdict(report),
                "arquivo_local": str(local_path),
                "colunas": list(SCHEMA.names),
                "tipos": {field.name: str(field.type) for field in SCHEMA},
                "data_inicial": min(row["data"] for row in validated.linhas).isoformat(),
                "data_final": max(row["data"] for row in validated.linhas).isoformat(),
                "carteiras": sorted({row["carteira"] for row in validated.linhas}),
                "taxas_venda": sorted({row["taxa_venda"] for row in validated.linhas}),
                "nulos": {
                    field: sum(row[field] is None for row in validated.linhas)
                    for field in ("valor_brl", "retorno_acumulado")
                },
            },
            ensure_ascii=False,
            sort_keys=True,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
