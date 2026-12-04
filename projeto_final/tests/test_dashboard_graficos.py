from copy import deepcopy
from datetime import date, datetime
from decimal import Decimal

import pytest
from streamlit.testing.v1 import AppTest


DOMINIO_KWARGS = {
    "margem": 0.05,
    "margem_constante_relativa": 0.001,
    "margem_minima_absoluta": 0.01,
}

D1 = date(2026, 10, 31)
D2 = date(2026, 11, 1)


def _graficos():
    from dashboard import graficos

    return graficos


def _silver_vazio():
    return {
        "precos": [],
        "produtos": [],
        "cambios": [],
        "caminhos": [],
    }


def _instalar_silver_vazio(monkeypatch, tela):
    monkeypatch.setattr(tela, "carregar_silver", lambda _raiz: _silver_vazio())
    if hasattr(tela, "converter_precos"):
        monkeypatch.setattr(tela, "converter_precos", lambda _precos, _cambios: [])


def _capturar_grafico(monkeypatch, tela, nome_funcao):
    funcao = getattr(tela, nome_funcao)
    capturado = {}

    def wrapper(*args, **kwargs):
        grafico = funcao(*args, **kwargs)
        capturado["grafico"] = grafico
        return grafico

    monkeypatch.setattr(tela, nome_funcao, wrapper)
    return capturado


def _dominio(grafico):
    return grafico.to_dict()["encoding"]["y"]["scale"]["domain"]


def _testar_app_com_grafico(monkeypatch, tela, nome_funcao, executar_tela):
    capturado = _capturar_grafico(monkeypatch, tela, nome_funcao)
    app_test = AppTest.from_function(executar_tela).run(timeout=120)

    assert not app_test.exception
    assert len(app_test.get("vega_lite_chart")) == 1
    assert "grafico" in capturado
    assert _dominio(capturado["grafico"])[0] > 0


def _resultado_p2():
    return {
        "periodo": (D1, D2),
        "data_base": D1,
        "datas_observadas": [D1, D2],
        "dados_grafico": [
            {"data": D1, "selados": 100.0, "cartas": 110.0},
            {"data": D2, "selados": 102.0, "cartas": 112.0},
        ],
        "raridades_cartas": ["Rare"],
        "quantidade_selados_selecionados": 0,
        "quantidade_cartas_selecionadas": 0,
        "quantidade_selados_distintos": 0,
        "quantidade_cartas_distintas": 0,
        "quantidade_sem_raridade": 0,
        "quantidade_raridades_fora_lista": 0,
        "quantidade_code_card_dimensao": 0,
        "exclusoes_pares": {},
        "produtos_selados_selecionados": [],
        "produtos_cartas_selecionados": [],
        "maximo_linhas": 50,
        "serie_t13": [],
    }


def _executar_app_q1():
    import streamlit as st

    from dashboard import app as tela

    tela.main()


def _executar_app_q2():
    import streamlit as st

    from dashboard import app_p2 as tela

    tela.main()


def _executar_app_q3():
    import streamlit as st

    from dashboard import app_p3 as tela

    tela.main()


def _executar_app_q4():
    import streamlit as st

    from dashboard import app_p4 as tela

    tela.main()


def _executar_app_q5():
    import streamlit as st

    from dashboard import app_p5 as tela

    tela.main()


def _executar_app_carteiras():
    import streamlit as st

    from dashboard import app_carteiras as tela

    tela.main()


def _resultado_p3():
    return {
        "periodo_comum": [D1, D2],
        "dados_grafico": [
            {
                "data": D1,
                "group_id=23651 (base 100)": 100.0,
                "PTAX (R$ por US$), base 100": 100.0,
            },
            {
                "data": D2,
                "group_id=23651 (base 100)": 102.0,
                "PTAX (R$ por US$), base 100": 101.0,
            },
        ],
        "cobertura": {},
        "quantidade_carregados": [],
        "code_cards_dimensao": 0,
        "code_cards_com_preco_periodo_comum": 0,
        "excluidas": {},
    }


def _resultado_p5():
    series = [
        {
            "product_id": 1,
            "acabamento": "Normal",
            "image_url": None,
            "url": None,
            "retorno_no_periodo": 0.1,
            "desvio_padrao_retornos_diarios": 0.1,
            "code_card": False,
        },
        {
            "product_id": 2,
            "acabamento": "Normal",
            "image_url": None,
            "url": None,
            "retorno_no_periodo": 0.2,
            "desvio_padrao_retornos_diarios": 0.2,
            "code_card": False,
        },
    ]
    return {
        "resultado_t16": {
            "data_inicial": D1,
            "data_final": D2,
            "cobertura": {
                "quantidade_datas": 2,
                "primeira_data": D1,
                "ultima_data": D2,
            },
            "exclusoes_por_motivo": {
                "preco_inicial_nao_maior_que_minimo": 0,
            },
        },
        "series": series,
        "dados_scatter": [
            {
                "product_id": row["product_id"],
                "acabamento": row["acabamento"],
                "retorno_no_periodo": row["retorno_no_periodo"],
                "desvio_padrao_retornos_diarios": row[
                    "desvio_padrao_retornos_diarios"
                ],
            }
            for row in series
        ],
        "quantidade_series_elegiveis": 2,
        "quantidade_excluidas_pelo_filtro": 0,
        "quantidade_series_sem_desvio": 0,
        "quantidade_code_card_product_ids": 0,
        "quantidade_code_card_series": 0,
    }


def _resultado_carteiras():
    carteiras = ("selado", "cesta_raras", "propria", "dolar", "cdi")
    taxas = (Decimal("0"), Decimal("0.15"))
    linhas = []
    dados_grafico = {}
    metricas = {}
    finais = []
    for taxa in taxas:
        fator = 1 if taxa == Decimal("0") else 0.85
        dados_grafico[taxa] = [
            {
                "data": dia,
                **{
                    carteira: valor * fator
                    for carteira, valor in zip(
                        carteiras,
                        (1000.0, 1001.0, 1002.0, 1003.0, 1004.0),
                    )
                },
            }
            for dia in (D1, D2)
        ]
    for carteira in carteiras:
        for taxa in taxas:
            linhas.append(
                {
                    "data": D1,
                    "group_id": 23651,
                    "carteira": carteira,
                    "valor_brl": Decimal("1000"),
                    "retorno_acumulado": Decimal("0"),
                    "taxa_venda": taxa,
                }
            )
            metricas.setdefault(carteira, {})[taxa] = {
                "retorno_acumulado": Decimal("0"),
                "excesso_sobre_cdi": Decimal("0"),
                "perda_maxima": Decimal("0"),
                "dias_preco_carregado": 0,
            }
        finais.append(
            {
                "carteira": carteira,
                "sem_taxa": Decimal("1000"),
                "com_taxa": Decimal("850"),
            }
        )
    return {
        "data_inicial": D1,
        "ultima_data": D2,
        "datas_sem_coleta": [],
        "dados_grafico_por_taxa": dados_grafico,
        "linhas_contrato": linhas,
        "resultados_finais": finais,
        "metricas": metricas,
        "preco_carregado_por_dia": [],
    }


def test_dominio_y_usa_minimo_e_maximo_observados_com_margem():
    dominio = _graficos().calcular_dominio_y(
        [10.0, 30.0],
        **DOMINIO_KWARGS,
    )

    assert dominio == (9.0, 31.0)


def test_dominio_y_constante_usa_margem_minima_declarada():
    dominio = _graficos().calcular_dominio_y(
        [100.0, 100.0],
        **DOMINIO_KWARGS,
    )

    assert dominio == pytest.approx((99.9, 100.1))


def test_dominio_y_ignora_none_sem_converte_lo_em_zero():
    dominio = _graficos().calcular_dominio_y(
        [10.0, None, 20.0],
        **DOMINIO_KWARGS,
    )

    assert dominio == (9.5, 20.5)


def test_dominio_de_linha_usa_todas_as_series():
    grafico = _graficos().grafico_linha(
        [
            {"data": D1, "primeira": 10.0, "segunda": 100.0},
            {"data": D2, "primeira": 20.0, "segunda": 110.0},
        ],
        eixo_x="data",
        series_y=("primeira", "segunda"),
        **DOMINIO_KWARGS,
    )

    assert _dominio(grafico) == [5.0, 115.0]
    assert grafico.to_dict()["encoding"]["x"]["type"] == "temporal"


def test_grafico_linha_serializa_date_como_iso_no_data_values():
    dia = date(2026, 11, 3)
    grafico = _graficos().grafico_linha(
        [{"data": dia, "valor": 10.0}],
        eixo_x="data",
        series_y=("valor",),
        **DOMINIO_KWARGS,
    )

    assert grafico.to_dict()["data"]["values"][0]["data"] == dia.isoformat()


def test_grafico_linha_serializa_datetime_como_iso_no_data_values():
    instante = datetime(2026, 11, 3, 14, 30, 45, 123456)
    grafico = _graficos().grafico_linha(
        [{"data": instante, "valor": 10.0}],
        eixo_x="data",
        series_y=("valor",),
        **DOMINIO_KWARGS,
    )

    assert grafico.to_dict()["data"]["values"][0]["data"] == instante.isoformat()


def test_data_values_nao_contem_dict_para_campos_de_data():
    instante = datetime(2026, 11, 4, 9, 15)
    grafico = _graficos().grafico_linha(
        [
            {"data": D1, "valor": 10.0},
            {"data": instante, "valor": 11.0},
        ],
        eixo_x="data",
        series_y=("valor",),
        **DOMINIO_KWARGS,
    )
    datas = [
        row["data"] for row in grafico.to_dict()["data"]["values"]
    ]

    assert all(isinstance(valor, str) for valor in datas)
    assert all(not isinstance(valor, dict) for valor in datas)


def test_grafico_linha_preserva_none_em_data_values():
    grafico = _graficos().grafico_linha(
        [{"data": D1, "observado": 10.0, "ausente": None}],
        eixo_x="data",
        series_y=("observado", "ausente"),
        **DOMINIO_KWARGS,
    )

    assert grafico.to_dict()["data"]["values"][0]["ausente"] is None


def test_grafico_de_barras_mantem_base_zero():
    grafico = _graficos().grafico_barras(
        [{"categoria": "a", "valor": 10.0}],
        eixo_x="categoria",
        eixo_y="valor",
    )

    assert grafico.to_dict()["encoding"]["y"]["scale"]["zero"] is True


def test_dominio_e_graficos_sao_deterministas_e_nao_alteram_entradas():
    graficos = _graficos()
    dados = [
        {"data": D1, "serie_a": 10.0, "serie_b": None},
        {"data": D2, "serie_a": 20.0, "serie_b": 30.0},
    ]
    original = deepcopy(dados)
    primeiro = graficos.calcular_dominio_y(
        [row["serie_a"] for row in dados]
        + [row["serie_b"] for row in dados],
        **DOMINIO_KWARGS,
    )
    segundo = graficos.calcular_dominio_y(
        [row["serie_a"] for row in dados]
        + [row["serie_b"] for row in dados],
        **DOMINIO_KWARGS,
    )
    grafico_a = graficos.grafico_linha(
        dados,
        eixo_x="data",
        series_y=("serie_a", "serie_b"),
        **DOMINIO_KWARGS,
    ).to_dict()
    grafico_b = graficos.grafico_linha(
        dados,
        eixo_x="data",
        series_y=("serie_a", "serie_b"),
        **DOMINIO_KWARGS,
    ).to_dict()

    assert dados == original
    assert primeiro == segundo
    assert grafico_a == grafico_b
    assert grafico_a["data"]["values"][0]["serie_b"] is None


def test_app_p1_renderiza_sem_grafico(monkeypatch):
    from dashboard import app

    _instalar_silver_vazio(monkeypatch, app)
    monkeypatch.setattr(
        app,
        "preparar_ranking_p1",
        lambda *_args, **_kwargs: {
            "data_inicio": D1,
            "data_fim": D2,
            "quantidade_comparacoes": 0,
            "excluidas": {},
            "maiores_altas": [],
            "maiores_quedas": [],
        },
    )
    app_test = AppTest.from_function(_executar_app_q1).run(timeout=120)

    assert not app_test.exception
    assert len(app_test.get("vega_lite_chart")) == 0


def test_app_p2_renderiza_linha_com_dominio_dinamico(monkeypatch):
    from dashboard import app_p2

    _instalar_silver_vazio(monkeypatch, app_p2)
    monkeypatch.setattr(
        app_p2,
        "preparar_comparacao_p2",
        lambda *_args, **_kwargs: _resultado_p2(),
    )
    _testar_app_com_grafico(
        monkeypatch, app_p2, "grafico_linha", _executar_app_q2
    )


def test_app_p3_renderiza_linha_com_dominio_dinamico(monkeypatch):
    from dashboard import app_p3

    _instalar_silver_vazio(monkeypatch, app_p3)
    monkeypatch.setattr(
        app_p3,
        "preparar_comparacao_p3",
        lambda *_args, **_kwargs: _resultado_p3(),
    )
    _testar_app_com_grafico(
        monkeypatch, app_p3, "grafico_linha", _executar_app_q3
    )


def test_app_p4_renderiza_sem_grafico(monkeypatch):
    from dashboard import app_p4

    _instalar_silver_vazio(monkeypatch, app_p4)
    monkeypatch.setattr(
        app_p4,
        "preparar_concentracao_p4",
        lambda *_args, **_kwargs: {
            "data_referencia": D2,
            "quantidade_cartas_limite": 0,
            "quantidade_cartas_limite_exibidas": 0,
            "quantidade_cartas_validas": 0,
            "quantidade_code_card_dimensao": 0,
            "quantidade_code_card_com_preco": 0,
            "participacao_por_raridade": [],
            "cartas_limite": [],
            "maximo_linhas": 50,
        },
    )
    app_test = AppTest.from_function(_executar_app_q4).run(timeout=120)

    assert not app_test.exception
    assert len(app_test.get("vega_lite_chart")) == 0


def test_app_p5_renderiza_dispersao_com_dominio_dinamico(monkeypatch):
    from dashboard import app_p5

    _instalar_silver_vazio(monkeypatch, app_p5)
    monkeypatch.setattr(
        app_p5,
        "preparar_retorno_risco_p5",
        lambda *_args, **_kwargs: _resultado_p5(),
    )
    _testar_app_com_grafico(
        monkeypatch, app_p5, "grafico_dispersao", _executar_app_q5
    )


def test_app_carteiras_renderiza_linha_com_dominio_dinamico(monkeypatch):
    from dashboard import app_carteiras

    _instalar_silver_vazio(monkeypatch, app_carteiras)
    monkeypatch.setattr(app_carteiras, "_carregar_cdi_local", lambda _raiz: [])
    monkeypatch.setattr(
        app_carteiras,
        "preparar_painel_carteiras",
        lambda *_args, **_kwargs: _resultado_carteiras(),
    )
    _testar_app_com_grafico(
        monkeypatch, app_carteiras, "grafico_linha", _executar_app_carteiras
    )
