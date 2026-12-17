"""Suggerimento dell'articolo della base di conoscenza (soluzione di riferimento del progetto di gruppo).

Senza modello: regole a parole chiave, con esclusioni per i casi dubbi decisi da Laura.
Meglio nessun suggerimento che uno sbagliato: un articolo esce solo se una regola
lo indica senza ambiguità.
"""

import re
from pathlib import Path
from typing import Optional

KB = Path(__file__).resolve().parents[1] / "docs" / "kb"

# Per ogni articolo: parole che lo indicano e parole che lo escludono.
REGOLE = {
    "KB-001": {
        "indica": [r"password", r"account (è )?bloccat", r"credenziali"],
        "esclude": [r"wi-?fi", r"ospit"],
    },
    "KB-002": {
        "indica": [r"\bvpn\b"],
        "esclude": [r"password", r"credenziali"],
    },
    "KB-003": {
        "indica": [r"stampa", r"stampant"],
        "esclude": [],
    },
    "KB-004": {
        "indica": [r"vorrei (un|una) ", r"posso averne", r"nuovo laptop", r"secondo monitor", r"sedia", r"tastiera"],
        "esclude": [r"non si accende", r"docking", r"installare", r"programma"],
    },
    "KB-005": {
        "indica": [r"\bgst-\d{3}\b"],
        "esclude": [],
    },
}


def suggerisci(titolo: str, descrizione: str) -> Optional[str]:
    """Restituisce il codice dell'articolo più adatto, oppure None se nessuno è pertinente."""
    testo = f"{titolo}\n{descrizione}".lower()
    candidati = [
        codice
        for codice, regola in REGOLE.items()
        if any(re.search(p, testo) for p in regola["indica"])
        and not any(re.search(p, testo) for p in regola["esclude"])
    ]
    # Due articoli diversi indicati insieme: il caso è dubbio, meglio non suggerire.
    return candidati[0] if len(candidati) == 1 else None


def titolo_articolo(codice: str) -> str:
    file = next(KB.glob(f"{codice}-*.md"))
    return file.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
