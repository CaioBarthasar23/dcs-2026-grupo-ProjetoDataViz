"""Leitura somente leitura das carteiras compartilhadas da turma."""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import re
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path, PurePosixPath
from typing import Any, Mapping, Sequence


PREFIXO_TURMA = "gold_turma/carteira/"
DESTINO_LOCAL = Path("data_local/turma/carteira")
CARTEIRAS_CONHECIDAS = frozenset(
    ("selado", "cesta_raras", "propria", "dolar", "cdi")
)
COLUNAS_CONTRATO = (
    "data",
    "group_id",
    "carteira",
    "valor_brl",
    "retorno_acumulado",
    "taxa_venda",
)
_COLUNAS = frozenset(COLUNAS_CONTRATO)
_TIPOS_CONTRATO = {
    "data": "DATE",
    "group_id": "INTEGER",
    "carteira": "VARCHAR",
    "valor_brl": "DOUBLE",
    "retorno_acumulado": "DOUBLE",
    "taxa_venda": "DOUBLE",
}
_EXTENSOES_SUPORTADAS = frozenset((".json", ".jsonl", ".csv", ".parquet"))
_GROUP_ID_SEGMENTO = re.compile(r"group_id=(\d+)\Z")


class CarteirasTurmaError(RuntimeError):
    """Falha ao listar ou ler o prefixo de carteiras compartilhadas."""


@dataclass(frozen=True)
class ResultadoValidacao:
    valida: bool
    linhas: tuple[dict[str, Any], ...]
    motivos: tuple[str, ...]


@dataclass(frozen=True)
class ResultadoListagem:
    chaves: tuple[str, ...]
    por_colecao: tuple[dict[str, Any], ...]


def _data_iso(valor: Any) -> date:
    if isinstance(valor, date) and not isinstance(valor, datetime):
        return valor
    if not isinstance(valor, str):
        raise ValueError("data: tipo inválido")
    try:
        parsed = date.fromisoformat(valor)
    except ValueError as erro:
        raise ValueError("data: inválida") from erro
    if parsed.isoformat() != valor:
        raise ValueError("data: formato inválido")
    return parsed


def _numero_finito(valor: Any, campo: str) -> float:
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{campo}: tipo inválido")
    numero = float(valor)
    if not math.isfinite(numero):
        raise ValueError(f"{campo}: deve ser finito")
    return numero


def validar_colecao(
    linhas: Sequence[Mapping[str, Any]],
    *,
    group_id_caminho: int | None,
) -> ResultadoValidacao:
    """Valida atomicamente uma coleção e preserva nulos permitidos."""
    motivos: list[str] = []
    normalizadas: list[dict[str, Any]] = []
    vistos: set[tuple[int, str, float, date]] = set()

    if group_id_caminho is None:
        motivos.append("group_id ausente ou ambíguo no caminho")
    if not linhas:
        motivos.append("coleção sem linhas")

    for indice, linha in enumerate(linhas, start=1):
        if not isinstance(linha, Mapping):
            motivos.append(f"linha {indice}: tipo inválido")
            continue

        colunas = set(linha)
        ausentes = _COLUNAS - colunas
        if ausentes:
            motivos.append(
                f"linha {indice}: coluna ausente ({', '.join(sorted(ausentes))})"
            )
        if ausentes:
            continue

        try:
            dia = _data_iso(linha["data"])
            group_id = linha["group_id"]
            if isinstance(group_id, bool) or not isinstance(group_id, int):
                raise ValueError("group_id: tipo inválido")
            if group_id_caminho is not None and group_id != group_id_caminho:
                raise ValueError("group_id diferente do caminho")

            carteira = linha["carteira"]
            if not isinstance(carteira, str):
                raise ValueError("carteira: tipo inválido")
            if carteira not in CARTEIRAS_CONHECIDAS:
                raise ValueError("carteira desconhecida")

            valor_brl = (
                None
                if linha["valor_brl"] is None
                else _numero_finito(linha["valor_brl"], "valor_brl")
            )
            retorno = (
                None
                if linha["retorno_acumulado"] is None
                else _numero_finito(linha["retorno_acumulado"], "retorno_acumulado")
            )
            taxa = _numero_finito(linha["taxa_venda"], "taxa_venda")
            if not 0 <= taxa <= 1:
                raise ValueError("taxa_venda fora do intervalo [0, 1]")

            chave = (group_id, carteira, taxa, dia)
            if chave in vistos:
                raise ValueError("linha duplicada")
            vistos.add(chave)
            normalizadas.append(
                {
                    "data": dia,
                    "group_id": group_id,
                    "carteira": carteira,
                    "valor_brl": valor_brl,
                    "retorno_acumulado": retorno,
                    "taxa_venda": taxa,
                }
            )
        except ValueError as erro:
            motivos.append(f"linha {indice}: {erro}")

    if motivos:
        return ResultadoValidacao(False, (), tuple(dict.fromkeys(motivos)))
    return ResultadoValidacao(True, tuple(normalizadas), ())


def _group_id_da_chave(chave: str) -> int | None:
    encontrados = [
        match.group(1)
        for segmento in PurePosixPath(chave).parts
        if (match := _GROUP_ID_SEGMENTO.fullmatch(segmento))
    ]
    if len(encontrados) != 1:
        return None
    return int(encontrados[0])


def _relativo_da_chave(chave: str) -> PurePosixPath:
    if not chave.startswith(PREFIXO_TURMA):
        raise ValueError("chave fora do prefixo autorizado")
    relativo = PurePosixPath(chave[len(PREFIXO_TURMA) :])
    if (
        relativo.is_absolute()
        or not relativo.parts
        or any(parte in ("", ".", "..") for parte in relativo.parts)
    ):
        raise ValueError("caminho de objeto inválido")
    return relativo


def listar_chaves(storage: Any) -> tuple[str, ...]:
    """Lista chaves no prefixo exato sem baixar nenhum corpo."""
    chaves: list[str] = []
    continuacao: str | None = None
    while True:
        parametros = {"Bucket": storage.bucket, "Prefix": PREFIXO_TURMA}
        if continuacao is not None:
            parametros["ContinuationToken"] = continuacao
        resposta = storage.client.list_objects_v2(**parametros)
        for objeto in resposta.get("Contents", []):
            chave = objeto["Key"]
            if not chave.startswith(PREFIXO_TURMA):
                raise CarteirasTurmaError("listagem retornou chave fora do prefixo")
            chaves.append(chave)
        if not resposta.get("IsTruncated"):
            break
        continuacao = resposta["NextContinuationToken"]
    return tuple(sorted(chaves))


def _resumo_listagem(chaves: Sequence[str]) -> tuple[dict[str, Any], ...]:
    grupos: dict[int | None, list[str]] = {}
    for chave in chaves:
        grupos.setdefault(_group_id_da_chave(chave), []).append(chave)
    return tuple(
        {
            "group_id": group_id,
            "arquivos": len(keys),
            "extensoes": dict(
                sorted(
                    {
                        PurePosixPath(key).suffix.lower() or "(sem extensão)": sum(
                            PurePosixPath(other).suffix.lower()
                            == PurePosixPath(key).suffix.lower()
                            for other in keys
                        )
                        for key in keys
                    }.items()
                )
            ),
        }
        for group_id, keys in sorted(
            grupos.items(), key=lambda item: (-1 if item[0] is None else item[0])
        )
    )


def listar_carteiras_turma(storage: Any) -> ResultadoListagem:
    chaves = listar_chaves(storage)
    return ResultadoListagem(chaves, _resumo_listagem(chaves))


def _ler_linhas(payload: bytes, extensao: str) -> list[dict[str, Any]]:
    if extensao == ".json":
        dados = json.loads(payload)
        if not isinstance(dados, list) or not all(
            isinstance(row, dict) for row in dados
        ):
            raise ValueError("formato JSON não é uma lista de linhas")
        return dados
    if extensao == ".jsonl":
        rows = []
        for numero, linha in enumerate(payload.decode("utf-8").splitlines(), start=1):
            if not linha.strip():
                continue
            valor = json.loads(linha)
            if not isinstance(valor, dict):
                raise ValueError(f"linha JSONL {numero}: objeto esperado")
            rows.append(valor)
        return rows
    if extensao == ".csv":
        rows = []
        reader = csv.DictReader(io.StringIO(payload.decode("utf-8"), newline=""))
        for raw in reader:
            linha: dict[str, Any] = dict(raw)
            if linha.get("group_id") not in (None, ""):
                linha["group_id"] = int(linha["group_id"])
            for campo in ("valor_brl", "retorno_acumulado", "taxa_venda"):
                valor = linha.get(campo)
                if valor == "" and campo in ("valor_brl", "retorno_acumulado"):
                    linha[campo] = None
                elif valor not in (None, ""):
                    linha[campo] = float(valor)
            rows.append(linha)
        return rows
    if extensao == ".parquet":
        try:
            import pyarrow.parquet as pq
        except ImportError as erro:
            raise ValueError("formato parquet indisponível neste ambiente") from erro
        return pq.read_table(io.BytesIO(payload)).to_pylist()
    raise ValueError("formato de arquivo não suportado")


def _iso_para_json(linhas: Sequence[Mapping[str, Any]]) -> bytes:
    serializaveis = [
        {
            campo: valor.isoformat() if isinstance(valor, date) else valor
            for campo, valor in linha.items()
        }
        for linha in linhas
    ]
    return json.dumps(
        serializaveis,
        ensure_ascii=False,
        allow_nan=False,
        separators=(",", ":"),
    ).encode("utf-8")


def _gravar_local(destino: Path, subdir: str, chave: str, payload: bytes) -> Path:
    relativo = _relativo_da_chave(chave)
    caminho = destino / subdir / Path(*relativo.parts)
    raiz_resolvida = destino.resolve()
    caminho_resolvido = caminho.resolve()
    if not caminho_resolvido.is_relative_to(raiz_resolvida):
        raise ValueError("caminho de gravação local fora do destino autorizado")
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_bytes(payload)
    return caminho


def _extensao_suportada(chave: str) -> bool:
    return PurePosixPath(chave).suffix.lower() in _EXTENSOES_SUPORTADAS


def _inspecionar_arquivo(
    payload: bytes,
    extensao: str,
) -> tuple[list[dict[str, Any]], list[str], dict[str, str]]:
    if extensao == ".parquet":
        import pyarrow.parquet as pq

        tabela = pq.read_table(io.BytesIO(payload))
        return (
            tabela.to_pylist(),
            list(tabela.column_names),
            {campo.name: str(campo.type) for campo in tabela.schema},
        )

    linhas = _ler_linhas(payload, extensao)
    colunas = list(linhas[0]) if linhas else []
    tipos: dict[str, str] = {}
    for coluna in colunas:
        tipos[coluna] = ", ".join(
            sorted(
                {
                    type(linha[coluna]).__name__
                    for linha in linhas
                    if linha.get(coluna) is not None
                }
            )
        ) or "NoneType"
    return linhas, colunas, tipos


def _motivos_esquema_parquet(
    colunas: Sequence[str],
    tipos: Mapping[str, str],
) -> list[str]:
    motivos = []
    ausentes = _COLUNAS - set(colunas)
    if ausentes:
        motivos.append(f"colunas ausentes: {', '.join(sorted(ausentes))}")

    for campo, esperado in _TIPOS_CONTRATO.items():
        tipo = tipos.get(campo)
        if tipo is None:
            continue
        compativel = {
            "DATE": tipo.startswith("date"),
            "INTEGER": tipo.startswith(("int", "uint")),
            "VARCHAR": tipo in ("string", "large_string"),
            "DOUBLE": tipo == "double",
        }[esperado]
        if not compativel:
            motivos.append(
                f"tipo incompatível em {campo}: esperado {esperado}, encontrado {tipo}"
            )
    return motivos


def ler_carteiras_turma(
    storage: Any,
    destino: str | Path = DESTINO_LOCAL,
) -> dict[str, Any]:
    """Lê objetos do prefixo, preserva bruto e materializa só coleções válidas."""
    destino = Path(destino)
    chaves = listar_chaves(storage)
    agrupadas: dict[int | None, list[str]] = {}
    for chave in chaves:
        _relativo_da_chave(chave)
        agrupadas.setdefault(_group_id_da_chave(chave), []).append(chave)

    cobertura: list[dict[str, Any]] = []
    arquivos_gravados = 0
    for group_id, arquivos in sorted(
        agrupadas.items(), key=lambda item: (-1 if item[0] is None else item[0])
    ):
        detalhes: list[dict[str, Any]] = []
        linhas_validas_por_arquivo: list[tuple[dict[str, Any], ...]] = []
        datas_colecao: set[date] = set()
        carteiras_colecao: set[str] = set()
        motivos_colecao: list[str] = []
        total_linhas = 0
        arquivos_nao_vazios = 0
        for chave in sorted(arquivos):
            resposta = storage.client.get_object(Bucket=storage.bucket, Key=chave)
            payload = resposta["Body"].read()
            _gravar_local(destino, "bruto", chave, payload)
            arquivos_gravados += 1
            if not _extensao_suportada(chave):
                motivo = "formato de arquivo não suportado"
                motivos_colecao.append(motivo)
                detalhes.append(
                    {
                        "chave": chave,
                        "colunas_esperadas": list(COLUNAS_CONTRATO),
                        "tipos_esperados": dict(_TIPOS_CONTRATO),
                        "colunas_encontradas": [],
                        "colunas_extras_ignoradas": [],
                        "tipos_encontrados": {},
                        "linhas": 0,
                        "data_inicio": None,
                        "data_fim": None,
                        "carteiras_presentes": [],
                        "ignorado": False,
                        "valida": False,
                        "motivos": [motivo],
                    }
                )
                continue
            try:
                linhas, colunas, tipos = _inspecionar_arquivo(
                    payload,
                    PurePosixPath(chave).suffix.lower(),
                )
                motivos_arquivo = (
                    _motivos_esquema_parquet(colunas, tipos)
                    if PurePosixPath(chave).suffix.lower() == ".parquet"
                    else []
                )
            except (
                ImportError,
                UnicodeDecodeError,
                json.JSONDecodeError,
                csv.Error,
                ValueError,
            ):
                linhas, colunas, tipos = [], [], {}
                motivos_arquivo = ["arquivo não pôde ser interpretado"]
            colunas_extras = sorted(set(colunas) - _COLUNAS)
            if not linhas and not motivos_arquivo:
                detalhes.append(
                    {
                        "chave": chave,
                        "colunas_esperadas": list(COLUNAS_CONTRATO),
                        "tipos_esperados": dict(_TIPOS_CONTRATO),
                        "colunas_encontradas": colunas,
                        "colunas_extras_ignoradas": colunas_extras,
                        "tipos_encontrados": tipos,
                        "linhas": 0,
                        "data_inicio": None,
                        "data_fim": None,
                        "carteiras_presentes": [],
                        "ignorado": True,
                        "valida": None,
                        "motivos": ["arquivo vazio ignorado"],
                    }
                )
                continue

            if linhas:
                arquivos_nao_vazios += 1
                resultado = validar_colecao(
                    linhas,
                    group_id_caminho=group_id,
                )
                motivos_arquivo.extend(resultado.motivos)
            else:
                resultado = ResultadoValidacao(
                    False,
                    (),
                    tuple(motivos_arquivo),
                )

            total_linhas += len(linhas)
            for linha in linhas:
                if isinstance(linha, Mapping):
                    dia = _data_para_relatorio(linha.get("data"))
                    if dia is not None:
                        datas_colecao.add(dia)
                    carteira = linha.get("carteira")
                    if isinstance(carteira, str) and carteira in CARTEIRAS_CONHECIDAS:
                        carteiras_colecao.add(carteira)

            arquivo_valido = not motivos_arquivo and resultado.valida
            if arquivo_valido:
                linhas_validas_por_arquivo.append(resultado.linhas)
            motivos_colecao.extend(motivos_arquivo)
            detalhes.append(
                {
                    "chave": chave,
                    "colunas_esperadas": list(COLUNAS_CONTRATO),
                    "tipos_esperados": dict(_TIPOS_CONTRATO),
                    "colunas_encontradas": colunas,
                    "colunas_extras_ignoradas": colunas_extras,
                    "tipos_encontrados": tipos,
                    "linhas": len(linhas),
                    "data_inicio": min(
                        (dia for linha in linhas if (dia := _data_para_relatorio(linha.get("data")))),
                        default=None,
                    ).isoformat()
                    if any(_data_para_relatorio(linha.get("data")) for linha in linhas)
                    else None,
                    "data_fim": max(
                        (dia for linha in linhas if (dia := _data_para_relatorio(linha.get("data")))),
                        default=None,
                    ).isoformat()
                    if any(_data_para_relatorio(linha.get("data")) for linha in linhas)
                    else None,
                    "carteiras_presentes": sorted(
                        {
                            linha["carteira"]
                            for linha in linhas
                            if isinstance(linha, Mapping)
                            and isinstance(linha.get("carteira"), str)
                            and linha.get("carteira") in CARTEIRAS_CONHECIDAS
                        }
                    ),
                    "valida": arquivo_valido,
                    "ignorado": False,
                    "motivos": list(dict.fromkeys(motivos_arquivo)),
                }
            )

        ambigua = arquivos_nao_vazios > 1
        if ambigua:
            motivos_colecao.append(
                "coleção ambígua: múltiplos arquivos não vazios"
            )
        if arquivos_nao_vazios == 0:
            motivos_colecao.append("coleção sem linhas")
        linhas_saida = (
            linhas_validas_por_arquivo[0]
            if arquivos_nao_vazios == 1 and len(linhas_validas_por_arquivo) == 1
            else ()
        )
        valida = (
            arquivos_nao_vazios == 1
            and not ambigua
            and not motivos_colecao
            and bool(linhas_saida)
        )
        if valida:
            caminho_saida = (
                destino
                / "validas"
                / f"group_id={group_id}"
                / "carteiras.json"
            )
            if not caminho_saida.resolve().is_relative_to(destino.resolve()):
                raise ValueError("caminho de gravação local fora do destino autorizado")
            caminho_saida.parent.mkdir(parents=True, exist_ok=True)
            caminho_saida.write_bytes(_iso_para_json(linhas_saida))
            arquivos_gravados += 1

        if ambigua:
            linhas_relatorio = None
            datas_relatorio: list[date] = []
            carteiras_relatorio: list[str] = []
        else:
            linhas_relatorio = total_linhas
            datas_relatorio = sorted(datas_colecao)
            carteiras_relatorio = sorted(carteiras_colecao)
        cobertura.append(
            {
                "group_id": group_id,
                "arquivos": len(arquivos),
                "linhas": linhas_relatorio,
                "colunas_contrato": list(COLUNAS_CONTRATO),
                "tipos_contrato": dict(_TIPOS_CONTRATO),
                "carteiras_presentes": carteiras_relatorio,
                "data_inicio": datas_relatorio[0].isoformat()
                if datas_relatorio
                else None,
                "data_fim": datas_relatorio[-1].isoformat()
                if datas_relatorio
                else None,
                "valida": valida,
                "motivos": list(dict.fromkeys(motivos_colecao)),
                "arquivos_detalhe": detalhes,
            }
        )

    return {
        "prefixo": PREFIXO_TURMA,
        "hipoteses": {
            "arquivo_vazio": (
                "hipótese, validação pendente: arquivos vazios são ignorados; "
                "zero arquivos não vazios invalida, um arquivo não vazio válido "
                "é aceito, e mais de um arquivo não vazio mantém a coleção ambígua"
            )
        },
        "arquivos_gravados_locais": arquivos_gravados,
        "cobertura": cobertura,
    }


def _data_para_relatorio(valor: Any) -> date | None:
    try:
        return _data_iso(valor)
    except ValueError:
        return None


def _serializar(objeto: Any) -> str:
    return json.dumps(objeto, ensure_ascii=False, sort_keys=True, indent=2)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    subparsers = ap.add_subparsers(dest="comando", required=True)
    subparsers.add_parser("listar", help="lista nomes sem baixar conteúdo")
    ler_parser = subparsers.add_parser("ler", help="lê e valida carteiras")
    ler_parser.add_argument("--destino", choices=("local",), required=True)
    args = ap.parse_args(argv)

    from botocore.exceptions import BotoCoreError, ClientError
    from src.collector import BUCKET, get_s3

    storage = get_s3()
    if args.comando == "listar":
        try:
            listagem = listar_carteiras_turma(storage)
        except ClientError as erro:
            resposta = erro.response
            print(
                _serializar(
                    {
                        "status": "erro_acesso",
                        "bucket": storage.bucket,
                        "prefixo": PREFIXO_TURMA,
                        "codigo_erro": resposta.get("Error", {}).get("Code"),
                        "http_status": resposta.get("ResponseMetadata", {}).get(
                            "HTTPStatusCode"
                        ),
                    }
                )
            )
            return 2
        except BotoCoreError as erro:
            print(
                _serializar(
                    {
                        "status": "erro_acesso",
                        "bucket": storage.bucket,
                        "prefixo": PREFIXO_TURMA,
                        "tipo_excecao": type(erro).__name__,
                    }
                )
            )
            return 2
        print(
            _serializar(
                {
                    "status": "ok" if listagem.chaves else "listagem_vazia",
                    "bucket": storage.bucket or BUCKET,
                    "prefixo": PREFIXO_TURMA,
                    "chaves": list(listagem.chaves),
                    "arquivos": len(listagem.chaves),
                    "por_colecao": list(listagem.por_colecao),
                }
            )
        )
        return 0

    resultado = ler_carteiras_turma(storage, DESTINO_LOCAL)
    print(_serializar(resultado))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
