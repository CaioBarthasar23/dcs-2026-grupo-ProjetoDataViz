"""Aplicação Streamlit da pergunta 3."""
from pathlib import Path

import streamlit as st

from dashboard import narrative, visual
from dashboard.common import carregar_silver
from dashboard.graficos import grafico_linha
from dashboard.p3 import preparar_comparacao_p3


def _colecoes_por_group_id(dados):
    group_ids = sorted(
        {row["group_id"] for row in dados["produtos"]}
        | {row["group_id"] for row in dados["precos"]}
    )
    return {
        group_id: {
            "produto": [
                row for row in dados["produtos"] if row["group_id"] == group_id
            ],
            "preco_diario": [
                row for row in dados["precos"] if row["group_id"] == group_id
            ],
        }
        for group_id in group_ids
    }


def main() -> None:
    st.set_page_config(page_title="Pergunta 3 — comparação", layout="wide")
    st.title("Como a coleção se compara às outras da turma?")
    moeda = st.radio("Moeda", ["R$", "US$"], horizontal=True)
    dados = carregar_silver(Path("data_local/silver"))
    resultado = preparar_comparacao_p3(
        _colecoes_por_group_id(dados),
        dados["cambios"],
        moeda="brl" if moeda == "R$" else "usd",
    )

    st.markdown(f"**Achado.** {narrative.achado_p3(resultado, moeda)}")

    if resultado["dados_grafico"]:
        campos_y = tuple(
            campo
            for campo in resultado["dados_grafico"][0]
            if campo != "data"
        )
        st.altair_chart(
            grafico_linha(
                resultado["dados_grafico"],
                eixo_x="data",
                series_y=campos_y,
                margem=0.05,
                margem_constante_relativa=0.001,
                margem_minima_absoluta=0.01,
            ),
            use_container_width=True,
        )
        st.caption(
            narrative.rotulos_finais(resultado["dados_grafico"], campos_y)
        )

    st.subheader("Cobertura por coleção")
    st.dataframe(
        [
            {"group_id": group_id, **cobertura}
            for group_id, cobertura in resultado["cobertura"].items()
        ],
        hide_index=True,
    )
    st.write(f"Code Cards na dimensão: {resultado['code_cards_dimensao']}")
    st.write(
        "Code Cards com preço não nulo no período comum: "
        f"{resultado['code_cards_com_preco_periodo_comum']}"
    )
    st.subheader("Preços carregados")
    st.dataframe(
        resultado["quantidade_carregados"],
        hide_index=True,
        column_config={
            "data": st.column_config.DateColumn(
                "data",
                format=visual.FORMATO_COLUNA_DATA,
            )
        },
    )
    if resultado["excluidas"]:
        st.subheader("Coleções excluídas")
        st.write(resultado["excluidas"])

    st.subheader("Limite do dado")
    periodo = resultado["periodo_comum"]
    if periodo:
        st.caption(
            f"Período comum: {visual.formatar_data(periodo[0])} a "
            f"{visual.formatar_data(periodo[-1])} "
            f"({len(periodo)} dias no período comum)."
        )
    else:
        st.caption("Não há período comum com preços não nulos para as coleções disponíveis.")
    st.caption(
        "comparação entre coleções limitada: só a coleção SV08 está disponível "
        "na fonte local."
    )
    st.caption(
        "PTAX (R$ por US$), base 100 permanece no gráfico nos dois modos "
        "(hipótese, validação pendente)."
    )


if __name__ == "__main__":
    main()
