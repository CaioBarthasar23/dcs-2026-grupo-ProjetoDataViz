"""T-41: entrada única do dashboard, com navegação entre as sete telas.

As telas continuam executáveis isoladamente:
`python -m streamlit run dashboard/app_p2.py` etc.
"""
from __future__ import annotations

import streamlit as st

TELAS = (
    ("Pergunta 1 — valorização", "app.py"),
    ("Pergunta 2 — selados e cartas", "app_p2.py"),
    ("Pergunta 3 — comparação", "app_p3.py"),
    ("Pergunta 4 — concentração", "app_p4.py"),
    ("Pergunta 5 — retorno e risco", "app_p5.py"),
    ("Carteiras", "app_carteiras.py"),
    ("Placar da turma", "app_placar.py"),
)


def inicio() -> None:
    st.title("Cartas Pokémon como ativo de coleção")
    st.caption(
        "Dashboard do projeto sobre a coleção SV08: Surging Sparks. Escolha uma "
        "tela na navegação ao lado."
    )
    st.markdown(
        "**Como ler as telas.** Cada tela segue a ordem pergunta, achado, "
        "gráfico ou tabela e limite do dado. O achado é gerado a partir dos "
        "números calculados; onde falta dado, o texto diz que não há dado."
    )
    for titulo, caminho in TELAS:
        st.page_link(caminho, label=titulo)
    st.caption(
        "Identidade visual: Manual de Identidade Visual do Mackenzie, versão 3 "
        "(vermelho #EB0029, branco, preto e cinzas derivados). Tipografia "
        "Roboto com alternativa sans-serif — hipótese de apresentação, "
        "validação pendente."
    )


def main() -> None:
    st.set_page_config(page_title="Cartas Pokémon — dashboard", layout="wide")
    paginas = [
        st.Page(inicio, title="Início", default=True),
        *(st.Page(caminho, title=titulo) for titulo, caminho in TELAS),
    ]
    st.navigation(paginas).run()


if __name__ == "__main__":
    main()
