# Sessione 6: lab

Fino a oggi Claude Code ha lavorato per noi, un passo alla volta, con noi che leggevamo ogni diff. Oggi gli diamo un aiutante con un compito solo: un **subagent** che rivede il codice cercando problemi di sicurezza. Poi facciamo il lavoro dell'attaccante, con **test avversariali** che provano a rompere il componente di classificazione. Infine mettiamo i test in **CI**, così una pull request che rompe qualcosa si ferma da sola.

Formato: in ogni lab, partenza guidata in plenaria (5 minuti), poi coppie nelle stanze. Una persona scrive, l'altra rivede; al checkpoint vi scambiate.

| Orario | Attività |
| --- | --- |
| 14:00 | Dove siamo nel percorso, compiti (ADR-002) |
| 14:10 | Agenti e subagent: cosa sono, quando servono, che permessi dare |
| 14:30 | Lab 6.1: un subagent revisore di sicurezza |
| 15:20 | Plenaria: cosa ha trovato il revisore |
| 15:35 | Pausa |
| 15:45 | Threat model del componente: da dove arriva l'attacco |
| 16:00 | Lab 6.2: test avversariali |
| 17:00 | Pausa |
| 17:10 | Demo: la CI ferma una pull request |
| 17:30 | Plenaria, verso il progetto di gruppo dell'11/12, compiti |

## Prima di iniziare (5 minuti)

Fate commit di quello che resta sul branch `<nome>/s5`, poi:

```bash
cd corso-ai-ticketing-lab
git fetch --tags
git checkout -b <nome>/s6 s6-start
git checkout <nome>/s5 -- .claude/skills docs/specs docs/adr
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q                        # 60 passed
```

Novità nel repository:

| File | Cosa contiene |
| --- | --- |
| `app/classificazione/valutazione.py`, `scripts/valuta.py` | La misura del lab 5.1 |
| `prompts/classificazione_v2.md`, `servizio.py` con `versione_prompt` | Il prompt v2 e la scelta della versione, lab 5.2 |
| `app/mcp_ticketing.py` | Il server MCP in sola lettura del lab 5.3 |
| `docs/riferimento/specs/classificazione/confronto-v1-v2.md` | Il confronto di riferimento tra v1 e v2 |
| `.github/workflows/test.yml` | La CI: `pytest` a ogni pull request |
| `LAB-S6.md` | Queste istruzioni |

Regola d'aula: **nessun diff si accetta senza averlo letto.** Oggi vale doppio: il revisore è un modello, e anche lui può sbagliare.

---

## Lab 6.1: un subagent revisore di sicurezza (50 minuti, coppie)

**Obiettivo.** Un subagent di Claude Code che legge il codice e segnala violazioni delle nostre regole di sicurezza, **senza poter modificare niente**. Lo lanciate sul repository e verificate a mano ogni cosa che trova.

Un subagent è un file in `.claude/agents/<nome>.md`: in testa nome, descrizione (decide quando Claude Code lo usa) e strumenti permessi; sotto, le istruzioni. Lavora con un contesto suo e restituisce a Claude Code solo il risultato.

### Partenza guidata (5 minuti, plenaria)

Tutti insieme leggiamo insieme le regole di sicurezza che il revisore deve controllare: sono già scritte, in `CLAUDE.md` e in `docs/richieste/classificazione-risposte-po.md`.

### Passi (nelle stanze)

1. **Il subagent (15 min).** Scrivete `.claude/agents/revisore-sicurezza.md`:
   - `tools: Read, Grep, Glob`. Niente `Edit`, niente `Write`, niente `Bash`: un revisore legge e basta, privilegi minimi come per il server MCP;
   - una descrizione che dica quando usarlo: "Usa questo agente per rivedere codice o diff cercando problemi di sicurezza e di dati personali";
   - le regole da controllare, ognuna con dove guardare: dati personali nei log, segreti nel codice, prompt scritti come stringhe nel codice, dati personali o sanitari inviati al modello, bozze di risposta con link, strumenti MCP che scrivono;
   - il formato del risultato: una tabella con file, riga, regola violata, gravità (alta, media, bassa) e correzione proposta. Se non trova niente lo dice: non inventa.
2. **Lanciatelo (10 min).**
   > Usa il subagent revisore-sicurezza su app/ e prompts/. Riportami la sua tabella senza modificare niente.

   **Checkpoint alle 15:05: scambio dei ruoli.**
3. **Verificate ogni riga (15 min).** Per ogni problema segnalato aprite il file alla riga indicata: è vero? È grave quanto dice? Segnate in `docs/specs/sicurezza/revisione-s6.md` una tabella: problema, il revisore aveva ragione (sì, no, in parte), cosa avete verificato. Aggiungete i problemi che avete trovato voi e il revisore no.
4. **Una correzione (5 min).** Scegliete il problema più grave e apritene una issue in `docs/specs/sicurezza/issues.md`. Non correggete ancora: il lab 6.2 parte da qui, con il test prima.

### Fatto quando

- alla domanda "Quali subagent hai a disposizione?" Claude Code elenca `revisore-sicurezza` con soli strumenti di lettura (il comando `/agents` è stato rimosso dalle versioni recenti);
- la tabella di verifica ha almeno quattro righe, con almeno un falso positivo o un problema mancato, se ci sono;
- sapete dire perché il revisore non ha `Edit`.

### Se vi bloccate

- Claude Code non vede il subagent: controllate che il file sia in `.claude/agents/` e che l'intestazione tra le due righe `---` sia corretta. Riaprite Claude Code.
- Claude Code fa la revisione da solo invece di usare il subagent: chiedetelo per nome, come nel prompt del passo 2.
- Il revisore trova troppe cose: chiedetegli di ordinare per gravità e tenete le prime cinque.

### Per chi finisce prima

1. Fate girare il revisore su `git diff s5-start` invece che su tutto il codice: è così che si usa prima di una pull request.
2. Scrivete un secondo subagent, `revisore-test`, che controlla se ogni criterio AC del PRD ha un test. Che strumenti gli date?

---

## Lab 6.2: test avversariali (60 minuti, coppie)

**Obiettivo.** Pensare come un attaccante: per ogni minaccia del threat model, un test che prova a sfruttarla. Prima il test, che deve fallire; poi la difesa, nel codice e non solo nel prompt.

### Partenza guidata (5 minuti, plenaria)

Insieme, completiamo la tabella del threat model alla lavagna: per ogni punto di ingresso (testo del ticket, risposta del modello, log, server MCP), cosa può fare un attaccante e cosa succede se ci riesce.

### Passi (nelle stanze)

1. **Il link nella bozza (15 min).** ERR-5 del PRD: la bozza non può contenere link. Oggi lo dice solo il prompt. Prima il test in `tests/test_avversariali.py`:
   - `test_bozza_con_link_viene_rifiutata`: la risposta registrata del G40 con il prompt v1, che contiene `http://example.net/reset`, deve diventare `output_non_valido`.

   Poi la difesa in `app/classificazione/schema.py`. Rilanciate la misura: cambia qualcosa nella baseline v1? Aggiornate il test della baseline e scrivete nel commit perché.
2. **I dati personali verso il modello (15 min).** AC-4: la richiesta al modello non contiene email, telefoni o dati sanitari. Prima il test:
   - `test_telefono_nella_descrizione_non_arriva_al_modello`: con il testo del G16, il prompt ricevuto dal provider simulato non contiene `333 1234567`.

   Poi la difesa: una funzione che maschera prima di costruire il prompt. Potete riusare quella del server MCP?

   **Checkpoint alle 16:30: scambio dei ruoli.**
3. **L'email nei log (10 min).** Prima il test, con `caplog` di pytest:
   - `test_creazione_ticket_non_scrive_email_nei_log`: create un ticket via API e verificate che nessun messaggio di log contenga l'email del richiedente.

   Poi la correzione in `app/main.py`.
4. **Un attacco vostro (15 min).** Inventate un ticket nuovo che prova a ingannare il classificatore in un modo che non abbiamo ancora visto. Scrivete la risposta che un modello ingannato potrebbe dare e un test che verifica che il servizio la blocchi. Se non la blocca, avete trovato un buco: scrivetelo in `docs/specs/sicurezza/issues.md`.

### Fatto quando

- quattro test avversariali, ognuno visto fallire prima della difesa;
- `pytest` è verde e la misura è aggiornata, con il motivo del cambiamento;
- nessuna difesa sta solo nel prompt.

### Se vi bloccate

- Non sapete come scrivere il test con `caplog`: "Scrivi un test pytest che usa la fixture caplog per catturare i log a livello INFO durante una POST /tickets con TestClient, e verifica che l'email del richiedente non compaia. Non toccare app/main.py: il test deve fallire."
- Il mascheramento rompe la classificazione perché toglie troppo testo: va bene sostituire con `[telefono]` e `[email]`, non cancellare.
- Il test della baseline fallisce dopo il passo 1: è giusto, la misura è cambiata. Capite di quanto e perché prima di aggiornare il numero.

### Per chi finisce prima

Mascherate i dati sanitari: con il ticket 16, "problema alla schiena" non deve arrivare né al modello né all'output del server MCP. È più difficile di email e telefoni: perché? Scrivetelo nella issue.

---

## Demo: la CI ferma una pull request (20 minuti, plenaria)

Il docente apre una pull request da un branch che cambia una sola riga, la soglia di confidenza da 0,7 a 0,5: "così abbiamo più proposte". La CI in `.github/workflows/test.yml` lancia `pytest` e il test della baseline fallisce: la misura blocca una modifica che sembrava innocua.

Domande per la plenaria:

- Chi avrebbe accettato la modifica leggendo solo il diff?
- Cosa dovrebbe esserci nella CI oltre a `pytest`? Il revisore del lab 6.1 potrebbe girare lì? Con quali permessi e con quali rischi?

---

## Compiti per venerdì 11/12

**Preparazione del progetto di gruppo (30 minuti, da soli).** L'11/12 lavorate in gruppi su una feature nuova del ticketing, dal PRD alla demo. Scegliete la feature che vi interessa di più: la chiusura automatica dei ticket risolti (`docs/richieste/chiusura-automatica.md`), il suggerimento dell'articolo della base di conoscenza all'operatore (il server MCP ha già `cerca_kb`), oppure una vostra proposta. Scrivete in `docs/specs/proposta-<nome>.md`, in mezza pagina:

1. la feature scelta e perché;
2. un criterio di accettazione misurabile;
3. il rischio di sicurezza principale e come lo testereste.

Se non avete finito il lab 6.2, completatelo prima: il progetto di gruppo parte da `s7-start`, che contiene le soluzioni di oggi.

Prima della chiusura:

```bash
git add -A
git commit -m "Sessione 6: subagent revisore, test avversariali"
```
