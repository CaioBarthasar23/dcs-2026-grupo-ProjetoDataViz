"""Aplicação Streamlit da pergunta 4."""
from pathlib import Path

import streamlit as st

from dashboard import narrative, visual
from dashboard.common import carregar_silver
from dashboard.p4 import preparar_concentracao_p4
from src.fx_asof import converter_precos


def main() -> None:
    st.set_page_config(page_title="Pergunta 4 — concentração", layout="wide")
    st.title("Onde está concentrado o valor da coleção?")
    moeda = st.radio("Moeda", ["R$", "US$"], horizontal=True)
    dados = carregar_silver(Path("data_local/silver"))
    fato = converter_precos(dados["precos"], dados["cambios"])
    resultado = preparar_concentracao_p4(
        fato,
        dados["produtos"],
        moeda="brl" if moeda == "R$" else "usd",
    )

    st.markdown(f"**Achado.** {narrative.achado_p4(resultado, moeda)}")

    st.write(
        f"Produtos que somam 80% do valor: "
        f"{resultado['quantidade_cartas_limite']}"
    )
    st.subheader("Participação por raridade")
    for row in resultado["participacao_por_raridade"]:
        st.write(
            f"{row['raridade']}: {visual.formatar_percentual(row['participacao'])} — "
            f"{visual.formatar_moeda(row['valor'], moeda)} "
            f"({row['quantidade_cartas']} produtos)"
        )

    st.subheader("Produtos que somam 80% do valor")
    if resultado["quantidade_cartas_limite_exibidas"] < resultado["quantidade_cartas_limite"]:
        st.caption(
            f"Exibindo {resultado['quantidade_cartas_limite_exibidas']} de "
            f"{resultado['quantidade_cartas_limite']} linhas; máximo "
            f"{resultado['maximo_linhas']} (hipótese, validação pendente)."
        )
    for row in resultado["cartas_limite"]:
        st.markdown(
            f"**product_id {row['product_id']} · {row['raridade']}**"
        )
        st.write(f"Acabamento usado no valor: {row['acabamento']}")
        if row["image_url"] is not None:
            st.image(row["image_url"], width=120)
        else:
            st.write("Imagem: —")
        if row["url"] is not None:
            st.link_button("Produto no TCGplayer", row["url"])
        else:
            st.write("Link: —")
        st.write(visual.formatar_moeda(row["valor"], moeda))

    st.subheader("Limite do dado")
    st.caption(
        f"Último dia disponível: {visual.formatar_data(resultado['data_referencia'])}."
    )
    st.caption(
        "Ausência de preço no último dia exclui a carta do total; lacunas não são interpoladas."
    )
    st.caption(
        "Valor de cada produto = acabamento de menor preço no último dia "
        "(regra da T-15; hipótese, validação pendente)."
    )
    st.write(
        f"Cartas não-Code Card com preço válido no último dia: "
        f"{resultado['quantidade_cartas_validas']}"
    )
    st.write(f"Code Cards na dimensão: {resultado['quantidade_code_card_dimensao']}")
    st.write(
        f"Code Cards com preço no último dia: {resultado['quantidade_code_card_com_preco']}"
    )


if __name__ == "__main__":
    main()
