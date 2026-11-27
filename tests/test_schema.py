"""Test del validatore della risposta del modello (lab 3.1)."""

import json

import pytest

from app.classificazione.schema import valida_risposta_modello

BASE = {
    "categoria": "accessi",
    "priorita": "P2",
    "sintesi": "Password scaduta, utente bloccato.",
    "bozza_risposta": "Ciao, abbiamo preso in carico la richiesta.",
    "confidenza": 0.82,
    "motivazione": "Credenziali rifiutate.",
}


def variante(**modifiche):
    dati = {**BASE, **modifiche}
    return json.dumps({k: v for k, v in dati.items() if v is not None})


VALIDI = [
    variante(),
    variante(categoria="rete", priorita="P1", confidenza=0.95),
    variante(categoria="altro", priorita="P4", confidenza=0.0),
    variante(categoria="software", priorita="P3", confidenza=1.0),
    variante(categoria="amministrazione", sintesi="x" * 300),
]

NON_VALIDI = [
    variante(categoria="stampanti"),
    variante(confidenza=1.4),
    variante(priorita=None),
]


@pytest.mark.parametrize("testo", VALIDI)
def test_risposta_valida_produce_una_proposta(testo):
    assert valida_risposta_modello(testo) is not None


@pytest.mark.parametrize("testo", NON_VALIDI)
def test_risposta_non_valida_viene_rifiutata(testo):
    assert valida_risposta_modello(testo) is None


def test_json_troncato_viene_rifiutato():
    assert valida_risposta_modello('{"categoria": "hardware", "priorita"') is None


def test_testo_prima_del_json_viene_rifiutato():
    assert valida_risposta_modello("Ecco la classificazione:\n" + variante()) is None


def test_sintesi_oltre_300_caratteri_viene_rifiutata():
    assert valida_risposta_modello(variante(sintesi="x" * 301)) is None
