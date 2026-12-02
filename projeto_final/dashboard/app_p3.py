"""Aplicação Streamlit da pergunta 3."""
from pathlib import Path

import streamlit as st

from dashboard.common import carregar_silver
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
    st.warning(
        "comparação entre coleções limitada: só a coleção SV08 está disponível "
        "na fonte local"
    )
    moeda = st.radio("Moeda", ["R$", "US$"], horizontal=True)
    dados = carregar_silver(Path("data_local/silver"))
    resultado = preparar_comparacao_p3(
        _colecoes_por_group_id(dados),
        dados["cambios"],
        moeda="brl" if moeda == "R$" else "usd",
    )

    periodo = resultado["periodo_comum"]
    if periodo:
        st.caption(
            f"Período comum: {periodo[0]} a {periodo[-1]} "
            f"({len(periodo)} dias no período comum)"
        )
    else:
        st.info("Não há período comum com preços não nulos para as coleções disponíveis.")

    st.caption(
        "PTAX (R$ por US$), base 100 permanece no gráfico nos dois modos "
        "(hipótese, validação pendente)."
    )
    if resultado["dados_grafico"]:
        st.line_chart(resultado["dados_grafico"], x="data")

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
    st.dataframe(resultado["quantidade_carregados"], hide_index=True)
    if resultado["excluidas"]:
        st.subheader("Coleções excluídas")
        st.write(resultado["excluidas"])


if __name__ == "__main__":
    main()
