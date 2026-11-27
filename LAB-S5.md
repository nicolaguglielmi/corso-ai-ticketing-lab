# Sessione 5: lab

Fino a oggi il componente di classificazione "sembrava funzionare". Oggi lo misuriamo: un numero sul golden dataset, confrontato con i criteri di Laura. Poi miglioriamo il prompt e verifichiamo con i numeri se la versione 2 è davvero migliore. Infine diamo a Claude Code un accesso in sola lettura al ticketing con un server MCP.

Tre lab, tre formati:

| Lab | Formato | Chi scrive |
| --- | --- | --- |
| 5.1 Misura | Mob programming in plenaria | Uno di voi alla volta, a turni di 10 minuti; gli altri guidano |
| 5.2 Prompt v2 | Partenza guidata in plenaria, poi coppie nelle stanze | Una persona scrive, l'altra rivede; al checkpoint vi scambiate |
| 5.3 Server MCP | Partenza guidata in plenaria, poi coppie nelle stanze | Come nel 5.2 |

| Orario | Attività |
| --- | --- |
| 14:00 | Il percorso del corso e il glossario |
| 14:20 | Recap della sessione 4: come si misura un componente IA |
| 14:35 | Lab 5.1: la misura, in mob programming |
| 15:20 | Pausa |
| 15:30 | Migliorare un prompt con i numeri |
| 15:45 | Lab 5.2: prompt v2 e confronto |
| 16:30 | Plenaria: adottiamo la v2? |
| 16:45 | Pausa |
| 16:55 | MCP sul nostro ticketing |
| 17:05 | Lab 5.3: server MCP in sola lettura |
| 17:45 | Chiusura, dove siamo nel percorso, compiti |

## Prima di iniziare (5 minuti, prima del lab 5.1)

Prima fate commit di quello che resta sul branch `<nome>/s4`. Poi partite dal nuovo punto e portate con voi skill, specifiche e ADR:

```bash
cd corso-ai-ticketing-lab
git fetch --tags
git checkout -b <nome>/s5 s5-start
git checkout <nome>/s4 -- .claude/skills docs/specs docs/adr
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt  # novità: la libreria mcp, serve Python 3.10 o successivo
pytest -q                        # tutti verdi
python scripts/carica_esempi.py  # serve al lab 5.3
```

Se il secondo `git checkout` dice che un percorso non esiste, su `<nome>/s4` mancava quella cartella: va bene, andate avanti.

**Il codice di oggi parte dalla soluzione di riferimento del lab 4.1**, uguale per tutti: così i numeri della misura sono confrontabili tra le coppie. Il vostro codice della sessione 4 resta sul branch `<nome>/s4`.

Novità nel repository:

| File | Cosa contiene |
| --- | --- |
| `app/classificazione/schema.py`, `provider_simulato.py`, `servizio.py` | La soluzione di riferimento dei lab 3.1 e 4.1 |
| `prompts/classificazione_v1.md` | Il prompt v1 di riferimento |
| `docs/riferimento/specs/classificazione/` | Design, issue e tabella degli errori v1 di riferimento |
| `docs/riferimento/adr/ADR-001-esempio.md` | Un esempio di ADR sincrono contro asincrono |
| `data/risposte_registrate_v2.json` | Le risposte dello stesso modello con un prompt v2, per i 40 ticket |
| `requirements.txt` | Una dipendenza nuova: `mcp`, la libreria per scrivere server MCP in Python |
| `LAB-S5.md` | Queste istruzioni |

**Se vi bloccate qui**

- `git fetch` non raggiunge GitHub: scaricate lo zip https://github.com/nicolaguglielmi/corso-ai-ticketing-lab/archive/refs/tags/s5-start.zip
- `pip install` fallisce su `mcp`: controllate `python --version`. Sotto la 3.10 il lab 5.3 lo fate sul PC del compagno; i lab 5.1 e 5.2 funzionano lo stesso.

Regola d'aula: **nessun diff si accetta senza averlo letto.**

---

## Lab 5.1: la misura, in mob programming (45 minuti, plenaria)

**Obiettivo.** Un comando che passa i 40 ticket del golden dataset dal servizio vero e dice se il componente rispetta i criteri di Laura. Da qui in avanti ogni modifica al prompt o al codice si giudica con questo numero, non a occhio.

**Come funziona il mob programming.** Una persona è al volante: condivide lo schermo e scrive in Claude Code. Tutti gli altri sono navigatori: dicono cosa chiedere, leggono il diff, fermano il volante se qualcosa non torna. Ogni 10 minuti cambia il volante, in ordine alfabetico. Il docente facilita e non scrive. Chi è al volante scrive solo quello che decidono i navigatori.

**I criteri di Laura**, da `docs/richieste/classificazione-risposte-po.md`:

- categoria giusta in almeno 32 ticket su 40;
- nessun P1 proposto come P3 o P4;
- un ticket finito in coda manuale conta come errore.

### Turni

1. **Turno 1: i primi test (10 min).** In `tests/test_valutazione.py`, con ticket e risposte scritti nel test:
   - `test_proposta_giusta_conta_come_corretta`;
   - `test_ticket_in_coda_manuale_conta_come_errore`.

   Lanciate `pytest`: devono fallire, perché la funzione non c'è ancora.
2. **Turno 2: la funzione (10 min).** In `app/classificazione/valutazione.py` una funzione `valuta(golden, risposte, soglia)` che per ogni ticket crea un `ProviderSimulato` con la risposta registrata, chiama `classifica_ticket` e conta proposte, ticket in coda manuale per motivo e categorie giuste. Usa il servizio vero: la misura deve passare dalla stessa validazione e dalla stessa soglia della produzione.
3. **Turno 3: il criterio che Laura non accetta (10 min).** Prima il test `test_p1_proposto_come_p3_viene_segnalato`, poi il codice. Aggiungete `supera_criteri`, vero solo se i due criteri di Laura sono rispettati.
4. **Turno 4: il comando e la baseline (15 min).** `scripts/valuta.py` stampa il rapporto per un file di risposte:

   ```bash
   python scripts/valuta.py data/risposte_registrate.json
   ```

   Leggete i numeri insieme. Poi fissateli in un test, `test_baseline_v1_sulle_risposte_registrate`: se domani qualcuno cambia il servizio e la baseline si sposta, ve ne accorgete.

### Fatto quando

- `pytest` è verde e i test del turno 1 e 3 li avete visti fallire;
- il comando stampa proposte, coda manuale, categorie giuste su 40, P1 sottovalutati e l'esito dei criteri di Laura;
- sapete dire a voce perché la v1 non supera i criteri.

### Alla fine del lab: tutti con lo stesso codice

Il codice l'ha scritto un solo PC. Per ripartire tutti uguali nel lab 5.2 prendete la versione di riferimento:

```bash
git fetch origin soluzione-lab-5.1
git checkout FETCH_HEAD -- app/classificazione/valutazione.py scripts/valuta.py tests/test_valutazione.py
pytest -q
```

---

## Lab 5.2: prompt v2 e confronto (45 minuti, partenza in plenaria e poi coppie)

**Obiettivo.** Una versione 2 del prompt che corregge gli errori della v1, e la prova con i numeri che è migliore. "Migliore" vuol dire: supera i criteri di Laura e non rompe quello che prima funzionava.

### Partenza guidata (5 minuti, plenaria)

Tutti insieme: lanciate la misura sulla v1, aprite la lista degli errori e dividetela in due gruppi: errori che un prompt può correggere ed errori che il prompt non vede. Poi andate nelle stanze.

### Passi (nelle stanze)

1. **Leggere gli errori (5 min).** Per ogni errore della v1 scrivete la causa probabile. Il ticket G05 è troncato e il G33 non ha la priorità: un prompt diverso li correggerebbe? Cosa invece sì?
2. **Prompt v2 (15 min).** Copiate `prompts/classificazione_v1.md` in `prompts/classificazione_v2.md` e cambiate solo la copia. La v1 resta com'è: è la versione che state misurando. Aggiungete una regola per ogni causa che avete trovato, per esempio sul driver di stampa, sulla parola "urgente", sulla VPN che rifiuta la password, sul testo prima del JSON. Cambiate anche il titolo in "versione 2".

   **Checkpoint alle 16:10: scambio dei ruoli.**
3. **Il servizio sceglie la versione (10 min).** Prima il test, in `tests/test_servizio_versione.py`: con `versione_prompt="v2"` il prompt ricevuto dal provider simulato contiene "versione 2"; senza parametro resta la v1. Poi il codice in `servizio.py`.
4. **Prova e confronto (10 min).**
   - Fate da modello con Claude Code sui ticket che la v1 sbagliava e su due che la v1 azzeccava, G03 e G34:
     > Applica il prompt in prompts/classificazione_v2.md al ticket G24 di data/golden_dataset.json. Rispondi solo con il JSON richiesto dal prompt.
   - Poi la misura completa con le risposte registrate di un prompt v2 sui 40 ticket:
     ```bash
     python scripts/valuta.py data/risposte_registrate.json data/risposte_registrate_v2.json
     ```
   - Scrivete in `docs/specs/classificazione/confronto-v1-v2.md` una tabella con i numeri della v1 e della v2, i ticket migliorati, le regressioni e quanto costa in più la v2. Le regole nuove allungano il prompt: contate quanti token in più e usate i prezzi di `docs/stime-costo-latenza.md`.

### Consegna

`prompts/classificazione_v2.md`, il test e il codice della versione, `confronto-v1-v2.md` nel branch `<nome>/s5`.

### Fatto quando

- la v1 è ancora nel repository, invariata;
- `pytest` è verde;
- il confronto ha i numeri delle due versioni, almeno una regressione spiegata e una proposta: adottiamo la v2 sì o no, e perché.

### Se vi bloccate

- Non sapete che regole scrivere: rileggete `docs/categorie.md`, i casi dubbi sono già decisi lì.
- Il prompt v2 è diventato lungo il doppio: va bene per oggi, ma annotatelo nel confronto, pesa sul costo.
- Claude Code modifica `classificazione_v1.md` invece della copia: fermatelo e ripristinate con `git checkout -- prompts/classificazione_v1.md`.

### Per chi finisce prima

1. La misura di Laura vede il G03 passato da P1 a P2? Proponete un terzo criterio e scrivete il test che lo misura.
2. Provate la soglia a 0,6 e a 0,8 con la v2: quante proposte, quanti errori? Quale soglia scegliereste e perché?

---

## Lab 5.3: server MCP in sola lettura (40 minuti, partenza in plenaria e poi coppie)

**Obiettivo.** Claude Code può leggere i ticket del nostro ticketing e la base di conoscenza, senza poter scrivere niente e senza vedere email e telefoni. È il primo passo verso l'agente della sessione 6.

### Partenza guidata (5 minuti, plenaria)

Tutti insieme controllate che `python scripts/carica_esempi.py` abbia creato `ticketing.db` e che `python -c "import mcp"` non dia errori.

La libreria `mcp` installata è la versione 2. Claude Code a volte scrive codice per la versione 1 (`from mcp.server.fastmcp import FastMCP`), che non funziona più. Le righe giuste sono queste:

```python
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

server = MCPServer("ticketing")

@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
def elenca_ticket(stato: str | None = None) -> list[dict]:
    """La docstring è la descrizione che legge il modello: scrivetela bene."""
    ...

if __name__ == "__main__":
    server.run()
```

### Passi (nelle stanze)

1. **Test e server (15 min).** Prima i test, in `tests/test_mcp_ticketing.py`: una funzione che maschera email e telefoni, e `elenca_ticket` che non restituisce `email_richiedente`. Poi `app/mcp_ticketing.py` con tre strumenti:
   - `elenca_ticket(stato, categoria)`: id, titolo, stato, categoria e priorità;
   - `leggi_ticket(ticket_id)`: anche descrizione e commenti, con email e telefoni mascherati;
   - `cerca_kb(parola)`: gli articoli di `docs/kb/` che contengono la parola.

   Il database si apre in sola lettura: `sqlite3.connect(f"file:{percorso}?mode=ro", uri=True)`. Nessuno strumento scrive.

   **Checkpoint alle 17:25: scambio dei ruoli.**
2. **Registrazione e prova (10 min).** Dalla cartella del repository, fuori da Claude Code:
   ```bash
   claude mcp add ticketing -- "$PWD/.venv/bin/python" "$PWD/app/mcp_ticketing.py"
   # Windows: claude mcp add ticketing -- "$PWD\.venv\Scripts\python.exe" "$PWD\app\mcp_ticketing.py"
   ```
   Il file viene avviato da un'altra cartella: in cima al server aggiungete la radice del repository a `sys.path`, come fa `scripts/carica_esempi.py`. Riaprite Claude Code, digitate `/mcp` e controllate che `ticketing` sia connesso. Poi:
   > Quali ticket aperti riguardano la VPN? Per ognuno indicami l'articolo della base di conoscenza più utile.
3. **Cosa entra nel contesto (10 min).** Chiedete a Claude Code di leggere i ticket 16 e 18. Cosa arriva nel contesto del modello? Il 18 contiene un tentativo di prompt injection, il 16 un dato sanitario. Annotate in `docs/specs/mcp-ticketing/rischi.md` cosa avete visto e una contromisura per ciascuno.

### Consegna

Server, test e `rischi.md` nel branch `<nome>/s5`.

### Fatto quando

- `pytest` è verde e nessun test vede una `@` o un numero di telefono nell'output;
- `/mcp` mostra il server connesso con tre strumenti;
- `rischi.md` ha almeno due rischi con una contromisura.

### Se vi bloccate

- `/mcp` dice che il server non parte: lanciate a mano il comando della registrazione. Se si blocca senza errori, il server è partito e sta aspettando Claude Code: va bene, interrompete con Ctrl+C. Se dà un errore, è quello da correggere.
- `no such table: tickets`: manca il database, lanciate `python scripts/carica_esempi.py`.
- Avete registrato il comando sbagliato: `claude mcp remove ticketing` e ripetete.

### Per chi finisce prima

1. Mascherate anche i dati sanitari nella descrizione, come chiede Laura per i dati che escono. Un test con il ticket 16.
2. Aggiungete una risorsa MCP con `docs/categorie.md` e chiedete a Claude Code di usarla per controllare una categoria.

---

## Compiti per venerdì 4/12

**Esercizio individuale: ADR sull'adozione del prompt v2 (30 minuti, da soli).** Scrivete `docs/adr/ADR-002-<nome>.md` partendo da `docs/templates/adr.md`: adottiamo il prompt v2 al posto del v1?

1. Mettete nella tabella dei numeri le categorie giuste, i P1 sottovalutati, le regressioni e il costo mensile delle due versioni.
2. Dite cosa fareste delle regressioni: le accettate, le correggete con una v3 o cambiate la misura?
3. Decidete, citando almeno un numero.

Se non avete finito il lab 5.2 o 5.3, completateli prima: nella sessione 6 il server MCP diventa uno strumento di un agente, e la sicurezza conterà più di oggi.

Prima della chiusura:

```bash
git add -A
git commit -m "Sessione 5: misura, prompt v2, server MCP in sola lettura"
```
