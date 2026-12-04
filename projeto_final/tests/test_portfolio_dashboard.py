from copy import deepcopy
from datetime import date
from decimal import Decimal

from dashboard.p_carteiras import preparar_painel_carteiras


D1 = date(2026, 10, 31)
D2 = date(2026, 11, 1)
D3 = date(2026, 11, 2)

TAXA_ZERO = Decimal("0")
TAXA_VENDA = Decimal("0.15")
CARTEIRAS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
COLUNAS_CONTRATO = {
    "data",
    "group_id",
    "carteira",
    "valor_brl",
    "retorno_acumulado",
    "taxa_venda",
}


def preco(product_id, valor, dia=D1):
    return {
        "data": dia,
        "product_id": product_id,
        "group_id": 23651,
        "acabamento": "Normal",
        "market_price": valor,
    }


def produto(product_id, tipo):
    return {
        "product_id": product_id,
        "group_id": 23651,
        "tipo_produto": tipo,
        "raridade": "Rare" if tipo == "carta" else None,
    }


def cambio(dia, compra, venda):
    return {
        "data": dia,
        "group_id": 23651,
        "cotacao_compra": compra,
        "cotacao_venda": venda,
    }


def entradas(*, gaps=False, null_price=False, drawdown=False):
    precos = [
        preco(1, 90),
        preco(2, 10),
        preco(3, 45),
        preco(10, 110),
    ]
    if not gaps:
        preco_selado_d2 = None if null_price else (120 if drawdown else 90)
        if preco_selado_d2 is not None or null_price:
            precos.append(preco(1, preco_selado_d2, D2))
        precos.extend((preco(2, 10, D2), preco(3, 45, D2), preco(10, 110, D2)))
    if drawdown:
        precos.extend(
            (preco(1, 30, D3), preco(2, 10, D3), preco(3, 45, D3), preco(10, 110, D3))
        )
    elif gaps:
        precos.extend((preco(1, 90, D3), preco(2, 10, D3), preco(3, 45, D3), preco(10, 110, D3)))

    return {
        "precos": precos,
        "produtos": [
            produto(1, "selado"),
            produto(2, "carta"),
            produto(3, "carta"),
            produto(10, "selado"),
        ],
        "cambios": [
            cambio(D1, compra=8, venda=10),
            cambio(D2, compra=9, venda=11),
            cambio(D3, compra=12, venda=13),
        ],
        "cdi": [
            {"data": D2, "taxa_dia": 1.0},
            {"data": D3, "taxa_dia": 0.5},
        ],
    }


def preparar(dados):
    return preparar_painel_carteiras(
        dados["precos"],
        dados["produtos"],
        dados["cambios"],
        dados["cdi"],
    )


def linha(resultado, dia, carteira, taxa):
    return next(
        row
        for row in resultado["linhas_contrato"]
        if row["data"] == dia
        and row["carteira"] == carteira
        and row["taxa_venda"] == taxa
    )


def metricas(resultado, carteira, taxa=TAXA_ZERO):
    return resultado["metricas"][carteira][taxa]


def test_five_portfolios_use_1000_initial_capital_without_normalizing_t18_values():
    resultado = preparar(entradas())

    assert resultado["capital_inicial_brl"] == Decimal("1000")
    assert resultado["capital_inicial_por_carteira"] == {
        carteira: Decimal("1000") for carteira in CARTEIRAS
    }
    assert set(resultado["composicao_inicial"]) >= set(CARTEIRAS)
    assert {
        row["carteira"]
        for row in resultado["linhas_contrato"]
        if row["data"] == D1 and row["taxa_venda"] == TAXA_ZERO
    } == set(CARTEIRAS)
    assert linha(resultado, D1, "selado", TAXA_ZERO)["valor_brl"] == Decimal("820.00")
    assert linha(resultado, D1, "cesta_raras", TAXA_ZERO)["valor_brl"] == Decimal("980.00")
    assert linha(resultado, D1, "propria", TAXA_ZERO)["valor_brl"] == Decimal("910.00")
    assert linha(resultado, D1, "dolar", TAXA_ZERO)["valor_brl"] == Decimal("800.00")
    assert linha(resultado, D1, "cdi", TAXA_ZERO)["valor_brl"] == Decimal("1000.00")


def test_buy_uses_ptax_venda_and_liquidation_uses_ptax_compra_asof():
    resultado = preparar(entradas())

    # product 10 costs $1,100 at the sale PTAX and must not be selected.
    assert resultado["composicao_inicial"]["selado"]["posicoes"][0]["product_id"] == 1
    # D1 uses purchase PTAX 8, not sale PTAX 10 or the future D2 quote.
    assert linha(resultado, D1, "selado", TAXA_ZERO)["valor_brl"] == Decimal("820.00")
    # On D2 the market price changes and the latest eligible purchase PTAX is 9.
    assert linha(resultado, D2, "selado", TAXA_ZERO)["valor_brl"] == Decimal("911.00")


def test_dolar_stays_in_usd_and_uses_ptax_asof():
    resultado = preparar(entradas(drawdown=True))

    assert linha(resultado, D1, "dolar", TAXA_ZERO)["valor_brl"] == Decimal("800.00")
    assert linha(resultado, D2, "dolar", TAXA_ZERO)["valor_brl"] == Decimal("900.00")
    assert linha(resultado, D3, "dolar", TAXA_ZERO)["valor_brl"] == Decimal("1200.00")


def test_cdi_compounds_published_rates_after_initial_day():
    resultado = preparar(entradas(drawdown=True))

    assert linha(resultado, D1, "cdi", TAXA_ZERO)["valor_brl"] == Decimal("1000.00")
    assert linha(resultado, D2, "cdi", TAXA_ZERO)["valor_brl"] == Decimal("1010.00")
    assert linha(resultado, D3, "cdi", TAXA_ZERO)["valor_brl"] == Decimal("1015.05")


def test_fee_changes_positions_only_and_final_table_compares_both_variants():
    resultado = preparar(entradas())

    assert linha(resultado, D1, "selado", TAXA_VENDA)["valor_brl"] == Decimal("712.00")
    assert linha(resultado, D1, "cesta_raras", TAXA_VENDA)["valor_brl"] == Decimal("968.00")
    assert linha(resultado, D1, "propria", TAXA_VENDA)["valor_brl"] == Decimal("856.00")
    for carteira in ("dolar", "cdi"):
        assert linha(resultado, D1, carteira, TAXA_VENDA)["valor_brl"] == linha(
            resultado, D1, carteira, TAXA_ZERO
        )["valor_brl"]

    finais = {row["carteira"]: row for row in resultado["resultados_finais"]}
    assert finais["selado"]["sem_taxa"] == Decimal("911.00")
    assert finais["selado"]["com_taxa"] == Decimal("789.50")
    assert finais["dolar"]["sem_taxa"] == finais["dolar"]["com_taxa"]


def test_uncollected_dates_remain_gaps_without_interpolation_or_zero():
    resultado = preparar(entradas(gaps=True))

    assert resultado["datas_observadas"] == [D1, D3]
    assert resultado["datas_sem_coleta"] == [D2]
    assert all(row["data"] != D2 for row in resultado["linhas_contrato"])
    assert all(
        D2 not in [point["data"] for point in points]
        for points in resultado["dados_grafico_por_taxa"].values()
    )
    assert not any(
        row["valor_brl"] == Decimal("0")
        for row in resultado["linhas_contrato"]
    )


def test_null_position_price_carries_last_value_and_is_marked():
    resultado = preparar(entradas(null_price=True))

    assert linha(resultado, D2, "selado", TAXA_ZERO)["valor_brl"] == Decimal("911.00")
    assert resultado["dias_preco_carregado"]["selado"][TAXA_ZERO] == 1
    assert resultado["preco_carregado_por_dia"] == [
        {
            "data": D2,
            "carteira": "selado",
            "taxa_venda": TAXA_ZERO,
            "preco_carregado": True,
        },
        {
            "data": D2,
            "carteira": "selado",
            "taxa_venda": TAXA_VENDA,
            "preco_carregado": True,
        },
    ]


def test_graph_and_table_rows_follow_rf13_contract():
    resultado = preparar(entradas())

    assert all(set(row) == COLUNAS_CONTRATO for row in resultado["linhas_contrato"])
    assert set(resultado["dados_grafico_por_taxa"]) == {TAXA_ZERO, TAXA_VENDA}
    for rows in resultado["dados_grafico_por_taxa"].values():
        assert set(rows[0]) == {"data", *CARTEIRAS}
    assert {
        row["carteira"] for row in resultado["resultados_finais"]
    } == set(CARTEIRAS)
    assert set(resultado["resultados_finais"][0]) == {
        "carteira",
        "sem_taxa",
        "com_taxa",
    }


def test_preparation_does_not_mutate_inputs_and_is_repeatable():
    dados = entradas(drawdown=True)
    snapshot = deepcopy(dados)

    primeiro = preparar(dados)
    segundo = preparar(dados)

    assert dados == snapshot
    assert primeiro == segundo


def test_cumulative_return_metric_matches_t18_final_row():
    resultado = preparar(entradas(drawdown=True))

    assert metricas(resultado, "selado")["retorno_acumulado"] == Decimal("-0.538490")
    assert metricas(resultado, "selado")["retorno_acumulado"] == linha(
        resultado, D3, "selado", TAXA_ZERO
    )["retorno_acumulado"]


def test_excess_over_cdi_metric_matches_hand_calculated_value():
    resultado = preparar(entradas(drawdown=True))

    assert metricas(resultado, "selado")["excesso_sobre_cdi"] == Decimal("-0.553540")


def test_maximum_drawdown_metric_uses_peak_to_subsequent_trough():
    resultado = preparar(entradas(drawdown=True))

    assert metricas(resultado, "selado")["perda_maxima"] == Decimal("0.609221")


def test_loaded_price_days_metric_counts_portfolio_days_once():
    resultado = preparar(entradas(null_price=True))

    assert resultado["dias_preco_carregado"]["selado"][TAXA_ZERO] == 1
