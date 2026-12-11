"""Servizio di classificazione: prompt dal file, chiamata al provider, validazione, fallback."""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from app.privacy import maschera
from app.classificazione.provider import (
    ClassificatoreProvider,
    ProviderNonDisponibile,
    TimeoutProvider,
)
from app.classificazione.schema import PropostaClassificazione, valida_risposta_modello

CARTELLA_PROMPT = Path(__file__).resolve().parents[2] / "prompts"
VERSIONE_PROMPT = "v1"
SOGLIA_CONFIDENZA = 0.7


@dataclass
class EsitoClassificazione:
    stato: str  # "da_confermare" oppure "manuale"
    motivo: str  # "proposta", "timeout", "provider_non_disponibile", "output_non_valido", "confidenza_bassa"
    proposta: Optional[PropostaClassificazione] = None


def costruisci_prompt(titolo: str, descrizione: str, versione: str = VERSIONE_PROMPT) -> str:
    modello = (CARTELLA_PROMPT / f"classificazione_{versione}.md").read_text(encoding="utf-8")
    # AC-4: email e telefoni non escono verso il modello
    return modello.replace("{titolo}", maschera(titolo)).replace("{descrizione}", maschera(descrizione))


def classifica_ticket(
    titolo: str,
    descrizione: str,
    provider: ClassificatoreProvider,
    soglia: float = SOGLIA_CONFIDENZA,
    versione_prompt: str = VERSIONE_PROMPT,
) -> EsitoClassificazione:
    try:
        testo = provider.classifica(costruisci_prompt(titolo, descrizione, versione_prompt))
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
