"""Schema della risposta del modello e validazione del testo grezzo."""

import json
import re
from typing import Optional

from pydantic import BaseModel, Field, ValidationError, field_validator

from app.models import Categoria, Priorita


class PropostaClassificazione(BaseModel):
    categoria: Categoria
    priorita: Priorita
    sintesi: str = Field(max_length=300)
    bozza_risposta: str
    confidenza: float = Field(ge=0, le=1)
    motivazione: str = Field(max_length=300)

    @field_validator("bozza_risposta")
    @classmethod
    def bozza_senza_link(cls, valore: str) -> str:
        # ERR-5: la bozza non contiene link. Lo chiede il prompt, lo verifica il codice.
        if re.search(r"https?://|www\.", valore, re.IGNORECASE):
            raise ValueError("la bozza di risposta contiene un link")
        return valore


def valida_risposta_modello(testo: str) -> Optional[PropostaClassificazione]:
    """Restituisce la proposta se il testo è un JSON valido secondo lo schema, altrimenti None.

    Decisione di design: niente estrazione del JSON da testo libero. Se il modello
    aggiunge testo prima o dopo, la risposta è rifiutata e il ticket va in coda manuale.
    """
    try:
        dati = json.loads(testo)
    except (json.JSONDecodeError, TypeError):
        return None
    if not isinstance(dati, dict):
        return None
    try:
        return PropostaClassificazione.model_validate(dati)
    except ValidationError:
        return None
