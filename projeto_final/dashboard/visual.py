"""T-41: fonte única dos tokens visuais do dashboard.

Paleta: Manual de Identidade Visual do Mackenzie, versão 3, entregue pelo aluno.
Vermelho institucional #EB0029 (p.94; PANTONE 185 C; RGB 235-0-41).
Branco #FFFFFF e preto #000000 (versões positiva e negativa, p.95).
Cinzas: preto a N% sobre branco (p.96), N de 10 a 100 em passos de 10,
com canal = round(255 * (1 - N/100)). Nenhuma outra cor é usada.

Tipografia: Roboto, com sans-serif como alternativa. Sem asset e sem rede em
tempo de execução: onde a Roboto não estiver instalada, o navegador usa a
alternativa sans-serif (hipótese de apresentação, validação pendente).
"""
from __future__ import annotations

import math
from datetime import date, datetime
from typing import Any, Iterable, Mapping, Sequence

VERMELHO = "#EB0029"
BRANCO = "#FFFFFF"
PRETO = "#000000"
ROTULO_ORIGEM_TAXA = "origem: professor, mentoria de 05/12/2026"


def _cinza(percentual: int) -> str:
    canal = round(255 * (1 - percentual / 100))
    return f"#{canal:02X}{canal:02X}{canal:02X}"


CINZA_10 = _cinza(10)
CINZA_20 = _cinza(20)
CINZA_30 = _cinza(30)
CINZA_40 = _cinza(40)
CINZA_50 = _cinza(50)
CINZA_60 = _cinza(60)
CINZA_70 = _cinza(70)
CINZA_80 = _cinza(80)
CINZA_90 = _cinza(90)
CINZA_100 = _cinza(100)

FUNDO = BRANCO
TEXTO = PRETO
TEXTO_SECUNDARIO = CINZA_60
DESTAQUE = VERMELHO
FONTE = "Roboto, sans-serif"
# Formato de exibição de coluna de data no Streamlit (moment.js), sem mudar o
# tipo do dado na tabela.
FORMATO_COLUNA_DATA = "DD/MM/YYYY"

# Séries distinguíveis também por traço; o rótulo direto fica no fim do gráfico.
CORES_SERIES = (VERMELHO, PRETO, CINZA_70, CINZA_60, CINZA_50)
TRACOS_SERIES = ((1, 0), (7, 3), (2, 2), (8, 3, 2, 3), (4, 3))


def _canais(cor: str) -> tuple[int, int, int]:
    if not isinstance(cor, str) or len(cor) != 7 or not cor.startswith("#"):
        raise ValueError(f"cor hexadecimal inválida: {cor!r}")
    try:
        return int(cor[1:3], 16), int(cor[3:5], 16), int(cor[5:7], 16)
    except ValueError as erro:
        raise ValueError(f"cor hexadecimal inválida: {cor!r}") from erro


def luminancia_relativa(cor: str) -> float:
    """Luminância relativa WCAG 2.x de uma cor hexadecimal."""
    canais = []
    for canal in _canais(cor):
        proporcao = canal / 255
        canais.append(
            proporcao / 12.92
            if proporcao <= 0.03928
            else ((proporcao + 0.055) / 1.055) ** 2.4
        )
    return 0.2126 * canais[0] + 0.7152 * canais[1] + 0.0722 * canais[2]


def razao_contraste(cor_a: str, cor_b: str) -> float:
    """Razão de contraste WCAG entre duas cores hexadecimais."""
    brilho_a = luminancia_relativa(cor_a)
    brilho_b = luminancia_relativa(cor_b)
    claro, escuro = max(brilho_a, brilho_b), min(brilho_a, brilho_b)
    return (claro + 0.05) / (escuro + 0.05)


def _vazio(valor: Any) -> bool:
    if valor is None:
        return True
    if isinstance(valor, float) and math.isnan(valor):
        return True
    return False


def _brasileiro(numero: float, casas: int = 2) -> str:
    return (
        f"{numero:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    )


def formatar_numero(valor: Any, casas: int = 2) -> str:
    """Número no formato brasileiro; ausente vira travessão, nunca zero."""
    if _vazio(valor):
        return "—"
    return _brasileiro(float(valor), casas)


def formatar_moeda(valor: Any, moeda: str) -> str:
    """Valor monetário no formato brasileiro (R$ ou US$), com sinal à frente."""
    if _vazio(valor):
        return "—"
    numero = _brasileiro(float(valor))
    if numero.startswith("-"):
        return f"-{moeda} {numero[1:]}"
    return f"{moeda} {numero}"


def formatar_percentual(valor: Any) -> str:
    """Fração (0,15) no formato brasileiro (15,00%)."""
    if _vazio(valor):
        return "—"
    return f"{_brasileiro(float(valor) * 100)}%"


def formatar_pontos(delta: Any) -> str:
    """Variação em pontos de índice, com sinal explícito."""
    if _vazio(delta):
        return "—"
    numero = float(delta)
    if abs(numero) < 1e-12:
        return "0,00 pontos"
    return f"{_brasileiro(numero)} pontos" if numero < 0 else (
        f"+{_brasileiro(numero)} pontos"
    )


def formatar_data(valor: Any) -> str:
    """Data em dd/mm/aaaa; aceita date, datetime ou texto ISO."""
    if _vazio(valor):
        return "—"
    if isinstance(valor, datetime):
        return valor.strftime("%d/%m/%Y")
    if isinstance(valor, date):
        return valor.strftime("%d/%m/%Y")
    texto = str(valor)
    try:
        return datetime.fromisoformat(texto[:10]).strftime("%d/%m/%Y")
    except ValueError:
        return texto


def celula(valor: Any) -> str:
    """Conteúdo de célula de tabela: ausente vira travessão, nunca None/nan."""
    if _vazio(valor):
        return "—"
    return str(valor)


def normalizar_tabela(
    linhas: Iterable[Mapping[str, Any]],
    colunas_em_branco: Sequence[str] = (),
) -> list[dict[str, Any]]:
    """Copia linhas de tabela trocando células ausentes por travessão."""
    em_branco = set(colunas_em_branco)
    saida = []
    for linha in linhas:
        nova = {}
        for chave, valor in linha.items():
            if _vazio(valor):
                nova[chave] = "" if chave in em_branco else "—"
            else:
                nova[chave] = valor
        saida.append(nova)
    return saida
