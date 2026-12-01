import json
from datetime import datetime, timedelta

import pytest

from src import collector as c

TZ = c.TZ


class FakeResp:
    def __init__(self, body):
        self.content = json.dumps(body).encode()
        self._body = body

    def json(self):
        return self._body


def fake_get_factory(estado):
    def fake_get(url, tentativas=3):
        estado["chamadas"] += 1
        if "/products" in url:
            return FakeResp({"success": True, "results": [{"productId": 1}]})
        if "/prices" in url:
            return FakeResp({"success": True, "results": [{"productId": 1, "marketPrice": 2.5}]})
        if "olinda" in url:
            return FakeResp({"value": estado["ptax"]})
        if "bcdata" in url:
            return FakeResp([{"data": "30/10/2026", "valor": "0.050788"}])
        raise AssertionError(url)

    return fake_get


FECH = [{"tipoBoletim": "Fechamento", "cotacaoCompra": 5.01, "cotacaoVenda": 5.02}]


def test_grava_tudo_e_nao_duplica(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    agora = datetime(2026, 10, 30, 18, 0, tzinfo=TZ)

    r1 = c.coletar(st, agora)
    assert all(v == "gravado" for v in r1.values()), r1
    assert len(list((tmp_path / "raw").rglob("*.json"))) == 4

    chamadas = estado["chamadas"]
    r2 = c.coletar(st, agora)
    assert all(v == "ja existia" for v in r2.values()), r2
    assert estado["chamadas"] == chamadas  # nem chama a rede de novo


def test_tcgcsv_nao_coleta_antes_da_atualizacao(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    r = c.coletar(st, datetime(2026, 10, 31, 11, 0, tzinfo=TZ))
    d = datetime(2026, 10, 31).date()
    assert r[c.key_tcg(d, "products")].startswith("ignorado")
    assert r[c.key_tcg(d, "prices")].startswith("ignorado")
    assert not (tmp_path / c.key_tcg(d, "products")).exists()
    # e depois das 18h a coleta correta ainda e possivel (nao caiu em "ja existia")
    r2 = c.coletar(st, datetime(2026, 10, 31, 18, 30, tzinfo=TZ))
    assert r2[c.key_tcg(d, "products")] == "gravado"


def test_ptax_aceita_rotulo_fechamento_ptax(tmp_path, monkeypatch):
    rotulo = [
        {"tipoBoletim": "Abertura", "cotacaoCompra": 5.0, "cotacaoVenda": 5.01},
        {"tipoBoletim": "Fechamento PTAX", "cotacaoCompra": 5.01, "cotacaoVenda": 5.02},
    ]
    estado = {"chamadas": 0, "ptax": rotulo}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    r = c.coletar(c.LocalStorage(tmp_path), datetime(2026, 11, 3, 18, 30, tzinfo=TZ))
    assert r[c.key_ptax(datetime(2026, 11, 3).date())] == "gravado"


def test_ptax_sem_fechamento_informa_os_tipos(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": [{"tipoBoletim": "Abertura"}]}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    r = c.coletar(c.LocalStorage(tmp_path), datetime(2026, 11, 3, 18, 30, tzinfo=TZ))
    msg = r[c.key_ptax(datetime(2026, 11, 3).date())]
    assert msg.startswith("ignorado") and "Abertura" in msg


def test_backfill_ptax_grava_e_nao_duplica(tmp_path, monkeypatch):
    from datetime import date

    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    r1 = c.backfill_ptax(st, date(2026, 11, 3), date(2026, 11, 6))
    assert list(r1.values()) == ["gravado"] * 4
    r2 = c.backfill_ptax(st, date(2026, 11, 3), date(2026, 11, 6))
    assert list(r2.values()) == ["ja existia"] * 4


def test_nao_sobrescreve_objeto_existente(tmp_path):
    st = c.LocalStorage(tmp_path)
    st.put("raw/tcgplayer/group_id=23651/data=2026-11-11/x.json", b"original")
    with pytest.raises(FileExistsError):
        st.put("raw/tcgplayer/group_id=23651/data=2026-11-11/x.json", b"novo")
    assert (tmp_path / "raw/tcgplayer/group_id=23651/data=2026-11-11/x.json").read_bytes() == b"original"


def test_ptax_sem_fechamento_de_manha_nao_grava(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": []}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    r = c.coletar(st, datetime(2026, 10, 30, 9, 0, tzinfo=TZ))
    assert r[c.key_ptax(datetime(2026, 10, 30).date())].startswith("ignorado")


def test_ptax_vazia_a_tarde_grava_como_sem_boletim(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": []}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    r = c.coletar(st, datetime(2026, 10, 31, 18, 0, tzinfo=TZ))  # sabado
    assert "sem boletim" in r[c.key_ptax(datetime(2026, 10, 31).date())]


def test_falha_de_uma_fonte_nao_derruba_as_outras(tmp_path, monkeypatch):
    base = fake_get_factory({"chamadas": 0, "ptax": FECH})

    def get(url, tentativas=3):
        if "olinda" in url:
            raise RuntimeError("bcb fora do ar")
        return base(url)

    monkeypatch.setattr(c, "http_get", get)
    r = c.coletar(c.LocalStorage(tmp_path), datetime(2026, 10, 30, 18, 0, tzinfo=TZ))
    assert any(v.startswith("ERRO") for v in r.values())
    assert sum(v == "gravado" for v in r.values()) == 3


def test_upload_nao_sobrescreve(tmp_path):
    local = c.LocalStorage(tmp_path / "local")
    destino = c.LocalStorage(tmp_path / "destino")
    local.put("raw/tcgplayer/group_id=23651/data=2026-11-11/a.json", b"1")
    local.put("raw/tcgplayer/group_id=23651/data=2026-11-11/b.json", b"2")
    destino.put("raw/tcgplayer/group_id=23651/data=2026-11-11/a.json", b"ja estava la")
    cont = c.subir_local(local, destino)
    assert cont == {"enviados": 1, "ja_existiam": 1}
    assert (
        tmp_path / "destino/raw/tcgplayer/group_id=23651/data=2026-11-11/a.json"
    ).read_bytes() == b"ja estava la"


@pytest.mark.parametrize("hora,minuto", [(0, 0), (0, 30), (5, 59)])
def test_coleta_madrugada_usa_data_anterior_para_products_e_prices(
    tmp_path, monkeypatch, hora, minuto
):
    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    agora = datetime(2026, 11, 27, hora, minuto, tzinfo=TZ)
    data_alvo = agora.date() - timedelta(days=1)

    resultado = c.coletar(st, agora)

    chave_products = c.key_tcg(data_alvo, "products")
    chave_prices = c.key_tcg(data_alvo, "prices")
    assert resultado[chave_products] == "gravado"
    assert resultado[chave_prices] == "gravado"
    assert (tmp_path / chave_products).exists()
    assert (tmp_path / chave_prices).exists()
    assert c.key_tcg(agora.date(), "products") not in resultado
    assert c.key_tcg(agora.date(), "prices") not in resultado


@pytest.mark.parametrize("hora,minuto", [(6, 0), (12, 0)])
def test_coleta_entre_06_e_18_ignora_tcg_e_mantem_ptax_cdi_na_data_atual(
    tmp_path, monkeypatch, hora, minuto
):
    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    agora = datetime(2026, 11, 27, hora, minuto, tzinfo=TZ)

    resultado = c.coletar(st, agora)

    assert resultado[c.key_tcg(agora.date(), "products")].startswith("ignorado")
    assert resultado[c.key_tcg(agora.date(), "prices")].startswith("ignorado")
    assert resultado[c.key_ptax(agora.date())] == "gravado"
    assert resultado[c.key_cdi(agora.date())] == "gravado"
    assert not (tmp_path / c.key_ptax(agora.date() - timedelta(days=1))).exists()


@pytest.mark.parametrize("hora,minuto", [(18, 0), (23, 59)])
def test_coleta_apos_18_usa_data_atual(tmp_path, monkeypatch, hora, minuto):
    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    agora = datetime(2026, 11, 27, hora, minuto, tzinfo=TZ)

    resultado = c.coletar(st, agora)

    assert resultado[c.key_tcg(agora.date(), "products")] == "gravado"
    assert resultado[c.key_tcg(agora.date(), "prices")] == "gravado"


def test_data_anterior_existente_ja_existe_sem_sobrescrever(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": FECH}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    dia_anterior = datetime(2026, 11, 26).date()
    produtos = c.key_tcg(dia_anterior, "products")
    precos = c.key_tcg(dia_anterior, "prices")
    st.put(produtos, b"products original")
    st.put(precos, b"prices original")

    resultado = c.coletar(st, datetime(2026, 11, 27, 0, 30, tzinfo=TZ))

    assert resultado[produtos] == "ja existia"
    assert resultado[precos] == "ja existia"
    assert (tmp_path / produtos).read_bytes() == b"products original"
    assert (tmp_path / precos).read_bytes() == b"prices original"


def test_ptax_sem_boletim_para_data_anterior_nao_grava(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": []}
    monkeypatch.setattr(c, "http_get", fake_get_factory(estado))
    st = c.LocalStorage(tmp_path)
    dia_anterior = datetime(2026, 11, 26).date()

    resultado = c.coletar(st, datetime(2026, 11, 27, 0, 30, tzinfo=TZ))

    assert resultado[c.key_ptax(dia_anterior)].startswith("ignorado")
    assert not (tmp_path / c.key_ptax(dia_anterior)).exists()


def test_cdi_usa_data_alvo_anterior(tmp_path, monkeypatch):
    estado = {"chamadas": 0, "ptax": FECH}
    chamadas = []
    get_base = fake_get_factory(estado)

    def fake_get(url, tentativas=3):
        chamadas.append(url)
        return get_base(url, tentativas)

    monkeypatch.setattr(c, "http_get", fake_get)
    dia_anterior = datetime(2026, 11, 26).date()

    resultado = c.coletar(
        c.LocalStorage(tmp_path), datetime(2026, 11, 27, 0, 30, tzinfo=TZ)
    )

    assert resultado[c.key_cdi(dia_anterior)] == "gravado"
    assert any("dataFinal=26/11/2026" in url for url in chamadas)
