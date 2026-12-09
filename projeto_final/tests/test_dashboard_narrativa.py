"""T-41: textos de achado gerados por funções puras, sem número escrito à mão."""
from __future__ import annotations

from datetime import date
from decimal import Decimal

import pytest

D1 = date(2026, 10, 31)
D2 = date(2026, 11, 30)


def _narrative():
    from dashboard import narrative

    return narrative


def _ranking(variacao_brl=4.95, percentual=0.980198):
    return {
        "data_inicio": D1,
        "data_fim": D2,
        "quantidade_comparacoes": 3,
        "maiores_altas": [
            {
                "product_id": 7,
                "acabamento": "Normal",
                "variacao_brl": variacao_brl,
                "variacao_usd": variacao_brl / 5,
                "variacao_percentual": percentual,
            }
        ],
        "maiores_quedas": [
            {
                "product_id": 3,
                "acabamento": "Holofoil",
                "variacao_brl": -10.0,
                "variacao_usd": -2.0,
                "variacao_percentual": -0.5,
            }
        ],
        "excluidas": {},
    }


def test_achado_p1_usa_os_valores_calculados():
    texto = _narrative().achado_p1(_ranking(), "R$")

    assert texto == (
        "Entre 3 comparações elegíveis, maior alta: product_id 7 (Normal), "
        "R$ 4,95 (98,02%); maior queda: product_id 3 (Holofoil), "
        "-R$ 10,00 (-50,00%)."
    )


def test_achado_p1_sem_dado_nao_vira_zero():
    ranking = {
        "data_inicio": D1,
        "data_fim": D2,
        "quantidade_comparacoes": 0,
        "maiores_altas": [],
        "maiores_quedas": [],
    }

    texto = _narrative().achado_p1(ranking, "R$")

    assert "Não há comparações elegíveis" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def test_achado_p1_nao_usa_numero_fixo():
    primeiro = _narrative().achado_p1(_ranking(variacao_brl=4.95), "R$")
    segundo = _narrative().achado_p1(
        _ranking(variacao_brl=7.5, percentual=0.5), "R$"
    )

    assert "R$ 4,95" in primeiro
    assert "R$ 7,50" in segundo
    assert "R$ 4,95" not in segundo
    assert "50,00%" in segundo


def _p2(dados=None):
    return {
        "periodo": (D1, D2),
        "data_base": D1,
        "datas_observadas": [D1, D2],
        "dados_grafico": dados
        if dados is not None
        else [
            {
                "data": D1,
                "Selados (média, base 100)": 100.0,
                "Cartas Double Rare em diante (soma, base 100)": 99.0,
            },
            {
                "data": D2,
                "Selados (média, base 100)": 102.5,
                "Cartas Double Rare em diante (soma, base 100)": 95.0,
            },
        ],
    }


def test_achado_p2_usa_os_indices_calculados():
    texto = _narrative().achado_p2(_p2(), "R$")

    assert texto == (
        "De 31/10/2026 a 30/11/2026, os índices base 100 variaram assim — "
        "Selados (média, base 100): de 100,00 para 102,50 pontos (+2,50 pontos); "
        "Cartas Double Rare em diante (soma, base 100): de 99,00 para 95,00 "
        "pontos (-4,00 pontos)."
    )


def test_achado_p2_sem_dado_nao_vira_zero():
    texto = _narrative().achado_p2(_p2([]), "R$")

    assert "Não há datas observadas" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def _p3():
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
                "PTAX (R$ por US$), base 100": 101.5,
            },
        ],
        "cobertura": {},
        "quantidade_carregados": [],
        "excluidas": {},
    }


def test_achado_p3_usa_o_periodo_comum_e_os_indices():
    texto = _narrative().achado_p3(_p3(), "R$")

    assert texto == (
        "No período comum de 31/10/2026 a 30/11/2026 (2 dias), "
        "group_id=23651 (base 100): de 100,00 para 102,00 pontos (+2,00 pontos); "
        "PTAX (R$ por US$), base 100: de 100,00 para 101,50 pontos (+1,50 pontos)."
    )


def test_achado_p3_sem_periodo_comum_nao_vira_zero():
    vazio = {**_p3(), "periodo_comum": [], "dados_grafico": []}

    texto = _narrative().achado_p3(vazio, "R$")

    assert "Não há período comum" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def _p4():
    return {
        "data_referencia": D2,
        "valor_total": 100.0,
        "quantidade_cartas_validas": 2,
        "quantidade_cartas_limite": 2,
        "participacao_por_raridade": [
            {
                "raridade": "Special Illustration Rare",
                "valor": 60.0,
                "participacao": 0.6,
                "quantidade_cartas": 2,
            }
        ],
        "cartas_limite": [{"valor": 40.0}, {"valor": 20.0}],
    }


def test_achado_p4_usa_participacao_e_corte_calculados():
    texto = _narrative().achado_p4(_p4(), "R$")

    assert texto == (
        "Com 2 cartas com preço válido no último dia, a maior fatia é "
        "Special Illustration Rare, com 60,00% do valor total (R$ 60,00). "
        "Os 2 produtos do corte de concentração somam R$ 60,00 de R$ 100,00."
    )


def test_achado_p4_sem_preco_nao_vira_zero():
    vazio = {
        **_p4(),
        "participacao_por_raridade": [],
        "cartas_limite": [],
        "quantidade_cartas_limite": 0,
        "quantidade_cartas_validas": 0,
    }

    texto = _narrative().achado_p4(vazio, "R$")

    assert "Não há preço válido" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def test_achado_p4_nao_usa_numero_fixo():
    outro = {
        **_p4(),
        "valor_total": 200.0,
        "quantidade_cartas_validas": 4,
        "quantidade_cartas_limite": 3,
        "participacao_por_raridade": [
            {
                "raridade": "Illustration Rare",
                "valor": 90.0,
                "participacao": 0.45,
                "quantidade_cartas": 4,
            }
        ],
        "cartas_limite": [{"valor": 50.0}, {"valor": 30.0}, {"valor": 10.0}],
    }

    texto = _narrative().achado_p4(outro, "R$")

    assert "R$ 90,00" in texto
    assert "R$ 90,00 de R$ 200,00" in texto
    assert "45,00%" in texto


def _p5(series=None, sem_desvio=1):
    series = series if series is not None else [
        {
            "product_id": 1,
            "acabamento": "Normal",
            "retorno_no_periodo": 0.10,
            "desvio_padrao_retornos_diarios": 0.10,
        },
        {
            "product_id": 2,
            "acabamento": "Normal",
            "retorno_no_periodo": 0.20,
            "desvio_padrao_retornos_diarios": 0.20,
        },
    ]
    return {
        "series": series,
        "quantidade_series_elegiveis": len(series),
        "quantidade_series_sem_desvio": sem_desvio,
    }


def test_achado_p5_usa_retornos_calculados():
    texto = _narrative().achado_p5(_p5(), "R$")

    assert texto == (
        "Das 2 séries elegíveis, o maior retorno no período foi product_id 2 "
        "(Normal), 20,00%; o menor foi product_id 1 (Normal), 10,00%. "
        "1 série ficou sem desvio-padrão por retornos insuficientes."
    )


def test_achado_p5_sem_serie_nao_vira_zero():
    texto = _narrative().achado_p5(_p5(series=[], sem_desvio=0), "R$")

    assert "Não há séries elegíveis" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def test_achado_p5_sem_serie_sem_desvio_nao_diz_zero_series():
    texto = _narrative().achado_p5(_p5(sem_desvio=0), "R$")

    assert "Nenhuma série ficou sem desvio-padrão" in texto
    assert "0 séries" not in texto


def _carteiras():
    return {
        "ultima_data": date(2026, 12, 31),
        "resultados_finais": [
            {"carteira": "selado", "sem_taxa": Decimal("1234.56"), "com_taxa": Decimal("1000.00")},
            {"carteira": "cdi", "sem_taxa": Decimal("1000.00"), "com_taxa": Decimal("1000.00")},
        ],
        "metricas": {
            "selado": {
                Decimal("0"): {"retorno_acumulado": Decimal("0.23456")},
                Decimal("0.15"): {"retorno_acumulado": Decimal("0.0")},
            },
            "cdi": {
                Decimal("0"): {"retorno_acumulado": Decimal("0.0")},
                Decimal("0.15"): {"retorno_acumulado": Decimal("0.0")},
            },
        },
    }


def test_achado_carteiras_usa_resultado_final_e_retorno():
    texto = _narrative().achado_carteiras(_carteiras(), Decimal("0"))

    assert texto == (
        "Em 31/12/2026, a maior carteira foi selado, com R$ 1.234,56; "
        "a menor foi cdi, com R$ 1.000,00. "
        "Retorno acumulado da maior carteira: 23,46%."
    )


def test_achado_carteiras_sem_resultado_nao_vira_zero():
    texto = _narrative().achado_carteiras(
        {"ultima_data": date(2026, 12, 31), "resultados_finais": [], "metricas": {}},
        Decimal("0"),
    )

    assert "Não há resultado final" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def _placar():
    def indicadores(vitorias, total, perda):
        return {
            "selado_sobre_cdi": {
                "vitorias": vitorias,
                "total_comparavel": total,
                "motivo": None,
            },
            "cesta_raras_sobre_dolar": {
                "vitorias": total - vitorias - 1,
                "total_comparavel": total,
                "motivo": None,
            },
            "perdas_maximas": {
                "selado": {"perda_maxima": perda, "motivo": None},
                "propria": {"perda_maxima": perda, "motivo": None},
            },
        }

    return {
        "colecoes": [
            {
                "group_id": 23651,
                "propria": True,
                "periodo": {
                    "inicio": date(2026, 1, 1),
                    "fim": date(2026, 1, 31),
                    "dias": 31,
                },
                "indicadores": {Decimal("0"): indicadores(1, 2, Decimal("0.045"))},
            },
            {
                "group_id": 101,
                "propria": False,
                "periodo": {
                    "inicio": date(2026, 1, 10),
                    "fim": date(2026, 1, 12),
                    "dias": 3,
                },
                "indicadores": {Decimal("0"): indicadores(0, 2, Decimal("0.001"))},
            },
        ],
        "aviso_periodos": "Os períodos são diferentes.",
        "disponibilidade": None,
    }


def test_achado_placar_usa_indicadores_da_carteira_propria():
    texto = _narrative().achado_placar(_placar())

    # Perda da própria: 0,045 -> 4,50%; a coleção 101 tem 0,001 (0,10%) e não
    # entra na frase, porque períodos diferentes não são comparados (ADR-014).
    assert texto == (
        "O placar reúne 2 coleções. Na carteira própria (grupo 23651, "
        "01/01/2026 a 31/01/2026), o selado venceu o CDI em 1 de 2 comparações "
        "e a cesta de raras venceu o dólar em 0 de 2 comparações. "
        "A perda máxima da carteira própria na variante sem taxa, "
        "no período de 31 dias observados, foi 4,50%."
    )


def test_achado_placar_nao_compara_colecoes_de_periodos_diferentes():
    import copy

    texto = _narrative().achado_placar(_placar())

    assert "entre as coleções" not in texto
    assert "0,10%" not in texto  # perda da coleção 101, de outro período

    # Mesmo com perda própria 0,00% e outras coleções com queda maior, a frase
    # continua sendo só da carteira própria.
    placar = copy.deepcopy(_placar())
    placar["colecoes"][0]["indicadores"][Decimal("0")]["perdas_maximas"][
        "propria"
    ]["perda_maxima"] = Decimal("0")
    placar["colecoes"][1]["indicadores"][Decimal("0")]["perdas_maximas"][
        "propria"
    ]["perda_maxima"] = Decimal("0.5")

    texto_zero = _narrative().achado_placar(placar)

    assert "entre as coleções" not in texto_zero
    assert "50,00%" not in texto_zero
    assert "0,00%" in texto_zero
    assert "31 dias observados" in texto_zero

    # Perda própria nula: usa o motivo do dado e não imprime 0,00%.
    placar_sem_perda = copy.deepcopy(_placar())
    placar_sem_perda["colecoes"][0]["indicadores"][Decimal("0")][
        "perdas_maximas"
    ]["propria"] = {"perda_maxima": None, "motivo": "carteira ausente: propria"}

    texto_nulo = _narrative().achado_placar(placar_sem_perda)

    assert "sem perda máxima calculável (carteira ausente: propria)" in texto_nulo
    assert "entre as coleções" not in texto_nulo
    assert "0,00%" not in texto_nulo


def test_achado_placar_sem_colecao_nao_vira_zero():
    texto = _narrative().achado_placar({"colecoes": [], "aviso_periodos": ""})

    assert "Não há coleções" in texto
    assert not any(caractere.isdigit() for caractere in texto)


def test_formatacao_brasileira_de_moeda_data_e_percentual():
    from dashboard import visual as modulo

    assert modulo.formatar_moeda(1234.5, "R$") == "R$ 1.234,50"
    assert modulo.formatar_moeda(1234.5, "US$") == "US$ 1.234,50"
    assert modulo.formatar_data(D1) == "31/10/2026"
    assert modulo.formatar_data("2026-10-31") == "31/10/2026"
    assert modulo.formatar_percentual(0.1234) == "12,34%"
    assert modulo.formatar_moeda(-10.0, "R$") == "-R$ 10,00"
    assert modulo.formatar_moeda(None, "R$") == "—"
    assert modulo.formatar_data(None) == "—"


def test_celula_vazia_usa_traco_nunca_none_ou_nan():
    from dashboard import visual

    assert visual.celula(None) == "—"
    assert visual.celula(float("nan")) == "—"
    assert visual.celula(0) == "0"
    assert visual.celula("texto") == "texto"
