"""Suggerimento dell'articolo KB (soluzione di riferimento del progetto di gruppo, sessione 7)."""

import json
from pathlib import Path

from app.suggerimento_kb import suggerisci
from scripts.valuta_kb import valuta

DATI = Path(__file__).resolve().parent.parent / "data"


def carica(nome):
    return json.loads((DATI / nome).read_text(encoding="utf-8"))


def test_la_misura_conta_come_sbagliato_un_suggerimento_dove_non_serviva():
    golden = [{"id": "T1", "titolo": "Cedolino", "descrizione": "Non trovo il cedolino"}]
    r = valuta(golden, {"T1": None}, suggeritore=lambda titolo, descrizione: "KB-001")
    assert r["sbagliati"] == [("T1", None, "KB-001")]
    assert not r["supera_criterio"]


def test_password_del_wifi_ospiti_non_e_un_reset_password():
    assert suggerisci("Password del Wi-Fi ospiti", "Posso avere la password del Wi-Fi ospiti?") is None


def test_vpn_che_rifiuta_la_password_porta_al_reset():
    assert suggerisci("La VPN rifiuta la password nuova", "Il PC accetta quella nuova") == "KB-001"


def test_il_criterio_di_laura_sul_golden_dataset():
    r = valuta(carica("golden_dataset.json"), carica("kb_golden.json")["attesi"])
    assert len(r["trovati"]) >= 9
    assert len(r["sbagliati"]) <= 2


def test_endpoint_suggerisce_kb_002_per_la_vpn(client, ticket_base):
    ticket = client.post("/tickets", json=ticket_base).json()
    r = client.get(f"/tickets/{ticket['id']}/suggerimento-kb")
    assert r.status_code == 200
    assert r.json()["articolo"]["codice"] == "KB-002"


def test_endpoint_senza_articolo_per_il_cedolino(client, ticket_base):
    ticket_base.update(titolo="Cedolino di settembre", descrizione="Non trovo il cedolino nel portale")
    ticket = client.post("/tickets", json=ticket_base).json()
    assert client.get(f"/tickets/{ticket['id']}/suggerimento-kb").json() == {"articolo": None}


def test_endpoint_ticket_inesistente(client):
    assert client.get("/tickets/999/suggerimento-kb").status_code == 404
