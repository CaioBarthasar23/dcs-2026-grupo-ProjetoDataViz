from __future__ import annotations

import io
import json
import math
from datetime import date
from pathlib import Path

import pytest


COLUNAS = {
    "data",
    "group_id",
    "carteira",
    "valor_brl",
    "retorno_acumulado",
    "taxa_venda",
}
CHAVES = (
    "gold_turma/carteira/group_id=100/carteiras.json",
    "gold_turma/carteira/group_id=200/carteiras.json",
)


def _modulo():
    from src import carteiras_turma

    return carteiras_turma


def _linha(
    *,
    dia="2026-12-01",
    group_id=100,
    carteira="selado",
    valor_brl=1000.0,
    retorno_acumulado=0.0,
    taxa_venda=0.0,
):
    return {
        "data": dia,
        "group_id": group_id,
        "carteira": carteira,
        "valor_brl": valor_brl,
        "retorno_acumulado": retorno_acumulado,
        "taxa_venda": taxa_venda,
    }


def _payload(linhas):
    return json.dumps(linhas, separators=(",", ":")).encode()


def _parquet_payload(linhas):
    import pyarrow as pa
    import pyarrow.parquet as pq

    buffer = io.BytesIO()
    pq.write_table(pa.Table.from_pylist(linhas), buffer)
    return buffer.getvalue()


def _parquet_vazio_payload():
    import pyarrow as pa
    import pyarrow.parquet as pq

    schema = pa.schema(
        [
            ("data", pa.date32()),
            ("group_id", pa.int32()),
            ("carteira", pa.string()),
            ("valor_brl", pa.float64()),
            ("retorno_acumulado", pa.float64()),
            ("taxa_venda", pa.float64()),
        ]
    )
    table = pa.Table.from_arrays(
        [pa.array([], type=field.type) for field in schema],
        schema=schema,
    )
    buffer = io.BytesIO()
    pq.write_table(table, buffer)
    return buffer.getvalue()


class _Body(io.BytesIO):
    pass


class FakeClient:
    def __init__(self, objects):
        self.objects = dict(objects)
        self.list_calls = []
        self.get_calls = []
        self.write_calls = []
        self._pages = []

    def list_objects_v2(self, **kwargs):
        self.list_calls.append(kwargs)
        if self._pages:
            return self._pages.pop(0)
        prefix = kwargs["Prefix"]
        return {
            "Contents": [
                {"Key": key}
                for key in sorted(self.objects)
                if key.startswith(prefix)
            ],
            "IsTruncated": False,
        }

    def get_object(self, *, Bucket, Key):
        self.get_calls.append((Bucket, Key))
        return {"Body": _Body(self.objects[Key])}

    def put_object(self, **kwargs):
        self.write_calls.append(("put_object", kwargs))
        raise RuntimeError("bucket writes forbidden in tests")

    def delete_object(self, **kwargs):
        self.write_calls.append(("delete_object", kwargs))
        raise RuntimeError("bucket writes forbidden in tests")

    def copy_object(self, **kwargs):
        self.write_calls.append(("copy_object", kwargs))
        raise RuntimeError("bucket writes forbidden in tests")


class FakeStorage:
    bucket = "tcg"

    def __init__(self, objects):
        self.client = FakeClient(objects)


def test_contrato_valido_preserva_seis_colunas_e_normaliza_data():
    linha = _linha()
    resultado = _modulo().validar_colecao([linha], group_id_caminho=100)

    assert resultado.valida
    assert set(resultado.linhas[0]) == COLUNAS
    assert resultado.linhas[0]["data"] == date(2026, 12, 1)
    assert resultado.linhas[0]["group_id"] == 100


def test_coluna_ausente_invalida_colecao_com_motivo():
    linha = _linha()
    del linha["taxa_venda"]
    resultado = _modulo().validar_colecao([linha], group_id_caminho=100)

    assert not resultado.valida
    assert "coluna ausente" in " ".join(resultado.motivos)


def test_coluna_extra_e_aceita_e_ignorada_na_saida_normalizada():
    linha = _linha()
    linha["excesso_cdi"] = "extra-value-must-not-leak"

    resultado = _modulo().validar_colecao([linha], group_id_caminho=100)

    assert resultado.valida
    assert set(resultado.linhas[0]) == COLUNAS
    assert "excesso_cdi" not in resultado.linhas[0]


def test_coluna_extra_e_listada_sem_copiar_seu_valor(tmp_path):
    chave = "gold_turma/carteira/group_id=100/carteiras.json"
    linha = _linha()
    linha["campo_extra"] = "extra-value-must-not-leak"
    destino = tmp_path / "data_local" / "turma" / "carteira"

    resultado = _modulo().ler_carteiras_turma(
        FakeStorage({chave: _payload([linha])}),
        destino,
    )

    detalhe = resultado["cobertura"][0]["arquivos_detalhe"][0]
    saida_valida = json.loads(
        (destino / "validas/group_id=100/carteiras.json").read_text()
    )
    assert resultado["cobertura"][0]["valida"]
    assert detalhe["colunas_extras_ignoradas"] == ["campo_extra"]
    assert set(saida_valida[0]) == COLUNAS
    assert "extra-value-must-not-leak" not in json.dumps(resultado)
    assert "extra-value-must-not-leak" not in json.dumps(saida_valida)


@pytest.mark.parametrize(
    ("campo", "valor"),
    [
        ("data", None),
        ("group_id", True),
        ("carteira", 123),
        ("taxa_venda", "0.15"),
        ("valor_brl", "1000"),
        ("retorno_acumulado", "0.1"),
    ],
)
def test_tipo_errado_invalida_campo_obrigatorio_ou_numerico(campo, valor):
    linha = _linha()
    linha[campo] = valor
    resultado = _modulo().validar_colecao([linha], group_id_caminho=100)

    assert not resultado.valida


def test_valor_brl_nulo_fica_nulo_e_nao_vira_zero():
    resultado = _modulo().validar_colecao(
        [_linha(valor_brl=None)],
        group_id_caminho=100,
    )

    assert resultado.valida
    assert resultado.linhas[0]["valor_brl"] is None


def test_retorno_acumulado_nulo_fica_nulo_e_nao_vira_zero():
    resultado = _modulo().validar_colecao(
        [_linha(retorno_acumulado=None)],
        group_id_caminho=100,
    )

    assert resultado.valida
    assert resultado.linhas[0]["retorno_acumulado"] is None


@pytest.mark.parametrize("valor", [math.inf, -math.inf, math.nan])
def test_valor_nao_finito_invalida_colecao(valor):
    resultado = _modulo().validar_colecao(
        [_linha(valor_brl=valor)],
        group_id_caminho=100,
    )

    assert not resultado.valida
    assert any("finito" in motivo for motivo in resultado.motivos)


def test_data_invalida_invalida_colecao():
    resultado = _modulo().validar_colecao(
        [_linha(dia="2026-02-30")],
        group_id_caminho=100,
    )

    assert not resultado.valida
    assert any("data" in motivo for motivo in resultado.motivos)


def test_duplicata_por_chave_contratual_invalida_colecao():
    linha = _linha()
    resultado = _modulo().validar_colecao(
        [linha, dict(linha)],
        group_id_caminho=100,
    )

    assert not resultado.valida
    assert any("duplicada" in motivo for motivo in resultado.motivos)


def test_group_id_divergente_do_caminho_invalida_colecao():
    resultado = _modulo().validar_colecao(
        [_linha(group_id=200)],
        group_id_caminho=100,
    )

    assert not resultado.valida
    assert any("group_id" in motivo for motivo in resultado.motivos)


def test_carteira_desconhecida_invalida_colecao():
    resultado = _modulo().validar_colecao(
        [_linha(carteira="carteira_inventada")],
        group_id_caminho=100,
    )

    assert not resultado.valida
    assert any("carteira" in motivo for motivo in resultado.motivos)


def test_taxa_venda_fora_de_zero_a_um_invalida_colecao():
    resultado = _modulo().validar_colecao(
        [_linha(taxa_venda=1.01)],
        group_id_caminho=100,
    )

    assert not resultado.valida
    assert any("taxa_venda" in motivo for motivo in resultado.motivos)


def test_colecao_invalida_nao_interrompe_colecao_valida(tmp_path):
    store = FakeStorage(
        {
            CHAVES[0]: _payload([_linha(group_id=100, valor_brl="1000")]),
            CHAVES[1]: _payload([_linha(group_id=200, carteira="cdi")]),
        }
    )
    resultado = _modulo().ler_carteiras_turma(store, tmp_path / "data_local/turma/carteira")

    cobertura = {row["group_id"]: row for row in resultado["cobertura"]}
    assert cobertura[100]["valida"] is False
    assert cobertura[200]["valida"] is True
    assert cobertura[200]["linhas"] == 1
    assert not list((tmp_path / "data_local/turma/carteira/validas").glob("group_id=100/*"))


def test_colecao_com_uma_linha_invalida_nao_publica_linhas_parciais(tmp_path):
    storage = FakeStorage(
        {
            CHAVES[0]: _payload(
                [
                    _linha(group_id=100),
                    _linha(group_id=100, dia="2026-12-02", taxa_venda=2),
                ]
            )
        }
    )
    destino = tmp_path / "data_local/turma/carteira"

    resultado = _modulo().ler_carteiras_turma(storage, destino)

    assert resultado["cobertura"][0]["valida"] is False
    assert not list((destino / "validas").rglob("*"))
    assert (destino / "bruto" / "group_id=100" / "carteiras.json").is_file()


def test_listagem_nao_baixa_conteudo_e_respeita_prefixo_e_paginacao():
    storage = FakeStorage({})
    storage.client._pages = [
        {
            "Contents": [{"Key": CHAVES[0]}],
            "IsTruncated": True,
            "NextContinuationToken": "next-page",
        },
        {
            "Contents": [{"Key": CHAVES[1]}],
            "IsTruncated": False,
        },
    ]

    resultado = _modulo().listar_carteiras_turma(storage)

    assert resultado.chaves == CHAVES
    assert len(storage.client.list_calls) == 2
    assert storage.client.list_calls[0]["Prefix"] == "gold_turma/carteira/"
    assert storage.client.list_calls[1]["ContinuationToken"] == "next-page"
    assert storage.client.get_calls == []


def test_cli_identifica_listagem_vazia_sem_classifica_la_como_erro(
    monkeypatch, capsys
):
    from src import collector

    monkeypatch.setattr(collector, "get_s3", lambda: FakeStorage({}))

    assert _modulo().main(["listar"]) == 0
    saida = json.loads(capsys.readouterr().out)

    assert saida["status"] == "listagem_vazia"
    assert saida["bucket"] == "tcg"
    assert saida["prefixo"] == "gold_turma/carteira/"
    assert saida["arquivos"] == 0


def test_cli_expõe_status_de_permissao_sem_mensagem_de_credenciais(
    monkeypatch, capsys
):
    from botocore.exceptions import ClientError
    from src import collector

    class ClienteComAcessoNegado(FakeClient):
        def list_objects_v2(self, **kwargs):
            raise ClientError(
                {
                    "Error": {"Code": "AccessDenied", "Message": "acesso negado"},
                    "ResponseMetadata": {"HTTPStatusCode": 403},
                },
                "ListObjectsV2",
            )

    storage = FakeStorage({})
    storage.client = ClienteComAcessoNegado({})
    monkeypatch.setattr(collector, "get_s3", lambda: storage)

    assert _modulo().main(["listar"]) == 2
    saida = json.loads(capsys.readouterr().out)

    assert saida["status"] == "erro_acesso"
    assert saida["bucket"] == "tcg"
    assert saida["codigo_erro"] == "AccessDenied"
    assert saida["http_status"] == 403
    assert "credencial" not in json.dumps(saida).lower()


def test_fake_recusa_escrita_e_leitor_nao_tenta_escrever_bucket(tmp_path):
    storage = FakeStorage({CHAVES[0]: _payload([_linha()])})

    with pytest.raises(RuntimeError, match="bucket writes forbidden"):
        storage.client.put_object(Bucket="tcg", Key=CHAVES[0], Body=b"")

    _modulo().ler_carteiras_turma(
        storage,
        tmp_path / "data_local/turma/carteira",
    )

    assert storage.client.write_calls == [("put_object", {
        "Bucket": "tcg",
        "Key": CHAVES[0],
        "Body": b"",
    })]
    assert all(call[1] != CHAVES[0] for call in storage.client.write_calls[1:])


def test_leitura_salva_bytes_originais_e_validas_somente_no_destino_local(tmp_path):
    payload = _payload([_linha(valor_brl=1000.0)])
    storage = FakeStorage({CHAVES[0]: payload})
    destino = tmp_path / "data_local" / "turma" / "carteira"

    resultado = _modulo().ler_carteiras_turma(storage, destino)

    bruto = destino / "bruto" / "group_id=100" / "carteiras.json"
    validas = destino / "validas" / "group_id=100" / "carteiras.json"
    assert bruto.read_bytes() == payload
    assert json.loads(validas.read_text())[0]["valor_brl"] == 1000.0
    assert resultado["arquivos_gravados_locais"] == 2
    assert set(tmp_path.rglob("carteiras.json")) == {bruto, validas}


def test_relatorio_nao_expoe_valores_das_carteiras(tmp_path):
    storage = FakeStorage(
        {CHAVES[0]: _payload([_linha(valor_brl=987654.321, retorno_acumulado=0.123456)])}
    )
    resultado = _modulo().ler_carteiras_turma(
        storage,
        tmp_path / "data_local/turma/carteira",
    )
    relatorio = json.dumps(resultado["cobertura"], sort_keys=True)

    assert "987654.321" not in relatorio
    assert "0.123456" not in relatorio
    assert set(resultado["cobertura"][0]["colunas_contrato"]) == COLUNAS


def test_funcoes_sao_deterministas_e_nao_alteram_entradas(tmp_path):
    rows = [_linha()]
    original_rows = json.loads(json.dumps(rows))
    first = _modulo().validar_colecao(rows, group_id_caminho=100)
    second = _modulo().validar_colecao(rows, group_id_caminho=100)
    assert rows == original_rows
    assert first == second

    objects = {CHAVES[0]: _payload(rows)}
    storage_a = FakeStorage(objects)
    storage_b = FakeStorage(objects)
    out_a = _modulo().ler_carteiras_turma(storage_a, tmp_path / "a")
    out_b = _modulo().ler_carteiras_turma(storage_b, tmp_path / "b")

    assert out_a == out_b
    assert objects[CHAVES[0]] == _payload(original_rows)


def test_chave_fora_do_prefixo_e_recusada_antes_de_download(tmp_path):
    storage = FakeStorage({})
    storage.client._pages = [
        {
            "Contents": [
                {"Key": "tcg/gold_turma/nao_carteira/group_id=100/carteiras.json"}
            ],
            "IsTruncated": False,
        }
    ]

    with pytest.raises(_modulo().CarteirasTurmaError, match="fora do prefixo"):
        _modulo().listar_carteiras_turma(storage)

    assert storage.client.get_calls == []


def test_extensao_nao_suportada_invalida_apenas_sua_colecao(tmp_path):
    storage = FakeStorage(
        {
            "gold_turma/carteira/group_id=100/carteiras.bin": b"opaque",
            CHAVES[1]: _payload([_linha(group_id=200)]),
        }
    )

    resultado = _modulo().ler_carteiras_turma(
        storage,
        tmp_path / "data_local/turma/carteira",
    )
    cobertura = {row["group_id"]: row for row in resultado["cobertura"]}

    assert not cobertura[100]["valida"]
    assert any("formato" in motivo for motivo in cobertura[100]["motivos"])
    assert cobertura[200]["valida"]


def test_23473_inspeciona_os_dois_parquets_separadamente_e_nao_os_publica(
    tmp_path,
):
    chave_a = "gold_turma/carteira/group_id=23473/carteira-2026-12-02.parquet"
    chave_b = "gold_turma/carteira/group_id=23473/carteira.parquet"
    storage = FakeStorage(
        {
            chave_a: _parquet_payload(
                [
                    _linha(
                        group_id=23473,
                        dia=date(2026, 12, 1),
                        carteira="selado",
                    )
                ]
            ),
            chave_b: _parquet_payload(
                [
                    _linha(
                        group_id=23473,
                        dia=date(2026, 12, 2),
                        carteira="cdi",
                    )
                ]
            ),
        }
    )
    destino = tmp_path / "data_local" / "turma" / "carteira"

    resultado = _modulo().ler_carteiras_turma(storage, destino)

    colecao = resultado["cobertura"][0]
    arquivos = {arquivo["chave"]: arquivo for arquivo in colecao["arquivos_detalhe"]}
    assert colecao["group_id"] == 23473
    assert colecao["valida"] is False
    assert colecao["linhas"] is None
    assert colecao["data_inicio"] is None
    assert colecao["data_fim"] is None
    assert colecao["carteiras_presentes"] == []
    assert any("ambígua" in motivo for motivo in colecao["motivos"])
    assert set(arquivos) == {chave_a, chave_b}
    assert arquivos[chave_a]["linhas"] == 1
    assert arquivos[chave_a]["data_inicio"] == "2026-12-01"
    assert arquivos[chave_a]["data_fim"] == "2026-12-01"
    assert arquivos[chave_a]["carteiras_presentes"] == ["selado"]
    assert arquivos[chave_b]["linhas"] == 1
    assert arquivos[chave_b]["data_inicio"] == "2026-12-02"
    assert arquivos[chave_b]["data_fim"] == "2026-12-02"
    assert arquivos[chave_b]["carteiras_presentes"] == ["cdi"]
    assert arquivos[chave_a]["valida"] is True
    assert arquivos[chave_b]["valida"] is True
    assert arquivos[chave_a]["colunas_encontradas"] == list(_modulo().COLUNAS_CONTRATO)
    assert not list((destino / "validas").rglob("*"))
    assert storage.client.get_calls == [("tcg", chave_a), ("tcg", chave_b)]


def test_arquivo_vazio_mais_um_nao_vazio_valido_ignora_o_vazio(tmp_path):
    chave_vazio = "gold_turma/carteira/group_id=23473/carteira-2026-12-02.parquet"
    chave_dados = "gold_turma/carteira/group_id=23473/carteira.parquet"
    storage = FakeStorage(
        {
            chave_vazio: _parquet_vazio_payload(),
            chave_dados: _parquet_payload(
                [
                    _linha(
                        group_id=23473,
                        dia=date(2026, 12, 2),
                        carteira="cdi",
                    )
                ]
            ),
        }
    )
    destino = tmp_path / "data_local" / "turma" / "carteira"

    resultado = _modulo().ler_carteiras_turma(storage, destino)

    colecao = resultado["cobertura"][0]
    detalhes = {item["chave"]: item for item in colecao["arquivos_detalhe"]}
    assert "hipótese, validação pendente" in resultado["hipoteses"]["arquivo_vazio"]
    assert colecao["valida"] is True
    assert colecao["linhas"] == 1
    assert detalhes[chave_vazio]["linhas"] == 0
    assert detalhes[chave_vazio]["motivos"] == ["arquivo vazio ignorado"]
    assert detalhes[chave_vazio]["ignorado"] is True
    assert detalhes[chave_dados]["valida"] is True
    assert len(
        json.loads(
            (destino / "validas/group_id=23473/carteiras.json").read_text()
        )
    ) == 1


def test_somente_arquivos_vazios_invalida_a_colecao(tmp_path):
    chave = "gold_turma/carteira/group_id=100/carteiras.parquet"
    destino = tmp_path / "data_local" / "turma" / "carteira"

    resultado = _modulo().ler_carteiras_turma(
        FakeStorage({chave: _parquet_vazio_payload()}),
        destino,
    )

    colecao = resultado["cobertura"][0]
    assert colecao["valida"] is False
    assert colecao["linhas"] == 0
    assert "coleção sem linhas" in colecao["motivos"]
    assert colecao["arquivos_detalhe"][0]["motivos"] == [
        "arquivo vazio ignorado"
    ]
    assert not list((destino / "validas").rglob("*"))


def test_parquet_com_tipo_divergente_fica_fora_de_validas_e_reporta_esquema(
    tmp_path,
):
    chave = "gold_turma/carteira/group_id=100/carteiras.parquet"
    linha = _linha()
    linha["valor_brl"] = "1000.0"
    storage = FakeStorage({chave: _parquet_payload([linha])})
    destino = tmp_path / "data_local" / "turma" / "carteira"

    resultado = _modulo().ler_carteiras_turma(storage, destino)

    colecao = resultado["cobertura"][0]
    arquivo = colecao["arquivos_detalhe"][0]
    assert not colecao["valida"]
    assert arquivo["tipos_encontrados"]["valor_brl"] == "string"
    assert "valor_brl" in arquivo["tipos_esperados"]
    assert any("tipo" in motivo for motivo in arquivo["motivos"])
    assert not list((destino / "validas").rglob("*"))


def test_arquivo_local_nao_pode_sair_das_subpastas_de_saida(tmp_path):
    storage = FakeStorage({CHAVES[0]: _payload([_linha()])})
    destino = tmp_path / "data_local" / "turma" / "carteira"

    _modulo().ler_carteiras_turma(storage, destino)

    assert all(
        path.is_relative_to(destino)
        for path in tmp_path.rglob("*")
        if path.is_file()
    )
