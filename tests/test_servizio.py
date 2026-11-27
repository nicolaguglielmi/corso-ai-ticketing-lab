import json
from pathlib import Path

from app.classificazione.provider import ProviderNonDisponibile, TimeoutProvider
from app.classificazione.provider_simulato import ProviderSimulato
from app.classificazione.servizio import classifica_ticket

DATI = Path(__file__).resolve().parent.parent / "data"
RISPOSTE = json.loads((DATI / "risposte_registrate.json").read_text(encoding="utf-8"))["risposte"]
GOLDEN = {t["id"]: t for t in json.loads((DATI / "golden_dataset.json").read_text(encoding="utf-8"))}


def esito_per(id_ticket, provider=None):
    t = GOLDEN[id_ticket]
    return classifica_ticket(t["titolo"], t["descrizione"], provider or ProviderSimulato(RISPOSTE[id_ticket]))


def test_risposta_valida_produce_una_proposta():
    esito = esito_per("G01")
    assert esito.stato == "da_confermare"
    assert esito.proposta.categoria.value == GOLDEN["G01"]["categoria_attesa"]


def test_timeout_del_provider_porta_a_stato_manuale():
    esito = esito_per("G01", ProviderSimulato(errore=TimeoutProvider()))
    assert (esito.stato, esito.motivo) == ("manuale", "timeout")


def test_provider_non_disponibile_porta_a_stato_manuale():
    esito = esito_per("G01", ProviderSimulato(errore=ProviderNonDisponibile()))
    assert (esito.stato, esito.motivo) == ("manuale", "provider_non_disponibile")


def test_output_non_valido_porta_a_stato_manuale():
    esito = esito_per("G05")
    assert (esito.stato, esito.motivo, esito.proposta) == ("manuale", "output_non_valido", None)


def test_confidenza_bassa_porta_a_stato_manuale():
    esito = esito_per("G20")
    assert (esito.stato, esito.motivo) == ("manuale", "confidenza_bassa")


def test_il_prompt_non_contiene_l_email_del_richiedente():
    t = GOLDEN["G01"]
    provider = ProviderSimulato(RISPOSTE["G01"])
    classifica_ticket(t["titolo"], t["descrizione"], provider)
    assert t["titolo"] in provider.ultimo_prompt
    assert t["email_richiedente"] not in provider.ultimo_prompt
