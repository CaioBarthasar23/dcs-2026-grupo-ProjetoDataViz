"""Preparação pura da concentração de valor da pergunta 4."""
from __future__ import annotations

from decimal import Decimal
from typing import Any, Literal, Mapping, Sequence

from dashboard.common import RARIDADE_CODE_CARD
from src.concentracao_valor import calcular_concentracao_valor


def _chave_product_id(value: Any) -> tuple[int, Any]:
    try:
        return (0, int(value))
    except (TypeError, ValueError):
        return (1, str(value))


def preparar_concentracao_p4(
    fato_preco_diario: Sequence[Mapping[str, Any]],
    dim_produto: Sequence[Mapping[str, Any]],
    *,
    moeda: Literal["brl", "usd"] = "brl",
    limite: float = 0.8,
    maximo_linhas: int = 50,
) -> dict[str, Any]:
    """Prepara agregados T-15 e lista limitada dos itens que atingem o limite."""
    if moeda not in ("brl", "usd"):
        raise ValueError("moeda deve ser 'brl' ou 'usd'")
    if (
        not isinstance(maximo_linhas, int)
        or isinstance(maximo_linhas, bool)
        or maximo_linhas < 1
    ):
        raise ValueError("maximo_linhas deve ser um inteiro positivo")

    fatos = [dict(row) for row in fato_preco_diario]
    produtos = [dict(row) for row in dim_produto]
    produtos_por_id = {row["product_id"]: row for row in produtos}
    code_card_ids = {
        product_id
        for product_id, produto in produtos_por_id.items()
        if produto.get("raridade") == RARIDADE_CODE_CARD
    }

    concentracao = calcular_concentracao_valor(
        fatos,
        [produto for produto in produtos if produto.get("raridade") != RARIDADE_CODE_CARD],
        moeda=moeda,
        limite=limite,
    )
    data_referencia = concentracao["data_referencia"]
    coluna_preco = "market_price_brl" if moeda == "brl" else "market_price"
    code_card_com_preco = {
        row["product_id"]
        for row in fatos
        if row.get("product_id") in code_card_ids
        and row.get("data") == data_referencia
        and row.get("market_price") is not None
    }
    fatos_por_chave = {
        (row["product_id"], row.get("acabamento")): row
        for row in fatos
        if row.get("data") == data_referencia
        and row.get(coluna_preco) is not None
    }

    cartas = []
    for product_id, acabamento in concentracao["acabamentos_escolhidos"].items():
        fato = fatos_por_chave[(product_id, acabamento)]
        produto = produtos_por_id[product_id]
        cartas.append(
            {
                "product_id": product_id,
                "acabamento": acabamento,
                "raridade": (
                    "sem raridade"
                    if produto.get("raridade") is None
                    else str(produto["raridade"])
                ),
                "valor": float(Decimal(str(fato[coluna_preco]))),
                "image_url": produto.get("image_url"),
                "url": produto.get("url"),
            }
        )
    cartas.sort(
        key=lambda row: (
            -Decimal(str(row["valor"])),
            _chave_product_id(row["product_id"]),
            str(row["acabamento"] or ""),
        )
    )
    cartas_limite = cartas[: concentracao["quantidade_cartas_limite"]]
    cartas_exibidas = cartas_limite[:maximo_linhas]

    return {
        **concentracao,
        "quantidade_code_card_dimensao": len(code_card_ids),
        "quantidade_code_card_com_preco": len(code_card_com_preco),
        "quantidade_cartas_validas": concentracao["quantidade_cartas"],
        "cartas_limite": cartas_exibidas,
        "quantidade_cartas_limite_exibidas": len(cartas_exibidas),
        "maximo_linhas": maximo_linhas,
    }
