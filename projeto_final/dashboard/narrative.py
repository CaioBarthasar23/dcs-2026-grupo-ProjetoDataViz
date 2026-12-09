"""T-41: textos de achado gerados a partir dos números calculados pelas telas.

Nenhum número é escrito à mão e nenhum ausente vira zero: quando falta dado,
o texto diz que não há dado. Funções puras, sem Streamlit e sem rede.
"""
from __future__ import annotations

from decimal import Decimal
from typing import Any, Mapping, Sequence

from dashboard import visual


def achado_p1(ranking: Mapping[str, Any], moeda: str) -> str:
    altas = list(ranking.get("maiores_altas") or [])
    quedas = list(ranking.get("maiores_quedas") or [])
    if not altas and not quedas:
        return (
            "Não há comparações elegíveis no período; sem dado para o ranking "
            "de altas e quedas."
        )

    total = ranking.get("quantidade_comparacoes")
    prefixo = (
        f"Entre {total} comparações elegíveis, "
        if total is not None
        else "Nas comparações elegíveis, "
    )
    campo = "variacao_brl" if moeda == "R$" else "variacao_usd"
    partes = []
    if altas:
        row = altas[0]
        partes.append(
            f"maior alta: product_id {row['product_id']} ({row['acabamento']}), "
            f"{visual.formatar_moeda(row[campo], moeda)} "
            f"({visual.formatar_percentual(row['variacao_percentual'])})"
        )
    else:
        partes.append("não há alta elegível")
    if quedas:
        row = quedas[0]
        partes.append(
            f"maior queda: product_id {row['product_id']} ({row['acabamento']}), "
            f"{visual.formatar_moeda(row[campo], moeda)} "
            f"({visual.formatar_percentual(row['variacao_percentual'])})"
        )
    else:
        partes.append("não há queda elegível")
    return prefixo + "; ".join(partes) + "."


def _variacoes_do_grafico(primeira: Mapping[str, Any], ultima: Mapping[str, Any]) -> list[str]:
    partes = []
    for serie, valor_inicial in primeira.items():
        if serie == "data":
            continue
        valor_final = ultima.get(serie)
        if valor_inicial is None or valor_final is None:
            partes.append(f"{serie}: sem dado na primeira ou na última data")
            continue
        partes.append(
            f"{serie}: de {visual.formatar_numero(valor_inicial)} para "
            f"{visual.formatar_numero(valor_final)} pontos "
            f"({visual.formatar_pontos(float(valor_final) - float(valor_inicial))})"
        )
    return partes


def achado_p2(resultado: Mapping[str, Any], moeda: str) -> str:
    dados = list(resultado.get("dados_grafico") or [])
    if not dados:
        return (
            "Não há datas observadas no período; sem dado para comparar "
            "selados e cartas."
        )
    primeira, ultima = dados[0], dados[-1]
    partes = _variacoes_do_grafico(primeira, ultima)
    return (
        f"De {visual.formatar_data(primeira.get('data'))} a "
        f"{visual.formatar_data(ultima.get('data'))}, os índices base 100 "
        "variaram assim — " + "; ".join(partes) + "."
    )


def achado_p3(resultado: Mapping[str, Any], moeda: str) -> str:
    periodo = list(resultado.get("periodo_comum") or [])
    dados = list(resultado.get("dados_grafico") or [])
    if not periodo or not dados:
        return (
            "Não há período comum com preços não nulos; sem dado para comparar "
            "as coleções."
        )
    partes = _variacoes_do_grafico(dados[0], dados[-1])
    return (
        f"No período comum de {visual.formatar_data(periodo[0])} a "
        f"{visual.formatar_data(periodo[-1])} ({len(periodo)} dias), "
        + "; ".join(partes) + "."
    )


def achado_p4(resultado: Mapping[str, Any], moeda: str) -> str:
    participacao = list(resultado.get("participacao_por_raridade") or [])
    if not participacao:
        return "Não há preço válido no último dia; sem dado para a concentração do valor."

    topo = participacao[0]
    validas = resultado.get("quantidade_cartas_validas")
    limite = resultado.get("quantidade_cartas_limite")
    total = resultado.get("valor_total")
    cartas = list(resultado.get("cartas_limite") or [])
    soma = sum(float(carta["valor"]) for carta in cartas if carta.get("valor") is not None)
    if not cartas:
        frase_corte = "O corte de concentração não selecionou produtos."
    elif limite == 1:
        frase_corte = (
            f"O produto do corte de concentração soma {visual.formatar_moeda(soma, moeda)} "
            f"de {visual.formatar_moeda(total, moeda)}."
        )
    else:
        frase_corte = (
            f"Os {limite} produtos do corte de concentração somam "
            f"{visual.formatar_moeda(soma, moeda)} de {visual.formatar_moeda(total, moeda)}."
        )
    return (
        f"Com {validas} "
        + ("carta" if validas == 1 else "cartas")
        + " com preço válido no último dia, a maior fatia é "
        f"{topo['raridade']}, com {visual.formatar_percentual(topo['participacao'])} "
        f"do valor total ({visual.formatar_moeda(topo['valor'], moeda)}). "
        + frase_corte
    )


def achado_p5(resultado: Mapping[str, Any], moeda: str) -> str:
    series = list(resultado.get("series") or [])
    total = resultado.get("quantidade_series_elegiveis")
    if not series or total in (None, 0):
        return "Não há séries elegíveis no período; sem dado para retorno e risco."
    com_retorno = [
        serie for serie in series if serie.get("retorno_no_periodo") is not None
    ]
    if not com_retorno:
        return (
            "Não há retorno calculado para as séries elegíveis; sem dado para "
            "comparar retorno e risco."
        )

    maior = max(com_retorno, key=lambda serie: float(serie["retorno_no_periodo"]))
    menor = min(com_retorno, key=lambda serie: float(serie["retorno_no_periodo"]))
    sem_desvio = resultado.get("quantidade_series_sem_desvio")
    if sem_desvio is None:
        frase_desvio = "Não há contagem de séries sem desvio-padrão."
    elif sem_desvio == 0:
        frase_desvio = (
            "Nenhuma série ficou sem desvio-padrão por retornos insuficientes."
        )
    elif sem_desvio == 1:
        frase_desvio = "1 série ficou sem desvio-padrão por retornos insuficientes."
    else:
        frase_desvio = (
            f"{sem_desvio} séries ficaram sem desvio-padrão por retornos insuficientes."
        )
    abertura = (
        "Da 1 série elegível" if total == 1 else f"Das {total} séries elegíveis"
    )
    return (
        f"{abertura}, o maior retorno no período foi "
        f"product_id {maior['product_id']} ({maior['acabamento']}), "
        f"{visual.formatar_percentual(maior['retorno_no_periodo'])}; o menor foi "
        f"product_id {menor['product_id']} ({menor['acabamento']}), "
        f"{visual.formatar_percentual(menor['retorno_no_periodo'])}. "
        + frase_desvio
    )


def achado_carteiras(resultado: Mapping[str, Any], taxa: Decimal) -> str:
    finais = list(resultado.get("resultados_finais") or [])
    if not finais:
        return (
            "Não há resultado final de carteira; sem dado para comparar as "
            "cinco carteiras."
        )

    campo = "sem_taxa" if Decimal(str(taxa)) == 0 else "com_taxa"
    validos = [row for row in finais if row.get(campo) is not None]
    if not validos:
        return (
            "Não há valor final calculado para a variante escolhida; sem dado "
            "para comparar as cinco carteiras."
        )

    maior = max(validos, key=lambda row: float(row[campo]))
    menor = min(validos, key=lambda row: float(row[campo]))
    metricas = (resultado.get("metricas") or {}).get(maior["carteira"], {})
    retorno = (metricas.get(taxa) or {}).get("retorno_acumulado")
    frase_retorno = (
        f"Retorno acumulado da maior carteira: {visual.formatar_percentual(retorno)}."
        if retorno is not None
        else "Retorno acumulado da maior carteira: sem dado."
    )
    return (
        f"Em {visual.formatar_data(resultado.get('ultima_data'))}, a maior "
        f"carteira foi {maior['carteira']}, com "
        f"{visual.formatar_moeda(maior[campo], 'R$')}; a menor foi "
        f"{menor['carteira']}, com {visual.formatar_moeda(menor[campo], 'R$')}. "
        + frase_retorno
    )


def _comparacao(
    sujeito: str,
    verbo: str,
    indicador: Mapping[str, Any] | None,
) -> str:
    indicador = indicador or {}
    vitorias = indicador.get("vitorias")
    total = indicador.get("total_comparavel")
    if vitorias is None or total in (None, 0):
        motivo = indicador.get("motivo") or "comparação indisponível"
        return f"{sujeito} não tem comparação disponível ({motivo})"
    unidade = "comparação" if total == 1 else "comparações"
    return f"{sujeito} {verbo} em {vitorias} de {total} {unidade}"


def achado_placar(placar: Mapping[str, Any]) -> str:
    colecoes = list(placar.get("colecoes") or [])
    if not colecoes:
        return "Não há coleções no placar; sem dado para os indicadores da turma."

    propria = next((item for item in colecoes if item.get("propria")), None)
    if propria is None:
        return (
            f"O placar reúne {len(colecoes)} coleções, mas nenhuma é marcada "
            "como própria; sem resumo da carteira própria."
        )

    taxa = Decimal("0")
    indicadores = (propria.get("indicadores") or {}).get(taxa, {})
    periodo = propria.get("periodo") or {}
    # T-43/ADR-014: sem ranking entre coleções de períodos diferentes. A perda
    # máxima citada é só a da carteira própria, na variante exibida.
    propria_perda = (indicadores.get("perdas_maximas") or {}).get("propria") or {}
    perda_maxima = propria_perda.get("perda_maxima")
    motivo_perda = propria_perda.get("motivo")
    if perda_maxima is None:
        frase_perda = "A carteira própria está sem perda máxima calculável"
        if motivo_perda:
            frase_perda += f" ({motivo_perda})"
        frase_perda += "."
    else:
        dias = periodo.get("dias")
        referencia = (
            f"no período de {dias} dias observados"
            if dias is not None
            else "no período observado"
        )
        frase_perda = (
            "A perda máxima da carteira própria na variante sem taxa, "
            f"{referencia}, foi {visual.formatar_percentual(perda_maxima)}."
        )

    return (
        f"O placar reúne {len(colecoes)} coleções. Na carteira própria "
        f"(grupo {propria.get('group_id')}, "
        f"{visual.formatar_data(periodo.get('inicio'))} a "
        f"{visual.formatar_data(periodo.get('fim'))}), "
        f"{_comparacao('o selado', 'venceu o CDI', indicadores.get('selado_sobre_cdi'))} e "
        f"{_comparacao('a cesta de raras', 'venceu o dólar', indicadores.get('cesta_raras_sobre_dolar'))}. "
        + frase_perda
    )


def rotulos_finais(
    dados: Sequence[Mapping[str, Any]],
    series_y: Sequence[str],
    moeda: str | None = None,
) -> str:
    """Rótulo direto do fim de cada série, ao lado do gráfico."""
    if not dados:
        return "Fim do período: sem séries para rotular."
    ultima = dados[-1]
    partes = []
    for serie in series_y:
        valor = ultima.get(serie)
        if valor is None:
            partes.append(f"{serie}: —")
        elif moeda:
            partes.append(f"{serie}: {visual.formatar_moeda(valor, moeda)}")
        else:
            partes.append(f"{serie}: {visual.formatar_numero(valor)}")
    return "Fim do período — " + "; ".join(partes) + "."
