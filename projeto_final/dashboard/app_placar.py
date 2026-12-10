"""Tela Streamlit local do placar de carteiras da turma."""
from __future__ import annotations

from decimal import Decimal
from pathlib import Path
from typing import Any

import duckdb
import streamlit as st

from dashboard import narrative, visual
from dashboard.common import GROUP_ID, carregar_silver
from dashboard.p_placar import (
    carregar_colecoes_locais,
    montar_placar_real,
    preparar_dados_locais,
)


_TAXAS = (Decimal("0"), Decimal("0.15"))
_RAIZ_VALIDAS = Path("data_local/turma/carteira/validas")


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


def main(
    raiz_silver: str | Path = Path("data_local/silver"),
    raiz_validas: str | Path | None = None,
) -> None:
    raiz = Path(raiz_silver)
    if any(part.startswith("silver_t08_") for part in raiz.parts):
        raise ValueError("o placar não pode ler data_local/silver_t08_*")
    raiz_resolvida = raiz.resolve()
    if any(part.startswith("silver_t08_") for part in raiz_resolvida.parts):
        raise ValueError("o placar não pode ler data_local/silver_t08_*")

    dados = carregar_silver(raiz_resolvida)
    cdi_diario = _carregar_cdi(raiz_resolvida)
    painel_local = preparar_dados_locais(
        dados["precos"],
        dados["produtos"],
        dados["cambios"],
        cdi_diario,
    )
    raiz_colecoes = Path(raiz_validas) if raiz_validas is not None else _RAIZ_VALIDAS
    carregadas = carregar_colecoes_locais(raiz_colecoes)
    colecoes = tuple(
        item for item in carregadas["colecoes"]
        if item["group_id"] != GROUP_ID
    )
    placar = montar_placar_real(painel_local["linhas_contrato"], colecoes)

    st.set_page_config(page_title="Placar da turma — carteiras", layout="wide")
    st.title("Placar da turma — carteiras")
    st.markdown(f"**Achado.** {narrative.achado_placar(placar)}")

    st.subheader("Indicadores por coleção e variante")
    for collection in placar["colecoes"]:
        group_id = collection["group_id"]
        own_label = " · carteira própria" if collection["propria"] else ""
        st.markdown(f"**group_id={group_id}{own_label}**")
        for fee in _TAXAS:
            fee_label = (
                "sem taxa"
                if fee == Decimal("0")
                else f"com taxa de 15% ({visual.ROTULO_ORIGEM_TAXA})"
            )
            st.markdown(f"_{fee_label}_")
            indicators = collection["indicadores"][fee]
            suffix = "" if collection["propria"] else f" — group_id={group_id}"
            for name, label in (
                ("selado_sobre_cdi", "Selado venceu CDI"),
                ("cesta_raras_sobre_dolar", "Cesta raras venceu dólar"),
            ):
                indicator = indicators[name]
                metric_value = (
                    "—"
                    if indicator["vitorias"] is None
                    else (
                        f"{indicator['vitorias']} / "
                        f"{indicator['total_comparavel']}"
                    )
                )
                st.metric(f"{label} — {fee_label}{suffix}", metric_value)
                if indicator["motivo"]:
                    st.caption(f"{label}: ausente — {indicator['motivo']}.")

            drawdown_rows = []
            for wallet, indicator in indicators["perdas_maximas"].items():
                drawdown_rows.append(
                    {
                        "carteira": wallet,
                        "perda máxima": (
                            "—"
                            if indicator["perda_maxima"] is None
                            else visual.formatar_percentual(
                                indicator["perda_maxima"]
                            )
                        ),
                        "motivo": indicator["motivo"] or "—",
                    }
                )
            st.subheader(
                f"Menor perda máxima por carteira — {fee_label}{suffix}"
            )
            st.dataframe(drawdown_rows, hide_index=True)

    st.subheader("Cobertura do placar local")
    coverage = []
    for collection in placar["colecoes"]:
        period = collection["periodo"]
        coverage.append(
            {
                "group_id": collection["group_id"],
                "origem": "própria" if collection["propria"] else "turma",
                "data_inicial": visual.formatar_data(period["inicio"]),
                "data_final": visual.formatar_data(period["fim"]),
                "dias_observados": period["dias"],
                "carteiras_ausentes": (
                    ", ".join(collection["cobertura"]["carteiras_ausentes"])
                    or "nenhuma"
                ),
                "valores_nulos": collection["cobertura"]["valores_nulos"],
            }
        )
    st.dataframe(coverage, hide_index=True)

    st.subheader("Limite do dado")
    st.warning(
        placar["aviso_periodos"]
        + " Hipótese de apresentação, validação pendente."
    )
    if not colecoes:
        st.warning(
            "Nenhuma coleção válida local disponível; exibindo apenas a carteira própria."
        )
    if carregadas["colecoes_invalidas"]:
        st.caption(
            f"Arquivos locais inválidos ignorados: "
            f"{carregadas['colecoes_invalidas']}."
        )
    st.caption(
        "Cada coleção usa o próprio período observado, sem completar lacunas; "
        "período e dias observados são exibidos por group_id."
    )
    st.caption(
        "Coleções inválidas ou ausentes não participam do placar."
    )
    for collection in placar["colecoes"]:
        period = collection["periodo"]
        st.caption(
            f"group_id={collection['group_id']}: período próprio "
            f"{period['inicio']} a {period['fim']} · "
            f"{period['dias']} dias observados."
        )
    if painel_local["datas_sem_coleta"]:
        st.caption(
            "Lacunas sem coleta na carteira própria (não preenchidas): "
            + ", ".join(
                visual.formatar_data(dia)
                for dia in painel_local["datas_sem_coleta"]
            )
        )
    else:
        st.caption("Lacunas sem coleta na carteira própria: nenhuma.")
    st.caption(
        f"A variante com 15% — {visual.ROTULO_ORIGEM_TAXA} (ADR-007)."
    )


if __name__ == "__main__":
    main()
