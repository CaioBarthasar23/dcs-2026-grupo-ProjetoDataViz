"""Tela Streamlit local do placar de carteiras da turma."""
from __future__ import annotations

from decimal import Decimal
from pathlib import Path
from typing import Any

import duckdb
import streamlit as st

from dashboard.common import GROUP_ID, carregar_silver
from dashboard.p_placar import (
    formatar_indicadores_locais,
    preparar_dados_locais,
    preparar_placar,
)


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
    nomes_colecoes = (
        {GROUP_ID: nome_colecao}
        if nome_colecao != "—"
        else None
    )
    placar_local = preparar_placar(
        painel_local["linhas_contrato"],
        nomes_colecoes=nomes_colecoes,
    )
    indicadores = formatar_indicadores_locais(placar_local)

    st.set_page_config(page_title="Placar da turma — carteiras", layout="wide")
    st.title("Placar da turma — carteiras")
    st.warning("placar da turma indisponível localmente")
    st.caption(
        "1 coleção local: não é o placar da turma; as demais coleções exigem "
        "leitura do bucket, desabilitada"
    )
    st.caption(
        f"Cobertura local: 1 coleção · group_id={GROUP_ID} · "
        f"{nome_colecao}"
    )
    periodo = indicadores["periodo"]
    ultima_data_comum = periodo["ultima_data_comum"]
    st.caption(
        f"Período comum local: {periodo['inicio']} a {periodo['fim']} · "
        f"última data comum: {ultima_data_comum if ultima_data_comum is not None else 'sem data'}"
    )

    st.subheader("Cobertura do placar local")
    cobertura = [
        {
            "group_id": row["group_id"],
            "coleção": row["nome"],
            "data_inicio": row["data_inicio"],
            "data_fim": row["data_fim"],
            "dias_observados": row["dias_observados"],
            "carteiras_ausentes": ", ".join(row["carteiras_ausentes"]) or "nenhuma",
            "valores_nulos": row["valores_nulos"],
        }
        for row in indicadores["cobertura"]
    ]
    st.dataframe(cobertura, hide_index=True)
    if painel_local["datas_sem_coleta"]:
        st.caption(
            "Lacunas sem coleta (não preenchidas): "
            + ", ".join(map(str, painel_local["datas_sem_coleta"]))
        )
    else:
        st.caption("Lacunas sem coleta no intervalo local: nenhuma.")

    st.subheader("Indicadores da coleção local")
    for taxa in _TAXAS:
        taxa_label = (
            "sem taxa"
            if taxa == Decimal("0")
            else "com taxa de 15% (hipótese, validação pendente)"
        )
        variante = indicadores["variantes"][taxa]
        st.markdown(f"**{taxa_label}**")
        primeiro = variante["selado_sobre_cdi"]
        segundo = variante["cesta_raras_sobre_dolar"]
        st.metric(
            f"Selado venceu CDI — {taxa_label}",
            f"{primeiro['vitorias']} / {primeiro['total_comparavel']}",
        )
        st.metric(
            f"Cesta raras venceu dólar — {taxa_label}",
            f"{segundo['vitorias']} / {segundo['total_comparavel']}",
        )
        st.subheader(f"Menor perda máxima por carteira — {taxa_label}")
        menores = variante["menores_perdas_maximas"]
        st.dataframe(
            [
                {
                    "carteira": carteira,
                    "perda máxima": (
                        None
                        if menores[carteira]["perda_maxima"] is None
                        else f"{float(menores[carteira]['perda_maxima']):.2%}"
                    ),
                    "coleção(ões) mínima(s)": (
                        ", ".join(map(str, menores[carteira]["group_ids_minimos"]))
                        or "sem dados"
                    ),
                    "papel": (
                        "referência"
                        if menores[carteira]["referencia"]
                        else "indicador"
                    ),
                }
                for carteira in ("selado", "cesta_raras", "propria", "dolar", "cdi")
            ],
            hide_index=True,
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
