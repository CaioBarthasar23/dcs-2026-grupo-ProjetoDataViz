"""Preparação pura do retorno e risco da pergunta 5 usando a T-16."""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Literal, Mapping, Sequence

from src.retorno_risco import calcular_retorno_risco


def _validar_limite_usd(valor: float | Decimal | str) -> Decimal:
    try:
        limite = Decimal(str(valor))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("preco_minimo_usd deve ser um número não negativo")
    if not limite.is_finite() or limite < 0:
        raise ValueError("preco_minimo_usd deve ser finito e não negativo")
    return limite


def _validar_maximo_linhas(maximo_linhas: int) -> None:
    if (
        not isinstance(maximo_linhas, int)
        or isinstance(maximo_linhas, bool)
        or maximo_linhas < 1
    ):
        raise ValueError("maximo_linhas deve ser um inteiro positivo")


def limitar_series_p5(
    series: Sequence[Mapping[str, Any]],
    maximo_linhas: int = 50,
) -> list[dict[str, Any]]:
    """Ordena por retorno decrescente e limita somente as linhas exibidas."""
    _validar_maximo_linhas(maximo_linhas)
    ordenadas = sorted(
        (dict(row) for row in series),
        key=lambda row: -row["retorno_no_periodo"],
    )
    return ordenadas[:maximo_linhas]


def preparar_retorno_risco_p5(
    fato_preco_diario: Sequence[Mapping[str, Any]],
    dim_produto: Sequence[Mapping[str, Any]],
    *,
    moeda: Literal["brl", "usd"] = "brl",
    preco_minimo_usd: float | Decimal | str = 5,
    maximo_linhas: int = 50,
) -> dict[str, Any]:
    """Chama a T-16 e acrescenta somente metadados para a visualização."""
    if moeda not in ("brl", "usd"):
        raise ValueError("moeda deve ser 'brl' ou 'usd'")
    _validar_limite_usd(preco_minimo_usd)
    _validar_maximo_linhas(maximo_linhas)

    fatos = [dict(row) for row in fato_preco_diario]
    produtos = [dict(row) for row in dim_produto]
    produtos_por_id = {row["product_id"]: row for row in produtos}
    resultado_t16 = calcular_retorno_risco(
        fatos,
        produtos,
        moeda=moeda,
        preco_minimo_usd=preco_minimo_usd,
    )

    series = []
    for row in resultado_t16["series"]:
        produto = produtos_por_id[row["product_id"]]
        series.append(
            {
                **row,
                "image_url": produto.get("image_url"),
                "url": produto.get("url"),
            }
        )

    series_exibidas = limitar_series_p5(series, maximo_linhas)
    series_sem_desvio = [
        row
        for row in series
        if row["desvio_padrao_retornos_diarios"] is None
    ]
    code_card_series = [row for row in series if row["code_card"]]
    code_card_product_ids = {
        row["product_id"] for row in code_card_series
    }

    return {
        "resultado_t16": resultado_t16,
        "series": series,
        "series_exibidas": series_exibidas,
        "dados_scatter": [
            {
                "product_id": row["product_id"],
                "acabamento": row["acabamento"],
                "retorno_no_periodo": row["retorno_no_periodo"],
                "desvio_padrao_retornos_diarios": row[
                    "desvio_padrao_retornos_diarios"
                ],
            }
            for row in series
        ],
        "quantidade_series_elegiveis": resultado_t16[
            "quantidade_series_elegiveis"
        ],
        "quantidade_series_exibidas": len(series_exibidas),
        "quantidade_series_sem_desvio": len(series_sem_desvio),
        "quantidade_excluidas_pelo_filtro": resultado_t16[
            "exclusoes_por_motivo"
        ]["preco_inicial_nao_maior_que_minimo"],
        "quantidade_code_card_series": len(code_card_series),
        "quantidade_code_card_product_ids": len(code_card_product_ids),
        "maximo_linhas": maximo_linhas,
    }
