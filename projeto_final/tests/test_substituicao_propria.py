from __future__ import annotations

from datetime import date, datetime
from io import BytesIO
from pathlib import Path
from typing import Any

import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from botocore.exceptions import ClientError

from src import collector, gold, pipeline, publicar_carteira, silver


GROUP_ID = 23651
RAW_PREFIX = f"raw/tcgplayer/group_id={GROUP_ID}/"
SILVER_KEY = (
    f"silver/preco_diario/group_id={GROUP_ID}/"
    "data=2026-11-01/preco.parquet"
)
GOLD_KEY = f"gold/group_id={GROUP_ID}/fato_preco_diario.parquet"
ORPHAN_KEY = f"silver/colecao/group_id={GROUP_ID}/colecao.parquet"
BACKUP_TIME = datetime(2026, 12, 7, 12, 30, 45)


class FakeClient:
    def __init__(
        self,
        objects: dict[str, bytes] | None = None,
        *,
        fail_get: set[str] | None = None,
    ) -> None:
        self.objects = dict(objects or {})
        self.fail_get = set(fail_get or ())
        self.calls: list[tuple[str, str]] = []
        self.put_keys: list[str] = []
        self.delete_calls = 0
        self.before_put = None

    def get_object(self, *, Bucket: str, Key: str) -> dict[str, Any]:
        self.calls.append(("get", Key))
        if Key in self.fail_get or Key not in self.objects:
            raise ClientError(
                {"Error": {"Code": "NoSuchKey", "Message": "missing"}},
                "GetObject",
            )
        return {"Body": BytesIO(self.objects[Key])}

    def list_objects_v2(
        self, *, Bucket: str, Prefix: str, **kwargs: Any
    ) -> dict[str, Any]:
        self.calls.append(("list", Prefix))
        keys = sorted(key for key in self.objects if key.startswith(Prefix))
        return {"Contents": [{"Key": key} for key in keys], "IsTruncated": False}

    def put_object(self, *, Bucket: str, Key: str, Body: bytes) -> None:
        if self.before_put is not None:
            self.before_put(Key)
        self.calls.append(("put", Key))
        self.put_keys.append(Key)
        self.objects[Key] = Body

    def delete_object(self, **kwargs: Any) -> None:
        self.calls.append(("delete", kwargs.get("Key", "")))
        self.delete_calls += 1


class FakeStorage:
    bucket = "tcg"

    def __init__(self, client: FakeClient) -> None:
        self.client = client

    def prefixes(self, prefix: str) -> list[str]:
        found = set()
        for key in self.client.objects:
            if key.startswith(prefix):
                tail = key[len(prefix) :]
                if "/" in tail:
                    found.add(prefix + tail.split("/", 1)[0] + "/")
        return sorted(found)


def _raw_objects() -> dict[str, bytes]:
    day = "2026-11-01"
    return {
        f"{RAW_PREFIX}data={day}/products.json": b'{"success":true,"results":[]}',
        f"{RAW_PREFIX}data={day}/prices.json": b'{"success":true,"results":[]}',
    }


def _install_pipeline(
    monkeypatch,
    *,
    outputs: tuple[str, ...] = (SILVER_KEY, GOLD_KEY),
    existing: dict[str, bytes] | None = None,
    fail_get: set[str] | None = None,
) -> FakeStorage:
    client = FakeClient({**_raw_objects(), **(existing or {})}, fail_get=fail_get)
    storage = FakeStorage(client)
    monkeypatch.setattr(collector, "get_s3", lambda: storage)
    monkeypatch.setattr(pipeline, "_load_stages", lambda: (silver, gold))

    def rebuild(source, destination, group_id):
        assert group_id == GROUP_ID
        assert source.datas(RAW_PREFIX) == [date(2026, 11, 1)]
        source.get(f"{RAW_PREFIX}data=2026-11-01/prices.json")
        for key in outputs:
            if key.startswith(("silver/", "quarentena/")):
                destination.put(key, b"rebuilt-silver")
        return {"preco_diario": {"lidos": 1, "validos": 1, "quarentena": 0}}

    def build(source, destination, group_id):
        assert group_id == GROUP_ID
        assert source.get(SILVER_KEY) == b"rebuilt-silver"
        for key in outputs:
            if key.startswith(("gold/", "raw/")):
                destination.put(key, b"rebuilt-gold")
        return {"fato_preco_diario": 1}

    monkeypatch.setattr(silver, "rebuild", rebuild)
    monkeypatch.setattr(gold, "build", build)
    return storage


def _run_pipeline(
    *,
    root: Path,
    gravar: bool = False,
    confirmar: bool = False,
    substituir: bool = False,
    instante_backup: datetime = BACKUP_TIME,
):
    return pipeline.run_pipeline(
        root,
        fonte="s3",
        destino="s3",
        gravar=gravar,
        confirmar_escrita_s3=confirmar,
        substituir_proprios=substituir,
        instante_backup=instante_backup,
    )


def _wallet_rows(days: tuple[date, ...]) -> list[dict[str, Any]]:
    return [
        {
            "data": day,
            "group_id": GROUP_ID,
            "carteira": wallet,
            "valor_brl": 1000.0,
            "retorno_acumulado": 0.1,
            "taxa_venda": rate,
        }
        for day in days
        for wallet in publicar_carteira.CARTEIRAS
        for rate in publicar_carteira.TAXAS
    ]


def _wallet_payload(days: tuple[date, ...]) -> bytes:
    table = publicar_carteira.montar_tabela_contrato(_wallet_rows(days))
    output = BytesIO()
    pq.write_table(table, output, compression="NONE", use_dictionary=False)
    return output.getvalue()


def test_substituir_flag_sem_gravar_ou_confirmacao_falha_antes_de_es(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("não deve inicializar etapas nem storage antes das guardas")

    monkeypatch.setattr(collector, "get_s3", forbidden)
    monkeypatch.setattr(pipeline, "_load_stages", forbidden)
    for gravar, confirmar in ((False, False), (False, True), (True, False)):
        with pytest.raises(pipeline.PipelineError, match="substituir-proprios"):
            pipeline.run_pipeline(
                fonte="s3",
                destino="s3",
                gravar=gravar,
                confirmar_escrita_s3=confirmar,
                substituir_proprios=True,
            )


@pytest.mark.parametrize(
    "unsafe_key",
    [
        f"raw/tcgplayer/group_id={GROUP_ID}/data=2026-11-01/prices.json",
        "silver/preco_diario/group_id=99999/data=2026-11-01/preco.parquet",
        "silver/tabela_inventada/group_id=23651/data=2026-11-01/x.parquet",
        "gold_turma/carteira/group_id=99999/carteira.parquet",
    ],
)
def test_escopo_recusa_raw_outro_group_tabela_e_carteira_alheia(unsafe_key):
    with pytest.raises(pipeline.PipelineError):
        pipeline.validar_escopo_substituicao(
            [unsafe_key],
            gold_tables=gold.SCHEMAS,
            carteira_key=publicar_carteira.CHAVE_DESTINO,
        )


def test_escopo_nao_aceita_chave_autorizada_injetada():
    with pytest.raises(pipeline.PipelineError, match="T-45"):
        pipeline.validar_escopo_substituicao(
            ["raw/tcgplayer/group_id=23651/data=2026-11-01/prices.json"],
            gold_tables=gold.SCHEMAS,
            carteira_key="raw/tcgplayer/group_id=23651/data=2026-11-01/prices.json",
        )


def test_planejamento_e_repetivel_e_preserva_orfaos_sem_mutar_entradas():
    staged = {SILVER_KEY: b"new-silver", GOLD_KEY: b"new-gold"}
    existing = {SILVER_KEY, ORPHAN_KEY}
    staged_before = dict(staged)
    existing_before = set(existing)

    first = pipeline.planejar_substituicao(staged, existing)
    second = pipeline.planejar_substituicao(staged, existing)

    assert first == second
    assert first.criados == (GOLD_KEY,)
    assert first.substituidos == (SILVER_KEY,)
    assert first.inalterados == (ORPHAN_KEY,)
    assert staged == staged_before
    assert existing == existing_before


def test_backup_local_preserva_bytes_e_nao_sobrescreve(tmp_path):
    paths = pipeline.fazer_backup_local(
        {SILVER_KEY: b"previous-version"},
        tmp_path,
        BACKUP_TIME,
    )
    path = paths[SILVER_KEY]
    assert path == (
        tmp_path / "backup_bucket" / "20261207-123045" / SILVER_KEY
    )
    assert path.read_bytes() == b"previous-version"

    with pytest.raises(pipeline.PipelineError):
        pipeline.fazer_backup_local(
            {SILVER_KEY: b"another-version"},
            tmp_path,
            BACKUP_TIME,
        )
    assert path.read_bytes() == b"previous-version"


def test_simulacao_pipeline_reporta_criados_substituidos_e_orfaos_sem_put(
    monkeypatch, tmp_path
):
    storage = _install_pipeline(
        monkeypatch,
        existing={
            SILVER_KEY: b"old-silver",
            ORPHAN_KEY: b"old-orphan",
            GOLD_KEY: b"old-gold",
        },
    )

    report = _run_pipeline(root=tmp_path)

    counts = report.contagens["substituicao"]
    assert counts["preco_diario"] == {
        "criados": 0,
        "substituidos": 1,
        "inalterados": 0,
    }
    assert counts["fato_preco_diario"] == {
        "criados": 0,
        "substituidos": 1,
        "inalterados": 0,
    }
    assert counts["colecao"]["inalterados"] == 1
    assert report.particoes_orfas == (ORPHAN_KEY,)
    assert storage.client.put_keys == []
    assert storage.client.delete_calls == 0


def test_sem_flag_objeto_existente_recusa_gravacao_como_antes(monkeypatch, tmp_path):
    storage = _install_pipeline(monkeypatch, existing={SILVER_KEY: b"old"})

    with pytest.raises(pipeline.PipelineError, match="exist"):
        _run_pipeline(root=tmp_path, gravar=True, confirmar=True)

    assert storage.client.put_keys == []
    assert storage.client.delete_calls == 0


def test_substitui_existentes_cria_novos_e_faz_todos_backups_antes_do_primeiro_put(
    monkeypatch, tmp_path
):
    storage = _install_pipeline(
        monkeypatch,
        existing={SILVER_KEY: b"old-silver", GOLD_KEY: b"old-gold"},
    )
    expected_backup_dir = tmp_path / "backup_bucket" / "20261207-123045"

    def assert_backups_precede_put(key):
        assert (expected_backup_dir / SILVER_KEY).read_bytes() == b"old-silver"
        assert (expected_backup_dir / GOLD_KEY).read_bytes() == b"old-gold"

    storage.client.before_put = assert_backups_precede_put
    report = _run_pipeline(
        root=tmp_path,
        gravar=True,
        confirmar=True,
        substituir=True,
    )

    assert set(storage.client.put_keys) == {SILVER_KEY, GOLD_KEY}
    assert report.particoes_gravadas == tuple(sorted((SILVER_KEY, GOLD_KEY)))
    assert storage.client.objects[SILVER_KEY] == b"rebuilt-silver"
    assert storage.client.objects[GOLD_KEY] == b"rebuilt-gold"
    assert storage.client.delete_calls == 0
    assert not any(key.startswith("raw/") for key in storage.client.put_keys)


def test_falha_em_qualquer_backup_impede_todos_os_puts(monkeypatch, tmp_path):
    storage = _install_pipeline(
        monkeypatch,
        existing={SILVER_KEY: b"old-silver", GOLD_KEY: b"old-gold"},
        fail_get={GOLD_KEY},
    )

    with pytest.raises(pipeline.PipelineError, match="backup"):
        _run_pipeline(
            root=tmp_path,
            gravar=True,
            confirmar=True,
            substituir=True,
        )

    assert storage.client.put_keys == []
    assert storage.client.delete_calls == 0


def test_publicacao_simula_substituicao_e_recusa_regressao_de_cobertura_diaria(
    tmp_path,
):
    key = publicar_carteira.CHAVE_DESTINO
    published_days = (date(2026, 12, 1), date(2026, 12, 2))
    replacement_days = (date(2026, 12, 2), date(2026, 12, 3))
    storage = FakeStorage(
        FakeClient({key: _wallet_payload(published_days)})
    )

    with pytest.raises(publicar_carteira.PublicacaoError, match="cobertura"):
        publicar_carteira.publicar(
            _wallet_payload(replacement_days),
            storage,
        )

    assert storage.client.put_keys == []
    assert storage.client.delete_calls == 0


@pytest.mark.parametrize(
    ("published_days", "replacement_days", "message"),
    [
        (
            (date(2026, 12, 2), date(2026, 12, 3)),
            (date(2026, 12, 1), date(2026, 12, 2)),
            "data final",
        ),
        (
            (date(2026, 12, 1), date(2026, 12, 2)),
            (date(2026, 12, 2),),
            "menos linhas",
        ),
    ],
)
def test_publicacao_regressiva_em_data_final_ou_linhas_e_recusada(
    published_days, replacement_days, message
):
    key = publicar_carteira.CHAVE_DESTINO
    published = _wallet_payload(published_days)
    storage = FakeStorage(FakeClient({key: published}))

    with pytest.raises(publicar_carteira.PublicacaoError, match=message):
        publicar_carteira.publicar(
            _wallet_payload(replacement_days),
            storage,
        )


def test_publicacao_confirmada_faz_backup_existente_antes_de_put(tmp_path):
    key = publicar_carteira.CHAVE_DESTINO
    previous = _wallet_payload((date(2026, 12, 1),))
    replacement = _wallet_payload(
        (date(2026, 12, 1), date(2026, 12, 2))
    )
    client = FakeClient({key: previous})
    storage = FakeStorage(client)
    backup_path = (
        tmp_path / "backup_bucket" / "20261207-123045" / key
    )

    def assert_backup_precedes_put(_key):
        assert backup_path.read_bytes() == previous

    client.before_put = assert_backup_precedes_put
    report = publicar_carteira.publicar(
        replacement,
        storage,
        gravar=True,
        confirmar_escrita_s3=True,
        substituir_proprios=True,
        raiz_local=tmp_path,
        instante_backup=BACKUP_TIME,
    )

    assert report.substituidas == 1
    assert report.criadas == 0
    assert report.inalteradas == 0
    assert client.put_keys == [key]
    assert client.delete_calls == 0


def test_flag_de_substituicao_na_publicacao_sem_confirmacao_nao_faz_e_s():
    storage = FakeStorage(FakeClient())

    with pytest.raises(publicar_carteira.PublicacaoError, match="substituir-proprios"):
        publicar_carteira.publicar(
            b"invalid payload",
            storage,
            substituir_proprios=True,
        )

    assert storage.client.calls == []
