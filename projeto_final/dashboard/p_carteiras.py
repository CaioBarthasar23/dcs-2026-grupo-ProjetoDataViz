"""Preparação pura do painel de carteiras a partir dos cálculos T-17/T-18."""
from __future__ import annotations

from datetime import timedelta
from decimal import Decimal
from typing import Any, Mapping, Sequence

from src.selecao_carteiras import selecionar_carteiras
from src.valor_carteiras import calcular_valor_carteiras


_CARTEIRAS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
_TAXAS = (Decimal("0"), Decimal("0.15"))


def preparar_painel_carteiras(
    preco_diario: Sequence[Mapping[str, Any]],
    produto: Sequence[Mapping[str, Any]],
    cambio_diario: Sequence[Mapping[str, Any]],
    cdi_diario: Sequence[Mapping[str, Any]],
    *,
    capital_brl: Decimal = Decimal("1000"),
) -> dict[str, Any]:
    """Prepara séries e métricas sem modificar entradas nem recalcular valores."""
    composicao = selecionar_carteiras(
        preco_diario,
        produto,
        cambio_diario,
        capital_brl=capital_brl,
    )
    resultado_t18 = calcular_valor_carteiras(
        composicao,
        preco_diario,
        cambio_diario,
        cdi_diario,
        taxas_venda=_TAXAS,
        capital_brl=capital_brl,
    )

    linhas_por_data_taxa: dict[tuple[Any, Decimal], dict[str, Mapping[str, Any]]] = {}
    datas = sorted({row["data"] for row in resultado_t18["linhas"]})
    for row in resultado_t18["linhas"]:
        chave = (row["data"], row["taxa_venda"])
        linhas_por_data_taxa.setdefault(chave, {})[row["carteira"]] = row

    linhas_contrato = [
        {
            "data": row["data"],
            "group_id": row["group_id"],
            "carteira": row["carteira"],
            "valor_brl": row["valor_brl"],
            "retorno_acumulado": row["retorno_acumulado"],
            "taxa_venda": row["taxa_venda"],
        }
        for row in resultado_t18["linhas"]
    ]
    preco_carregado_por_dia = [
        {
            "data": row["data"],
            "carteira": row["carteira"],
            "taxa_venda": row["taxa_venda"],
            "preco_carregado": row["preco_carregado"],
        }
        for row in resultado_t18["linhas"]
        if row["preco_carregado"]
    ]

    dados_grafico_por_taxa = {
        taxa: [
            {
                "data": data,
                **{
                    carteira: float(linhas_por_data_taxa[(data, taxa)][carteira]["valor_brl"])
                    for carteira in _CARTEIRAS
                },
            }
            for data in datas
        ]
        for taxa in _TAXAS
    }

    metricas: dict[str, dict[Decimal, dict[str, Any]]] = {}
    dias_preco_carregado: dict[str, dict[Decimal, int]] = {}
    finais: dict[str, dict[str, Any]] = {}
    for carteira in _CARTEIRAS:
        metricas[carteira] = {}
        dias_preco_carregado[carteira] = {}
        finais[carteira] = {"carteira": carteira}
        for taxa in _TAXAS:
            linhas_carteira = [
                row
                for row in resultado_t18["linhas"]
                if row["carteira"] == carteira and row["taxa_venda"] == taxa
            ]
            linha_final = linhas_carteira[-1]
            metrica_t18 = resultado_t18["metricas"][carteira][taxa]
            metricas[carteira][taxa] = {
                "retorno_acumulado": linha_final["retorno_acumulado"],
                "excesso_sobre_cdi": linha_final["excesso_sobre_cdi"],
                "perda_maxima": metrica_t18["perda_maxima"],
                "dias_preco_carregado": metrica_t18["dias_preco_carregado"],
            }
            dias_preco_carregado[carteira][taxa] = metrica_t18[
                "dias_preco_carregado"
            ]
            finais[carteira][
                "sem_taxa" if taxa == Decimal("0") else "com_taxa"
            ] = linha_final["valor_brl"]

    datas_sem_coleta = []
    dia = datas[0]
    while dia < datas[-1]:
        dia += timedelta(days=1)
        if dia not in set(datas):
            datas_sem_coleta.append(dia)

    return {
        "capital_inicial_brl": capital_brl,
        "capital_inicial_por_carteira": {
            carteira: capital_brl for carteira in _CARTEIRAS
        },
        "data_inicial": composicao["metadata"]["data_inicial"],
        "ultima_data": datas[-1],
        "datas_observadas": datas,
        "datas_sem_coleta": datas_sem_coleta,
        "composicao_inicial": composicao,
        "linhas_contrato": linhas_contrato,
        "preco_carregado_por_dia": preco_carregado_por_dia,
        "dados_grafico_por_taxa": dados_grafico_por_taxa,
        "resultados_finais": list(finais.values()),
        "metricas": metricas,
        "dias_preco_carregado": dias_preco_carregado,
    }
