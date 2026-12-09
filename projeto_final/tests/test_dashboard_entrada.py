"""T-41: entrada única, eixos dd/mm e células vazias sem None/nan."""
from __future__ import annotations

import math
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]

TELAS_ESPERADAS = {
    "app.py",
    "app_p2.py",
    "app_p3.py",
    "app_p4.py",
    "app_p5.py",
    "app_carteiras.py",
    "app_placar.py",
}


def test_entrada_lista_as_sete_telas():
    from dashboard import app_home

    caminhos = [caminho for _titulo, caminho in app_home.TELAS]

    assert len(app_home.TELAS) == 7
    assert set(caminhos) == TELAS_ESPERADAS
    assert len(set(caminhos)) == len(caminhos)


def test_app_da_entrada_executa_sem_excecao_e_mostra_sete_links():
    at = AppTest.from_file(RAIZ / "dashboard" / "app_home.py").run(timeout=120)

    assert not at.exception
    assert len(at.get("page_link")) == 7


def test_eixo_temporal_usa_dd_mm():
    from dashboard.graficos import grafico_linha

    grafico = grafico_linha(
        [{"data": date(2026, 10, 31), "valor": 10.0}],
        eixo_x="data",
        series_y=("valor",),
        margem=0.05,
        margem_constante_relativa=0.001,
        margem_minima_absoluta=0.01,
    )

    especificacao = grafico.to_dict()

    assert especificacao["encoding"]["x"]["axis"]["format"] == "%d/%m"


def test_eixo_temporal_gera_uma_marca_por_dia_sem_tick_sub_diario():
    from dashboard.graficos import grafico_linha

    grafico = grafico_linha(
        [
            {"data": date(2026, 10, 31), "valor": 10.0},
            {"data": date(2026, 11, 1), "valor": 11.0},
            {"data": date(2026, 11, 2), "valor": 12.0},
        ],
        eixo_x="data",
        series_y=("valor",),
        margem=0.05,
        margem_constante_relativa=0.001,
        margem_minima_absoluta=0.01,
    )
    eixo = grafico.to_dict()["encoding"]["x"]["axis"]

    assert eixo["format"] == "%d/%m"
    assert eixo["tickCount"] == {"interval": "day", "step": 1}
    assert eixo["tickCount"]["interval"] != "hours"


def test_grafico_de_linha_usa_cores_e_tracos_do_modulo_visual():
    from dashboard import visual
    from dashboard.graficos import grafico_linha

    grafico = grafico_linha(
        [
            {"data": date(2026, 10, 31), "a": 10.0, "b": 20.0},
            {"data": date(2026, 11, 1), "a": 11.0, "b": 19.0},
        ],
        eixo_x="data",
        series_y=("a", "b"),
        margem=0.05,
        margem_constante_relativa=0.001,
        margem_minima_absoluta=0.01,
    )
    especificacao = grafico.to_dict()

    assert especificacao["encoding"]["color"]["scale"]["range"] == list(
        visual.CORES_SERIES[:2]
    )
    assert len(especificacao["encoding"]["strokeDash"]["scale"]["range"]) == 2


def test_grafico_de_linha_permite_fixar_a_cor_da_serie_propria():
    from dashboard import visual
    from dashboard.graficos import grafico_linha

    grafico = grafico_linha(
        [
            {"data": date(2026, 10, 31), "propria": 10.0, "cdi": 20.0},
            {"data": date(2026, 11, 1), "propria": 11.0, "cdi": 21.0},
        ],
        eixo_x="data",
        series_y=("propria", "cdi"),
        margem=0.05,
        margem_constante_relativa=0.001,
        margem_minima_absoluta=0.01,
        cores={"propria": visual.VERMELHO, "cdi": visual.CINZA_70},
    )
    escala = grafico.to_dict()["encoding"]["color"]["scale"]

    assert escala["domain"] == ["propria", "cdi"]
    assert escala["range"] == [visual.VERMELHO, visual.CINZA_70]


def _sem_none_nem_nan(at):
    valores = []
    for bloco in at.dataframe:
        tabela = bloco.value
        for valor in tabela.to_numpy().ravel():
            if isinstance(valor, float) and math.isnan(valor):
                raise AssertionError("célula com nan")
            assert str(valor) not in {"None", "nan", "NaN", "NaT", "<NA>"}, valor
            valores.append(valor)
    return valores


def test_tela_p3_usa_formato_de_data_da_fonte_unica_na_tabela_de_precos(
    monkeypatch,
):
    from streamlit import column_config as column_config_real

    from dashboard import app_p3, visual

    resultado = {
        "periodo_comum": [],
        "dados_grafico": [],
        "cobertura": {},
        "quantidade_carregados": [
            {
                "data": date(2026, 10, 31),
                "group_id": 23651,
                "quantidade_carregados": 0,
            }
        ],
        "code_cards_dimensao": 0,
        "code_cards_com_preco_periodo_comum": 0,
        "excluidas": {},
    }
    capturado = {}

    class FakeStreamlit:
        column_config = column_config_real

        def __getattr__(self, nome):
            if nome == "radio":
                return lambda *args, **kwargs: "R$"
            if nome == "dataframe":
                def dataframe(data, **kwargs):
                    if data and "quantidade_carregados" in data[0]:
                        capturado["config"] = kwargs.get("column_config")
                return dataframe
            return lambda *args, **kwargs: None

    monkeypatch.setattr(app_p3, "st", FakeStreamlit())
    monkeypatch.setattr(
        app_p3,
        "carregar_silver",
        lambda _raiz: {
            "precos": [],
            "produtos": [],
            "cambios": [],
            "caminhos": [],
        },
    )
    monkeypatch.setattr(
        app_p3, "preparar_comparacao_p3", lambda *_a, **_k: resultado
    )

    app_p3.main()

    config = capturado["config"]["data"]["type_config"]
    assert config["type"] == "date"
    assert config["format"] == visual.FORMATO_COLUNA_DATA
    assert visual.FORMATO_COLUNA_DATA == "DD/MM/YYYY"



def _resultado_p5():
    return {
        "resultado_t16": {
            "data_inicial": date(2026, 10, 31),
            "data_final": date(2026, 11, 30),
            "cobertura": {
                "quantidade_datas": 2,
                "primeira_data": date(2026, 10, 31),
                "ultima_data": date(2026, 11, 30),
            },
            "exclusoes_por_motivo": {},
        },
        "series": [
            {
                "product_id": 1,
                "acabamento": "Normal",
                "image_url": None,
                "url": None,
                "retorno_no_periodo": 0.1,
                "desvio_padrao_retornos_diarios": None,
                "code_card": False,
            }
        ],
        "dados_scatter": [
            {
                "product_id": 1,
                "acabamento": "Normal",
                "retorno_no_periodo": 0.1,
                "desvio_padrao_retornos_diarios": None,
            }
        ],
        "quantidade_series_elegiveis": 1,
        "quantidade_excluidas_pelo_filtro": 0,
        "quantidade_series_sem_desvio": 1,
        "quantidade_code_card_product_ids": 0,
        "quantidade_code_card_series": 0,
    }


def test_tela_p5_nao_exibe_none_nem_nan(monkeypatch):
    from dashboard import app_p5

    monkeypatch.setattr(
        app_p5,
        "carregar_silver",
        lambda _raiz: {"precos": [], "produtos": [], "cambios": [], "caminhos": []},
    )
    monkeypatch.setattr(app_p5, "converter_precos", lambda _p, _c: [])
    monkeypatch.setattr(
        app_p5, "preparar_retorno_risco_p5", lambda *_a, **_k: _resultado_p5()
    )

    def executar():
        from dashboard import app_p5 as tela

        tela.main()

    at = AppTest.from_function(executar).run(timeout=120)

    assert not at.exception
    _sem_none_nem_nan(at)


def _linhas_placar(sem_carteira=None):
    linhas = []
    for deslocamento in range(2):
        dia = date(2026, 1, 1) + timedelta(days=deslocamento)
        for carteira in ("selado", "cesta_raras", "propria", "dolar", "cdi"):
            if carteira == sem_carteira:
                continue
            for taxa in (Decimal("0"), Decimal("0.15")):
                linhas.append(
                    {
                        "data": dia.isoformat(),
                        "group_id": 23651,
                        "carteira": carteira,
                        "valor_brl": Decimal("1000") + deslocamento,
                        "retorno_acumulado": Decimal("0"),
                        "taxa_venda": taxa,
                    }
                )
    return linhas


def test_tela_placar_usa_traco_com_motivo_e_nunca_none(monkeypatch, tmp_path):
    from dashboard import app_placar

    monkeypatch.setattr(app_placar, "_RAIZ_VALIDAS", tmp_path / "sem-validas")
    monkeypatch.setattr(
        app_placar,
        "carregar_silver",
        lambda _raiz: {"precos": [], "produtos": [], "cambios": [], "caminhos": []},
    )
    monkeypatch.setattr(app_placar, "_carregar_cdi", lambda _raiz: [])
    monkeypatch.setattr(
        app_placar,
        "preparar_dados_locais",
        lambda *_a: {
            "linhas_contrato": _linhas_placar(sem_carteira="selado"),
            "datas_sem_coleta": [],
            "resultados_finais": [],
            "metricas": {},
        },
    )

    def executar():
        from pathlib import Path

        from dashboard import app_placar as tela

        tela.main(Path("data_local/silver"))

    at = AppTest.from_function(executar).run(timeout=120)

    assert not at.exception
    valores = _sem_none_nem_nan(at)
    assert any(str(valor) == "—" for valor in valores)
