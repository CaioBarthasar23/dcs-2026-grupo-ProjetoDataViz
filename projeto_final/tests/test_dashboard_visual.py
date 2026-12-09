"""T-41: tokens, contraste e tema do dashboard (fonte única em dashboard/visual.py)."""
from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


def _visual():
    from dashboard import visual

    return visual


def _hex_do_cinza(percentual: int) -> str:
    canal = round(255 * (1 - percentual / 100))
    return f"#{canal:02X}{canal:02X}{canal:02X}"


def test_cinzas_sao_derivados_da_tabela_do_manual():
    visual = _visual()

    for percentual in range(10, 110, 10):
        token = getattr(visual, f"CINZA_{percentual}")
        assert token == _hex_do_cinza(percentual), percentual


def test_razao_de_contraste_em_casos_conhecidos():
    visual = _visual()

    assert visual.razao_contraste(visual.PRETO, visual.BRANCO) == pytest.approx(21.0)
    assert visual.razao_contraste(visual.BRANCO, visual.BRANCO) == pytest.approx(1.0)
    assert visual.razao_contraste(visual.VERMELHO, visual.BRANCO) == pytest.approx(
        4.60, abs=0.01
    )


def test_contraste_minimo_de_texto_4_5():
    visual = _visual()
    combinacoes = [
        (visual.PRETO, visual.BRANCO),
        (visual.CINZA_60, visual.BRANCO),
        (visual.CINZA_70, visual.BRANCO),
        (visual.CINZA_80, visual.BRANCO),
        (visual.CINZA_90, visual.BRANCO),
        (visual.CINZA_100, visual.BRANCO),
        (visual.BRANCO, visual.VERMELHO),
    ]

    for texto, fundo in combinacoes:
        assert visual.razao_contraste(texto, fundo) >= 4.5, (texto, fundo)


def test_contraste_minimo_das_series_3_0():
    visual = _visual()

    for cor in visual.CORES_SERIES:
        assert visual.razao_contraste(cor, visual.FUNDO) >= 3.0, cor


def test_series_tem_tracos_distintos_e_rotulos():
    visual = _visual()

    assert len(visual.CORES_SERIES) >= 5
    assert len(set(visual.CORES_SERIES)) == len(visual.CORES_SERIES)
    assert len(visual.TRACOS_SERIES) >= len(visual.CORES_SERIES)
    assert len(set(visual.TRACOS_SERIES)) == len(visual.TRACOS_SERIES)


def test_config_tema_usa_os_tokens_de_visual():
    visual = _visual()
    with (RAIZ / ".streamlit" / "config.toml").open("rb") as arquivo:
        config = tomllib.load(arquivo)
    tema = config["theme"]

    assert tema["primaryColor"] == visual.VERMELHO
    assert tema["backgroundColor"] == visual.BRANCO
    assert tema["secondaryBackgroundColor"] == visual.CINZA_10
    assert tema["textColor"] == visual.PRETO
    assert tema["font"] == visual.FONTE
    assert tema["base"] == "light"


def test_config_tema_nao_declara_cor_fora_dos_tokens():
    with (RAIZ / ".streamlit" / "config.toml").open("rb") as arquivo:
        tema = tomllib.load(arquivo)["theme"]

    assert set(tema) == {
        "base",
        "primaryColor",
        "backgroundColor",
        "secondaryBackgroundColor",
        "textColor",
        "font",
    }
