"""Validates requirement traceability and ATAM scenario documents."""

from __future__ import annotations

import os
import re
from pathlib import Path

from tests.test_secrets_not_versioned import _contains_secret as scan_text


ROOT = Path(__file__).resolve().parents[1]
TRACE_PATH = Path(os.environ.get("T48_TRACE_PATH", ROOT / "docs/rastreabilidade.md"))
ATAM_PATH = Path(os.environ.get("T48_ATAM_PATH", ROOT / "docs/atam.md"))
VALID_STATES = {"atendido", "parcial", "não atendido"}
PARTS = (
    "Fonte do estímulo",
    "Estímulo",
    "Artefato",
    "Ambiente",
    "Resposta",
    "Medida da resposta",
)


def _read(path: Path) -> str:
    assert path.is_file(), f"documento obrigatório ausente: {path.relative_to(ROOT)}"
    return path.read_text(encoding="utf-8")


def _requirements() -> set[str]:
    text = (ROOT / "specs/spec.md").read_text(encoding="utf-8")
    return set(re.findall(r"^###\s+((?:RF|RNF)-\d+)\s+[—-]", text, flags=re.MULTILINE))


def _task_ids() -> set[str]:
    text = (ROOT / "specs/tasks.md").read_text(encoding="utf-8")
    return set(re.findall(r"^\|\s*(T-\d+)\s*\|", text, flags=re.MULTILINE))


def _trace_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(r"(?:RF|RNF)-\d+", cells[0]):
            rows.append(cells)
    return rows


def _inline_paths(cell: str) -> list[str]:
    return [item.strip() for item in re.findall(r"`([^`]+)`", cell)]


def test_each_spec_requirement_has_exactly_one_traceability_row() -> None:
    expected = _requirements()
    rows = _trace_rows(_read(TRACE_PATH))
    present = [row[0] for row in rows]
    assert set(present) == expected, (
        f"requisitos ausentes={sorted(expected - set(present))}; "
        f"inexistentes={sorted(set(present) - expected)}"
    )
    duplicates = sorted({item for item in present if present.count(item) != 1})
    assert not duplicates, f"requisitos não aparecem exatamente uma vez: {duplicates}"
    assert all(len(row) == 8 for row in rows), "cada linha deve preencher as oito colunas"


def test_traceability_states_tasks_and_cited_paths_are_valid() -> None:
    rows = _trace_rows(_read(TRACE_PATH))
    task_ids = _task_ids()
    for row in rows:
        requirement, _, tasks_cell, code_test_cell, evidence_cell, adr_cell, state, _ = row
        assert state in VALID_STATES, f"estado inválido em {requirement}: {state}"

        cited_tasks = set(re.findall(r"\bT-\d+\b", tasks_cell))
        assert cited_tasks <= task_ids, (
            f"tarefas inexistentes em {requirement}: {sorted(cited_tasks - task_ids)}"
        )

        for cell in (code_test_cell, evidence_cell, adr_cell):
            for cited in _inline_paths(cell):
                assert (ROOT / cited).is_file(), f"caminho citado não existe em {requirement}: {cited}"

        if state == "atendido":
            has_test = any(path.startswith("tests/") for path in _inline_paths(code_test_cell))
            has_evidence = any(path.startswith("docs/evidencias/") for path in _inline_paths(evidence_cell))
            assert has_test or has_evidence, (
                f"{requirement} marcado atendido sem teste ou evidência; ADR sozinho não prova"
            )


def test_each_atam_scenario_has_six_parts_and_an_existing_adr() -> None:
    text = _read(ATAM_PATH)
    sections = re.split(r"(?m)^###\s+", text)[1:]
    scenarios = [section for section in sections if re.match(r"Cenário\s+ATAM\b", section)]
    assert scenarios, "atam.md precisa conter cenários com título 'Cenário ATAM'"
    for scenario in scenarios:
        title = scenario.splitlines()[0]
        for part in PARTS:
            match = re.search(
                rf"(?m)^-[ \t]+\*{{0,2}}{re.escape(part)}:\*{{0,2}}[ \t]*(.*)$",
                scenario,
            )
            assert match and match.group(1).strip(), f"{title}: parte vazia ou ausente: {part}"
        for cited in re.findall(r"`([^`]+)`", scenario):
            if cited.startswith(("src/", "tests/", "docs/", "dashboard/", "specs/", "README.md", "AGENTS.md")):
                assert (ROOT / cited).is_file(), f"{title}: caminho citado não existe: {cited}"
        adr_paths = re.findall(r"`(docs/adr/[^`]+\.md)`", scenario)
        assert adr_paths, f"{title}: cite ao menos um caminho ADR existente"
        for cited in adr_paths:
            assert (ROOT / cited).is_file(), f"{title}: ADR citado não existe: {cited}"


def test_traceability_has_known_limitations_section() -> None:
    text = _read(TRACE_PATH)
    assert re.search(r"(?m)^## Limitações conhecidas\s*$", text), (
        "rastreabilidade deve conter a seção Limitações conhecidas"
    )


def test_traceability_and_atam_documents_have_no_credential_values() -> None:
    assert not scan_text(_read(TRACE_PATH), suffix=".md"), (
        "possível valor de credencial em docs/rastreabilidade.md"
    )
    assert not scan_text(_read(ATAM_PATH), suffix=".md"), (
        "possível valor de credencial em docs/atam.md"
    )
