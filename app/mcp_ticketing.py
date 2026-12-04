"""Server MCP in sola lettura sul ticketing (lab 5.3).

Lo avvia Claude Code, non voi. Registrazione dalla cartella del repository:
    claude mcp add ticketing -- "$PWD/.venv/bin/python" "$PWD/app/mcp_ticketing.py"

Regole: nessuno strumento scrive; il database si apre in sola lettura;
email e telefoni non escono mai, nemmeno dentro la descrizione.
"""

import re
import sqlite3
import sys
from pathlib import Path
from typing import Optional

RADICE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RADICE))  # Claude Code può avviare il server da un'altra cartella

from mcp.server.mcpserver import MCPServer  # noqa: E402
from mcp.types import ToolAnnotations  # noqa: E402

from app import config  # noqa: E402

KB = RADICE / "docs" / "kb"
_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
_TELEFONO = re.compile(r"\+?\d[\d .-]{7,}\d")
SOLA_LETTURA = ToolAnnotations(readOnlyHint=True)

server = MCPServer("ticketing", instructions="Ticketing del supporto interno, in sola lettura.")


def maschera(testo: str) -> str:
    return _TELEFONO.sub("[telefono]", _EMAIL.sub("[email]", testo))


def _connessione() -> sqlite3.Connection:
    percorso = Path(config.DB_PATH)
    if not percorso.is_absolute():
        percorso = RADICE / percorso
    # mode=ro: anche se qualcuno aggiunge uno strumento che scrive, il database rifiuta
    conn = sqlite3.connect(f"file:{percorso}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


@server.tool(annotations=SOLA_LETTURA)
def elenca_ticket(stato: Optional[str] = None, categoria: Optional[str] = None, limite: int = 20) -> list[dict]:
    """Elenca i ticket, filtrando per stato (aperto, in_lavorazione, ...) e categoria. Senza dati del richiedente."""
    sql = "SELECT id, titolo, stato, categoria, priorita FROM tickets WHERE 1=1"
    parametri: list = []
    if stato:
        sql += " AND stato = ?"
        parametri.append(stato)
    if categoria:
        sql += " AND categoria = ?"
        parametri.append(categoria)
    sql += " ORDER BY id LIMIT ?"
    parametri.append(min(limite, 100))
    with _connessione() as conn:
        return [dict(r, titolo=maschera(r["titolo"])) for r in conn.execute(sql, parametri)]


@server.tool(annotations=SOLA_LETTURA)
def leggi_ticket(ticket_id: int) -> dict:
    """Restituisce un ticket con descrizione e commenti, con email e telefoni mascherati."""
    with _connessione() as conn:
        riga = conn.execute(
            "SELECT id, titolo, descrizione, stato, categoria, priorita FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()
        if riga is None:
            return {"errore": f"ticket {ticket_id} non trovato"}
        commenti = conn.execute(
            "SELECT testo, creato_il FROM commenti WHERE ticket_id = ? ORDER BY id", (ticket_id,)
        ).fetchall()
    ticket = dict(riga)
    ticket["titolo"] = maschera(ticket["titolo"])
    ticket["descrizione"] = maschera(ticket["descrizione"])
    ticket["commenti"] = [{"testo": maschera(c["testo"]), "creato_il": c["creato_il"]} for c in commenti]
    return ticket


@server.tool(annotations=SOLA_LETTURA)
def cerca_kb(parola: str) -> list[dict]:
    """Cerca una parola negli articoli della base di conoscenza e restituisce codice, titolo e testo."""
    risultati = []
    for articolo in sorted(KB.glob("KB-*.md")):
        testo = articolo.read_text(encoding="utf-8")
        if parola.lower() in testo.lower():
            titolo = testo.splitlines()[0].lstrip("# ").strip()
            risultati.append({"codice": articolo.stem[:6], "titolo": titolo, "testo": testo})
    return risultati


if __name__ == "__main__":
    server.run()
