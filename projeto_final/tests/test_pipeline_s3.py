from __future__ import annotations

from datetime import date
from io import BytesIO
import pytest
from botocore.exceptions import ClientError

from src import collector, gold, pipeline, silver


GROUP_ID = 23651
RAW_PREFIX = f"raw/tcgplayer/group_id={GROUP_ID}/"
SILVER_KEY = f"silver/group_id={GROUP_ID}/test.parquet"
GOLD_KEY = f"gold/group_id={GROUP_ID}/test.parquet"


class _FakeS3Client:
    def __init__(self, objects=None):
        self.objects = dict(objects or {})
        self.calls = []
        self.put_keys = []
        self.delete_calls = 0

    def get_object(self, *, Bucket, Key):
        self.calls.append(("get", Bucket, Key))
        if Key not in self.objects:
            raise ClientError(
                {"Error": {"Code": "NoSuchKey", "Message": "missing"}},
                "GetObject",
            )
        return {"Body": BytesIO(self.objects[Key])}

    def list_objects_v2(self, *, Bucket, Prefix, **kwargs):
        self.calls.append(("list", Bucket, Prefix))
        keys = sorted(key for key in self.objects if key.startswith(Prefix))
        return {"Contents": [{"Key": key} for key in keys], "IsTruncated": False}

    def head_object(self, *, Bucket, Key):
        self.calls.append(("head", Bucket, Key))
        if Key not in self.objects:
            raise ClientError(
                {"Error": {"Code": "404", "Message": "missing"}},
                "HeadObject",
            )
        return {}

    def put_object(self, *, Bucket, Key, Body, **kwargs):
        self.calls.append(("put", Bucket, Key))
        self.put_keys.append(Key)
        self.objects[Key] = Body

    def delete_object(self, **kwargs):
        self.delete_calls += 1
        self.calls.append(("delete", kwargs.get("Bucket"), kwargs.get("Key")))


class _FakeS3Storage:
    bucket = "tcg"

    def __init__(self, objects=None):
        self.client = _FakeS3Client(objects)

    def prefixes(self, prefix):
        self.client.calls.append(("prefixes", self.bucket, prefix))
        found = set()
        for key in self.client.objects:
            if key.startswith(prefix):
                tail = key[len(prefix) :]
                if "/" in tail:
                    found.add(prefix + tail.split("/", 1)[0] + "/")
        return sorted(found)


def _raw_objects():
    day = date(2026, 11, 1).isoformat()
    return {
        f"{RAW_PREFIX}data={day}/products.json": b'{"success":true,"results":[]}',
        f"{RAW_PREFIX}data={day}/prices.json": b'{"success":true,"results":[]}',
    }


def _install_fake_pipeline(monkeypatch, *, output_keys=(SILVER_KEY, GOLD_KEY), objects=None):
    s3 = _FakeS3Storage({**_raw_objects(), **(objects or {})})
    monkeypatch.setattr(collector, "get_s3", lambda: s3)
    monkeypatch.setattr(pipeline, "_load_stages", lambda: (silver, gold))

    def rebuild(fonte, destino, group_id):
        assert group_id == GROUP_ID
        assert fonte.datas(RAW_PREFIX) == [date(2026, 11, 1)]
        fonte.get(f"{RAW_PREFIX}data=2026-11-01/prices.json")
        for key in output_keys:
            if key.startswith(("silver/", "quarentena/")):
                destino.put(key, b"derived-silver")
        return {"preco_diario": {"lidos": 1, "validos": 1, "quarentena": 0}}

    def build(fonte, destino, group_id):
        assert group_id == GROUP_ID
        assert fonte.get(SILVER_KEY) == b"derived-silver"
        for key in output_keys:
            if key.startswith("gold/") or key.startswith("raw/"):
                destino.put(key, b"derived-gold")
        return {"fato_preco_diario": 1}

    monkeypatch.setattr(silver, "rebuild", rebuild)
    monkeypatch.setattr(gold, "build", build)
    return s3


def _run(*, gravar=False, confirmar=False):
    return pipeline.run_pipeline(
        fonte="s3",
        destino="s3",
        gravar=gravar,
        confirmar_escrita_s3=confirmar,
    )


def _install_local_source_stages(monkeypatch):
    s3 = _FakeS3Storage()
    get_s3_calls = []

    def get_s3():
        get_s3_calls.append("get_s3")
        return s3

    def rebuild(fonte, destino, group_id):
        assert group_id == GROUP_ID
        destino.put(SILVER_KEY, b"derived-silver")
        return {"preco_diario": {"lidos": 1, "validos": 1, "quarentena": 0}}

    def build(fonte, destino, group_id):
        assert group_id == GROUP_ID
        assert fonte.get(SILVER_KEY) == b"derived-silver"
        destino.put(GOLD_KEY, b"derived-gold")
        return {"fato_preco_diario": 1}

    monkeypatch.setattr(collector, "get_s3", get_s3)
    monkeypatch.setattr(pipeline, "_load_stages", lambda: (silver, gold))
    monkeypatch.setattr(silver, "rebuild", rebuild)
    monkeypatch.setattr(gold, "build", build)
    return s3, get_s3_calls


def test_s3_simulation_does_not_call_put_object(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch)

    report = _run()

    assert report.modo == "simulação"
    assert s3.client.put_keys == []
    assert "put" not in [call[0] for call in s3.client.calls]


def test_s3_destination_keys_stay_under_the_own_silver_and_gold_prefixes(
    monkeypatch,
):
    s3 = _install_fake_pipeline(monkeypatch)

    report = _run()

    assert set(report.particoes_previstas) == {SILVER_KEY, GOLD_KEY}
    assert all(
        key.startswith(f"{layer}/group_id={GROUP_ID}/")
        for key in report.particoes_previstas
        for layer in ("silver", "gold")
        if key.startswith(f"{layer}/")
    )
    assert not s3.client.put_keys


def test_s3_does_not_plan_or_write_quarantine(monkeypatch):
    quarantine_key = "quarentena/preco_diario/rejeitados.json"
    s3 = _install_fake_pipeline(
        monkeypatch, output_keys=(SILVER_KEY, GOLD_KEY, quarantine_key)
    )

    report = _run()

    assert set(report.particoes_previstas) == {SILVER_KEY, GOLD_KEY}
    assert quarantine_key not in report.particoes_previstas
    assert "quarentena" in {item["etapa"] for item in report.etapas_puladas}
    assert not s3.client.put_keys


@pytest.mark.parametrize(
    "unsafe_key",
    [
        f"raw/tcgplayer/group_id={GROUP_ID}/data=2026-11-01/forbidden.json",
        "silver/group_id=99999/test.parquet",
    ],
)
def test_unsafe_destination_key_is_rejected_before_any_write(monkeypatch, unsafe_key):
    s3 = _install_fake_pipeline(monkeypatch, output_keys=(SILVER_KEY, unsafe_key))

    with pytest.raises(pipeline.PipelineError):
        _run(gravar=True, confirmar=True)

    assert s3.client.put_keys == []
    assert "put" not in [call[0] for call in s3.client.calls]


def test_existing_s3_destination_stops_before_writing_any_object(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch, objects={SILVER_KEY: b"existing"})

    with pytest.raises(pipeline.PipelineError, match="exist"):
        _run(gravar=True, confirmar=True)

    assert s3.client.put_keys == []


def test_s3_write_requires_both_gravar_and_explicit_confirmation(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch)

    simulated = _run(gravar=False, confirmar=True)
    assert simulated.modo == "simulação"

    with pytest.raises(pipeline.PipelineError, match="confirmação"):
        _run(gravar=True, confirmar=False)

    assert s3.client.put_keys == []


def test_cli_without_confirmation_stops_before_creating_s3_client(monkeypatch, capsys):
    def forbidden_client():
        raise AssertionError("S3 client must not be initialized without confirmation")

    monkeypatch.setattr(collector, "get_s3", forbidden_client)

    result = pipeline.main(["rebuild", "--destino", "s3", "--gravar"])

    assert result == 1
    assert "confirmação explícita" in capsys.readouterr().err


def test_pipeline_never_calls_delete_object(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch, objects={SILVER_KEY: b"existing"})

    with pytest.raises(pipeline.PipelineError):
        _run(gravar=True, confirmar=True)

    assert s3.client.delete_calls == 0


def test_second_s3_write_stops_on_existing_keys_without_new_writes(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch)

    first = _run(gravar=True, confirmar=True)
    written_once = list(s3.client.put_keys)
    assert set(written_once) == {SILVER_KEY, GOLD_KEY}

    with pytest.raises(pipeline.PipelineError, match="exist"):
        _run(gravar=True, confirmar=True)

    assert s3.client.put_keys == written_once
    assert first.particoes_gravadas == tuple(sorted((SILVER_KEY, GOLD_KEY)))


def test_s3_raw_reads_are_limited_to_the_own_raw_prefix(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch)

    _run()

    raw_reads = [call[2] for call in s3.client.calls if call[0] == "get"]
    assert raw_reads
    assert all(key.startswith(RAW_PREFIX) for key in raw_reads)
    source_prefixes = [call[2] for call in s3.client.calls if call[0] == "prefixes"]
    assert source_prefixes
    assert all(prefix in pipeline.RAW_PREFIXES for prefix in source_prefixes)
    destination_prefixes = [call[2] for call in s3.client.calls if call[0] == "list"]
    assert set(destination_prefixes) == set(pipeline.DERIVED_PREFIXES)


def test_s3_simulation_is_repeatable_and_does_not_mutate_input_objects(monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch)
    before = dict(s3.client.objects)

    first = _run()
    second = _run()

    assert first == second
    assert s3.client.objects == before
    assert not s3.client.put_keys


def test_local_source_to_s3_simulation_is_rejected_before_get_s3(
    tmp_path, monkeypatch
):
    s3, get_s3_calls = _install_local_source_stages(monkeypatch)
    error = None

    try:
        pipeline.run_pipeline(tmp_path, fonte="local", destino="s3")
    except pipeline.PipelineError as exc:
        error = str(exc)

    assert (len(get_s3_calls), s3.client.put_keys, error) == (
        0,
        [],
        "destino S3 exige fonte S3",
    )


def test_local_source_to_s3_write_is_rejected_before_get_s3_or_put(
    tmp_path, monkeypatch
):
    s3, get_s3_calls = _install_local_source_stages(monkeypatch)
    error = None

    try:
        pipeline.run_pipeline(
            tmp_path,
            fonte="local",
            destino="s3",
            gravar=True,
            confirmar_escrita_s3=True,
        )
    except pipeline.PipelineError as exc:
        error = str(exc)

    assert (len(get_s3_calls), s3.client.put_keys, error) == (
        0,
        [],
        "destino S3 exige fonte S3",
    )


def test_s3_source_with_local_destination_still_writes_locally(tmp_path, monkeypatch):
    s3 = _install_fake_pipeline(monkeypatch)

    report = pipeline.run_pipeline(
        tmp_path,
        fonte="s3",
        destino="local",
        gravar=True,
    )

    assert report.modo == "local"
    assert report.particoes_gravadas == tuple(sorted((SILVER_KEY, GOLD_KEY)))
    assert (tmp_path / SILVER_KEY).is_file()
    assert (tmp_path / GOLD_KEY).is_file()
    assert s3.client.put_keys == []


def test_cli_rejects_local_source_with_s3_destination(tmp_path, monkeypatch, capsys):
    s3, get_s3_calls = _install_local_source_stages(monkeypatch)

    result = pipeline.main(
        [
            "rebuild",
            "--fonte",
            "local",
            "--destino",
            "s3",
            "--raiz-local",
            str(tmp_path),
        ]
    )
    stderr = capsys.readouterr().err

    assert (result, len(get_s3_calls), s3.client.put_keys) == (1, 0, [])
    assert "destino S3 exige fonte S3" in stderr
