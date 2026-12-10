from __future__ import annotations

from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from streamlit.testing.v1 import AppTest

from dashboard import visual


DATA1 = date(2026, 1, 1)
DATA2 = date(2026, 1, 2)
TAXA_ZERO = Decimal("0")
TAXA_VENDA = Decimal("0.15")
CARTEIRAS = ("selado", "cesta_raras", "propria", "dolar", "cdi")


def _resultado_carteiras():
    valores_zero = {
        "selado": (Decimal("800"), Decimal("820")),
        "cesta_raras": (Decimal("900"), Decimal("950")),
        "propria": (Decimal("1000"), Decimal("1000")),
        "dolar": (Decimal("1100"), Decimal("1150")),
        "cdi": (Decimal("1000"), Decimal("1010")),
    }
    valores_taxados = {
        carteira: (
            valores_zero[carteira][0] * Decimal("0.85")
            if carteira in ("selado", "cesta_raras", "propria")
            else valores_zero[carteira][0],
            valores_zero[carteira][1] * Decimal("0.85")
            if carteira in ("selado", "cesta_raras", "propria")
            else valores_zero[carteira][1],
        )
        for carteira in CARTEIRAS
    }
    linhas = []
    graficos = {}
    for taxa, valores in (
        (TAXA_ZERO, valores_zero),
        (TAXA_VENDA, valores_taxados),
    ):
        graficos[taxa] = []
        for indice, dia in enumerate((DATA1, DATA2)):
            graficos[taxa].append(
                {
                    "data": dia,
                    **{
                        carteira: float(valores[carteira][indice])
                        for carteira in CARTEIRAS
                    },
                }
            )
            for carteira in CARTEIRAS:
                valor = valores[carteira][indice]
                linhas.append(
                    {
                        "data": dia,
                        "group_id": 23651,
                        "carteira": carteira,
                        "valor_brl": valor,
                        "retorno_acumulado": valor / Decimal("1000") - 1,
                        "taxa_venda": taxa,
                    }
                )
    resultados_finais = [
        {
            "carteira": carteira,
            "sem_taxa": valores_zero[carteira][-1],
            "com_taxa": valores_taxados[carteira][-1],
        }
        for carteira in CARTEIRAS
    ]
    metricas = {
        carteira: {
            taxa: {
                "retorno_acumulado": Decimal("0.01"),
                "excesso_sobre_cdi": Decimal("0.02"),
                "perda_maxima": Decimal("0.03"),
                "dias_preco_carregado": 0,
            }
            for taxa in (TAXA_ZERO, TAXA_VENDA)
        }
        for carteira in CARTEIRAS
    }
    return {
        "dados_grafico_por_taxa": graficos,
        "linhas_contrato": linhas,
        "resultados_finais": resultados_finais,
        "metricas": metricas,
        "preco_carregado_por_dia": [],
        "data_inicial": DATA1,
        "ultima_data": DATA2,
        "datas_sem_coleta": [],
    }


def _run_carteiras(monkeypatch):
    from dashboard import app_carteiras

    monkeypatch.setattr(
        app_carteiras,
        "carregar_silver",
        lambda _root: {
            "precos": [],
            "produtos": [],
            "cambios": [],
            "caminhos": [],
        },
    )
    monkeypatch.setattr(app_carteiras, "_carregar_cdi_local", lambda _root: [])
    monkeypatch.setattr(
        app_carteiras,
        "preparar_painel_carteiras",
        lambda *_args: _resultado_carteiras(),
    )
    monkeypatch.setattr(
        app_carteiras.narrative,
        "achado_carteiras",
        lambda *_args: "resultado calculado",
    )
    monkeypatch.setattr(
        app_carteiras.narrative,
        "rotulos_finais",
        lambda *_args: "",
    )

    def run():
        from pathlib import Path
        from dashboard import app_carteiras as screen

        screen.main(Path("data_local/silver"))

    return AppTest.from_function(run).run(timeout=120)


def _placar_rows():
    values = {
        "selado": (1200, 1200),
        "cesta_raras": (1300, 1300),
        "propria": (1100, 1100),
        "dolar": (1000, 1000),
        "cdi": (1000, 1100),
    }
    rows = []
    for carteira in CARTEIRAS:
        for taxa in (TAXA_ZERO, TAXA_VENDA):
            for offset, dia in enumerate((DATA1, DATA2)):
                value = Decimal(values[carteira][offset])
                if taxa == TAXA_VENDA and carteira in (
                    "selado",
                    "cesta_raras",
                    "propria",
                ):
                    value *= Decimal("0.70")
                rows.append(
                    {
                        "data": dia.isoformat(),
                        "group_id": 23651,
                        "carteira": carteira,
                        "valor_brl": value,
                        "retorno_acumulado": value / Decimal("1000") - 1,
                        "taxa_venda": taxa,
                    }
                )
    return rows


def _run_placar(monkeypatch, tmp_path):
    from dashboard import app_placar

    monkeypatch.setattr(
        app_placar,
        "carregar_silver",
        lambda _root: {
            "precos": [],
            "produtos": [],
            "cambios": [],
            "caminhos": [],
        },
    )
    monkeypatch.setattr(app_placar, "_carregar_cdi", lambda _root: [])
    monkeypatch.setattr(app_placar, "_RAIZ_VALIDAS", tmp_path)
    monkeypatch.setattr(
        app_placar,
        "preparar_dados_locais",
        lambda *_args: {
            "linhas_contrato": _placar_rows(),
            "datas_sem_coleta": [],
        },
    )

    def run():
        from pathlib import Path
        from dashboard import app_placar as screen

        screen.main(Path("data_local/silver"))

    return AppTest.from_function(run).run(timeout=120)


def _visible_strings(app):
    strings = []
    for attribute in (
        "title",
        "header",
        "subheader",
        "markdown",
        "caption",
        "warning",
        "metric",
        "radio",
    ):
        for element in getattr(app, attribute, []):
            for field in ("value", "label", "options"):
                value = getattr(element, field, None)
                if isinstance(value, str):
                    strings.append(value)
                elif isinstance(value, (list, tuple)):
                    strings.extend(item for item in value if isinstance(item, str))
    for element in app.dataframe:
        table = element.value
        strings.extend(str(column) for column in table.columns)
        strings.extend(
            value
            for value in table.to_numpy().ravel()
            if isinstance(value, str)
        )
    return strings


def test_carteiras_usa_constante_em_tempo_de_execucao_e_preserva_dados(
    monkeypatch,
):
    marcador = "MARCADOR_ORIGEM_INJETADO"
    monkeypatch.setattr(visual, "ROTULO_ORIGEM_TAXA", marcador, raising=False)
    app = _run_carteiras(monkeypatch)

    assert not app.exception
    assert any(marcador in texto for texto in _visible_strings(app))
    assert tuple(app.radio[0].options) == (
        "Sem taxa",
        f"Com taxa de 15% ({marcador})",
    )

    contrato = app.dataframe[0].value
    assert contrato.to_dict("records") == [
        {
            "data": "01/01/2026",
            "group_id": 23651,
            "carteira": "selado",
            "valor_brl": "R$ 800,00",
            "retorno_acumulado": "-20,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "01/01/2026",
            "group_id": 23651,
            "carteira": "cesta_raras",
            "valor_brl": "R$ 900,00",
            "retorno_acumulado": "-10,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "01/01/2026",
            "group_id": 23651,
            "carteira": "propria",
            "valor_brl": "R$ 1.000,00",
            "retorno_acumulado": "0,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "01/01/2026",
            "group_id": 23651,
            "carteira": "dolar",
            "valor_brl": "R$ 1.100,00",
            "retorno_acumulado": "10,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "01/01/2026",
            "group_id": 23651,
            "carteira": "cdi",
            "valor_brl": "R$ 1.000,00",
            "retorno_acumulado": "0,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "02/01/2026",
            "group_id": 23651,
            "carteira": "selado",
            "valor_brl": "R$ 820,00",
            "retorno_acumulado": "-18,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "02/01/2026",
            "group_id": 23651,
            "carteira": "cesta_raras",
            "valor_brl": "R$ 950,00",
            "retorno_acumulado": "-5,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "02/01/2026",
            "group_id": 23651,
            "carteira": "propria",
            "valor_brl": "R$ 1.000,00",
            "retorno_acumulado": "0,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "02/01/2026",
            "group_id": 23651,
            "carteira": "dolar",
            "valor_brl": "R$ 1.150,00",
            "retorno_acumulado": "15,00%",
            "taxa_venda": "0,00%",
        },
        {
            "data": "02/01/2026",
            "group_id": 23651,
            "carteira": "cdi",
            "valor_brl": "R$ 1.010,00",
            "retorno_acumulado": "1,00%",
            "taxa_venda": "0,00%",
        },
    ]
    resultado_final = app.dataframe[1].value
    assert list(resultado_final.columns) == [
        "carteira",
        "sem taxa",
        f"Com taxa de 15% ({marcador})",
    ]
    assert resultado_final["sem taxa"].tolist() == [
        "R$ 820,00",
        "R$ 950,00",
        "R$ 1.000,00",
        "R$ 1.150,00",
        "R$ 1.010,00",
    ]
    assert resultado_final[f"Com taxa de 15% ({marcador})"].tolist() == [
        "R$ 697,00",
        "R$ 807,50",
        "R$ 850,00",
        "R$ 1.150,00",
        "R$ 1.010,00",
    ]


def test_placar_usa_constante_em_tempo_de_execucao_e_preserva_indicadores(
    monkeypatch, tmp_path
):
    marcador = "MARCADOR_ORIGEM_INJETADO"
    monkeypatch.setattr(visual, "ROTULO_ORIGEM_TAXA", marcador, raising=False)
    app = _run_placar(monkeypatch, tmp_path)

    assert not app.exception
    visible = _visible_strings(app)
    assert any(marcador in texto for texto in visible)
    assert any(
        f"Selado venceu CDI — com taxa de 15% ({marcador})" == item.label
        and item.value == "0 / 1"
        for item in app.metric
    )
    assert any(
        f"Cesta raras venceu dólar — com taxa de 15% ({marcador})" == item.label
        and item.value == "0 / 1"
        for item in app.metric
    )
    assert any(
        item.label == "Selado venceu CDI — sem taxa" and item.value == "1 / 1"
        for item in app.metric
    )
    assert any(
        item.label == "Cesta raras venceu dólar — sem taxa" and item.value == "1 / 1"
        for item in app.metric
    )


def test_dados_exibidos_de_carteiras_e_indicadores_permanecem_iguais(
    monkeypatch, tmp_path
):
    carteiras = _run_carteiras(monkeypatch)
    placar = _run_placar(monkeypatch, tmp_path)

    assert not carteiras.exception
    assert not placar.exception
    contrato = carteiras.dataframe[0].value
    assert contrato["valor_brl"].tolist() == [
        "R$ 800,00",
        "R$ 900,00",
        "R$ 1.000,00",
        "R$ 1.100,00",
        "R$ 1.000,00",
        "R$ 820,00",
        "R$ 950,00",
        "R$ 1.000,00",
        "R$ 1.150,00",
        "R$ 1.010,00",
    ]
    valores_finais = carteiras.dataframe[1].value
    assert valores_finais.iloc[:, 1:].values.tolist() == [
        ["R$ 820,00", "R$ 697,00"],
        ["R$ 950,00", "R$ 807,50"],
        ["R$ 1.000,00", "R$ 850,00"],
        ["R$ 1.150,00", "R$ 1.150,00"],
        ["R$ 1.010,00", "R$ 1.010,00"],
    ]
    assert sorted(item.value for item in placar.metric) == [
        "0 / 1",
        "0 / 1",
        "1 / 1",
        "1 / 1",
    ]


def test_rotulos_antigos_da_taxa_nao_aparecem_e_outras_hipoteses_permanecem(
    monkeypatch, tmp_path
):
    monkeypatch.setattr(visual, "ROTULO_ORIGEM_TAXA", "origem injetada", raising=False)
    carteiras = _run_carteiras(monkeypatch)
    placar = _run_placar(monkeypatch, tmp_path)

    assert not carteiras.exception
    assert not placar.exception
    for app in (carteiras, placar):
        assert not any(
            "15%" in texto and "hipótese, validação pendente" in texto
            for texto in _visible_strings(app)
        )
    assert any(
        "hipótese, validação pendente" in texto
        and "ADR-006" in texto
        for texto in _visible_strings(carteiras)
    )
    assert any(
        "Hipótese de apresentação, validação pendente." in texto
        for texto in _visible_strings(placar)
    )

    retidos = {
        "dashboard/app_p2.py": "hipótese, validação pendente",
        "dashboard/app_p3.py": "hipótese, validação pendente",
        "dashboard/app_p4.py": "hipótese, validação pendente",
        "dashboard/app_p5.py": "hipótese, validação pendente",
        "dashboard/app_home.py": "hipótese de apresentação",
        "dashboard/visual.py": "hipótese de apresentação",
        "dashboard/p_placar.py": '"hipotese": "hipótese, validação pendente"',
        "tests/test_pipeline.py": 'startswith("hipótese, validação pendente")',
        "tests/test_carteiras_turma.py": '"hipótese, validação pendente" in resultado',
    }
    raiz = Path(__file__).resolve().parents[1]
    for caminho, texto in retidos.items():
        assert texto in (raiz / caminho).read_text(encoding="utf-8"), caminho

