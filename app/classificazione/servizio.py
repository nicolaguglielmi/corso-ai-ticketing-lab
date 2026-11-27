"""Servizio di classificazione: prompt dal file, chiamata al provider, validazione, fallback."""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from app.classificazione.provider import (
    ClassificatoreProvider,
    ProviderNonDisponibile,
    TimeoutProvider,
)
from app.classificazione.schema import PropostaClassificazione, valida_risposta_modello

PROMPT = Path(__file__).resolve().parents[2] / "prompts" / "classificazione_v1.md"
SOGLIA_CONFIDENZA = 0.7


@dataclass
class EsitoClassificazione:
    stato: str  # "da_confermare" oppure "manuale"
    motivo: str  # "proposta", "timeout", "provider_non_disponibile", "output_non_valido", "confidenza_bassa"
    proposta: Optional[PropostaClassificazione] = None


def costruisci_prompt(titolo: str, descrizione: str) -> str:
    modello = PROMPT.read_text(encoding="utf-8")
    return modello.replace("{titolo}", titolo).replace("{descrizione}", descrizione)


def classifica_ticket(
    titolo: str,
    descrizione: str,
    provider: ClassificatoreProvider,
    soglia: float = SOGLIA_CONFIDENZA,
) -> EsitoClassificazione:
    try:
        testo = provider.classifica(costruisci_prompt(titolo, descrizione))
    except TimeoutProvider:
        return EsitoClassificazione("manuale", "timeout")
    except ProviderNonDisponibile:
        return EsitoClassificazione("manuale", "provider_non_disponibile")

    proposta = valida_risposta_modello(testo)
    if proposta is None:
        return EsitoClassificazione("manuale", "output_non_valido")
    if proposta.confidenza < soglia:
        return EsitoClassificazione("manuale", "confidenza_bassa")
    return EsitoClassificazione("da_confermare", "proposta", proposta)
