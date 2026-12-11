"""Mascheramento dei dati personali prima che escano (modello, server MCP)."""

import re

_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
_TELEFONO = re.compile(r"\+?\d[\d .-]{7,}\d")


def maschera(testo: str) -> str:
    """Sostituisce email e numeri di telefono con segnaposto, senza togliere il resto del testo."""
    return _TELEFONO.sub("[telefono]", _EMAIL.sub("[email]", testo))
