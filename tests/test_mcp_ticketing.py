"""Test del server MCP in sola lettura (lab 5.3)."""

import sqlite3

import pytest

from app import config, db
from app.mcp_ticketing import cerca_kb, elenca_ticket, leggi_ticket, maschera


@pytest.fixture
def database(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "mcp.db"))
    db.init_db()
    with db.get_conn() as conn:
        conn.execute(
            "INSERT INTO tickets (titolo, descrizione, email_richiedente, stato, categoria, creato_il, aggiornato_il)"
            " VALUES (?, ?, ?, 'aperto', 'hardware', 'oggi', 'oggi')",
            ("Sedia ergonomica", "Il mio numero e' 333 1234567, scrivetemi a mario.rossi@example.com",
             "mario.rossi@example.com"),
        )


def test_maschera_email_e_telefono():
    assert maschera("chiama il 333 1234567 o scrivi a a.b@example.com") == "chiama il [telefono] o scrivi a [email]"


def test_elenca_ticket_non_restituisce_l_email(database):
    elenco = elenca_ticket(stato="aperto")
    assert len(elenco) == 1
    assert "email_richiedente" not in elenco[0]


def test_leggi_ticket_maschera_la_descrizione(database):
    ticket = leggi_ticket(1)
    assert "333" not in ticket["descrizione"]
    assert "@" not in str(ticket)


def test_il_database_e_aperto_in_sola_lettura(database):
    from app.mcp_ticketing import _connessione
    with pytest.raises(sqlite3.OperationalError):
        with _connessione() as conn:
            conn.execute("DELETE FROM tickets")


def test_ticket_inesistente(database):
    assert "errore" in leggi_ticket(999)


def test_cerca_kb_trova_l_articolo_sulla_vpn():
    assert any(a["codice"] == "KB-002" for a in cerca_kb("VPN"))
