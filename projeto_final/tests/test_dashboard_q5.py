from copy import deepcopy
from datetime import date

import pytest
from streamlit.testing.v1 import AppTest

from dashboard.p5 import preparar_retorno_risco_p5
from src.retorno_risco import calcular_retorno_risco


D1 = date(2026, 10, 31)
D2 = date(2026, 11, 1)
D3 = date(2026, 11, 3)


def _produto(
    product_id,
    raridade="Rare",
    image_url=None,
    url=None,
):
    return {
        "group_id": 23651,
        "product_id": product_id,
        "tipo_produto": "carta",
        "raridade": raridade,
        "image_url": image_url,
        "url": url,
    }


def _preco(product_id, dia, usd, brl, acabamento="Normal"):
    return {
        "group_id": 23651,
        "product_id": product_id,
        "data": dia,
        "acabamento": acabamento,
        "market_price": usd,
        "market_price_brl": brl,
    }


@pytest.fixture
def entradas():
    produtos = [
        _produto(1, image_url="https://img/1", url="https://produto/1"),
        _produto(2),
        _produto(3),
        _produto(
            4,
            raridade="Code Card",
            image_url="https://img/4",
            url="https://produto/4",
        ),
        _produto(5),
        _produto(6),
    ]
    fatos = [
        _preco(1, D1, 10.0, 50.0),
        _preco(1, D2, 12.0, 72.0),
        _preco(1, D3, 9.0, 63.0),
        _preco(2, D1, 5.0, 50.0),
        _preco(2, D2, 6.0, 60.0),
        _preco(2, D3, 7.0, 70.0),
        _preco(3, D1, 5.01, 4.99),
        _preco(3, D2, 6.0, 6.0),
        _preco(3, D3, 6.5, 6.5),
        _preco(4, D1, 6.0, 60.0),
        _preco(4, D2, 7.0, 70.0),
        _preco(4, D3, 8.0, 80.0),
        _preco(5, D1, 10.0, 100.0),
        _preco(5, D2, None, None),
        _preco(5, D3, 12.0, 120.0),
        _preco(6, D1, 4.99, 100.0),
        _preco(6, D2, 5.5, 110.0),
        _preco(6, D3, 6.0, 120.0),
    ]
    return fatos, produtos


def _preparar(entradas, moeda="brl", **kwargs):
    fatos, produtos = entradas
    return preparar_retorno_risco_p5(
        fatos,
        produtos,
        moeda=moeda,
        **kwargs,
    )


def _app_test(monkeypatch, entradas):
    from dashboard import app_p5

    fatos, produtos = entradas
    monkeypatch.setattr(
        app_p5,
        "carregar_silver",
        lambda raiz: {"precos": [], "cambios": [], "produtos": produtos},
    )
    monkeypatch.setattr(
        app_p5,
        "converter_precos",
        lambda precos, cambios: fatos,
    )

    def executar_tela():
        from dashboard import app_p5 as tela
        import streamlit as st

        try:
            tela.main()
        except ValueError as erro:
            st.error(str(erro))

    return AppTest.from_function(executar_tela).run(timeout=120)


def test_retorno_periodo_e_desvio_amostral_por_carta(entradas):
    resultado = _preparar(entradas, moeda="usd")
    serie = next(
        row for row in resultado["series"] if row["product_id"] == 1
    )

    assert serie["retorno_no_periodo"] == pytest.approx(-0.1)
    assert serie["quantidade_retornos"] == 2
    assert serie["desvio_padrao_retornos_diarios"] == pytest.approx(
        0.31819805153394637
    )


def test_fronteira_usd_5_exclui_igual_e_inclui_acima(entradas):
    resultado = _preparar(entradas, moeda="usd")
    ids = {row["product_id"] for row in resultado["series"]}

    assert 2 not in ids
    assert 3 in ids
    assert resultado["resultado_t16"]["exclusoes_por_motivo"][
        "preco_inicial_nao_maior_que_minimo"
    ] == 2


def test_filtro_permanece_em_usd_nos_dois_modos(entradas):
    brl = _preparar(entradas, moeda="brl")
    usd = _preparar(entradas, moeda="usd")
    ids_brl = {row["product_id"] for row in brl["series"]}
    ids_usd = {row["product_id"] for row in usd["series"]}

    assert 3 in ids_brl
    assert 6 not in ids_brl
    assert 3 in ids_usd
    assert 6 not in ids_usd


def test_limite_alternativo_e_repassado_a_t16(entradas):
    resultado = _preparar(entradas, moeda="usd", preco_minimo_usd=6)
    ids = {row["product_id"] for row in resultado["series"]}

    assert resultado["resultado_t16"]["preco_minimo_usado"] == 6
    assert 4 not in ids
    assert 1 in ids
    assert 5 in ids


def test_code_card_incluida_e_contada_conforme_t16(entradas):
    resultado = _preparar(entradas, moeda="usd")
    code_card = next(
        row for row in resultado["series"] if row["product_id"] == 4
    )

    assert code_card["code_card"] is True
    assert resultado["quantidade_code_card_series"] == 1
    assert resultado["quantidade_code_card_product_ids"] == 1


def test_lacuna_e_retorno_insuficiente_nao_viram_zero(entradas):
    resultado = _preparar(entradas, moeda="usd")
    serie = next(
        row for row in resultado["series"] if row["product_id"] == 5
    )

    assert serie["retorno_no_periodo"] == pytest.approx(0.2)
    assert serie["quantidade_retornos"] == 0
    assert serie["desvio_padrao_retornos_diarios"] is None
    assert resultado["quantidade_series_sem_desvio"] == 1


def test_linha_ausente_no_dia_observado_permanece_lacuna(entradas):
    fatos, produtos = entradas
    fatos_sem_linha = [
        row
        for row in fatos
        if not (row["product_id"] == 5 and row["data"] == D2)
    ]
    resultado = preparar_retorno_risco_p5(
        fatos_sem_linha,
        produtos,
        moeda="usd",
    )
    serie = next(
        row for row in resultado["series"] if row["product_id"] == 5
    )

    assert serie["quantidade_retornos"] == 0
    assert serie["desvio_padrao_retornos_diarios"] is None


def test_data_globalmente_ausente_nao_cria_observacao(entradas):
    fatos, produtos = entradas
    fatos_sem_dia = [row for row in fatos if row["data"] != D2]
    resultado = preparar_retorno_risco_p5(
        fatos_sem_dia,
        produtos,
        moeda="usd",
    )
    serie = next(
        row for row in resultado["series"] if row["product_id"] == 1
    )

    assert resultado["resultado_t16"]["cobertura"]["quantidade_datas"] == 2
    assert serie["quantidade_retornos"] == 1
    assert serie["retorno_no_periodo"] == pytest.approx(-0.1)
    assert serie["desvio_padrao_retornos_diarios"] is None


def test_alternador_muda_unidade_e_valores(entradas):
    brl = _preparar(entradas, moeda="brl")
    usd = _preparar(entradas, moeda="usd")
    serie_brl = next(row for row in brl["series"] if row["product_id"] == 1)
    serie_usd = next(row for row in usd["series"] if row["product_id"] == 1)

    assert serie_usd["retorno_no_periodo"] == pytest.approx(-0.1)
    assert serie_brl["retorno_no_periodo"] == pytest.approx(0.26)
    assert serie_usd["desvio_padrao_retornos_diarios"] == pytest.approx(
        0.31819805153394637
    )
    assert serie_brl["desvio_padrao_retornos_diarios"] != pytest.approx(
        serie_usd["desvio_padrao_retornos_diarios"]
    )
    assert usd["resultado_t16"]["moeda"] == "usd"
    assert brl["resultado_t16"]["moeda"] == "brl"


def test_metadados_de_produto_ou_none(entradas):
    resultado = _preparar(entradas, moeda="usd")
    com_metadados = next(
        row for row in resultado["series"] if row["product_id"] == 1
    )
    sem_metadados = next(
        row for row in resultado["series"] if row["product_id"] == 5
    )

    assert com_metadados["image_url"] == "https://img/1"
    assert com_metadados["url"] == "https://produto/1"
    assert sem_metadados["image_url"] is None
    assert sem_metadados["url"] is None


def test_entradas_inalteradas_e_resultado_deterministico(entradas):
    original = deepcopy(entradas)
    primeiro = _preparar(entradas, moeda="usd")
    segundo = _preparar(entradas, moeda="usd")

    assert entradas == original
    assert primeiro == segundo


def test_seletor_limita_linhas_sem_alterar_total(entradas):
    resultado = _preparar(entradas, moeda="usd", maximo_linhas=1)
    retornos = [
        row["retorno_no_periodo"] for row in resultado["series_exibidas"]
    ]

    assert resultado["quantidade_series_elegiveis"] == 4
    assert resultado["quantidade_series_exibidas"] == 1
    assert len(resultado["series"]) == 4
    assert len(resultado["series_exibidas"]) == 1
    assert retornos == sorted(retornos, reverse=True)
    assert resultado["series_exibidas"][0]["product_id"] == 4


def test_limite_negativo_e_recusado(entradas):
    with pytest.raises(ValueError, match="não negativo"):
        _preparar(entradas, preco_minimo_usd=-1)


def test_tela_sem_series_elegiveis_nao_renderiza_grafico_ou_tabela(
    monkeypatch,
    entradas,
):
    at = _app_test(monkeypatch, entradas)

    at.number_input[0].set_value(100000).run(timeout=120)

    assert not at.exception
    assert len(at.error) == 0
    assert any(
        "Nenhuma carta acima de US$ 100000.00 no período" in element.value
        for element in at.info
    )
    assert len(at.number_input) == 1
    assert len(at.dataframe) == 0
    assert len(at.get("vega_lite_chart")) == 0


def test_tela_com_uma_serie_elegivel_mantem_limite_valido(
    monkeypatch,
    entradas,
):
    fatos, produtos = entradas
    fatos = [row for row in fatos if row["product_id"] == 1]
    produtos = [row for row in produtos if row["product_id"] == 1]
    at = _app_test(monkeypatch, (fatos, produtos))

    assert not at.exception
    assert any(
        "Séries elegíveis: 1" in element.value for element in at.markdown
    )
    assert any(
        "Exibindo 1 de 1 séries" in element.value
        for element in at.caption
    )
    assert len(at.number_input) == 2
    assert len(at.dataframe) == 2
    assert len(at.get("vega_lite_chart")) == 1


def test_tela_normal_sem_regressao(monkeypatch, entradas):
    at = _app_test(monkeypatch, entradas)

    assert not at.exception
    assert any(
        "Séries elegíveis: 4" in element.value for element in at.markdown
    )
    assert any(
        "Exibindo 4 de 4 séries" in element.value
        for element in at.caption
    )
    assert len(at.number_input) == 2
    assert len(at.dataframe) == 2
    assert len(at.get("vega_lite_chart")) == 1


def test_tela_nao_silencia_outro_valueerror(monkeypatch, entradas):
    from dashboard import app_p5

    def falhar_com_erro_distinto(*args, **kwargs):
        raise ValueError("erro distinto")

    monkeypatch.setattr(
        app_p5,
        "preparar_retorno_risco_p5",
        falhar_com_erro_distinto,
    )
    at = _app_test(monkeypatch, entradas)

    assert any(element.value == "erro distinto" for element in at.error)
