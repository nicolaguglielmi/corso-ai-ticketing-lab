import pytest

from app.classificazione.provider import TimeoutProvider
from app.classificazione.provider_simulato import ProviderSimulato


def test_provider_simulato_restituisce_output_configurato():
    assert ProviderSimulato(risposta="ciao").classifica("prompt") == "ciao"


def test_provider_simulato_solleva_errore_configurato():
    with pytest.raises(TimeoutProvider):
        ProviderSimulato(errore=TimeoutProvider()).classifica("prompt")


def test_provider_simulato_ricorda_l_ultimo_prompt():
    provider = ProviderSimulato(risposta="x")
    provider.classifica("il mio prompt")
    assert provider.ultimo_prompt == "il mio prompt"
