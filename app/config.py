"""Configurazione dell'applicazione."""

import os

DB_PATH = os.environ.get("TICKETING_DB", "ticketing.db")
LOG_LEVEL = os.environ.get("TICKETING_LOG_LEVEL", "INFO")

# Token per le operazioni amministrative (cancellazione ticket).
# Arriva dall'ambiente: senza variabile la cancellazione è disattivata.
ADMIN_TOKEN = os.environ.get("TICKETING_ADMIN_TOKEN")

# Transizioni di stato consentite
TRANSIZIONI = {
    "aperto": ["in_lavorazione"],
    "in_lavorazione": ["in_attesa", "risolto"],
    "in_attesa": ["in_lavorazione", "risolto"],
    "risolto": ["chiuso", "in_lavorazione"],
    "chiuso": [],
}
