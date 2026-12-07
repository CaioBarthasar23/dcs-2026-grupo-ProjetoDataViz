from __future__ import annotations

from datetime import date
from decimal import Decimal
from io import BytesIO
from pathlib import Path
from typing import Any

import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from botocore.exceptions import ClientError

from src import publicar_carteira


GROUP_ID = 23651
PREFIX = "gold_turma/carteira/"
KEY = f"{PREFIX}group_id={GROUP_ID}/carteira.parquet"
CARTEIRAS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
TAXAS = (Decimal("0"), Decimal("0.15"))
SCHEMA = pa.schema(
    [
        ("data", pa.date32()),
        ("group_id", pa.int32()),
        ("carteira", pa.string()),
        ("valor_brl", pa.float64()),
        ("retorno_acumulado", pa.float64()),
        ("taxa_venda", pa.float64()),
    ]
)


class FakeClient:
    def __init__(self, objects: dict[str, bytes] | None = None) -> None:
        self.objects = dict(objects or {})
        self.get_calls: list[dict[str, Any]] = []
        self.list_calls: list[dict[str, Any]] = []
        self.put_calls: list[dict[str, Any]] = []
        self.delete_calls: list[dict[str, Any]] = []

    def list_objects_v2(self, **kwargs: Any) -> dict[str, Any]:
        self.list_calls.append(kwargs)
        prefix = kwargs["Prefix"]
        keys = sorted(key for key in self.objects if key.startswith(prefix))
        return {
            "Contents": [{"Key": key} for key in keys],
            "IsTruncated": False,
        }

    def get_object(self, **kwargs: Any) -> dict[str, Any]:
        self.get_calls.append(kwargs)
        key = kwargs["Key"]
        if key not in self.objects:
            raise ClientError(
                {"Error": {"Code": "NoSuchKey", "Message": "missing"}},
                "GetObject",
            )
        return {"Body": BytesIO(self.objects[key])}

    def put_object(self, **kwargs: Any) -> None:
        self.put_calls.append(kwargs)
        self.objects[kwargs["Key"]] = kwargs["Body"]

    def delete_object(self, **kwargs: Any) -> None:
        self.delete_calls.append(kwargs)


class FakeStorage:
    bucket = "tcg"

    def __init__(self, objects: dict[str, bytes] | None = None) -> None:
        self.client = FakeClient(objects)


def _rows(
    *,
    day: date = date(2026, 12, 1),
    wallets: tuple[str, ...] = CARTEIRAS,
    rates: tuple[Decimal, ...] = TAXAS,
) -> list[dict[str, Any]]:
    return [
        {
            "data": day,
            "group_id": GROUP_ID,
            "carteira": wallet,
            "valor_brl": Decimal("1000.25"),
            "retorno_acumulado": Decimal("0.00025"),
            "taxa_venda": rate,
        }
        for wallet in wallets
        for rate in rates
    ]


def _payload(rows: list[dict[str, Any]] | None = None) -> bytes:
    table = publicar_carteira.montar_tabela_contrato(rows or _rows())
    output = BytesIO()
    pq.write_table(table, output, compression="NONE", use_dictionary=False)
    return output.getvalue()


def _read_payload(payload: bytes) -> pa.Table:
    return pq.read_table(BytesIO(payload))


def test_parquet_tem_exatamente_seis_colunas_tipos_ordem_e_ordenacao():
    rows = _rows(day=date(2026, 12, 2)) + _rows(day=date(2026, 12, 1))
    table = publicar_carteira.montar_tabela_contrato(rows)

    assert table.schema == SCHEMA
    assert table.column_names == list(SCHEMA.names)
    actual = table.to_pylist()
    assert actual == sorted(
        actual,
        key=lambda row: (row["data"], row["carteira"], row["taxa_venda"]),
    )


def test_parquet_gerado_passar_na_validacao_da_t42():
    resultado = publicar_carteira.validar_antes_de_publicar(_payload())

    assert resultado.valida
    assert all(row["group_id"] == GROUP_ID for row in resultado.linhas)


def test_coluna_extra_e_recusada_antes_de_qualquer_operacao_de_storage():
    rows = [row | {"excesso_cdi": 0.2} for row in _rows()]
    storage = FakeStorage()

    with pytest.raises(publicar_carteira.PublicacaoError, match="colunas"):
        publicar_carteira.montar_tabela_contrato(rows)

    table = pa.Table.from_pylist(rows)
    output = BytesIO()
    pq.write_table(table, output)
    with pytest.raises(publicar_carteira.PublicacaoError, match="schema"):
        publicar_carteira.publicar(output.getvalue(), storage)

    assert storage.client.list_calls == []
    assert storage.client.put_calls == []


def test_tipo_errado_group_id_diferente_e_carteira_desconhecida_nao_publicam():
    storage = FakeStorage()
    bad_type = _rows()
    bad_type[0]["group_id"] = "23651"
    wrong_group = _rows()
    wrong_group[0]["group_id"] = 99999
    unknown_wallet = _rows()
    unknown_wallet[0]["carteira"] = "inventada"

    with pytest.raises((TypeError, ValueError, publicar_carteira.PublicacaoError)):
        publicar_carteira.montar_tabela_contrato(bad_type)

    for rows in (wrong_group, unknown_wallet):
        payload = _payload(rows)
        with pytest.raises(publicar_carteira.PublicacaoError):
            publicar_carteira.publicar(payload, storage)

    assert storage.client.list_calls == []
    assert storage.client.put_calls == []


def test_nulos_sao_preservados_e_restritos_a_valor_e_retorno():
    rows = _rows()
    rows[0]["valor_brl"] = None
    rows[1]["retorno_acumulado"] = None
    table = publicar_carteira.montar_tabela_contrato(rows)
    payload = _payload(rows)
    result = publicar_carteira.validar_antes_de_publicar(payload)
    table_rows = {row["carteira"] + str(row["taxa_venda"]): row for row in table.to_pylist()}
    result_rows = {row["carteira"] + str(row["taxa_venda"]): row for row in result.linhas}

    assert table_rows["selado0.0"]["valor_brl"] is None
    assert table_rows["selado0.15"]["retorno_acumulado"] is None
    assert result.valida
    assert result_rows["selado0.0"]["valor_brl"] is None
    assert result_rows["selado0.15"]["retorno_acumulado"] is None

    for field in ("data", "group_id", "carteira", "taxa_venda"):
        invalid = _rows()
        invalid[0][field] = None
        with pytest.raises((TypeError, ValueError, publicar_carteira.PublicacaoError)):
            publicar_carteira.montar_tabela_contrato(invalid)


def test_simulacao_lista_destino_sem_put_nem_delete():
    storage = FakeStorage()
    result = publicar_carteira.publicar(_payload(), storage)

    assert result.modo == "simulação"
    assert result.chave == KEY
    assert [call["Prefix"] for call in storage.client.list_calls] == [KEY]
    assert storage.client.put_calls == []
    assert storage.client.delete_calls == []


def test_chave_de_destino_e_fixa_e_chaves_forasteiras_sao_recusadas():
    assert publicar_carteira.chave_destino() == KEY
    with pytest.raises(publicar_carteira.PublicacaoError):
        publicar_carteira.chave_destino(99999)
    for key in (
        "gold_turma/carteira/group_id=99999/carteira.parquet",
        "gold_turma/outra/group_id=23651/carteira.parquet",
        "tcg/gold_turma/carteira/group_id=23651/carteira.parquet",
    ):
        with pytest.raises(publicar_carteira.PublicacaoError):
            publicar_carteira.validar_chave_destino(key)


def test_objeto_existente_interrompe_sem_escrever():
    storage = FakeStorage({KEY: b"existing"})

    with pytest.raises(publicar_carteira.PublicacaoError, match="exist"):
        publicar_carteira.publicar(
            _payload(),
            storage,
            gravar=True,
            confirmar_escrita_s3=True,
        )

    assert storage.client.put_calls == []
    assert storage.client.delete_calls == []


def test_simulacao_de_objeto_existente_classifica_substituicao_sem_put():
    storage = FakeStorage({KEY: _payload()})

    result = publicar_carteira.publicar(_payload(), storage)

    assert result.modo == "simulação"
    assert result.criadas == 0
    assert result.substituidas == 1
    assert result.inalteradas == 0
    assert result.datas_publicadas == 1
    assert result.datas_novas == 1
    assert result.datas_cobertas == 1
    assert [call["Key"] for call in storage.client.get_calls] == [KEY]
    assert storage.client.put_calls == []
    assert storage.client.delete_calls == []


@pytest.mark.parametrize(
    ("gravar", "confirmar"),
    [(False, False), (False, True)],
)
def test_sem_gravar_nao_escreve(gravar: bool, confirmar: bool):
    storage = FakeStorage()

    publicar_carteira.publicar(
        _payload(),
        storage,
        gravar=gravar,
        confirmar_escrita_s3=confirmar,
    )

    assert storage.client.put_calls == []


def test_gravar_sem_confirmacao_falha_antes_de_listar():
    storage = FakeStorage()

    with pytest.raises(publicar_carteira.PublicacaoError, match="confirmar-escrita-s3"):
        publicar_carteira.publicar(_payload(), storage, gravar=True)

    assert storage.client.list_calls == []
    assert storage.client.put_calls == []
    assert storage.client.delete_calls == []


def test_cli_gravar_sem_confirmacao_para_antes_de_ler_silver_ou_s3(
    monkeypatch, capsys
):
    monkeypatch.setattr(
        publicar_carteira,
        "preparar_linhas_locais",
        lambda *_: pytest.fail("não deve ler silver sem confirmação"),
    )
    monkeypatch.setattr(
        publicar_carteira,
        "_s3_storage",
        lambda: pytest.fail("não deve inicializar S3 sem confirmação"),
    )

    assert publicar_carteira.main(["publicar", "--gravar"]) == 1
    assert "--confirmar-escrita-s3" in capsys.readouterr().err


def test_cli_substituicao_sem_as_duas_flags_para_antes_de_ler_silver_ou_s3(
    monkeypatch, capsys
):
    monkeypatch.setattr(
        publicar_carteira,
        "preparar_linhas_locais",
        lambda *_: pytest.fail("não deve ler silver sem as duas flags"),
    )
    monkeypatch.setattr(
        publicar_carteira,
        "_s3_storage",
        lambda: pytest.fail("não deve inicializar S3 sem as duas flags"),
    )

    assert publicar_carteira.main(
        ["publicar", "--substituir-proprios"]
    ) == 1
    assert "--gravar" in capsys.readouterr().err


def test_gravar_com_as_duas_flags_escreve_somente_a_chave_fixa():
    storage = FakeStorage()

    result = publicar_carteira.publicar(
        _payload(),
        storage,
        gravar=True,
        confirmar_escrita_s3=True,
    )

    assert result.chave == KEY
    assert [call["Key"] for call in storage.client.put_calls] == [KEY]
    assert storage.client.delete_calls == []


def test_entradas_nao_sao_alteradas_e_payload_e_repetivel():
    rows = _rows()
    original = [row.copy() for row in rows]

    first = _payload(rows)
    second = _payload(rows)

    assert rows == original
    assert first == second
    assert _read_payload(first).equals(_read_payload(second))


def test_linhas_publicadas_sao_iguais_ao_painel_local_com_os_mesmos_dados():
    from dashboard.common import carregar_silver
    from dashboard.p_placar import preparar_dados_locais

    root = Path("data_local/silver")
    required = (
        root / "produto" / f"group_id={GROUP_ID}" / "produto.parquet",
        root / "cambio_diario" / f"group_id={GROUP_ID}" / "cambio.parquet",
        root / "cdi_diario" / f"group_id={GROUP_ID}" / "cdi.parquet",
    )
    if not all(path.is_file() for path in required):
        pytest.skip("silver local completa ausente")
    prices_dir = root / "preco_diario" / f"group_id={GROUP_ID}"
    if not list(prices_dir.glob("data=*/preco.parquet")):
        pytest.skip("silver local de preços ausente")

    silver = carregar_silver(root)
    cdi = publicar_carteira.carregar_cdi_local(root)
    expected = preparar_dados_locais(
        silver["precos"],
        silver["produtos"],
        silver["cambios"],
        cdi,
    )[
        "linhas_contrato"
    ]
    table = publicar_carteira.montar_tabela_contrato(expected)

    assert table.to_pylist() == [
        {
            "data": row["data"],
            "group_id": row["group_id"],
            "carteira": row["carteira"],
            "valor_brl": None if row["valor_brl"] is None else float(row["valor_brl"]),
            "retorno_acumulado": (
                None
                if row["retorno_acumulado"] is None
                else float(row["retorno_acumulado"])
            ),
            "taxa_venda": float(row["taxa_venda"]),
        }
        for row in sorted(
            expected,
            key=lambda row: (
                row["data"],
                row["carteira"],
                float(row["taxa_venda"]),
            ),
        )
    ]


def test_leitura_cdi_local_usa_o_caminho_do_placar_sem_importar_tela(tmp_path):
    cdi_path = (
        tmp_path
        / "cdi_diario"
        / f"group_id={GROUP_ID}"
        / "cdi.parquet"
    )
    cdi_path.parent.mkdir(parents=True)
    table = pa.Table.from_pylist(
        [{"data": date(2026, 12, 1), "taxa_diaria": 0.0005}]
    )
    pq.write_table(table, cdi_path)

    rows = publicar_carteira.carregar_cdi_local(tmp_path)

    assert rows == table.to_pylist()


def test_validacao_t42_ocorre_antes_da_listagem(monkeypatch):
    storage = FakeStorage()
    rows = _rows()
    rows.append(rows[0].copy())
    payload = _payload(rows)

    with pytest.raises(publicar_carteira.PublicacaoError):
        publicar_carteira.publicar(payload, storage)

    assert storage.client.list_calls == []
    assert storage.client.put_calls == []


def test_parquet_com_schema_errado_e_recusado():
    wrong_schema = pa.schema(
        [
            ("data", pa.string()),
            ("group_id", pa.int64()),
            ("carteira", pa.string()),
            ("valor_brl", pa.float64()),
            ("retorno_acumulado", pa.float64()),
            ("taxa_venda", pa.float64()),
        ]
    )
    table = pa.Table.from_arrays(
        [pa.array([], type=field.type) for field in wrong_schema],
        schema=wrong_schema,
    )
    output = BytesIO()
    pq.write_table(table, output)

    with pytest.raises(publicar_carteira.PublicacaoError, match="schema"):
        publicar_carteira.validar_antes_de_publicar(output.getvalue())


def test_parquet_valido_na_t42_mas_sem_cinco_carteiras_e_duas_taxas_e_recusado():
    invalid_cases = (
        (_rows(wallets=("selado",)), "cinco carteiras"),
        (_rows(rates=(Decimal("0"),)), "duas taxas"),
    )
    for rows, expected_error in invalid_cases:
        table = pa.Table.from_pylist(
            [
                {
                    **row,
                    "valor_brl": float(row["valor_brl"]),
                    "retorno_acumulado": float(row["retorno_acumulado"]),
                    "taxa_venda": float(row["taxa_venda"]),
                }
                for row in rows
            ],
            schema=SCHEMA,
        )
        output = BytesIO()
        pq.write_table(table, output)

        with pytest.raises(
            publicar_carteira.PublicacaoError,
            match=expected_error,
        ):
            publicar_carteira.validar_antes_de_publicar(output.getvalue())


def test_parquet_com_schema_certo_mas_campo_nulo_nao_permitido_e_recusado():
    rows = _rows()
    rows[0]["taxa_venda"] = None
    table = pa.Table.from_pylist(
        [
            {
                **row,
                "valor_brl": (
                    None if row["valor_brl"] is None else float(row["valor_brl"])
                ),
                "retorno_acumulado": (
                    None
                    if row["retorno_acumulado"] is None
                    else float(row["retorno_acumulado"])
                ),
                "taxa_venda": (
                    None if row["taxa_venda"] is None else float(row["taxa_venda"])
                ),
            }
            for row in rows
        ],
        schema=SCHEMA,
    )
    output = BytesIO()
    pq.write_table(table, output)

    with pytest.raises(publicar_carteira.PublicacaoError):
        publicar_carteira.validar_antes_de_publicar(output.getvalue())


def test_listagem_com_chave_de_destino_malformada_para_sem_put():
    class MalformedClient(FakeClient):
        def list_objects_v2(self, **kwargs: Any) -> dict[str, Any]:
            self.list_calls.append(kwargs)
            return {
                "Contents": [{"Key": "tcg/gold_turma/carteira/other"}],
                "IsTruncated": False,
            }

    storage = FakeStorage()
    storage.client = MalformedClient()

    with pytest.raises(publicar_carteira.PublicacaoError):
        publicar_carteira.publicar(
            _payload(),
            storage,
            gravar=True,
            confirmar_escrita_s3=True,
        )

    assert storage.client.put_calls == []
