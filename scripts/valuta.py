"""Misura il classificatore sul golden dataset con un file di risposte registrate.

Uso:
    python scripts/valuta.py data/risposte_registrate.json
    python scripts/valuta.py data/risposte_registrate.json data/risposte_registrate_v2.json
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.classificazione.valutazione import MINIMO_CATEGORIE_CORRETTE, valuta  # noqa: E402

GOLDEN = Path(__file__).resolve().parent.parent / "data" / "golden_dataset.json"


def stampa(nome, r):
    print(f"\n== {nome}")
    print(f"Proposte: {r.proposte}/{r.totale}   Coda manuale: {r.totale - r.proposte} {r.manuali}")
    print(f"Categoria corretta: {r.categoria_corretta}/{r.totale} (minimo {MINIMO_CATEGORIE_CORRETTE})")
    print(f"Priorità corretta: {r.priorita_corretta}/{r.totale}")
    print(f"P1 proposti come P3 o P4: {r.p1_sottovalutati or 'nessuno'}")
    print(f"Criteri di Laura: {'SUPERATI' if r.supera_criteri else 'NON SUPERATI'}")
    for e in r.errori:
        print(f"  {e['id']}: atteso {e['atteso']}, ottenuto {e['ottenuto']}")


def main(percorsi):
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    rapporti = {}
    for p in percorsi:
        risposte = json.loads(Path(p).read_text(encoding="utf-8"))["risposte"]
        rapporti[p] = valuta(golden, risposte)
        stampa(p, rapporti[p])
    if len(rapporti) == 2:
        (a, ra), (b, rb) = rapporti.items()
        ea = {e["id"] for e in ra.errori}
        eb = {e["id"] for e in rb.errori}
        print(f"\nCorretti in {b} e sbagliati in {a}: {sorted(ea - eb)}")
        print(f"Regressioni, corretti in {a} e sbagliati in {b}: {sorted(eb - ea)}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["data/risposte_registrate.json"])
