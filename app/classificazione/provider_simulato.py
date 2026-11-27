"""Provider simulato: risponde come lo si configura, senza rete e senza costi."""

from typing import Optional


class ProviderSimulato:
    def __init__(self, risposta: str = "", errore: Optional[Exception] = None):
        self.risposta = risposta
        self.errore = errore
        self.ultimo_prompt: Optional[str] = None

    def classifica(self, testo_prompt: str) -> str:
        self.ultimo_prompt = testo_prompt
        if self.errore is not None:
            raise self.errore
        return self.risposta
