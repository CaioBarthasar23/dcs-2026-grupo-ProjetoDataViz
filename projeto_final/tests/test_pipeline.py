import hashlib
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import pytest

from src import pipeline


GROUP_ID = 23651


def _product(product_id=1):
    return {
        "productId": product_id,
        "name": "Pikachu ex",
        "cleanName": "Pikachu ex",
        "categoryId": 3,
        "groupId": GROUP_ID,
        "imageUrl": f"https://img/{product_id}.jpg",
        "url": f"https://tcg/{product_id}",
        "modifiedOn": "2024-12-23T20:27:39.373",
        "extendedData": [
            {"name": "Rarity", "displayName": "Rarity", "value": "Double Rare"},
            {"name": "Number", "displayName": "Number", "value": "057/191"},
        ],
    }


def _price(product_id=1, market=1.5):
    return {
        "productId": product_id,
        "lowPrice": 1.0,
        "midPrice": 1.4,
        "highPrice": 3.0,
        "marketPrice": market,
        "directLowPrice": None,
        "subTypeName": "Normal",
    }


def _write_raw_day(root: Path, day: date, *, prices=True):
    directory = root / f"raw/tcgplayer/group_id={GROUP_ID}/data={day.isoformat()}"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "products.json").write_text(
        json.dumps({"success": True, "errors": [], "results": [_product()]})
    )
    if prices:
        (directory / "prices.json").write_text(
            json.dumps({"success": True, "errors": [], "results": [_price()]})
        )


def _tree_hashes(root: Path, relative="raw"):
    base = root / relative
    if not base.exists():
        return {}
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(base.rglob("*"))
        if path.is_file()
    }


class _FakeLocalLake:
    def __init__(self, root):
        self.root = Path(root)

    def get(self, key):
        path = self.root / key
        return path.read_bytes() if path.is_file() else None

    def put(self, key, data):
        path = self.root / key
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def datas(self, prefix):
        directory = self.root / prefix
        if not directory.is_dir():
            return []
        found = []
        for path in directory.iterdir():
            if path.is_dir() and path.name.startswith("data="):
                try:
                    found.append(date.fromisoformat(path.name[5:]))
                except ValueError:
                    continue
        return sorted(found)


def _fake_stages(calls):
    def rebuild(fonte, destino, group_id):
        calls.append("silver")
        destino.put("silver/test.parquet", b"silver")
        return {"preco_diario": {"lidos": 1, "validos": 1, "quarentena": 0}}

    def build(fonte, destino, group_id):
        calls.append("gold")
        assert fonte.get("silver/test.parquet") == b"silver"
        destino.put("gold/test.parquet", b"gold")
        return {"fato_preco_diario": 1}

    return (
        SimpleNamespace(rebuild=rebuild, LocalLake=_FakeLocalLake),
        SimpleNamespace(build=build),
    )


def test_pipeline_orders_silver_then_gold(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(pipeline, "_load_stages", lambda: _fake_stages(calls))

    report = pipeline.run_pipeline(tmp_path)

    assert calls == ["silver", "gold"]
    assert report.etapas_executadas == ("silver.rebuild", "gold.build")


def test_failure_stops_following_steps_and_cli_returns_nonzero(
    tmp_path, monkeypatch, capsys
):
    calls = []

    def rebuild(*args, **kwargs):
        calls.append("silver")
        raise ValueError("silver failed")

    silver = SimpleNamespace(rebuild=rebuild, LocalLake=_FakeLocalLake)
    gold = SimpleNamespace(build=lambda *args, **kwargs: calls.append("gold"))
    monkeypatch.setattr(pipeline, "_load_stages", lambda: (silver, gold))

    result = pipeline.main(
        ["rebuild", "--fonte", "local", "--destino", "local", "--raiz-local", str(tmp_path)]
    )

    assert result != 0
    assert calls == ["silver"]
    error_output = capsys.readouterr().err
    assert "silver" in error_output
    assert '"etapa": "silver.rebuild"' in error_output
    assert '"etapa": "gold.build"' in error_output


def test_simulation_writes_no_files(tmp_path, monkeypatch):
    _write_raw_day(tmp_path, date(2026, 10, 1))
    before = _tree_hashes(tmp_path, "")
    calls = []
    monkeypatch.setattr(pipeline, "_load_stages", lambda: _fake_stages(calls))

    report = pipeline.run_pipeline(tmp_path)

    assert _tree_hashes(tmp_path, "") == before
    assert report.particoes_gravadas == ()
    assert "silver/test.parquet" in report.particoes_previstas
    assert "gold/test.parquet" in report.particoes_previstas


def test_raw_is_unchanged(tmp_path):
    _write_raw_day(tmp_path, date(2026, 10, 1))
    before = _tree_hashes(tmp_path)

    pipeline.run_pipeline(tmp_path, gravar=True)

    assert _tree_hashes(tmp_path) == before


def test_rebuild_is_idempotent(tmp_path):
    _write_raw_day(tmp_path, date(2026, 10, 1))

    first = pipeline.run_pipeline(tmp_path, gravar=True)
    first_outputs = _tree_hashes(tmp_path, "silver") | _tree_hashes(tmp_path, "gold")
    second = pipeline.run_pipeline(tmp_path, gravar=True)
    second_outputs = _tree_hashes(tmp_path, "silver") | _tree_hashes(tmp_path, "gold")

    assert first_outputs == second_outputs
    assert first == second


def test_s3_destination_requires_explicit_confirmation_before_io(tmp_path):
    root = tmp_path / "destination"
    with pytest.raises(pipeline.PipelineError, match="confirmação"):
        pipeline.run_pipeline(root, destino="s3", gravar=True)

    assert not root.exists()


def test_gaps_are_reported_without_synthetic_partitions(tmp_path):
    _write_raw_day(tmp_path, date(2026, 10, 1))
    _write_raw_day(tmp_path, date(2026, 10, 3))

    report = pipeline.run_pipeline(tmp_path, gravar=True)

    assert "2026-10-02" in report.lacunas
    assert all("data=2026-10-02" not in key for key in report.particoes_gravadas)
    assert not (
        tmp_path
        / f"silver/preco_diario/group_id={GROUP_ID}/data=2026-10-02/preco.parquet"
    ).exists()
    assert report.janela_lacunas.startswith("hipótese, validação pendente")


def test_orphaned_derived_partition_is_reported_and_preserved(tmp_path):
    _write_raw_day(tmp_path, date(2026, 10, 1))
    orphan = (
        tmp_path
        / f"silver/preco_diario/group_id={GROUP_ID}/data=2026-09-30/preco.parquet"
    )
    orphan.parent.mkdir(parents=True)
    orphan.write_bytes(b"old derived partition")

    report = pipeline.run_pipeline(tmp_path)

    assert orphan.read_bytes() == b"old derived partition"
    assert orphan.relative_to(tmp_path).as_posix() in report.particoes_orfas


def test_report_lists_executed_and_skipped_steps(tmp_path, monkeypatch):
    _write_raw_day(tmp_path, date(2026, 10, 1))
    calls = []
    monkeypatch.setattr(pipeline, "_load_stages", lambda: _fake_stages(calls))

    report = pipeline.run_pipeline(tmp_path)

    assert report.etapas_executadas == ("silver.rebuild", "gold.build")
    skipped = {item["etapa"]: item["motivo"] for item in report.etapas_puladas}
    assert "coleta" in skipped
    assert "simulação" in skipped["gravação"]
    assert report.particoes_lidas
    assert report.contagens["silver"]["preco_diario"]["lidos"] == 1
    assert report.contagens["gold"]["fato_preco_diario"] == 1


def test_pipeline_never_calls_collection_or_network(tmp_path, monkeypatch):
    _write_raw_day(tmp_path, date(2026, 10, 1))
    monkeypatch.setenv("PYTHON_DOTENV_DISABLED", "true")
    from src import collector

    def forbidden(*args, **kwargs):
        raise AssertionError("collection/network must not run")

    monkeypatch.setattr(collector, "coletar", forbidden)
    monkeypatch.setattr(collector, "http_get", forbidden)

    monkeypatch.delenv("PYTHON_DOTENV_DISABLED")
    report = pipeline.run_pipeline(tmp_path)

    assert os.environ["PYTHON_DOTENV_DISABLED"].lower() == "true"
    assert "coleta" in {item["etapa"] for item in report.etapas_puladas}


def test_cli_disables_dotenv_before_importing_stages(tmp_path):
    root = tmp_path / "lake"
    _write_raw_day(root, date(2026, 10, 1))
    work = tmp_path / "work"
    work.mkdir()
    (work / ".env").write_text("T27_DOTENV_SENTINEL=must_not_load\n")
    project = Path(__file__).resolve().parents[1]
    script = """
import os
from src.pipeline import main
result = main([
    "rebuild", "--fonte", "local", "--destino", "local",
    "--raiz-local", os.environ["T27_ROOT"],
])
print("dotenv_sentinel_loaded=", os.getenv("T27_DOTENV_SENTINEL"))
raise SystemExit(result)
"""
    environment = os.environ.copy()
    environment.pop("PYTHON_DOTENV_DISABLED", None)
    environment.pop("T27_DOTENV_SENTINEL", None)
    environment["PYTHONPATH"] = str(project)
    environment["T27_ROOT"] = str(root)

    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=work,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert "dotenv_sentinel_loaded= None" in result.stdout
    assert "must_not_load" not in result.stdout + result.stderr
    assert not (root / "silver").exists()
    assert not (root / "gold").exists()
