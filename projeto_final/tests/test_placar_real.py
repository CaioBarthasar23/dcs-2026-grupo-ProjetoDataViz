from __future__ import annotations

import json
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from streamlit.testing.v1 import AppTest

from dashboard import p_placar


WALLETS = ("selado", "cesta_raras", "propria", "dolar", "cdi")
FEES = (Decimal("0"), Decimal("0.15"))
def _rows(group_id: int, start: date, count: int = 2) -> list[dict]:
    rows = []
    for offset in range(count):
        day = start + timedelta(days=offset)
        for wallet in WALLETS:
            for fee in FEES:
                # Discriminating values: both required comparisons are strict wins.
                base_values = {
                    "selado": 1200,
                    "cesta_raras": 1300,
                    "propria": 1100,
                    "dolar": 1000,
                    "cdi": 1000,
                }
                value = Decimal(base_values[wallet] + offset * 100)
                if fee and wallet in ("selado", "cesta_raras", "propria"):
                    value *= Decimal("0.85")
                rows.append(
                    {
                        "data": day.isoformat(),
                        "group_id": group_id,
                        "carteira": wallet,
                        "valor_brl": value,
                        "retorno_acumulado": value / Decimal("1000") - 1,
                        "taxa_venda": fee,
                    }
                )
    return rows


def _collection(rows: list[dict]) -> dict:
    return {"group_id": rows[0]["group_id"], "linhas": rows}


def _app(monkeypatch, validas: Path):
    from dashboard import app_placar

    monkeypatch.setattr(app_placar, "_RAIZ_VALIDAS", validas, raising=False)
    start = date(2026, 1, 1)
    monkeypatch.setattr(
        app_placar,
        "carregar_silver",
        lambda _root: {
            "precos": [],
            "produtos": [],
            "cambios": [],
            "caminhos": [],
        },
    )
    monkeypatch.setattr(app_placar, "_carregar_cdi", lambda _root: [])
    monkeypatch.setattr(
        app_placar,
        "preparar_dados_locais",
        lambda *_args: {
            "linhas_contrato": _rows(23651, start),
            "datas_sem_coleta": [],
            "resultados_finais": [],
            "metricas": {},
        },
    )

    def run():
        from pathlib import Path
        from dashboard import app_placar as screen

        screen.main(Path("data_local/silver"))

    return AppTest.from_function(run).run(timeout=120)


def test_periodo_usa_janela_propria_por_colecao():
    first = _rows(101, date(2026, 1, 1), 2)
    second = _rows(202, date(2026, 1, 10), 3)

    result = p_placar.montar_placar_real(first, [_collection(second)])
    by_id = {row["group_id"]: row for row in result["colecoes"]}

    assert by_id[101]["periodo"] == {
        "inicio": date(2026, 1, 1),
        "fim": date(2026, 1, 2),
        "dias": 2,
    }
    assert by_id[202]["periodo"] == {
        "inicio": date(2026, 1, 10),
        "fim": date(2026, 1, 12),
        "dias": 3,
    }


def test_periodos_sem_intersecao_ainda_geram_indicadores():
    rows_a = _rows(101, date(2026, 1, 1))
    rows_b = _rows(202, date(2026, 1, 10))

    result = p_placar.montar_placar_real(rows_a, [_collection(rows_b)])

    assert [row["periodo"]["inicio"] for row in result["colecoes"]] == [
        date(2026, 1, 1),
        date(2026, 1, 10),
    ]
    assert all(
        row["indicadores"][Decimal("0")]["selado_sobre_cdi"]["vitorias"] == 1
        for row in result["colecoes"]
    )


def test_indicador_sem_carteira_e_none_com_motivo():
    rows = [
        row for row in _rows(101, date(2026, 1, 1))
        if row["carteira"] != "cdi"
    ]

    result = p_placar.montar_placar_real(rows, [])
    indicator = result["colecoes"][0]["indicadores"][Decimal("0")][
        "selado_sobre_cdi"
    ]

    assert indicator["vitorias"] is None
    assert indicator["total_comparavel"] is None
    assert "cdi" in indicator["motivo"]


def test_lacunas_nao_sao_preenchidas():
    rows = _rows(101, date(2026, 1, 1), 3)
    rows = [
        row for row in rows
        if row["data"] != date(2026, 1, 2).isoformat()
    ]

    result = p_placar.montar_placar_real(rows, [])
    collection = result["colecoes"][0]

    assert collection["periodo"]["dias"] == 2
    assert collection["periodo"]["inicio"] == date(2026, 1, 1)
    assert collection["periodo"]["fim"] == date(2026, 1, 3)
    assert collection["cobertura"]["datas_observadas"] == (
        date(2026, 1, 1),
        date(2026, 1, 3),
    )
    assert date(2026, 1, 2) not in collection["cobertura"]["datas_observadas"]


def test_saida_ordenada_por_group_id_e_marca_propria():
    result = p_placar.montar_placar_real(
        _rows(23651, date(2026, 1, 1)),
        [
            _collection(_rows(300, date(2026, 1, 1))),
            _collection(_rows(200, date(2026, 1, 1))),
        ],
    )

    assert [row["group_id"] for row in result["colecoes"]] == [200, 300, 23651]
    own = next(row for row in result["colecoes"] if row["group_id"] == 23651)
    assert own["propria"] is True
    assert all(row["propria"] is False for row in result["colecoes"] if row is not own)


def test_loader_so_le_validas_e_pasta_ausente_ou_vazia_e_vazia(tmp_path):
    assert p_placar.carregar_colecoes_locais(tmp_path / "nao-existe") == {
        "colecoes": (),
        "colecoes_invalidas": 0,
    }

    validas = tmp_path / "carteira" / "validas"
    validas.mkdir(parents=True)
    (validas.parent / "bruto").mkdir()
    (validas.parent / "bruto" / "group_id=23237.json").write_text("not-json")
    assert p_placar.carregar_colecoes_locais(validas) == {
        "colecoes": (),
        "colecoes_invalidas": 0,
    }


def test_loader_rejeita_grupo_invalido_nao_incluido_em_validas(tmp_path):
    validas = tmp_path / "carteira" / "validas"
    validas.mkdir(parents=True)
    (validas / "group_id=101").mkdir()
    (validas / "group_id=101" / "carteiras.json").write_text(
        json.dumps(_rows(999, date(2026, 1, 1)), default=str)
    )
    raw_invalid = validas.parent / "bruto" / "group_id=23237"
    raw_invalid.mkdir(parents=True)
    invalid_rows = _rows(23237, date(2026, 1, 1))
    invalid_rows[0]["carteira"] = "desconhecida"
    (raw_invalid / "carteiras.json").write_text(
        json.dumps(invalid_rows, default=str)
    )

    assert p_placar.carregar_colecoes_locais(validas) == {
        "colecoes": (),
        "colecoes_invalidas": 1,
    }


def test_entradas_nao_sao_mutadas_e_resultado_e_repetivel():
    own = _rows(23651, date(2026, 1, 1))
    peers = [_rows(101, date(2026, 1, 10))]
    own_before, peers_before = json.dumps(own, default=str), json.dumps(peers, default=str)

    collections = [_collection(peer) for peer in peers]
    first = p_placar.montar_placar_real(own, collections)
    second = p_placar.montar_placar_real(own, collections)

    assert json.dumps(own, default=str) == own_before
    assert json.dumps(peers, default=str) == peers_before
    assert first == second


def test_app_mostra_periodos_aviso_e_ausencia_generica(monkeypatch, tmp_path):
    validas = tmp_path / "validas"
    validas.mkdir()
    group = validas / "group_id=101"
    group.mkdir()
    (group / "carteiras.json").write_text(
        json.dumps(_rows(101, date(2026, 1, 10)), default=str)
    )

    app = _app(monkeypatch, validas)

    assert not app.exception
    assert any("períodos são diferentes" in item.value for item in app.warning)
    assert any(
        "hipótese de apresentação, validação pendente" in item.value.lower()
        for item in app.warning
    )
    assert any("2026-01-10" in item.value for item in app.caption)
    assert any(
        "coleções inválidas ou ausentes não participam" in item.value.lower()
        for item in app.caption
    )


def test_app_sem_validas_mostra_ausencia_sem_excecao(monkeypatch, tmp_path):
    app = _app(monkeypatch, tmp_path / "missing")

    assert not app.exception
    assert any(
        "nenhuma coleção válida local disponível" in item.value.lower()
        for item in app.warning
    ), [item.value for item in app.warning]


def test_app_nao_cria_cliente_s3(monkeypatch, tmp_path):
    import boto3

    calls = []

    def client_spy(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("cliente S3 não deve ser criado")

    monkeypatch.setattr(boto3, "client", client_spy)
    app = _app(monkeypatch, tmp_path / "missing")

    assert not app.exception
    assert calls == []
