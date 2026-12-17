"""Misura il suggeritore KB sul golden dataset con il criterio di Laura.

Uso: python scripts/valuta_kb.py
"""

import json
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE))

from app.suggerimento_kb import suggerisci  # noqa: E402


def valuta(golden, attesi, suggeritore=suggerisci):
    trovati, sbagliati, mancati = [], [], []
    for t in golden:
        atteso = attesi[t["id"]]
        ottenuto = suggeritore(t["titolo"], t["descrizione"])
        if ottenuto and ottenuto == atteso:
            trovati.append(t["id"])
        elif ottenuto:
            sbagliati.append((t["id"], atteso, ottenuto))
        elif atteso:
            mancati.append((t["id"], atteso))
    con_articolo = sum(1 for v in attesi.values() if v)
    supera = len(trovati) >= 9 and len(sbagliati) <= 2
    return {"trovati": trovati, "sbagliati": sbagliati, "mancati": mancati,
            "con_articolo": con_articolo, "supera_criterio": supera}


def main():
    golden = json.loads((RADICE / "data" / "golden_dataset.json").read_text(encoding="utf-8"))
    attesi = json.loads((RADICE / "data" / "kb_golden.json").read_text(encoding="utf-8"))["attesi"]
    r = valuta(golden, attesi)
    print(f"Trovati: {len(r['trovati'])}/{r['con_articolo']} (minimo 9)")
    print(f"Sbagliati: {len(r['sbagliati'])}/{len(golden)} (massimo 2)")
    for i, atteso, ottenuto in r["sbagliati"]:
        print(f"  {i}: atteso {atteso}, suggerito {ottenuto}")
    for i, atteso in r["mancati"]:
        print(f"  {i}: mancato {atteso}")
    print("Criterio di Laura:", "SUPERATO" if r["supera_criterio"] else "NON SUPERATO")


if __name__ == "__main__":
    main()
