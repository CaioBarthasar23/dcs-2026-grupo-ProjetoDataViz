"""Aplicação Streamlit local do painel das carteiras."""
from __future__ import annotations

from decimal import Decimal
from pathlib import Path
from typing import Any

import duckdb
import streamlit as st

from dashboard import narrative, visual
from dashboard.common import carregar_silver
from dashboard.graficos import grafico_linha
from dashboard.p_carteiras import preparar_painel_carteiras


_TAXA_ZERO = Decimal("0")
_TAXA_VENDA = Decimal("0.15")
_CORES_CARTEIRAS = {
    "selado": visual.PRETO,
    "cesta_raras": visual.CINZA_70,
    "propria": visual.VERMELHO,
    "dolar": visual.CINZA_60,
    "cdi": visual.CINZA_50,
}


def _carregar_cdi_local(raiz_silver: Path) -> list[dict[str, Any]]:
    caminho = (
        raiz_silver
        / "cdi_diario"
        / "group_id=23651"
        / "cdi.parquet"
    )
    if not caminho.is_file():
        raise FileNotFoundError(f"silver de CDI ausente: {caminho}")
    with duckdb.connect(database=":memory:") as con:
        return con.execute(
            "SELECT * FROM read_parquet(?)",
            [str(caminho)],
        ).to_arrow_table().to_pylist()


def _preparar_linhas_contrato(
    linhas: list[dict[str, Any]],
    taxa: Decimal,
) -> list[dict[str, Any]]:
    return [
        {
            **row,
            "valor_brl": float(row["valor_brl"]),
            "retorno_acumulado": float(row["retorno_acumulado"]),
            "taxa_venda": float(row["taxa_venda"]),
        }
        for row in linhas
        if row["taxa_venda"] == taxa
    ]


def main(raiz_silver: str | Path = Path("data_local/silver")) -> None:
    raiz = Path(raiz_silver)
    if any(part.startswith("silver_t08_") for part in raiz.parts):
        raise ValueError("o painel não pode ler data_local/silver_t08_*")
    raiz_resolvida = raiz.resolve()
    if any(part.startswith("silver_t08_") for part in raiz_resolvida.parts):
        raise ValueError("o painel não pode ler data_local/silver_t08_*")

    st.set_page_config(page_title="Carteiras — evolução e liquidação", layout="wide")
    st.title("Como evoluem as cinco carteiras?")
    rotulo_taxa_venda = f"Com taxa de 15% ({visual.ROTULO_ORIGEM_TAXA})"
    escolha_taxa = st.radio(
        "Série do gráfico e tabela contratual",
        ("Sem taxa", rotulo_taxa_venda),
        horizontal=True,
    )
    taxa_selecionada = (
        _TAXA_VENDA if escolha_taxa == rotulo_taxa_venda else _TAXA_ZERO
    )

    dados = carregar_silver(raiz_resolvida)
    cdi_diario = _carregar_cdi_local(raiz_resolvida)
    resultado = preparar_painel_carteiras(
        dados["precos"],
        dados["produtos"],
        dados["cambios"],
        cdi_diario,
    )

    st.markdown(
        f"**Achado.** {narrative.achado_carteiras(resultado, taxa_selecionada)}"
    )

    dados_grafico = resultado["dados_grafico_por_taxa"][taxa_selecionada]
    series = ("selado", "cesta_raras", "propria", "dolar", "cdi")
    st.altair_chart(
        grafico_linha(
            dados_grafico,
            eixo_x="data",
            series_y=series,
            margem=0.05,
            margem_constante_relativa=0.001,
            margem_minima_absoluta=0.01,
            cores=_CORES_CARTEIRAS,
        ),
        use_container_width=True,
    )
    st.caption(narrative.rotulos_finais(dados_grafico, series, "R$"))

    st.subheader("Série temporal — contrato RF-13")
    st.dataframe(
        [
            {
                "data": visual.formatar_data(row["data"]),
                "group_id": row["group_id"],
                "carteira": row["carteira"],
                "valor_brl": visual.formatar_moeda(row["valor_brl"], "R$"),
                "retorno_acumulado": visual.formatar_percentual(
                    row["retorno_acumulado"]
                ),
                "taxa_venda": visual.formatar_percentual(row["taxa_venda"]),
            }
            for row in _preparar_linhas_contrato(
                resultado["linhas_contrato"],
                taxa_selecionada,
            )
        ],
        hide_index=True,
    )

    st.subheader("Resultado final: sem e com taxa")
    st.dataframe(
        [
            {
                "carteira": row["carteira"],
                "sem taxa": visual.formatar_moeda(row["sem_taxa"], "R$"),
                rotulo_taxa_venda: visual.formatar_moeda(row["com_taxa"], "R$"),
            }
            for row in resultado["resultados_finais"]
        ],
        hide_index=True,
    )

    st.subheader(f"Métricas T-18 — {escolha_taxa}")
    metricas = [
        {
            "carteira": carteira,
            "retorno_acumulado": visual.formatar_percentual(
                resultado["metricas"][carteira][taxa_selecionada]["retorno_acumulado"]
            ),
            "excesso_sobre_cdi": visual.formatar_percentual(
                resultado["metricas"][carteira][taxa_selecionada]["excesso_sobre_cdi"]
            ),
            "perda_maxima": visual.formatar_percentual(
                resultado["metricas"][carteira][taxa_selecionada]["perda_maxima"]
            ),
            "dias_preco_carregado": resultado["metricas"][carteira][
                taxa_selecionada
            ]["dias_preco_carregado"],
        }
        for carteira in series
    ]
    st.dataframe(metricas, hide_index=True)

    st.subheader("Preços carregados")
    precos_carregados = [
        {
            "data": visual.formatar_data(row["data"]),
            "carteira": row["carteira"],
            "preco_carregado": row["preco_carregado"],
        }
        for row in resultado["preco_carregado_por_dia"]
        if row["taxa_venda"] == taxa_selecionada
    ]
    if precos_carregados:
        st.dataframe(precos_carregados, hide_index=True)
    else:
        st.write("Nenhum dia com preço carregado nesta variante.")

    st.subheader("Limite do dado")
    st.caption(
        "Capital inicial: R$ 1.000,00 por carteira. O primeiro ponto é o valor "
        "de liquidação calculado pela T-18, sem normalização (compra pela PTAX "
        "de venda e avaliação pela PTAX de compra); hipótese, validação pendente "
        "(ADR-006); "
        f"{visual.ROTULO_ORIGEM_TAXA} (ADR-007)."
    )
    st.caption(
        f"Período observado: {visual.formatar_data(resultado['data_inicial'])} a "
        f"{visual.formatar_data(resultado['ultima_data'])} · último dia "
        f"disponível: {visual.formatar_data(resultado['ultima_data'])}."
    )
    st.caption(
        "A carteira dolar permanece em USD e varia pela PTAX de compra ASOF; "
        "a carteira cdi capitaliza somente as taxas CDI publicadas após o dia inicial."
    )
    st.caption(
        "Dias sem coleta não são interpolados nem recebem zero; a série conserva "
        "somente as datas observadas."
    )
    if resultado["datas_sem_coleta"]:
        st.write(
            "Lacunas sem coleta:",
            ", ".join(visual.formatar_data(dia) for dia in resultado["datas_sem_coleta"]),
        )
    else:
        st.write("Lacunas sem coleta no intervalo observado: nenhuma.")
    caminhos_lidos = [
        *dados["caminhos"],
        str(raiz_resolvida / "cdi_diario" / "group_id=23651" / "cdi.parquet"),
    ]
    st.caption("Arquivos locais lidos: " + " · ".join(caminhos_lidos))


if __name__ == "__main__":
    main()
