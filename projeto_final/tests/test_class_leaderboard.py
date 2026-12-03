from copy import deepcopy
from datetime import date
from decimal import Decimal

import pytest

from dashboard import p_placar
from src.valor_carteiras import calcular_valor_carteiras


START = date(2026, 1, 1)
MID = date(2026, 1, 2)
END = date(2026, 1, 3)
NO_FEE = Decimal("0")
FEE = Decimal("0.15")
WALLETS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
CONTRACT_COLUMNS = {
    "data",
    "group_id",
    "carteira",
    "valor_brl",
    "retorno_acumulado",
    "taxa_venda",
}


def _row(group_id, day, wallet, value, fee=NO_FEE):
    return {
        "data": day,
        "group_id": group_id,
        "carteira": wallet,
        "valor_brl": Decimal(str(value)),
        "retorno_acumulado": Decimal("0"),
        "taxa_venda": fee,
    }


def _class_contract(*, missing=None, gap_group=None):
    values = {
        101: {
            "selado": (100, 160, 150),
            "cesta_raras": (80, 150, 150),
            "propria": (100, 90, 105),
            "dolar": (100, 100, 100),
            "cdi": (100, 105, 107),
        },
        202: {
            "selado": (100, 105, 109),
            "cesta_raras": (100, 100, 100),
            "propria": (100, 100, 100),
            "dolar": (100, 100, 100),
            "cdi": (100, 104, 106),
        },
        303: {
            "selado": (100, 95, 92),
            "cesta_raras": (100, 120, 130),
            "propria": (100, 102, 103),
            "dolar": (100, 100, 100),
            "cdi": (100, 103, 105),
        },
    }
    rows = []
    for group_id, wallets in values.items():
        for wallet, amounts in wallets.items():
            if missing == (group_id, wallet):
                continue
            for fee in (NO_FEE, FEE):
                for day, amount in zip((START, MID, END), amounts, strict=True):
                    if gap_group == group_id and day == END:
                        continue
                    adjusted = amount
                    if fee == FEE and wallet in ("selado", "cesta_raras", "propria"):
                        adjusted = Decimal(amount) * Decimal("0.85")
                    rows.append(_row(group_id, day, wallet, adjusted, fee))
    return rows


def _local_inputs():
    prices = [
        {
            "data": day,
            "product_id": product_id,
            "group_id": 23651,
            "acabamento": "Normal",
            "market_price": price,
        }
        for day in (START, MID)
        for product_id, price in ((1, 100), (2, 10))
    ]
    products = [
        {"product_id": 1, "group_id": 23651, "tipo_produto": "selado", "raridade": None},
        {"product_id": 2, "group_id": 23651, "tipo_produto": "carta", "raridade": "Comum"},
    ]
    fx = [
        {
            "data": day,
            "group_id": 23651,
            "cotacao_compra": 1,
            "cotacao_venda": 1,
        }
        for day in (START, MID)
    ]
    cdi = [{"data": MID, "group_id": 23651, "taxa_dia": Decimal("1")}]
    return prices, products, fx, cdi


def test_scoreboard_counts_strict_wins_separately_for_each_fee_variant():
    result = p_placar.preparar_placar(_class_contract())

    assert result["vitorias"][NO_FEE]["selado_sobre_cdi"]["vitorias"] == 2
    assert result["vitorias"][NO_FEE]["cesta_raras_sobre_dolar"]["vitorias"] == 2
    assert result["vitorias"][FEE]["selado_sobre_cdi"]["vitorias"] == 1
    assert result["vitorias"][FEE]["cesta_raras_sobre_dolar"]["vitorias"] == 2
    assert result["vitorias"][NO_FEE]["selado_sobre_cdi"]["ultima_data_comum"] == END


def test_tied_final_values_are_not_wins_and_drawdown_ties_list_all_groups():
    rows = _class_contract()
    result = p_placar.preparar_placar(rows)

    basket = result["vitorias"][NO_FEE]["cesta_raras_sobre_dolar"]
    assert basket["empates"] == (202,)
    assert 202 not in basket["vencedoras"]
    minima = result["perdas_maximas"][NO_FEE]["dolar"]
    assert minima["group_ids_minimos"] == (101, 202, 303)


def test_drawdown_table_is_grouped_by_wallet_and_fee_variant():
    result = p_placar.preparar_placar(_class_contract())

    sealed = result["perdas_maximas"][NO_FEE]["selado"]
    assert [row["group_id"] for row in sealed["por_colecao"]] == [101, 202, 303]
    assert sealed["por_colecao"][0]["perda_maxima"] == Decimal("0.062500")
    assert sealed["group_ids_minimos"] == (202,)
    assert result["perdas_maximas"][FEE]["selado"]["group_ids_minimos"] == (202,)


def test_missing_wallet_is_not_zero_or_a_win_and_is_reported_in_coverage():
    rows = _class_contract(missing=(303, "cesta_raras"))
    result = p_placar.preparar_placar(rows)

    coverage = {item["group_id"]: item for item in result["cobertura"]}
    assert coverage[303]["carteiras_ausentes"] == ("cesta_raras",)
    wins = result["vitorias"][NO_FEE]["cesta_raras_sobre_dolar"]
    assert 303 not in wins["comparaveis"]
    assert wins["total_comparavel"] == 2
    assert wins["vitorias"] == 1


def test_null_contract_value_is_not_zero_and_is_reported():
    rows = _class_contract()
    rows.append(
        {
            "data": START,
            "group_id": 404,
            "carteira": "selado",
            "valor_brl": None,
            "retorno_acumulado": None,
            "taxa_venda": NO_FEE,
        }
    )
    result = p_placar.preparar_placar(rows)

    coverage = {item["group_id"]: item for item in result["cobertura"]}
    assert coverage[404]["data_inicio"] is None
    assert coverage[404]["valores_nulos"] == 1
    assert 404 not in result["vitorias"][NO_FEE]["selado_sobre_cdi"]["comparaveis"]


def test_common_period_uses_observed_dates_without_filling_gaps():
    rows = _class_contract(gap_group=101)
    result = p_placar.preparar_placar(rows)

    assert result["periodo"]["inicio"] == START
    assert result["periodo"]["fim"] == MID
    assert result["periodo"]["ultima_data_comum"] == MID
    coverage = {item["group_id"]: item for item in result["cobertura"]}
    assert coverage[101]["datas_observadas"] == (START, MID)
    assert all(row["data"] != END for row in rows if row["group_id"] == 101)


def test_drawdown_helper_matches_t18_metric_on_local_portfolio_series():
    d1, d2, d3 = START, MID, END
    composition = {
        "metadata": {"group_id": 23651, "data_inicial": d1, "capital_brl": Decimal("1000")},
        "selado": {
            "posicoes": [
                {"product_id": 1, "acabamento": "Normal", "unidades": 1, "market_price_usd": Decimal("100")}
            ],
            "caixa_brl": Decimal("0"),
        },
        "cesta_raras": {"posicoes": [], "caixa_brl": Decimal("1000")},
        "propria": {"posicoes": [], "caixa_brl": Decimal("1000")},
        "dolar": {"dolar_parado_usd": Decimal("100")},
        "cdi": {"caixa_brl": Decimal("1000")},
    }
    prices = [
        {"data": day, "product_id": 1, "group_id": 23651, "acabamento": "Normal", "market_price": value}
        for day, value in ((d1, 100), (d2, 150), (d3, 75))
    ]
    fx = [
        {"data": day, "group_id": 23651, "cotacao_compra": 1, "cotacao_venda": 1}
        for day in (d1, d2, d3)
    ]
    t18 = calcular_valor_carteiras(composition, prices, fx, [], taxas_venda=(NO_FEE,))
    t18_series = [
        row["valor_brl"]
        for row in t18["linhas"]
        if row["carteira"] == "selado" and row["taxa_venda"] == NO_FEE
    ]

    assert p_placar.calcular_perda_maxima(t18_series) == t18["metricas"]["selado"][NO_FEE]["perda_maxima"]


def test_local_dashboard_preparation_delegates_to_t25_and_t18(monkeypatch):
    sentinel = {"linhas_contrato": [{"data": START, "group_id": 23651}]}
    calls = []

    def projection(*args, **kwargs):
        calls.append((args, kwargs))
        return sentinel

    monkeypatch.setattr(p_placar, "preparar_painel_carteiras", projection)
    result = p_placar.preparar_dados_locais([], [], [], [])

    assert result is sentinel
    assert len(calls) == 1


def test_local_dashboard_preserves_t18_fee_scope_for_dollar_and_cdi():
    prices, products, fx, cdi = _local_inputs()
    result = p_placar.preparar_dados_locais(prices, products, fx, cdi)
    finals = {row["carteira"]: row for row in result["resultados_finais"]}

    assert finals["dolar"]["sem_taxa"] == finals["dolar"]["com_taxa"]
    assert finals["cdi"]["sem_taxa"] == finals["cdi"]["com_taxa"]
    assert finals["selado"]["com_taxa"] < finals["selado"]["sem_taxa"]


def test_local_dashboard_propagates_t18_calculation_failure(monkeypatch):
    prices, products, fx, cdi = _local_inputs()
    from dashboard import p_carteiras

    def fail(*args, **kwargs):
        raise RuntimeError("T-18 cálculo indisponível")

    monkeypatch.setattr(p_carteiras, "calcular_valor_carteiras", fail)
    with pytest.raises(RuntimeError, match="T-18"):
        p_placar.preparar_dados_locais(prices, products, fx, cdi)


def test_preparation_does_not_mutate_inputs_and_is_repeatable():
    rows = _class_contract()
    before = deepcopy(rows)

    first = p_placar.preparar_placar(rows, nomes_colecoes={101: "Coleção A"})
    second = p_placar.preparar_placar(rows, nomes_colecoes={101: "Coleção A"})

    assert rows == before
    assert first == second
    assert set(first["taxas"]) == {NO_FEE, FEE}
    assert all(set(row) == CONTRACT_COLUMNS for row in rows)


def test_bucket_reads_and_publication_are_refused():
    with pytest.raises(p_placar.PlacarError, match="bucket|Bucket"):
        p_placar.ler_bucket()
    with pytest.raises(p_placar.PlacarError, match="bucket|Bucket"):
        p_placar.publicar_bucket([])


def test_no_local_peer_data_is_explicitly_unavailable():
    result = p_placar.preparar_placar(_class_contract()[:0])

    assert result["disponibilidade"] == "placar da turma indisponível localmente"
    assert result["cobertura"] == ()
