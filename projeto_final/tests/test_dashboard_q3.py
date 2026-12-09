from copy import deepcopy
from datetime import date

import pytest

from dashboard.p3 import preparar_comparacao_p3
from src.comparacao_colecoes import calcular_comparacao_colecoes


D1 = date(2026, 10, 9)
D2 = date(2026, 10, 10)
D3 = date(2026, 10, 11)


def _produto(group_id, product_id, raridade="Rare"):
    return {
        "group_id": group_id,
        "product_id": product_id,
        "tipo_produto": "carta",
        "raridade": raridade,
    }


def _preco(group_id, product_id, dia, valor):
    return {
        "group_id": group_id,
        "product_id": product_id,
        "acabamento": "Normal",
        "data": dia,
        "market_price": valor,
        "moeda": "USD",
    }


def _cambios():
    return [
        {"data": D1, "cotacao_compra": 5.0, "cotacao_venda": 5.1},
        {"data": D3, "cotacao_compra": 7.0, "cotacao_venda": 7.1},
    ]


def _colecoes():
    return {
        101: {
            "produto": [
                _produto(101, 11),
                _produto(101, 12),
                _produto(101, 13, "Code Card"),
            ],
            "preco_diario": [
                _preco(101, 11, D1, 10),
                _preco(101, 11, D2, None),
                _preco(101, 11, D3, 12),
                _preco(101, 12, D1, 0.5),
                _preco(101, 12, D2, 0.75),
                _preco(101, 12, D3, 0.5),
                _preco(101, 13, D1, 100),
                _preco(101, 13, D3, 1000),
            ],
        },
        202: {
            "produto": [_produto(202, 21)],
            "preco_diario": [
                _preco(202, 21, D1, 2),
                _preco(202, 21, D3, 3),
            ],
        },
    }


def _preparar(colecoes=None, *, moeda="brl"):
    return preparar_comparacao_p3(
        _colecoes() if colecoes is None else colecoes,
        _cambios(),
        moeda=moeda,
    )


def test_indices_comecam_em_100_na_data_base():
    resultado = _preparar()

    assert resultado["periodo_comum"] == [D1, D3]
    assert resultado["series"][101][0]["indice_colecao"] == pytest.approx(100)
    assert resultado["series"][202][0]["indice_colecao"] == pytest.approx(100)
    assert resultado["indice_ptax"][0]["indice"] == pytest.approx(100)


def test_ptax_base_100_compartilha_datas_e_estrutura_do_grafico():
    resultado = _preparar()
    datas_grafico = [row["data"] for row in resultado["dados_grafico"]]
    datas_ptax = [row["data"] for row in resultado["indice_ptax"]]

    assert datas_grafico == resultado["periodo_comum"] == datas_ptax
    assert "PTAX (R$ por US$), base 100" in resultado["dados_grafico"][0]
    assert resultado["dados_grafico"][0]["PTAX (R$ por US$), base 100"] == 100
    assert resultado["dados_grafico"][-1]["PTAX (R$ por US$), base 100"] == 140


def test_periodo_comum_e_cobertura_reutilizam_t14():
    colecoes = _colecoes()
    resultado = _preparar(colecoes)
    direto = calcular_comparacao_colecoes(colecoes, _cambios(), preco_minimo_usd=None)

    assert resultado["periodo_comum"] == [D1, D3]
    assert resultado["cobertura"] == direto["cobertura"]
    assert resultado["cobertura"][101]["dias_com_preco"] == 2
    assert resultado["cobertura"][101]["dias_periodo_comum"] == 2
    assert resultado["cobertura"][101]["proporcao_dias"] == 1


def test_sem_filtro_usd_inclui_carta_abaixo_de_1():
    resultado = _preparar(moeda="usd")

    assert resultado["disponiveis"][101]["quantidade_cartas"] == 2
    assert resultado["series"][101][0]["valor_usd"] == pytest.approx(10.5)


def test_code_card_excluida_e_contada_sem_alterar_indice():
    colecoes_com_code = _colecoes()
    colecoes_sem_code = deepcopy(colecoes_com_code)
    colecoes_sem_code[101]["produto"] = [
        produto
        for produto in colecoes_sem_code[101]["produto"]
        if produto["raridade"] != "Code Card"
    ]
    colecoes_sem_code[101]["preco_diario"] = [
        preco
        for preco in colecoes_sem_code[101]["preco_diario"]
        if preco["product_id"] != 13
    ]

    resultado = _preparar(colecoes_com_code)
    sem_code = _preparar(colecoes_sem_code)

    assert resultado["code_cards_dimensao"] == 1
    assert resultado["code_cards_com_preco_periodo_comum"] == 1
    assert resultado["series"][101] == sem_code["series"][101]
    assert resultado["disponiveis"][101]["acabamentos_escolhidos"] == {
        11: "Normal",
        12: "Normal",
    }


def test_dia_sem_coleta_permanece_ausente_sem_interpolacao_ou_zero():
    resultado = _preparar()
    datas_grafico = [row["data"] for row in resultado["dados_grafico"]]

    assert D2 not in resultado["periodo_comum"]
    assert D2 not in datas_grafico
    assert all(row["data"] != D2 for row in resultado["indice_ptax"])


def test_alternador_brl_usd_recalcula_indices_e_mantem_ptax():
    brl = _preparar(moeda="brl")
    usd = _preparar(moeda="usd")

    assert brl["moeda"] == "brl"
    assert usd["moeda"] == "usd"
    assert brl["series"][202][-1]["indice_colecao"] == pytest.approx(210)
    assert usd["series"][202][-1]["indice_colecao"] == pytest.approx(150)
    assert [row["indice"] for row in brl["indice_ptax"]] == [
        row["indice"] for row in usd["indice_ptax"]
    ]


def test_quantidade_carregados_e_exibida_sem_alterar_o_indice():
    colecoes = {
        303: {
            "produto": [_produto(303, 31), _produto(303, 32)],
            "preco_diario": [
                _preco(303, 31, D1, 10),
                _preco(303, 31, D2, None),
                _preco(303, 31, D3, 12),
                _preco(303, 32, D1, 1),
                _preco(303, 32, D2, 1.1),
                _preco(303, 32, D3, 1.2),
            ],
        }
    }
    resultado = preparar_comparacao_p3(colecoes, _cambios(), moeda="brl")
    direto = calcular_comparacao_colecoes(
        colecoes, _cambios(), moeda="brl", preco_minimo_usd=None
    )

    carregado = next(
        row
        for row in resultado["quantidade_carregados"]
        if row["data"] == D2 and row["group_id"] == 303
    )
    assert carregado["quantidade_carregados"] == 1
    assert resultado["series"][303] == direto["series"][303]
    assert resultado["series"][303][1]["indice_colecao"] == pytest.approx(
        100 * (10 * 5 + 1.1 * 5) / (10 * 5 + 1 * 5)
    )


def test_tela_exibe_quantidade_carregados_sem_alterar_indice_do_grafico(monkeypatch):
    from dashboard import app_p3

    cambios = [
        {"data": D1, "cotacao_compra": 5.0, "cotacao_venda": 5.1},
        {"data": D3, "cotacao_compra": 7.0, "cotacao_venda": 7.1},
    ]
    productos = [_produto(303, 31), _produto(303, 32)]
    precos = [
        _preco(303, 31, D1, 10),
        _preco(303, 31, D2, None),
        _preco(303, 31, D3, 12),
        _preco(303, 32, D1, 1),
        _preco(303, 32, D2, 1.1),
        _preco(303, 32, D3, 1.2),
    ]
    colecoes = {
        303: {"produto": productos, "preco_diario": precos},
    }
    direto = calcular_comparacao_colecoes(
        colecoes, cambios, moeda="brl", preco_minimo_usd=None
    )

    class FakeStreamlit:
        def __init__(self):
            from types import SimpleNamespace

            self.dataframes = []
            self.chart = None
            self.column_config = SimpleNamespace(
                DateColumn=lambda *_args, **kwargs: {"type": "date", **kwargs}
            )

        def __getattr__(self, nome):
            if nome == "radio":
                return lambda *args, **kwargs: "R$"
            if nome == "dataframe":
                return lambda data, **kwargs: self.dataframes.append(data)
            if nome == "altair_chart":
                return lambda chart, **kwargs: setattr(self, "chart", chart)
            return lambda *args, **kwargs: None

    fake_st = FakeStreamlit()
    monkeypatch.setattr(app_p3, "st", fake_st)
    monkeypatch.setattr(
        app_p3,
        "carregar_silver",
        lambda raiz: {
            "produtos": productos,
            "precos": precos,
            "cambios": cambios,
            "caminhos": [],
        },
    )

    app_p3.main()

    tabela_carregados = next(
        table
        for table in fake_st.dataframes
        if table and "quantidade_carregados" in table[0]
    )
    dia_carregado = next(row for row in tabela_carregados if row["data"] == D2)
    dados_grafico = fake_st.chart.to_dict()["data"]["values"]
    linha_grafico = next(
        row
        for row in dados_grafico
        if row["data"] == D2.isoformat()
    )
    indice_direto = direto["series"][303][1]["indice_colecao"]

    assert dia_carregado["quantidade_carregados"] == 1
    assert linha_grafico["group_id=303 (base 100)"] == indice_direto


def test_preparo_nao_muta_entradas_e_e_deterministico():
    colecoes = _colecoes()
    original = deepcopy(colecoes)

    primeira = _preparar(colecoes)
    segunda = _preparar(colecoes)

    assert colecoes == original
    assert primeira == segunda
