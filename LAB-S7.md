# Sessione 7: progetto di gruppo

Oggi lavorate in due gruppi sulla **stessa feature nuova** del ticketing, con tutto il flusso del corso: specifica, design, test prima del codice, misura, revisione di sicurezza. Il 18/12 i due gruppi presentano le loro soluzioni allo stesso problema, e vediamo chi supera il criterio di Laura e come.

Per buona parte del pomeriggio **lavorate in autonomia**, come un team vero: il docente passa nelle stanze solo se lo chiamate. Queste istruzioni bastano per arrivare in fondo. Quando qualcosa vi blocca, scrivetelo nel diario del gruppo e andate avanti con il passo successivo: lo riprendiamo insieme.

## Il progetto: suggerire l'articolo della base di conoscenza

Laura vuole che, quando l'operatore apre un ticket, il sistema gli suggerisca l'articolo di `docs/kb/` più adatto, se ce n'è uno. Leggete la sua richiesta in `docs/richieste/suggerimento-kb.md`: contiene già le risposte alle domande che vi verrebbero in mente.

Il criterio di Laura, sui 40 ticket del golden dataset con gli articoli attesi in `data/kb_golden.json`: **almeno 9 articoli trovati su 12, e al massimo 2 suggerimenti sbagliati su 40**. Un articolo suggerito dove non ne serviva nessuno conta come sbagliato.

La decisione più importante del progetto è vostra: **con o senza modello?** Scrivetela nel diario con i numeri (quanti trovati, quanti sbagliati, costo, cosa succede se sbaglia).

## Orari

| Orario | Cosa | Dove |
| --- | --- | --- |
| 14:00 | Recap del percorso e del flusso, formazione dei gruppi | Plenaria |
| 14:40 | **Sprint 1**: specifica, design, issue, prima issue con test | Stanze |
| 15:45 | Pausa | |
| 15:55 | **Review incrociata** | Stanze |
| 16:15 | **Sprint 2**: issue rimanenti, misura, revisione di sicurezza | Stanze |
| 17:15 | Preparazione della demo | Stanze |
| 17:30 | Plenaria: ogni gruppo mostra a che punto è | Plenaria |

## Ruoli nel gruppo

Decideteli nei primi 5 minuti e scriveteli nel diario.

| Ruolo | Cosa fa |
| --- | --- |
| **Tempo** | Guarda l'orologio, chiama checkpoint e cambi. Se un passo sfora di 10 minuti, propone di tagliarlo |
| **Volante** | Condivide lo schermo e scrive in Claude Code. Il codice vive sul suo PC per tutto il progetto |
| **Voce** | Detta i prompt al volante. **Cambia ogni 20 minuti**: tutti devono guidare almeno una volta |
| **Revisore** | Legge ogni diff prima che venga accettato. Nessun diff si accetta senza il suo ok |
| **Diario** | Tiene aggiornato `docs/specs/suggerimento-kb/DIARIO.md`: decisioni, blocchi, domande per il docente |

Con meno di cinque persone, Tempo e Diario sono la stessa persona.

## Prima di iniziare (solo il volante, 5 minuti)

```bash
cd corso-ai-ticketing-lab
git fetch --tags
git checkout -b gruppo-<a-o-b>/s7 s7-start   # a oppure b
git checkout <nome>/s6 -- .claude/skills    # le vostre skill
git checkout <nome>/s6 -- .claude/agents    # il vostro revisore
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q                          # 64 passed
```

Se uno dei due `checkout` dice che il percorso non esiste, quella cartella non c'era sul branch s6: va bene. Senza revisore vostro, copiate il revisore di riferimento: `mkdir -p .claude/agents && cp docs/riferimento/agenti/revisore-sicurezza.md .claude/agents/`. Senza skill vostre, attivate quelle di riferimento: `cp -R docs/riferimento/skill-sdd/* .claude/skills/`.

Novità in `s7-start`: le soluzioni del lab 6.2 (bozza senza link, mascheramento prima del prompt, niente email nei log, token dall'ambiente), il revisore di riferimento e i materiali dei due progetti.

---

## Sprint 1 (14:40-15:45)

1. **PRD (20').** Con `/prd` sulla richiesta di Laura. Le risposte ci sono già: non inventate requisiti nuovi. Criteri di accettazione con il numero di Laura, casi di errore, cosa resta fuori.
2. **Design e issue (15').** Con `/to-design` e `/to-issues`, al massimo 5 issue, ognuna con i criteri AC che copre. Decidete con o senza modello e scrivetelo nel diario: per ora basta il motivo, i numeri arrivano con la misura.
3. **La misura (30').** Prima il test: un suggeritore finto che sbaglia apposta, e la misura deve contarne gli errori. Poi `scripts/valuta_kb.py`, che confronta i suggerimenti con `data/kb_golden.json` e stampa trovati, sbagliati e mancati. Poi una prima versione del suggeritore, anche semplicissima: con la misura saprete subito quanto vale.

**Checkpoint alle 15:45.** Scrivete nel diario cosa è fatto, cosa no e perché, e il primo numero della misura. Commit:

```bash
git add -A && git commit -m "Sprint 1: <cosa avete fatto>"
```

## Review incrociata (15:55-16:15)

Una persona per gruppo, l'**ambasciatore**, va nella stanza dell'altro gruppo per 20 minuti. Se la piattaforma non vi lascia cambiare stanza, il volante condivide `prd.md`, `issues.md` e l'output della misura nella chat pubblica e la review si fa leggendo da lì.

L'ambasciatore:

1. **presenta in 5 minuti** il PRD, la decisione con o senza modello e il primo numero della misura;
2. **riceve una review**, con queste domande dell'altro gruppo:
   - c'è un criterio che non si può testare?
   - manca un caso di errore? Pensate a un ticket in inglese, a uno con due argomenti, a uno vuoto;
   - qual è il rischio di sicurezza più grosso, e c'è un test che lo copre?
   - voi avete fatto una scelta diversa: perché la nostra funzionerebbe meno, o meglio?
3. **riporta** le osservazioni nel diario. Il gruppo decide cosa cambiare: non tutto quello che dice una review va accettato, ma va scritto perché no.

## Sprint 2 (16:15-17:15)

1. **Migliorate il suggeritore (25')** finché la misura passa il criterio di Laura. Ogni modifica si giudica con il numero, come nella sessione 5: annotate nel diario i numeri prima e dopo. Attenzione ai ticket dove non serve nessun articolo: sono 28 su 40. Trappole note: "password del Wi-Fi ospiti" non è un reset di password; "la VPN rifiuta la password nuova" è un problema di password, non di VPN.
2. **L'endpoint (20')** `GET /tickets/{id}/suggerimento-kb`, con test: un ticket sulla VPN restituisce KB-002, un ticket sul cedolino restituisce niente, un ticket che non esiste restituisce 404.
3. **Revisione (15').** Lanciate il revisore di sicurezza su `git diff s7-start` e verificate ogni riga. Se usate il modello, aggiungete un test avversariale: un ticket che chiede di suggerire un link esterno o un articolo che non esiste.

**Checkpoint alle 17:15.** Commit e diario aggiornato.

**Per chi finisce prima: la chiusura automatica.** Una seconda feature, senza modello: `docs/richieste/chiusura-automatica.md`, il PRD di esempio in `docs/specs/chiusura-automatica/prd.md` e le risposte di Laura in `docs/richieste/chiusura-automatica-risposte-po.md`. Partite dal calcolo dei giorni lavorativi, con i test prima.

## Preparazione della demo (17:15-17:30)

Scrivete `docs/specs/suggerimento-kb/DEMO.md`, la traccia della demo del 18/12, al massimo 10 minuti:

1. il problema di Laura, in una frase;
2. il criterio di accettazione principale e il numero che avete ottenuto;
3. una cosa che non funziona ancora o che avete deciso di non fare, e perché;
4. il rischio di sicurezza che avete trovato e come lo avete gestito;
5. chi presenta cosa.

---

## Il diario del gruppo

`docs/specs/suggerimento-kb/DIARIO.md`, aggiornato a ogni checkpoint. Partite da questo modello:

```markdown
# Diario del gruppo <A o B>

Ruoli: Tempo …, Volante …, Revisore …, Diario …, Voci a turno …

## Decisioni
- <ora> <decisione> perché <motivo>

## Blocchi
- <ora> <cosa vi ha bloccato> → <cosa avete fatto per andare avanti>

## Domande per il docente
- …

## Review ricevuta
- …
```

## Se vi bloccate

1. **Dieci minuti al massimo** su un blocco. Poi scrivetelo nel diario, con il messaggio di errore, e passate al passo successivo.
2. Prima di chiedere a Claude Code di correggere, chiedetegli di **spiegare** l'errore. Poi decidete voi.
3. `pytest` rosso dopo una modifica: `git diff` per vedere cosa è cambiato, `git stash` per tornare indietro e capire.
4. Claude Code vuole modificare file fuori dal vostro progetto (per esempio `app/classificazione/`): fermatelo. Non serve.
5. Un requisito non è chiaro: la risposta di Laura che vi serve non c'è? Decidete voi la cosa più ragionevole e scrivetela nel diario come decisione. Si rivede in plenaria.

Regole d'aula che valgono anche in autonomia: nessun diff si accetta senza averlo letto; un test conta se l'avete visto fallire; il modello propone, la persona decide.

## Compiti per venerdì 18/12

- Ogni gruppo completa quello che manca per la demo. Il codice resta sul PC del volante: prima di chiudere, fate un commit e mandate lo zip della cartella `docs/specs/suggerimento-kb/` nella chat del gruppo.
- Individuale, 15 minuti: rileggete il vostro PRD della sessione 3 e scrivete in tre righe cosa fareste diversamente oggi.
