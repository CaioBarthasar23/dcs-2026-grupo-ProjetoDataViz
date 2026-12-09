"""Aplicação Streamlit da pergunta 5."""
from pathlib import Path

import streamlit as st

from dashboard import narrative, visual
from dashboard.common import carregar_silver
from dashboard.graficos import grafico_dispersao
from dashboard.p5 import limitar_series_p5, preparar_retorno_risco_p5
from src.fx_asof import converter_precos


def main(raiz_silver: str | Path = Path("data_local/silver")) -> None:
    st.set_page_config(page_title="Pergunta 5 — retorno e risco", layout="wide")
    st.title("Quais cartas tiveram mais retorno para o risco assumido?")
    moeda = st.radio("Moeda", ["R$", "US$"], horizontal=True)
    limite_usd = st.number_input(
        "Preço mínimo (US$)",
        min_value=0.0,
        value=5.0,
        format="%.2f",
    )
    dados = carregar_silver(raiz_silver)
    fato = converter_precos(dados["precos"], dados["cambios"])
    try:
        resultado = preparar_retorno_risco_p5(
            fato,
            dados["produtos"],
            moeda="brl" if moeda == "R$" else "usd",
            preco_minimo_usd=limite_usd,
        )
    except ValueError as erro:
        if str(erro) != "nenhuma série elegível":
            raise
        st.info(
            f"Nenhuma carta acima de US$ {limite_usd:.2f} no período."
        )
        return
    t16 = resultado["resultado_t16"]

    st.markdown(f"**Achado.** {narrative.achado_p5(resultado, moeda)}")

    st.subheader("Retorno do período e desvio-padrão")
    st.altair_chart(
        grafico_dispersao(
            resultado["dados_scatter"],
            eixo_x="desvio_padrao_retornos_diarios",
            eixo_y="retorno_no_periodo",
            margem=0.05,
            margem_constante_relativa=0.001,
            margem_minima_absoluta=0.01,
        ),
        use_container_width=True,
    )

    st.write(f"Séries elegíveis: {resultado['quantidade_series_elegiveis']}")

    total = resultado["quantidade_series_elegiveis"]
    linhas_padrao = min(50, total)
    maximo_linhas = st.number_input(
        "Máximo de linhas",
        min_value=1,
        max_value=total,
        value=linhas_padrao,
        step=1,
        help="Padrão 50 linhas (hipótese, validação pendente).",
    )
    series_exibidas = limitar_series_p5(
        resultado["series"],
        int(maximo_linhas),
    )
    st.subheader("Séries elegíveis")
    st.caption(
        f"Exibindo {len(series_exibidas)} de {total} séries; "
        "o total elegível não muda com o seletor."
    )
    tabela = [
        {
            "product_id": row["product_id"],
            "acabamento": row["acabamento"],
            "imagem": row["image_url"] if row["image_url"] is not None else "",
            "link TCGplayer": row["url"] if row["url"] is not None else "",
            "retorno no período": visual.formatar_percentual(
                row["retorno_no_periodo"]
            ),
            "desvio-padrão dos retornos diários": visual.formatar_percentual(
                row["desvio_padrao_retornos_diarios"]
            ),
            "code_card": row["code_card"],
        }
        for row in series_exibidas
    ]
    st.dataframe(
        tabela,
        hide_index=True,
        column_config={
            "imagem": st.column_config.ImageColumn("Imagem"),
            "link TCGplayer": st.column_config.LinkColumn(
                "Link TCGplayer",
                display_text="Abrir",
            ),
        },
    )
    for row in series_exibidas:
        ausentes = []
        if row["image_url"] is None:
            ausentes.append("imagem: —")
        if row["url"] is None:
            ausentes.append("link: —")
        if ausentes:
            st.caption(
                f"product_id {row['product_id']} · {row['acabamento']}: "
                + ", ".join(ausentes)
            )

    st.subheader("Séries excluídas")
    st.dataframe(
        [
            {"motivo": motivo, "quantidade": quantidade}
            for motivo, quantidade in t16["exclusoes_por_motivo"].items()
        ],
        hide_index=True,
    )

    st.subheader("Limite do dado")
    st.caption(
        "O limite inicial de US$ 5 é hipótese de apresentação, validação pendente; "
        "o filtro permanece em dólar nos dois modos."
    )
    st.caption(
        "A conversão para R$ usa cotação_compra do conversor ASOF "
        "(hipótese, validação pendente)."
    )
    st.caption(
        "Retornos entre datas observadas adjacentes; datas inteiramente ausentes "
        "não geram retornos diários."
    )
    st.caption(
        "A T-16 calcula séries por (product_id, acabamento); Code Card permanece "
        "incluída e marcada conforme a regra atual."
    )
    st.caption(
        "Ordem da tabela: retorno no período decrescente "
        "(hipótese, validação pendente)."
    )
    st.write(f"Período: {visual.formatar_data(t16['data_inicial'])} a {visual.formatar_data(t16['data_final'])}")
    st.write(
        "Cobertura: "
        f"{t16['cobertura']['quantidade_datas']} datas observadas "
        f"({visual.formatar_data(t16['cobertura']['primeira_data'])} a "
        f"{visual.formatar_data(t16['cobertura']['ultima_data'])})"
    )
    st.write(
        f"Excluídas pelo filtro de US$ {limite_usd:.2f}: "
        f"{resultado['quantidade_excluidas_pelo_filtro']}"
    )
    st.write(
        "Elegíveis sem desvio-padrão por retornos insuficientes: "
        f"{resultado['quantidade_series_sem_desvio']}"
    )
    st.write(
        "Code Card entre as elegíveis: "
        f"{resultado['quantidade_code_card_product_ids']} product_id distintos "
        f"({resultado['quantidade_code_card_series']} séries)"
    )
    st.caption(
        "Os retornos são frações (por exemplo, 0,10 = 10%); desvios nulos "
        "permanecem nulos e não são convertidos em zero."
    )


if __name__ == "__main__":
    main()
