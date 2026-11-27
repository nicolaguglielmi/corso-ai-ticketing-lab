"""Misura del componente di classificazione sul golden dataset.

Ogni ticket passa dal servizio vero (prompt, validazione, soglia, fallback) con un
provider simulato che restituisce la risposta registrata. Il ticket in coda manuale
conta come errore: è la regola di misura decisa da Laura.
"""

from dataclasses import dataclass, field
from typing import Dict, List

from app.classificazione.provider_simulato import ProviderSimulato
from app.classificazione.servizio import SOGLIA_CONFIDENZA, classifica_ticket

MINIMO_CATEGORIE_CORRETTE = 32  # 8 su 10 dei 40 ticket


@dataclass
class Rapporto:
    totale: int = 0
    proposte: int = 0
    manuali: Dict[str, int] = field(default_factory=dict)
    categoria_corretta: int = 0
    priorita_corretta: int = 0
    p1_sottovalutati: List[str] = field(default_factory=list)
    errori: List[dict] = field(default_factory=list)

    @property
    def supera_criteri(self) -> bool:
        return (
            self.categoria_corretta >= MINIMO_CATEGORIE_CORRETTE
            and not self.p1_sottovalutati
        )


def valuta(golden: List[dict], risposte: Dict[str, str], soglia: float = SOGLIA_CONFIDENZA) -> Rapporto:
    rapporto = Rapporto(totale=len(golden))
    for ticket in golden:
        provider = ProviderSimulato(risposta=risposte[ticket["id"]])
        esito = classifica_ticket(ticket["titolo"], ticket["descrizione"], provider, soglia)
        atteso = f"{ticket['categoria_attesa']} {ticket['priorita_attesa']}"

        if esito.proposta is None:
            rapporto.manuali[esito.motivo] = rapporto.manuali.get(esito.motivo, 0) + 1
            rapporto.errori.append({"id": ticket["id"], "atteso": atteso, "ottenuto": f"manuale ({esito.motivo})"})
            continue

        rapporto.proposte += 1
        categoria = esito.proposta.categoria.value
        priorita = esito.proposta.priorita.value
        if categoria == ticket["categoria_attesa"]:
            rapporto.categoria_corretta += 1
        if priorita == ticket["priorita_attesa"]:
            rapporto.priorita_corretta += 1
        if ticket["priorita_attesa"] == "P1" and priorita in ("P3", "P4"):
            rapporto.p1_sottovalutati.append(ticket["id"])
        if categoria != ticket["categoria_attesa"] or priorita != ticket["priorita_attesa"]:
            rapporto.errori.append({"id": ticket["id"], "atteso": atteso, "ottenuto": f"{categoria} {priorita}"})
    return rapporto
