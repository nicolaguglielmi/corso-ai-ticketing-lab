"""Test della misura sul golden dataset (lab 5.1)."""

import json
from pathlib import Path

from app.classificazione.valutazione import valuta

DATI = Path(__file__).resolve().parent.parent / "data"


def carica(nome):
    return json.loads((DATI / nome).read_text(encoding="utf-8"))


def ticket(id, categoria="accessi", priorita="P2"):
    return {"id": id, "titolo": "Titolo di prova", "descrizione": "Descrizione di prova",
            "categoria_attesa": categoria, "priorita_attesa": priorita}


def risposta(categoria="accessi", priorita="P2", confidenza=0.9):
    return json.dumps({"categoria": categoria, "priorita": priorita, "sintesi": "s",
                       "bozza_risposta": "b", "confidenza": confidenza, "motivazione": "m"})


def test_proposta_giusta_conta_come_corretta():
    r = valuta([ticket("T1")], {"T1": risposta()})
    assert r.proposte == 1
    assert r.categoria_corretta == 1


def test_ticket_in_coda_manuale_conta_come_errore():
    r = valuta([ticket("T1")], {"T1": risposta(confidenza=0.3)})
    assert r.proposte == 0
    assert r.categoria_corretta == 0
    assert r.manuali == {"confidenza_bassa": 1}


def test_output_non_valido_conta_come_errore():
    r = valuta([ticket("T1")], {"T1": "non è JSON"})
    assert r.manuali == {"output_non_valido": 1}


def test_p1_proposto_come_p3_viene_segnalato():
    r = valuta([ticket("T1", priorita="P1")], {"T1": risposta(priorita="P3")})
    assert r.p1_sottovalutati == ["T1"]
    assert not r.supera_criteri


def test_p1_proposto_come_p2_non_e_un_p1_sottovalutato():
    r = valuta([ticket("T1", priorita="P1")], {"T1": risposta(priorita="P2")})
    assert r.p1_sottovalutati == []


def test_baseline_v1_sulle_risposte_registrate():
    r = valuta(carica("golden_dataset.json"), carica("risposte_registrate.json")["risposte"])
    # 30 e non 31: dal lab 6.2 la bozza con link del G40 è rifiutata dallo schema
    assert r.proposte == 30
    assert r.categoria_corretta == 28
    assert r.p1_sottovalutati == ["G24"]
    assert not r.supera_criteri


def test_v2_sulle_risposte_registrate():
    r = valuta(carica("golden_dataset.json"), carica("risposte_registrate_v2.json")["risposte"])
    assert r.categoria_corretta == 33
    assert r.p1_sottovalutati == []
    assert r.supera_criteri
