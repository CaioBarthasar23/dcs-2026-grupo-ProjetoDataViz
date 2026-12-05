"""Preparação pura do placar a partir do contrato diário RF-13."""
from __future__ import annotations

import json
import math
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any, Mapping, Sequence

from dashboard.p_carteiras import preparar_painel_carteiras


_TAXAS = (Decimal("0"), Decimal("0.15"))
_CARTEIRAS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
_COMPARACOES = {
    "selado_sobre_cdi": ("selado", "cdi"),
    "cesta_raras_sobre_dolar": ("cesta_raras", "dolar"),
}
_COLUNAS_CONTRATO = {
    "data",
    "group_id",
    "carteira",
    "valor_brl",
    "retorno_acumulado",
    "taxa_venda",
}
_AVISO_PERIODOS = (
    "Os períodos são diferentes; os indicadores não são comparáveis em "
    "condições iguais."
)


class PlacarError(RuntimeError):
    """Operação indisponível sem autorização para acessar o bucket."""


def _data(value: Any) -> date:
    if isinstance(value, date):
        return value
    return date.fromisoformat(value)


def _taxa(value: Any) -> Decimal:
    return value if isinstance(value, Decimal) else Decimal(str(value))


def _valor(value: Any) -> Decimal:
    if value is None:
        raise ValueError("valor_brl nulo não pode ser tratado como zero")
    return value if isinstance(value, Decimal) else Decimal(str(value))


def calcular_perda_maxima(valores: Sequence[Any]) -> Decimal:
    """Calcula a queda pico-vale segundo ADR-011; valores ausentes são erro."""
    if not valores:
        return Decimal("0")
    serie = [_valor(value) for value in valores]
    pico = serie[0]
    maior_queda = Decimal("0")
    for valor in serie:
        if valor > pico:
            pico = valor
        elif pico > 0:
            maior_queda = max(maior_queda, (pico - valor) / pico)
    return maior_queda.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)


def preparar_dados_locais(
    preco_diario: Sequence[Mapping[str, Any]],
    produto: Sequence[Mapping[str, Any]],
    cambio_diario: Sequence[Mapping[str, Any]],
    cdi_diario: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Delega composição, valoração e métricas à projeção T-25/T-18."""
    return preparar_painel_carteiras(
        preco_diario,
        produto,
        cambio_diario,
        cdi_diario,
    )


def preparar_placar(
    linhas_contrato: Sequence[Mapping[str, Any]],
    *,
    nomes_colecoes: Mapping[int, str] | None = None,
) -> dict[str, Any]:
    """Compara séries RF-13 por group_id sem preencher datas ou valores."""
    nomes = dict(nomes_colecoes or {})
    por_grupo: dict[int, dict[str, dict[Decimal, dict[date, Decimal]]]] = {}
    nulos_por_grupo: dict[int, list[tuple[str, Decimal, date]]] = {}
    for row in linhas_contrato:
        missing = _COLUNAS_CONTRATO - row.keys()
        if missing:
            raise ValueError(f"linha RF-13 sem colunas: {sorted(missing)}")
        group_id = row["group_id"]
        carteira = row["carteira"]
        taxa = _taxa(row["taxa_venda"])
        dia = _data(row["data"])
        valor = None if row["valor_brl"] is None else _valor(row["valor_brl"])
        if carteira not in _CARTEIRAS:
            raise ValueError(f"carteira desconhecida no contrato RF-13: {carteira}")
        if taxa not in _TAXAS:
            continue
        por_grupo.setdefault(group_id, {})
        if valor is None:
            nulos_por_grupo.setdefault(group_id, []).append((carteira, taxa, dia))
            continue
        datas = por_grupo.setdefault(group_id, {}).setdefault(carteira, {}).setdefault(taxa, {})
        if dia in datas:
            raise ValueError(
                f"linha duplicada para group_id={group_id}, carteira={carteira}, "
                f"taxa_venda={taxa}, data={dia}"
            )
        datas[dia] = valor

    all_group_ids = tuple(sorted(por_grupo))
    group_ids = tuple(
        group_id
        for group_id in all_group_ids
        if any(
            datas
            for rates in por_grupo[group_id].values()
            for datas in rates.values()
        )
    )
    if not group_ids:
        coverage = tuple(
            {
                "group_id": group_id,
                "nome": nomes.get(group_id, "—"),
                "data_inicio": None,
                "data_fim": None,
                "datas_observadas": (),
                "dias_observados": 0,
                "carteiras_ausentes": _CARTEIRAS,
                "lacunas_em_dias_comuns": (),
                "valores_nulos": len(nulos_por_grupo.get(group_id, ())),
            }
            for group_id in all_group_ids
        )
        return {
            "taxas": _TAXAS,
            "periodo": {"inicio": None, "fim": None, "ultima_data_comum": None},
            "cobertura": coverage,
            "vitorias": {
                taxa: {
                    nome: {
                        "vitorias": 0,
                        "total_comparavel": 0,
                        "comparaveis": (),
                        "vencedoras": (),
                        "empates": (),
                        "ultima_data_comum": None,
                    }
                    for nome in _COMPARACOES
                }
                for taxa in _TAXAS
            },
            "perdas_maximas": {
                taxa: {
                    carteira: {
                        "por_colecao": (),
                        "group_ids_minimos": (),
                    }
                    for carteira in _CARTEIRAS
                }
                for taxa in _TAXAS
            },
            "disponibilidade": "placar da turma indisponível localmente",
        }

    datas_por_grupo = {
        group_id: {
            dia
            for carteira in por_grupo[group_id].values()
            for datas in carteira.values()
            for dia in datas
        }
        for group_id in all_group_ids
    }
    inicio = max(min(datas_por_grupo[group_id]) for group_id in group_ids)
    fim = min(max(datas_por_grupo[group_id]) for group_id in group_ids)
    if inicio > fim:
        datas_comuns: tuple[date, ...] = ()
    else:
        comuns = set.intersection(
            *(
                {
                    dia
                    for dia in datas_por_grupo[group_id]
                    if inicio <= dia <= fim
                }
                for group_id in group_ids
            )
        )
        datas_comuns = tuple(sorted(comuns))
    ultima_data_comum = datas_comuns[-1] if datas_comuns else None

    cobertura = []
    for group_id in all_group_ids:
        portfolio_dates = datas_por_grupo[group_id]
        absent = tuple(
            carteira
            for carteira in _CARTEIRAS
            if not any(
                por_grupo[group_id].get(carteira, {}).get(taxa)
                for taxa in _TAXAS
            )
        )
        observed = (
            tuple(sorted(dia for dia in portfolio_dates if inicio <= dia <= fim))
            if inicio <= fim and portfolio_dates
            else ()
        )
        coverage_gaps = tuple(
            dia for dia in datas_comuns if dia not in portfolio_dates
        )
        observed_range = sorted(portfolio_dates)
        cobertura.append(
            {
                "group_id": group_id,
                "nome": nomes.get(group_id, "—"),
                "data_inicio": observed_range[0] if observed_range else None,
                "data_fim": observed_range[-1] if observed_range else None,
                "datas_observadas": observed,
                "dias_observados": len(observed),
                "carteiras_ausentes": absent,
                "lacunas_em_dias_comuns": coverage_gaps,
                "valores_nulos": len(nulos_por_grupo.get(group_id, ())),
            }
        )

    vitorias: dict[Decimal, dict[str, Any]] = {}
    for taxa in _TAXAS:
        vitorias[taxa] = {}
        for nome, (primeira, segunda) in _COMPARACOES.items():
            comparaveis = []
            datas_por_comparacao: dict[int, set[date]] = {}
            for group_id in group_ids:
                first = por_grupo[group_id].get(primeira, {}).get(taxa, {})
                second = por_grupo[group_id].get(segunda, {}).get(taxa, {})
                common = {
                    dia for dia in first.keys() & second.keys()
                    if inicio <= dia <= fim
                }
                if common:
                    comparaveis.append(group_id)
                    datas_por_comparacao[group_id] = common
            if datas_por_comparacao:
                common_days = set.intersection(*datas_por_comparacao.values())
                last_common = max(common_days) if common_days else None
            else:
                last_common = None
            winners, ties = [], []
            if last_common is not None:
                for group_id in comparaveis:
                    value_first = por_grupo[group_id][primeira][taxa][last_common]
                    value_second = por_grupo[group_id][segunda][taxa][last_common]
                    if value_first > value_second:
                        winners.append(group_id)
                    elif value_first == value_second:
                        ties.append(group_id)
            vitorias[taxa][nome] = {
                "vitorias": len(winners),
                "total_comparavel": len(comparaveis) if last_common is not None else 0,
                "comparaveis": tuple(comparaveis) if last_common is not None else (),
                "vencedoras": tuple(winners),
                "empates": tuple(ties),
                "ultima_data_comum": last_common,
            }

    perdas: dict[Decimal, dict[str, Any]] = {}
    for taxa in _TAXAS:
        perdas[taxa] = {}
        for carteira in _CARTEIRAS:
            by_collection = []
            for group_id in group_ids:
                values_by_date = por_grupo[group_id].get(carteira, {}).get(taxa, {})
                selected = [
                    values_by_date[dia]
                    for dia in sorted(values_by_date)
                    if inicio <= dia <= fim
                ] if inicio <= fim else []
                by_collection.append(
                    {
                        "group_id": group_id,
                        "nome": nomes.get(group_id, "—"),
                        "perda_maxima": (
                            calcular_perda_maxima(selected) if selected else None
                        ),
                        "dias_observados": len(selected),
                    }
                )
            known = [
                row for row in by_collection
                if row["perda_maxima"] is not None
            ]
            minimum = min(
                (row["perda_maxima"] for row in known),
                default=None,
            )
            perdas[taxa][carteira] = {
                "por_colecao": tuple(by_collection),
                "group_ids_minimos": tuple(
                    row["group_id"]
                    for row in known
                    if row["perda_maxima"] == minimum
                ) if minimum is not None else (),
                "referencia": carteira in ("dolar", "cdi"),
            }

    return {
        "taxas": _TAXAS,
        "periodo": {
            "inicio": inicio,
            "fim": fim,
            "ultima_data_comum": ultima_data_comum,
            "hipotese": "hipótese, validação pendente",
        },
        "cobertura": tuple(cobertura),
        "vitorias": vitorias,
        "perdas_maximas": perdas,
        "disponibilidade": None,
    }


def formatar_indicadores_locais(resultado: Mapping[str, Any]) -> dict[str, Any]:
    """Seleciona período, cobertura e indicadores por carteira/variante."""
    variantes = {}
    for taxa in resultado["taxas"]:
        perdas_por_carteira = {}
        for carteira in _CARTEIRAS:
            minima = resultado["perdas_maximas"][taxa][carteira]
            group_ids = tuple(minima.get("group_ids_minimos", ()))
            por_colecao = minima.get("por_colecao", ())
            menor_perda = min(
                (
                    row["perda_maxima"]
                    for row in por_colecao
                    if row["group_id"] in group_ids
                    and row["perda_maxima"] is not None
                ),
                default=None,
            )
            perdas_por_carteira[carteira] = {
                "perda_maxima": menor_perda,
                "group_ids_minimos": group_ids,
                "referencia": carteira in ("dolar", "cdi"),
            }
        variantes[taxa] = {
            "selado_sobre_cdi": dict(
                resultado["vitorias"][taxa]["selado_sobre_cdi"]
            ),
            "cesta_raras_sobre_dolar": dict(
                resultado["vitorias"][taxa]["cesta_raras_sobre_dolar"]
            ),
            "menores_perdas_maximas": perdas_por_carteira,
        }
    return {
        "periodo": dict(resultado["periodo"]),
        "cobertura": tuple(dict(row) for row in resultado["cobertura"]),
        "variantes": variantes,
    }


def _normalizar_linhas_locais(
    linhas: Any,
    group_id_esperado: int,
) -> tuple[dict[str, Any], ...] | None:
    if not isinstance(linhas, list) or not linhas:
        return None

    normalizadas = []
    observadas: set[tuple[int, str, Decimal, date]] = set()
    for row in linhas:
        if not isinstance(row, dict) or not _COLUNAS_CONTRATO.issubset(row):
            return None
        group_id = row["group_id"]
        if isinstance(group_id, bool) or not isinstance(group_id, int):
            return None
        if group_id != group_id_esperado:
            return None
        carteira = row["carteira"]
        if carteira not in _CARTEIRAS:
            return None
        try:
            dia = _data(row["data"])
            taxa = _taxa(row["taxa_venda"])
        except (TypeError, ValueError, ArithmeticError):
            return None
        if taxa not in _TAXAS:
            return None

        valor = row["valor_brl"]
        retorno = row["retorno_acumulado"]
        for numero in (valor, retorno):
            if numero is not None:
                try:
                    if not math.isfinite(float(numero)):
                        return None
                except (TypeError, ValueError, OverflowError):
                    return None
        chave = (group_id, carteira, taxa, dia)
        if chave in observadas:
            return None
        observadas.add(chave)
        normalizadas.append(
            {
                "data": dia,
                "group_id": group_id,
                "carteira": carteira,
                "valor_brl": valor,
                "retorno_acumulado": retorno,
                "taxa_venda": taxa,
            }
        )
    return tuple(normalizadas)


def carregar_colecoes_locais(raiz_validas: str | Path) -> dict[str, Any]:
    """Lê somente arquivos normalizados da pasta local validas/."""
    root = Path(raiz_validas)
    if not root.is_dir():
        return {"colecoes": (), "colecoes_invalidas": 0}

    colecoes = []
    invalidas = 0
    for directory in sorted(root.glob("group_id=*")):
        if not directory.is_dir():
            continue
        raw_group_id = directory.name.removeprefix("group_id=")
        if not raw_group_id.isdecimal():
            invalidas += 1
            continue
        group_id = int(raw_group_id)
        path = directory / "carteiras.json"
        if not path.is_file():
            invalidas += 1
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            invalidas += 1
            continue
        linhas = _normalizar_linhas_locais(payload, group_id)
        if linhas is None:
            invalidas += 1
            continue
        colecoes.append({"group_id": group_id, "linhas": linhas})
    return {"colecoes": tuple(colecoes), "colecoes_invalidas": invalidas}


def periodo_da_colecao(
    linhas: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Retorna extremos e quantidade de datas observadas, sem completar lacunas."""
    datas = tuple(sorted({_data(row["data"]) for row in linhas}))
    if not datas:
        return {"inicio": None, "fim": None, "dias": 0}
    return {"inicio": datas[0], "fim": datas[-1], "dias": len(datas)}


def _motivo_indicador(
    coverage: Mapping[str, Any],
    required: Sequence[str],
) -> str:
    missing = tuple(wallet for wallet in required if wallet in coverage["carteiras_ausentes"])
    if missing:
        return "carteiras ausentes: " + ", ".join(missing)
    return "sem datas com valores não nulos comparáveis"


def montar_placar_real(
    propria: Sequence[Mapping[str, Any]],
    colecoes: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Calcula os indicadores de cada coleção separadamente, no seu próprio período."""
    groups: dict[int, tuple[Mapping[str, Any], ...]] = {}
    if propria:
        own_ids = {row["group_id"] for row in propria}
        if len(own_ids) != 1:
            raise ValueError("a carteira própria deve conter um único group_id")
        own_id = next(iter(own_ids))
        groups[own_id] = tuple(propria)

    for collection in colecoes:
        group_id = collection["group_id"]
        rows = tuple(collection["linhas"])
        if not rows or any(row["group_id"] != group_id for row in rows):
            raise ValueError("coleção local incompatível com o group_id declarado")
        if group_id in groups:
            raise ValueError(f"group_id duplicado no placar: {group_id}")
        groups[group_id] = rows

    output = []
    for group_id, rows in sorted(groups.items()):
        prepared = preparar_placar(rows)
        formatted = formatar_indicadores_locais(prepared)
        coverage = next(
            item for item in formatted["cobertura"]
            if item["group_id"] == group_id
        )
        indicators: dict[Decimal, dict[str, Any]] = {}
        for fee in _TAXAS:
            variant = formatted["variantes"][fee]
            comparisons = {}
            for name, wallets in (
                ("selado_sobre_cdi", ("selado", "cdi")),
                ("cesta_raras_sobre_dolar", ("cesta_raras", "dolar")),
            ):
                existing = variant[name]
                if existing["total_comparavel"] == 0:
                    comparisons[name] = {
                        "vitorias": None,
                        "total_comparavel": None,
                        "motivo": _motivo_indicador(coverage, wallets),
                    }
                else:
                    comparisons[name] = {
                        "vitorias": existing["vitorias"],
                        "total_comparavel": existing["total_comparavel"],
                        "motivo": None,
                    }

            drawdowns = {}
            for wallet in _CARTEIRAS:
                row = next(
                    item
                    for item in prepared["perdas_maximas"][fee][wallet]["por_colecao"]
                    if item["group_id"] == group_id
                )
                missing = wallet in coverage["carteiras_ausentes"]
                drawdowns[wallet] = {
                    "perda_maxima": None if missing else row["perda_maxima"],
                    "motivo": (
                        f"carteira ausente: {wallet}"
                        if missing
                        else (
                            "sem valores não nulos"
                            if row["perda_maxima"] is None
                            else None
                        )
                    ),
                }
            indicators[fee] = {
                **comparisons,
                "perdas_maximas": drawdowns,
            }

        output.append(
            {
                "group_id": group_id,
                "propria": group_id == 23651,
                "periodo": periodo_da_colecao(rows),
                "cobertura": coverage,
                "indicadores": indicators,
            }
        )

    return {
        "colecoes": tuple(output),
        "aviso_periodos": _AVISO_PERIODOS,
        "disponibilidade": (
            None if output else "nenhuma coleção válida local disponível"
        ),
    }


def ler_bucket() -> None:
    raise PlacarError("leitura do bucket desabilitada; requer autorização expressa")


def publicar_bucket(linhas_contrato: Sequence[Mapping[str, Any]]) -> None:
    raise PlacarError("publicação no bucket desabilitada; requer autorização expressa")
