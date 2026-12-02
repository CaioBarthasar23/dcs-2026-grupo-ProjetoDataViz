from copy import deepcopy
from datetime import date

import pytest

from dashboard.p4 import preparar_concentracao_p4


D1 = date(2026, 11, 28)
D2 = date(2026, 11, 29)


def produto(product_id, *, raridade="Rare", image_url="image", url="product"):
    row = {
        "group_id": 23651,
        "product_id": product_id,
        "tipo_produto": "carta",
        "raridade": raridade,
    }
    if image_url is not ...:
        row["image_url"] = image_url
    if url is not ...:
        row["url"] = url
    return row


def preco(product_id, dia, usd, brl, acabamento="Normal"):
    return {
        "group_id": 23651,
        "product_id": product_id,
        "acabamento": acabamento,
        "data": dia,
        "market_price": usd,
        "market_price_brl": brl,
    }


def dados():
    produtos = [
        produto(1, raridade="Rare", image_url="img-1", url="url-1"),
        produto(2, raridade="Common", image_url="img-2", url="url-2"),
        produto(3, raridade=None, image_url=None, url=None),
        produto(4, raridade="Rare", image_url=..., url=...),
        produto(5, raridade="Code Card", image_url="img-5", url="url-5"),
        produto(6, raridade="Rare"),
    ]
    fatos = [
        preco(1, D1, 100, 100),
        preco(1, D2, 40, 80),
        preco(2, D2, 40, 20),
        preco(3, D2, 19.5, 19.5),
        preco(4, D2, 0.5, 1),
        preco(5, D2, 1000, 1000),
        preco(6, D1, 500, 500),
        preco(6, D2, None, None),
    ]
    return fatos, produtos


def preparar(fatos=None, produtos=None, **kwargs):
    if fatos is None or produtos is None:
        fatos, produtos = dados()
    return preparar_concentracao_p4(fatos, produtos, **kwargs)


def test_participacao_por_raridade_soma_100_e_inclui_sem_raridade():
    resultado = preparar(moeda="usd")
    participacoes = resultado["participacao_por_raridade"]

    assert sum(row["participacao"] for row in participacoes) == pytest.approx(
        1.0, abs=1e-12
    )
    valores = {row["raridade"]: row["valor"] for row in participacoes}
    assert valores == {
        "Rare": pytest.approx(40.5),
        "Common": pytest.approx(40),
        "sem raridade": pytest.approx(19.5),
    }
    assert resultado["quantidade_cartas"] == 4
    assert any(row["raridade"] == "sem raridade" for row in participacoes)


def test_quantidade_80_inclui_fronteira_exata_e_exige_proxima_carta_abaixo():
    resultado_exato = preparar(moeda="usd")
    assert resultado_exato["quantidade_cartas_limite"] == 2

    fatos = [
        preco(10, D2, 40, 40),
        preco(11, D2, 39.99, 39.99),
        preco(12, D2, 20.01, 20.01),
    ]
    abaixo = preparar(fatos, [produto(10), produto(11), produto(12)])
    assert abaixo["quantidade_cartas_limite"] == 3


def test_carta_abaixo_de_usd_1_entra_no_total_sem_filtro_minimo():
    resultado = preparar(moeda="usd")
    ids_validos = {row["product_id"] for row in resultado["cartas_limite"]}

    assert resultado["valor_total"] == pytest.approx(100)
    assert resultado["quantidade_cartas"] == 4
    assert 4 not in ids_validos  # Está no total, mas fora dos dois primeiros do 80%.


def test_code_card_excluida_e_contada_sem_alterar_total():
    resultado = preparar(moeda="usd")

    assert resultado["quantidade_code_card_dimensao"] == 1
    assert resultado["quantidade_code_card_com_preco"] == 1
    assert resultado["valor_total"] == pytest.approx(100)
    assert resultado["quantidade_cartas"] == 4
    assert all(row["product_id"] != 5 for row in resultado["cartas_limite"])


def test_usa_o_ultimo_dia_disponivel_e_nao_o_primeiro():
    resultado = preparar(moeda="usd")

    assert resultado["data_referencia"] == D2
    assert resultado["valor_total"] == pytest.approx(100)


def test_preco_ausente_no_ultimo_dia_e_excluido_e_contado_sem_virar_zero():
    resultado = preparar(moeda="usd")

    assert resultado["quantidade_excluidas"] == 1
    assert resultado["quantidade_cartas"] == 4
    assert resultado["valor_total"] == pytest.approx(100)
    assert all(row["product_id"] != 6 for row in resultado["cartas_limite"])


def test_alternador_recalcula_valor_na_moeda_selecionada():
    brl = preparar(moeda="brl")
    usd = preparar(moeda="usd")

    assert brl["valor_total"] == pytest.approx(120.5)
    assert usd["valor_total"] == pytest.approx(100)
    assert brl["moeda"] == "brl"
    assert usd["moeda"] == "usd"
    assert sum(
        row["participacao"] for row in brl["participacao_por_raridade"]
    ) == pytest.approx(1)
    assert sum(
        row["participacao"] for row in usd["participacao_por_raridade"]
    ) == pytest.approx(1)


def test_cartas_do_80_preservam_product_id_imagem_e_link_ou_none():
    fatos = [
        preco(1, D2, 40, 40),
        preco(2, D2, 40, 40),
        preco(3, D2, 20, 20),
    ]
    produtos = [
        produto(1, image_url="img-1", url="url-1"),
        produto(2, image_url=..., url=...),
        produto(3),
    ]
    resultado = preparar(fatos, produtos, moeda="usd")
    cartas = resultado["cartas_limite"]

    assert [row["product_id"] for row in cartas] == [1, 2]
    assert cartas[0]["image_url"] == "img-1"
    assert cartas[0]["url"] == "url-1"
    assert cartas[1]["image_url"] is None
    assert cartas[1]["url"] is None
    assert resultado["quantidade_cartas_limite"] == 2
    assert resultado["quantidade_cartas_limite_exibidas"] == 2


def test_lista_p4_usa_acabamento_de_menor_preco_escolhido_pela_t15():
    fatos = [
        preco(20, D2, 7, 7, acabamento="Holofoil"),
        preco(20, D2, 4, 4, acabamento="Reverse Holo"),
        preco(20, D2, 4, 4, acabamento="Normal"),
    ]
    produtos = [produto(20)]

    resultado = preparar(fatos, produtos, moeda="usd")

    assert resultado["acabamentos_escolhidos"] == {20: "Normal"}
    assert resultado["cartas_limite"][0]["acabamento"] == "Normal"
    assert resultado["cartas_limite"][0]["valor"] == pytest.approx(4)


def test_maximo_de_linhas_limita_exibicao_sem_alterar_total_do_80():
    resultado = preparar(maximo_linhas=1)

    assert resultado["quantidade_cartas_limite"] == 2
    assert resultado["quantidade_cartas_limite_exibidas"] == 1
    assert len(resultado["cartas_limite"]) == 1
    assert resultado["cartas_limite"][0]["product_id"] == 1


def test_preparo_nao_muta_entradas_e_repeticao_e_deterministica():
    fatos, produtos = dados()
    fatos_originais, produtos_originais = deepcopy(fatos), deepcopy(produtos)

    primeira = preparar_concentracao_p4(fatos, produtos)
    segunda = preparar_concentracao_p4(fatos, produtos)

    assert fatos == fatos_originais
    assert produtos == produtos_originais
    assert primeira == segunda
