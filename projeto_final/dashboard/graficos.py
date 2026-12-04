"""Helpers puros para gráficos com domínio vertical baseado nos dados."""
from __future__ import annotations

from datetime import date, datetime
from math import isfinite
from numbers import Real
from typing import Any, Iterable, Mapping, Sequence

import altair as alt


def calcular_dominio_y(
    valores: Iterable[float | int | None],
    *,
    margem: float,
    margem_constante_relativa: float,
    margem_minima_absoluta: float,
) -> tuple[float, float]:
    """Calcula o domínio observado com margens explícitas de apresentação."""
    if margem < 0 or margem_constante_relativa < 0:
        raise ValueError("as margens relativas não podem ser negativas")
    if margem_minima_absoluta <= 0:
        raise ValueError("a margem mínima absoluta deve ser positiva")

    observados = []
    for valor in valores:
        if valor is None:
            continue
        numero = float(valor)
        if not isfinite(numero):
            raise ValueError("os valores observados devem ser finitos")
        observados.append(numero)
    if not observados:
        raise ValueError("não há valores observados para calcular o domínio Y")

    minimo = min(observados)
    maximo = max(observados)
    amplitude = maximo - minimo
    margem_aplicada = (
        amplitude * margem
        if amplitude
        else max(abs(minimo) * margem_constante_relativa, margem_minima_absoluta)
    )
    return minimo - margem_aplicada, maximo + margem_aplicada


def _tipo_campo(dados: Sequence[Mapping[str, Any]], campo: str) -> str:
    valor = next(
        (linha[campo] for linha in dados if linha[campo] is not None),
        None,
    )
    if isinstance(valor, (date, datetime)):
        return "T"
    if isinstance(valor, Real):
        return "Q"
    return "N"


def _linhas_copiadas(
    dados: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    return [
        {
            campo: valor.isoformat()
            if isinstance(valor, (date, datetime))
            else valor
            for campo, valor in linha.items()
        }
        for linha in dados
    ]


def grafico_linha(
    dados: Sequence[Mapping[str, Any]],
    *,
    eixo_x: str,
    series_y: Sequence[str],
    margem: float,
    margem_constante_relativa: float,
    margem_minima_absoluta: float,
) -> alt.Chart:
    """Monta linhas a partir de dados largos sem alterar os dados de origem."""
    linhas = _linhas_copiadas(dados)
    if not linhas or not series_y:
        raise ValueError("o gráfico de linha requer dados e ao menos uma série")
    tipo_x = _tipo_campo(dados, eixo_x)
    dominio = calcular_dominio_y(
        (linha[campo] for linha in linhas for campo in series_y),
        margem=margem,
        margem_constante_relativa=margem_constante_relativa,
        margem_minima_absoluta=margem_minima_absoluta,
    )
    return (
        alt.Chart(alt.Data(values=linhas))
        .transform_fold(list(series_y), as_=["serie", "valor"])
        .mark_line()
        .encode(
            x=alt.X(f"{eixo_x}:{tipo_x}"),
            y=alt.Y(
                "valor:Q",
                scale=alt.Scale(domain=list(dominio), zero=False),
            ),
            color=alt.Color("serie:N"),
            tooltip=[
                "serie:N",
                alt.Tooltip(f"{eixo_x}:{tipo_x}"),
            ],
        )
    )


def grafico_dispersao(
    dados: Sequence[Mapping[str, Any]],
    *,
    eixo_x: str,
    eixo_y: str,
    margem: float,
    margem_constante_relativa: float,
    margem_minima_absoluta: float,
) -> alt.Chart:
    """Monta uma dispersão com domínio Y dos valores observados."""
    linhas = _linhas_copiadas(dados)
    if not linhas:
        raise ValueError("o gráfico de dispersão requer dados")
    tipos_campos = {
        campo: _tipo_campo(dados, campo)
        for campo in dados[0]
    }
    dominio = calcular_dominio_y(
        (linha[eixo_y] for linha in linhas),
        margem=margem,
        margem_constante_relativa=margem_constante_relativa,
        margem_minima_absoluta=margem_minima_absoluta,
    )
    return (
        alt.Chart(alt.Data(values=linhas))
        .mark_circle()
        .encode(
            x=alt.X(f"{eixo_x}:{tipos_campos[eixo_x]}"),
            y=alt.Y(
                f"{eixo_y}:{tipos_campos[eixo_y]}",
                scale=alt.Scale(domain=list(dominio), zero=False),
            ),
            tooltip=[
                alt.Tooltip(f"{campo}:{tipo}")
                for campo, tipo in tipos_campos.items()
            ],
        )
    )


def grafico_barras(
    dados: Sequence[Mapping[str, Any]],
    *,
    eixo_x: str,
    eixo_y: str,
) -> alt.Chart:
    """Monta barras com base em zero para não distorcer diferenças."""
    linhas = _linhas_copiadas(dados)
    tipo_x = _tipo_campo(dados, eixo_x)
    tipo_y = _tipo_campo(dados, eixo_y)
    return (
        alt.Chart(alt.Data(values=linhas))
        .mark_bar()
        .encode(
            x=alt.X(f"{eixo_x}:{tipo_x}"),
            y=alt.Y(
                f"{eixo_y}:{tipo_y}",
                scale=alt.Scale(zero=True),
            ),
        )
    )
