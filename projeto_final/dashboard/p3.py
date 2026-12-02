"""Preparação pura das séries da pergunta 3."""
from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from dashboard.common import RARIDADE_CODE_CARD
from src.comparacao_colecoes import calcular_comparacao_colecoes


_ROTULO_PTAX = "PTAX (R$ por US$), base 100"


def preparar_comparacao_p3(
    colecoes: Mapping[int, Mapping[str, Sequence[Mapping[str, Any]]]],
    cambios: Sequence[Mapping[str, Any]],
    *,
    moeda: Literal["brl", "usd"] = "brl",
) -> dict[str, Any]:
    """Usa a T-14 para índices, período comum, PTAX e cobertura."""
    resultado = calcular_comparacao_colecoes(
        colecoes,
        cambios,
        moeda=moeda,
        preco_minimo_usd=None,
    )
    periodo_comum = resultado["periodo_comum"]
    ptax_por_data = {
        row["data"]: row["indice"] for row in resultado["indice_ptax"]
    }
    indices_por_colecao = {
        group_id: {
            row["data"]: row["indice_colecao"] for row in rows
        }
        for group_id, rows in resultado["series"].items()
    }
    dados_grafico = []
    for dia in periodo_comum:
        ponto = {"data": dia}
        for group_id, indices in indices_por_colecao.items():
            ponto[f"group_id={group_id} (base 100)"] = indices[dia]
        ponto[_ROTULO_PTAX] = ptax_por_data[dia]
        dados_grafico.append(ponto)

    quantidade_carregados = [
        {
            "data": row["data"],
            "group_id": group_id,
            "quantidade_carregados": row["quantidade_carregados"],
        }
        for group_id, rows in resultado["series"].items()
        for row in rows
    ]

    code_cards_dimensao = 0
    code_cards_com_preco = set()
    dias_comuns = set(periodo_comum)
    for group_id, grupo in colecoes.items():
        ids_code_card = {
            produto["product_id"]
            for produto in grupo["produto"]
            if produto["raridade"] == RARIDADE_CODE_CARD
        }
        code_cards_dimensao += len(ids_code_card)
        code_cards_com_preco.update(
            (group_id, row["product_id"])
            for row in grupo["preco_diario"]
            if row["product_id"] in ids_code_card
            and row["data"] in dias_comuns
            and row["market_price"] is not None
        )

    return {
        **resultado,
        "dados_grafico": dados_grafico,
        "quantidade_carregados": quantidade_carregados,
        "code_cards_dimensao": code_cards_dimensao,
        "code_cards_com_preco_periodo_comum": len(code_cards_com_preco),
    }
