"""Tela Streamlit local do placar de carteiras da turma."""
from __future__ import annotations

from decimal import Decimal
from pathlib import Path
from typing import Any

import duckdb
import streamlit as st

from dashboard.common import GROUP_ID, carregar_silver
from dashboard.p_placar import preparar_dados_locais


_TAXAS = (Decimal("0"), Decimal("0.15"))


def _ler_parquet(caminho: Path) -> list[dict[str, Any]]:
    with duckdb.connect(database=":memory:") as con:
        return con.execute(
            "SELECT * FROM read_parquet(?)",
            [str(caminho)],
        ).to_arrow_table().to_pylist()


def _carregar_cdi(raiz_silver: Path) -> list[dict[str, Any]]:
    caminho = (
        raiz_silver
        / "cdi_diario"
        / f"group_id={GROUP_ID}"
        / "cdi.parquet"
    )
    if not caminho.is_file():
        raise FileNotFoundError(f"silver de CDI ausente: {caminho}")
    return _ler_parquet(caminho)


def _nome_colecao_local(raiz_silver: Path) -> str:
    caminho = (
        raiz_silver
        / "colecao"
        / f"group_id={GROUP_ID}"
        / "colecao.parquet"
    )
    if not caminho.is_file():
        return "—"
    colecoes = _ler_parquet(caminho)
    if not colecoes:
        return "—"
    return colecoes[0]["nome"]


def main(raiz_silver: str | Path = Path("data_local/silver")) -> None:
    raiz = Path(raiz_silver)
    if any(part.startswith("silver_t08_") for part in raiz.parts):
        raise ValueError("o placar não pode ler data_local/silver_t08_*")
    raiz_resolvida = raiz.resolve()
    if any(part.startswith("silver_t08_") for part in raiz_resolvida.parts):
        raise ValueError("o placar não pode ler data_local/silver_t08_*")

    dados = carregar_silver(raiz_resolvida)
    cdi_diario = _carregar_cdi(raiz_resolvida)
    caminho_cdi = (
        raiz_resolvida
        / "cdi_diario"
        / f"group_id={GROUP_ID}"
        / "cdi.parquet"
    )
    caminho_colecao = (
        raiz_resolvida
        / "colecao"
        / f"group_id={GROUP_ID}"
        / "colecao.parquet"
    )
    nome_colecao = _nome_colecao_local(raiz_resolvida)
    painel_local = preparar_dados_locais(
        dados["precos"],
        dados["produtos"],
        dados["cambios"],
        cdi_diario,
    )

    st.set_page_config(page_title="Placar da turma — carteiras", layout="wide")
    st.title("Placar da turma — carteiras")
    st.warning("placar da turma indisponível localmente")
    st.caption(
        "A leitura de contratos de outras coleções e a publicação compartilhada "
        "estão desabilitadas; esta tela usa apenas silver local."
    )
    st.caption(
        f"Cobertura local: 1 coleção · group_id={GROUP_ID} · "
        f"{nome_colecao}"
    )
    st.caption(
        f"Período observado: {painel_local['data_inicial']} a "
        f"{painel_local['ultima_data']} · "
        "cobertura entre coleções: insuficiente para calcular o placar."
    )

    finais = []
    for row in painel_local["resultados_finais"]:
        linha_final = {"carteira": row["carteira"]}
        for taxa in _TAXAS:
            linha_final[
                "sem taxa" if taxa == Decimal("0") else
                "com taxa de 15% (hipótese, validação pendente)"
            ] = float(
                row[
                    "sem_taxa" if taxa == Decimal("0") else "com_taxa"
                ]
            )
        finais.append(linha_final)

    st.subheader("Coleção local — valores finais das carteiras")
    st.dataframe(finais, hide_index=True)

    metricas = []
    for carteira, por_taxa in painel_local["metricas"].items():
        for taxa in _TAXAS:
            metricas.append(
                {
                    "carteira": carteira,
                    "taxa_venda": float(taxa),
                    "perda_maxima": float(por_taxa[taxa]["perda_maxima"]),
                    "retorno_acumulado": float(
                        por_taxa[taxa]["retorno_acumulado"]
                    ),
                    "excesso_sobre_cdi": float(
                        por_taxa[taxa]["excesso_sobre_cdi"]
                    ),
                    "dias_preco_carregado": por_taxa[taxa][
                        "dias_preco_carregado"
                    ],
                }
            )
    st.subheader("Métricas T-18 — coleção local")
    st.dataframe(metricas, hide_index=True)
    st.caption(
        "A variante com 15% é hipótese, validação pendente (ADR-007)."
    )
    caminhos_lidos = [*dados["caminhos"], str(caminho_cdi)]
    if caminho_colecao.is_file():
        caminhos_lidos.append(str(caminho_colecao))
    st.caption("Arquivos locais lidos: " + " · ".join(caminhos_lidos))


if __name__ == "__main__":
    main()
