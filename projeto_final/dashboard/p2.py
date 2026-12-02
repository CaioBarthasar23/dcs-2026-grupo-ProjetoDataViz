"""Preparação pura da comparação da pergunta 2 usando a T-13."""
from __future__ import annotations

from decimal import Decimal
from typing import Any, Literal, Mapping, Sequence

from dashboard.common import RARIDADE_CODE_CARD
from src.selado_vs_cartas import (
    RARIDADES_CARTAS_PADRAO,
    calcular_comparacao,
)


_ROTULO_SELADOS = "Selados (média, base 100)"
_ROTULO_CARTAS = "Cartas Double Rare em diante (soma, base 100)"


def _chave_product_id(value: Any) -> tuple[int, Any]:
    try:
        return (0, int(value))
    except (TypeError, ValueError):
        return (1, str(value))


def _chave_par(par: tuple[Any, Any]) -> tuple[tuple[int, Any], str]:
    return (_chave_product_id(par[0]), str(par[1] or ""))


def _validar_maximo_linhas(maximo_linhas: int) -> None:
    if (
        not isinstance(maximo_linhas, int)
        or isinstance(maximo_linhas, bool)
        or maximo_linhas < 1
    ):
        raise ValueError("maximo_linhas deve ser um inteiro positivo")


def preparar_comparacao_p2(
    fato_preco_diario: Sequence[Mapping[str, Any]],
    dim_produto: Sequence[Mapping[str, Any]],
    *,
    moeda: Literal["brl", "usd"] = "brl",
    maximo_linhas: int = 50,
) -> dict[str, Any]:
    """Prepara as séries e listas de membros das cestas definidas pela T-13."""
    if moeda not in ("brl", "usd"):
        raise ValueError("moeda deve ser 'brl' ou 'usd'")
    _validar_maximo_linhas(maximo_linhas)

    fatos = [dict(row) for row in fato_preco_diario]
    produtos = [dict(row) for row in dim_produto]
    produtos_por_id = {row["product_id"]: row for row in produtos}
    serie = calcular_comparacao(
        fatos,
        produtos,
        moeda=moeda,
        preco_minimo_usd=None,
    )
    data_base = serie[0]["data"]
    coluna_preco = "market_price_brl" if moeda == "brl" else "market_price"
    por_chave = {
        (row["product_id"], row.get("acabamento"), row["data"]): row
        for row in fatos
    }

    pares_observados = {
        (row["product_id"], row.get("acabamento"))
        for row in fatos
    }
    selecionados: dict[str, list[dict[str, Any]]] = {
        "selados": [],
        "cartas": [],
    }
    exclusoes = {
        "sem produto na dimensão": 0,
        "tipo ou raridade fora da cesta da T-13": 0,
        "sem preço não nulo na data-base e moeda escolhida": 0,
    }

    for product_id, acabamento in sorted(pares_observados, key=_chave_par):
        produto = produtos_por_id.get(product_id)
        if produto is None:
            exclusoes["sem produto na dimensão"] += 1
            continue

        tipo_produto = produto.get("tipo_produto")
        if tipo_produto == "selado":
            cesta = "selados"
        elif (
            tipo_produto == "carta"
            and produto.get("raridade") in RARIDADES_CARTAS_PADRAO
        ):
            cesta = "cartas"
        else:
            exclusoes["tipo ou raridade fora da cesta da T-13"] += 1
            continue

        linha_base = por_chave.get((product_id, acabamento, data_base))
        preco_base = linha_base.get(coluna_preco) if linha_base is not None else None
        if preco_base is None:
            exclusoes[
                "sem preço não nulo na data-base e moeda escolhida"
            ] += 1
            continue

        selecionados[cesta].append(
            {
                "product_id": product_id,
                "acabamento": acabamento,
                "tipo_produto": tipo_produto,
                "raridade": produto.get("raridade"),
                "preco_base": preco_base,
                "image_url": produto.get("image_url"),
                "url": produto.get("url"),
            }
        )

    for itens in selecionados.values():
        itens.sort(
            key=lambda row: (
                -Decimal(str(row["preco_base"])),
                _chave_product_id(row["product_id"]),
                str(row["acabamento"] or ""),
            )
        )

    primeira_linha = serie[0]
    if len(selecionados["selados"]) != primeira_linha["quantidade_selados"]:
        raise RuntimeError("lista auxiliar de selados diverge da seleção da T-13")
    if len(selecionados["cartas"]) != primeira_linha["quantidade_cartas"]:
        raise RuntimeError("lista auxiliar de cartas diverge da seleção da T-13")

    produtos_sem_raridade = {
        row["product_id"]
        for row in produtos
        if row.get("tipo_produto") == "carta" and row.get("raridade") is None
    }
    produtos_fora_lista = {
        row["product_id"]
        for row in produtos
        if row.get("tipo_produto") == "carta"
        and row.get("raridade") is not None
        and row.get("raridade") not in RARIDADES_CARTAS_PADRAO
    }
    code_cards = {
        row["product_id"]
        for row in produtos
        if row.get("tipo_produto") == "carta"
        and row.get("raridade") == RARIDADE_CODE_CARD
    }

    dados_grafico = [
        {
            "data": row["data"],
            _ROTULO_SELADOS: row["indice_selados"],
            _ROTULO_CARTAS: row["indice_cartas"],
        }
        for row in serie
    ]
    return {
        "moeda": moeda,
        "data_base": data_base,
        "periodo": (serie[0]["data"], serie[-1]["data"]),
        "datas_observadas": [row["data"] for row in serie],
        "serie_t13": serie,
        "dados_grafico": dados_grafico,
        "raridades_cartas": RARIDADES_CARTAS_PADRAO,
        "quantidade_selados_selecionados": len(selecionados["selados"]),
        "quantidade_cartas_selecionadas": len(selecionados["cartas"]),
        "quantidade_selados_distintos": len(
            {row["product_id"] for row in selecionados["selados"]}
        ),
        "quantidade_cartas_distintas": len(
            {row["product_id"] for row in selecionados["cartas"]}
        ),
        "produtos_selados_selecionados": selecionados["selados"][:maximo_linhas],
        "produtos_cartas_selecionados": selecionados["cartas"][:maximo_linhas],
        "quantidade_selados_exibidos": min(
            len(selecionados["selados"]), maximo_linhas
        ),
        "quantidade_cartas_exibidos": min(
            len(selecionados["cartas"]), maximo_linhas
        ),
        "maximo_linhas": maximo_linhas,
        "exclusoes_pares": exclusoes,
        "quantidade_sem_raridade": len(produtos_sem_raridade),
        "quantidade_raridades_fora_lista": len(produtos_fora_lista),
        "quantidade_code_card_dimensao": len(code_cards),
    }
