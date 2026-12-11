"""Checks that README commands and collection gaps match the project."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

from tests.test_secrets_not_versioned import _contains_secret


ROOT = Path(__file__).resolve().parents[1]
README_PATH = Path(os.environ.get("T28_README_PATH", ROOT / "README.md"))
MODULE_COMMAND = re.compile(r"python\s+-m\s+(src\.[A-Za-z_][A-Za-z0-9_.]*)")
SRC_COMMAND = re.compile(r"python\s+-m\s+(src\.(?:pipeline|publicar_carteira))\b[^\n]*")
OPTION = re.compile(r"(?<!\w)--[a-z][a-z0-9-]*")


def _readme_text() -> str:
    assert README_PATH.is_file(), f"README ausente: {README_PATH}"
    return README_PATH.read_text(encoding="utf-8")


def _code_blocks(text: str) -> str:
    return "\n".join(
        block
        for block in re.findall(r"```[^\n]*\n(.*?)```", text, flags=re.DOTALL)
    )


def test_readme_documents_required_commands() -> None:
    text = _readme_text()
    for command in (
        "python -m src.pipeline rebuild",
        "python -m pytest",
        "python -m src.publicar_carteira publicar",
        "python -m streamlit run dashboard/app_home.py",
    ):
        assert command in text, f"comando ausente no README: {command}"


def test_readme_src_commands_reference_existing_modules() -> None:
    code = _code_blocks(_readme_text())
    modules = MODULE_COMMAND.findall(code)
    assert modules, "nenhum comando python -m src.<módulo> em bloco de código"
    for module in modules:
        relative = Path(*module.split("."))
        assert (ROOT / relative.with_suffix(".py")).is_file() or (
            ROOT / relative / "__init__.py"
        ).is_file(), f"módulo documentado não existe: {module}"


def _module_help(module: str, subcommand: str) -> str:
    result = subprocess.run(
        ["python", "-m", module, subcommand, "--help"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, (
        f"ajuda de {module} terminou com {result.returncode}: {result.stderr}"
    )
    return result.stdout + result.stderr


def test_documented_pipeline_and_publisher_flags_exist_in_module_help() -> None:
    code = _code_blocks(_readme_text())
    commands = [match.group(0) for match in SRC_COMMAND.finditer(code)]
    documented = {
        "src.pipeline": set(),
        "src.publicar_carteira": set(),
    }
    for command in commands:
        module = "src.pipeline" if "src.pipeline" in command else "src.publicar_carteira"
        documented[module].update(OPTION.findall(command))

    for module, subcommand in (
        ("src.pipeline", "rebuild"),
        ("src.publicar_carteira", "publicar"),
    ):
        help_text = _module_help(module, subcommand)
        available = set(OPTION.findall(help_text))
        missing = documented[module] - available
        assert not missing, (
            f"flags documentadas sem suporte em {module}: {', '.join(sorted(missing))}"
        )


def test_readme_declares_collection_gaps_and_ptax_recovery() -> None:
    text = _readme_text()
    table_rows = [
        row.strip()
        for row in text.splitlines()
        if row.strip().startswith("|") and row.count("|") >= 3
    ]
    date_row = next(
        (
            row
            for row in table_rows
            if all(re.search(rf"\b{day}\b", row) for day in ("23", "24", "26", "27"))
            and re.search(r"\b30/11\b", row)
        ),
        None,
    )
    assert date_row is not None, "tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha"
    cells = [cell.strip() for cell in date_row.strip("|").split("|")]
    assert len(cells) >= 3 and re.search(r"\w", cells[2]), (
        "a linha das datas precisa informar um motivo na coluna Motivo"
    )
    assert re.search(
        r"PTAX.{0,100}recuperad[ao].{0,50}01/12/2026|"
        r"recuperad[ao].{0,50}PTAX.{0,100}01/12/2026",
        text,
        flags=re.IGNORECASE,
    ), "README deve informar 01/12/2026 como data de recuperação da PTAX"


def test_readme_contains_no_credential_value() -> None:
    assert not _contains_secret(_readme_text(), suffix=".md"), (
        "possível valor de credencial no README"
    )
