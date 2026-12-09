"""Aplicação Streamlit da pergunta 2."""
from pathlib import Path

import streamlit as st

from dashboard import narrative, visual
from dashboard.common import carregar_silver
from dashboard.graficos import grafico_linha
from dashboard.p2 import preparar_comparacao_p2
from src.fx_asof import converter_precos


def _mostrar_produtos(
    titulo: str,
    produtos: list[dict],
    quantidade: int,
    maximo: int,
    moeda: str,
) -> None:
    st.subheader(titulo)
    if quantidade > maximo:
        st.caption(
            f"Exibindo {len(produtos)} de {quantidade} pares; máximo "
            f"{maximo} linhas (hipótese, validação pendente)."
        )
    for produto in produtos:
        st.markdown(
            f"**product_id {produto['product_id']} · "
            f"{produto['raridade'] or produto['tipo_produto']}**"
        )
        st.write(f"Acabamento: {produto['acabamento'] or '—'}")
        if produto["image_url"] is not None:
            st.image(produto["image_url"], width=120)
        else:
            st.write("Imagem: —")
        if produto["url"] is not None:
            st.link_button("Produto no TCGplayer", produto["url"])
        else:
            st.write("Link: —")
        st.write(
            f"Preço na data-base: "
            f"{visual.formatar_moeda(produto['preco_base'], moeda)}"
        )


def main() -> None:
    st.set_page_config(page_title="Pergunta 2 — selados e cartas", layout="wide")
    st.title("Como evoluem os produtos selados e as cartas Double Rare em diante?")
    moeda = st.radio("Moeda", ["R$", "US$"], horizontal=True)
    dados = carregar_silver(Path("data_local/silver"))
    fato = converter_precos(dados["precos"], dados["cambios"])
    resultado = preparar_comparacao_p2(
        fato,
        dados["produtos"],
        moeda="brl" if moeda == "R$" else "usd",
    )

    st.markdown(f"**Achado.** {narrative.achado_p2(resultado, moeda)}")

    inicio, fim = resultado["periodo"]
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

    st.write(
        "Pares selados na cesta T-13: "
        f"{resultado['quantidade_selados_selecionados']} "
        f"({resultado['quantidade_selados_distintos']} product_id distintos)"
    )
    st.write(
        "Pares de cartas na cesta T-13: "
        f"{resultado['quantidade_cartas_selecionadas']} "
        f"({resultado['quantidade_cartas_distintas']} product_id distintos)"
    )

    _mostrar_produtos(
        "Produtos selados selecionados",
        resultado["produtos_selados_selecionados"],
        resultado["quantidade_selados_selecionados"],
        resultado["maximo_linhas"],
        moeda,
    )
    _mostrar_produtos(
        "Cartas Double Rare em diante selecionadas",
        resultado["produtos_cartas_selecionados"],
        resultado["quantidade_cartas_selecionadas"],
        resultado["maximo_linhas"],
        moeda,
    )

    st.subheader("Preços carregados pela T-13")
    st.dataframe(
        [
            {
                "data": row["data"],
                "pares selados carregados": row["quantidade_selados_carregados"],
                "pares de cartas carregados": row["quantidade_cartas_carregadas"],
            }
            for row in resultado["serie_t13"]
        ],
        hide_index=True,
    )

    st.subheader("Limite do dado")
    st.caption(
        f"Data-base: {visual.formatar_data(resultado['data_base'])} · período "
        f"observado: {visual.formatar_data(inicio)} a {visual.formatar_data(fim)} "
        f"({len(resultado['datas_observadas'])} datas)."
    )
    st.caption(f"Índices em {moeda}, base 100.")
    st.caption(
        "As séries e a data-base seguem a T-13. Datas inteiramente ausentes não "
        "são criadas; em datas observadas, preços ausentes seguem o carregamento "
        "definido pela T-13."
    )
    st.caption(
        "Sem filtro de preço mínimo nesta pergunta (decisão do aluno); "
        "a relação com OBJ-02 continua pendente de ADR."
    )
    st.caption(
        "Conversão para R$ usa cotação_compra, hipótese com validação pendente "
        "e ADR pendente."
    )
    st.caption(
        "Raridades de cartas elegíveis: "
        f"{', '.join(resultado['raridades_cartas'])} "
        "(hipótese da T-13, validação e ADR pendentes)."
    )
    st.subheader("Contagens informativas da dimensão")
    st.write(f"Cartas sem raridade: {resultado['quantidade_sem_raridade']}")
    st.write(
        "Cartas com raridade fora da lista padrão (inclui Code Card): "
        f"{resultado['quantidade_raridades_fora_lista']}"
    )
    st.write(
        "Code Card na dimensão (subconjunto da contagem anterior): "
        f"{resultado['quantidade_code_card_dimensao']}"
    )
    st.write("Pares excluídos da seleção T-13 na data-base:")
    for motivo, quantidade in resultado["exclusoes_pares"].items():
        st.write(f"{motivo}: {quantidade}")


if __name__ == "__main__":
    main()
