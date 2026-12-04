"""Il servizio sceglie la versione del prompt (lab 5.2)."""

from app.classificazione.provider_simulato import ProviderSimulato
from app.classificazione.servizio import classifica_ticket


def test_di_default_usa_il_prompt_v1():
    provider = ProviderSimulato(risposta="{}")
    classifica_ticket("Titolo", "Descrizione", provider)
    assert "versione 1" in provider.ultimo_prompt


def test_con_versione_v2_usa_il_prompt_v2():
    provider = ProviderSimulato(risposta="{}")
    classifica_ticket("Titolo", "Descrizione", provider, versione_prompt="v2")
    assert "versione 2" in provider.ultimo_prompt
