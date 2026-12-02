from copy import deepcopy
from datetime import date

import pytest

from dashboard.p2 import preparar_comparacao_p2
from src.selado_vs_cartas import (
    RARIDADES_CARTAS_PADRAO,
    calcular_comparacao,
)


D1 = date(2026, 10, 31)
D2 = date(2026, 11, 1)
D3 = date(2026, 11, 2)
D4 = date(2026, 11, 3)


def _produto(product_id, tipo, raridade=None, image_url=None, url=None):
    return {
        "product_id": product_id,
        "tipo_produto": tipo,
        "raridade": raridade,
        "image_url": image_url,
        "url": url,
    }


def _fato(product_id, acabamento, dia, usd, brl):
    return {
        "product_id": product_id,
        "acabamento": acabamento,
        "data": dia,
        "market_price": usd,
        "market_price_brl": brl,
    }


@pytest.fixture
def entradas():
    produtos = [
        _produto(1, "selado", image_url="https://img/1", url="https://produto/1"),
        _produto(2, "carta", "Double Rare", "https://img/2", "https://produto/2"),
        _produto(3, "carta", "Rare", "https://img/3", "https://produto/3"),
        _produto(4, "carta", "Hyper Rare", "https://img/4", "https://produto/4"),
        _produto(5, "carta", "Double Rare"),
        _produto(6, "carta", "Code Card", "https://img/6", "https://produto/6"),
        _produto(7, "carta", "Double Rare", "https://img/7", "https://produto/7"),
        _produto(8, "carta"),
    ]
    precos = [
        _fato(1, "Box", D1, 20, 100),
        _fato(2, "Normal", D1, 10, 50),
        _fato(3, "Normal", D1, 1000, 5000),
        _fato(4, "Holofoil", D1, 20, 100),
        _fato(4, "Reverse Holofoil", D1, 30, 150),
        _fato(5, "Normal", D1, 0.5, 2.5),
        _fato(6, "Normal", D1, 2000, 10000),
        _fato(1, "Box", D2, 30, 150),
        _fato(2, "Normal", D2, 20, 120),
        _fato(3, "Normal", D2, 1100, 5500),
        # A ausência de Holofoil em D2 deve seguir a regra de carry da T-13.
        _fato(4, "Reverse Holofoil", D2, 60, 360),
        _fato(5, "Normal", D2, 1, 5),
        _fato(6, "Normal", D2, 2100, 10500),
        _fato(7, "Normal", D2, 4, 20),
        _fato(1, "Box", D4, 40, 220),
        _fato(2, "Normal", D4, 25, 150),
        _fato(3, "Normal", D4, 1200, 6000),
        _fato(4, "Holofoil", D4, 40, 220),
        _fato(4, "Reverse Holofoil", D4, 90, 450),
        _fato(5, "Normal", D4, 1.5, 8),
        _fato(6, "Normal", D4, 2200, 11000),
        _fato(7, "Normal", D4, 5, 25),
    ]
    return precos, produtos


def _preparar(entradas, moeda="brl", **kwargs):
    precos, produtos = entradas
    return preparar_comparacao_p2(
        precos,
        produtos,
        moeda=moeda,
        **kwargs,
    )


def test_dois_indices_comecam_em_100_na_data_base(entradas):
    resultado = _preparar(entradas)

    assert resultado["serie_t13"][0]["data"] == D1
    assert resultado["serie_t13"][0]["indice_selados"] == pytest.approx(100)
    assert resultado["serie_t13"][0]["indice_cartas"] == pytest.approx(100)
    assert resultado["data_base"] == D1


def test_elegibilidade_usa_raridades_padrao_da_t13_e_conta_pares(entradas):
    resultado = _preparar(entradas, moeda="usd")
    primeira_linha = resultado["serie_t13"][0]

    assert resultado["raridades_cartas"] == RARIDADES_CARTAS_PADRAO
    assert primeira_linha["quantidade_cartas"] == 4
    assert primeira_linha["soma_cartas"] == pytest.approx(60.5)
    assert resultado["quantidade_cartas_distintas"] == 3


def test_duas_series_estao_no_mesmo_grafico_e_eixo_de_datas(entradas):
    resultado = _preparar(entradas, moeda="usd")

    assert resultado["dados_grafico"] == [
        {
            "data": row["data"],
            "Selados (média, base 100)": row["indice_selados"],
            "Cartas Double Rare em diante (soma, base 100)": row["indice_cartas"],
        }
        for row in resultado["serie_t13"]
    ]
    assert all(
        "Selados (média, base 100)" in row
        and "Cartas Double Rare em diante (soma, base 100)" in row
        for row in resultado["dados_grafico"]
    )


def test_data_sem_coleta_permanece_ausente_sem_interpolacao_ou_zero(entradas):
    resultado = _preparar(entradas)

    assert [row["data"] for row in resultado["dados_grafico"]] == [D1, D2, D4]
    assert D3 not in {row["data"] for row in resultado["dados_grafico"]}
    assert all(
        value != 0
        for row in resultado["dados_grafico"]
        for key, value in row.items()
        if key != "data"
    )


def test_alternador_usa_indices_da_moeda_escolhida(entradas):
    usd = _preparar(entradas, moeda="usd")
    brl = _preparar(entradas, moeda="brl")

    rotulo_cartas = "Cartas Double Rare em diante (soma, base 100)"
    assert usd["dados_grafico"][1][rotulo_cartas] == pytest.approx(
        usd["serie_t13"][1]["indice_cartas"]
    )
    assert brl["dados_grafico"][1][rotulo_cartas] == pytest.approx(
        brl["serie_t13"][1]["indice_cartas"]
    )
    assert usd["serie_t13"][1]["indice_cartas"] != pytest.approx(
        brl["serie_t13"][1]["indice_cartas"]
    )
    assert usd["moeda"] == "usd"
    assert brl["moeda"] == "brl"


def test_nao_aplica_filtro_de_preco_e_code_card_nao_altera_cesta(entradas):
    resultado = _preparar(entradas, moeda="usd")
    primeira_linha = resultado["serie_t13"][0]
    ids_carta = {
        row["product_id"] for row in resultado["produtos_cartas_selecionados"]
    }

    assert 5 in ids_carta
    assert 6 not in ids_carta
    assert 3 not in ids_carta
    assert 7 not in ids_carta
    assert primeira_linha["quantidade_cartas"] == 4
    assert primeira_linha["soma_cartas"] == pytest.approx(60.5)
    assert resultado["quantidade_code_card_dimensao"] == 1
    assert resultado["quantidade_raridades_fora_lista"] == 2
    assert resultado["quantidade_sem_raridade"] == 1


def test_produtos_listados_tem_metadados_e_ausencias_sao_none(entradas):
    resultado = _preparar(entradas)
    selado = resultado["produtos_selados_selecionados"][0]
    carta_sem_metadados = next(
        row
        for row in resultado["produtos_cartas_selecionados"]
        if row["product_id"] == 5
    )

    assert selado["image_url"] == "https://img/1"
    assert selado["url"] == "https://produto/1"
    assert carta_sem_metadados["image_url"] is None
    assert carta_sem_metadados["url"] is None
    assert carta_sem_metadados["acabamento"] == "Normal"


def test_quantidades_selecionadas_coincidem_com_t13_e_linhas_sao_limitadas(entradas):
    precos, produtos = entradas
    resultado = _preparar(entradas, maximo_linhas=1)
    direta = calcular_comparacao(
        precos,
        produtos,
        moeda="brl",
        preco_minimo_usd=None,
    )
    linha_base = resultado["serie_t13"][0]

    assert resultado["serie_t13"] == direta
    assert (
        resultado["quantidade_selados_selecionados"]
        == linha_base["quantidade_selados"]
    )
    assert (
        resultado["quantidade_cartas_selecionadas"]
        == linha_base["quantidade_cartas"]
    )
    assert len(resultado["produtos_selados_selecionados"]) == 1
    assert len(resultado["produtos_cartas_selecionados"]) == 1
    assert resultado["quantidade_selados_exibidos"] == 1
    assert resultado["quantidade_cartas_exibidos"] == 1


def test_resultado_e_deterministico_e_nao_altera_entradas(entradas):
    original = deepcopy(entradas)
    primeiro = _preparar(entradas, moeda="usd")
    segundo = _preparar(entradas, moeda="usd")

    assert entradas == original
    assert primeiro == segundo
