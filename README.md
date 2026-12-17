# Ticketing interno: repository del corso

Repository del corso "Design e integrazione di soluzioni IA-enabled". Contiene un sistema di ticketing interno, API REST in Python con FastAPI e SQLite. Durante il corso ci abbiamo aggiunto, una sessione alla volta, un componente che propone categoria, priorità e bozza di risposta, la misura sul golden dataset, un server MCP in sola lettura, test avversariali e il suggerimento dell'articolo della base di conoscenza.

## Requisiti

- Python 3.11 o superiore
- Git
- Claude Code installato e autenticato

## Scaricare il repository

La prima volta:

```bash
git clone https://github.com/nicolaguglielmi/corso-ai-ticketing-lab.git
cd corso-ai-ticketing-lab
git checkout -b <nome>/s1 s1-start
```

Ogni lezione ha un punto di partenza (`s1-start`, `s2-start` e così via) che si aggiunge al repository prima dell'incontro. Il tag di una lezione contiene anche le soluzioni dei lab precedenti, così chi resta indietro riparte allineato:

```bash
git fetch --tags
git checkout -b <nome>/s2 s2-start
```

Calendario, avvisi e materiali sono nell'agenda del corso:
https://docs.google.com/document/d/1LLEUcFKwNrcOZavjMW7vbQtu0467KHFGSmE2YHINh3w/edit?usp=sharing

## Avvio

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
pytest                                   # la suite deve essere verde
python scripts/carica_esempi.py          # carica 20 ticket di esempio
uvicorn app.main:app --reload            # API su http://127.0.0.1:8000/docs
```

## Struttura

```
app/                codice dell'API
app/classificazione/ componente di classificazione: schema, provider, servizio, misura
app/mcp_ticketing.py server MCP in sola lettura (sessione 5)
app/suggerimento_kb.py suggerimento dell'articolo KB (sessione 7)
tests/              test automatici (pytest)
docs/               processo di supporto, categorie, architettura, base di conoscenza (kb/),
                    template SDD (templates/), richieste del product owner (richieste/), specifiche (specs/),
                    materiali di riferimento (riferimento/), stime di costo e latenza
data/               ticket di esempio, golden dataset di 40 ticket, risposte registrate del modello,
                    articoli KB attesi
prompts/            prompt versionati
scripts/            carica_esempi.py, valuta.py (misura della classificazione), valuta_kb.py
.github/workflows/  CI: pytest a ogni pull request
CLAUDE.md           istruzioni di progetto per Claude Code
NOTE.md             il tuo diario di lab
```

## Lab

| Sessione | Tema | Istruzioni | Punto di partenza |
| --- | --- | --- | --- |
| 1 | Capire un repository con Claude Code, CLAUDE.md, MCP | [LAB-S1.md](LAB-S1.md) | `s1-start` |
| 2 | Dal vibe coding alla specifica | [LAB-S2.md](LAB-S2.md), soluzioni della 1 in [SOLUZIONI-S1.md](SOLUZIONI-S1.md) | `s2-start` |
| 3 | Le skill SDD e la specifica della classificazione | [LAB-S3.md](LAB-S3.md), skill di riferimento in [docs/riferimento/](docs/riferimento/README.md) | `s3-start` |
| 4 | Dal design al primo codice | [LAB-S4.md](LAB-S4.md) | `s4-start` |
| 5 | Misurare e collegare: golden dataset, prompt v2, server MCP | [LAB-S5.md](LAB-S5.md) | `s5-start` |
| 6 | Agenti e sicurezza: subagent revisore, test avversariali, CI | [LAB-S6.md](LAB-S6.md) | `s6-start` |
| 7 | Progetto di gruppo: il suggerimento dell'articolo KB | [LAB-S7.md](LAB-S7.md) | `s7-start` |
| 8 | Demo, test finale, roadmap | [LAB-S8.md](LAB-S8.md) | `s8-start` |

Le soluzioni di riferimento di ogni sessione sono nel tag della sessione successiva; quelle della sessione 7 sono in `s8-start`.
