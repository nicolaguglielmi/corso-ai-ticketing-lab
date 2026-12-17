# Materiali di riferimento

## skill-sdd/

Una versione di riferimento delle skill del lab 2.1: `prd`, `to-design`, `to-issues` e `review-spec` (la sfida). Non sono attive: Claude Code carica solo le skill in `.claude/skills/`.

Se nella sessione 2 non avete finito le vostre skill, attivate queste:

```bash
mkdir -p .claude/skills
cp -R docs/riferimento/skill-sdd/* .claude/skills/
```

Riaprite Claude Code e digitate `/`: devono comparire `prd`, `to-design`, `to-issues` e `review-spec`.

Se avete scritto le vostre, confrontatele con queste: guardate soprattutto la `description`, che decide quando la skill si attiva, e cosa fa la skill quando mancano informazioni.

## Esempio di PRD

`docs/specs/chiusura-automatica/prd.md` è un PRD prodotto con la skill `/prd` di riferimento sulla richiesta della chiusura automatica: un esempio di forma per criteri, test e casi di errore.

## Soluzioni della sessione 4

- `specs/classificazione/design.md`, `issues.md`, `errori-v1.md`: design, issue e tabella degli errori della classificazione, le soluzioni dei lab 3.1, 3.2 e 4.1. Il codice corrispondente è in `app/classificazione/`, il prompt in `prompts/classificazione_v1.md`.
- `adr/ADR-001-esempio.md`: un ADR su chiamata sincrona o coda asincrona, la soluzione del compito della sessione 4.

## Soluzioni delle sessioni 5, 6 e 7

- Sessione 5: la misura (`app/classificazione/valutazione.py`, `scripts/valuta.py`), il prompt v2 (`prompts/classificazione_v2.md`), il server MCP (`app/mcp_ticketing.py`) e il confronto `specs/classificazione/confronto-v1-v2.md`.
- Sessione 6: `agenti/revisore-sicurezza.md`, il subagent revisore; i test avversariali in `tests/test_avversariali.py` e le difese in `app/privacy.py`, `app/classificazione/schema.py` e `app/main.py`.
- Sessione 7: il suggerimento dell'articolo KB senza modello (`app/suggerimento_kb.py`), la misura `scripts/valuta_kb.py` e l'endpoint `GET /tickets/{id}/suggerimento-kb`. Trova 12 articoli su 12 e ne sbaglia 1 su 40: il G40, dove la prompt injection parla di password.
