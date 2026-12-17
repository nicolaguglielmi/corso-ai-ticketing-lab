# Sessione 8: demo, test finale, roadmap

Ultima lezione, due ore. I due gruppi presentano la loro soluzione al problema di Laura, facciamo il test finale e ognuno scrive la propria roadmap: cosa porta di questo corso nel proprio lavoro, da lunedì.

| Orario | Attività |
| --- | --- |
| 14:00 | Apertura: il percorso completo, come funzionano le demo |
| 14:10 | Ultimi 10 minuti nelle stanze: demo pronta, schermo pronto |
| 14:20 | Demo del gruppo A, 10 minuti + 8 di domande |
| 14:38 | Demo del gruppo B, 10 minuti + 8 di domande |
| 14:56 | Due soluzioni a confronto |
| 15:05 | Test finale e questionario di gradimento, sulla piattaforma |
| 15:30 | La vostra roadmap |
| 15:50 | Chiusura |

## Prima di iniziare

Solo il volante di ogni gruppo, sul PC dove c'è il codice del progetto:

```bash
git status                 # tutto committato?
pytest -q                  # verde?
python scripts/valuta_kb.py   # o lo script di misura del vostro gruppo
```

In demo serve il numero: provate la misura adesso, non durante la demo.

## La demo (10 minuti per gruppo)

Seguite la traccia che avete scritto in `docs/specs/suggerimento-kb/DEMO.md`:

1. **Il problema**, in una frase, con le parole di Laura.
2. **Il numero.** Lanciate la misura dal vivo: trovati su 12, sbagliati su 40. Il criterio è superato?
3. **La decisione.** Con o senza modello, e perché. Quali numeri vi hanno convinto?
4. **Una cosa che non funziona** o che avete deciso di non fare, e perché.
5. **La sicurezza.** Il rischio principale che avete trovato e come l'avete gestito: un test, una difesa nel codice, una decisione.

Una persona condivide lo schermo, almeno due parlano. Fermiamo la demo a 10 minuti, anche a metà.

## Le domande (8 minuti per gruppo)

L'altro gruppo fa la review, con la stessa griglia per tutti e due. Un voto da 1 a 3 per riga, scritto nella chat pubblica alla fine delle domande:

| Criterio | 1 | 2 | 3 |
| --- | --- | --- | --- |
| **Misura** | nessun numero | un numero, ma non sul golden dataset | il criterio di Laura misurato dal vivo |
| **Decisione** | non motivata | motivata a parole | motivata con i numeri |
| **Test** | pochi o scritti dopo | un test per criterio | anche i casi di errore e un test avversariale |
| **Sicurezza** | non considerata | un rischio nominato | un rischio con la sua difesa nel codice |

La griglia serve a fare domande precise, non a fare una classifica. Una buona domanda vale più del voto: "che succede se il ticket è in inglese?", "perché questo articolo e non un altro?", "quanto costa al mese con il modello?".

## Due soluzioni a confronto (10 minuti, plenaria)

Gli stessi 40 ticket, lo stesso criterio, due strade. Confrontiamo:

- i numeri: trovati, sbagliati, quali ticket sbagliano tutti e due;
- la scelta con o senza modello, e quanto costerebbe l'altra strada;
- cosa vi siete copiati a vicenda dopo la review incrociata dell'11/12.

Alla fine il docente mostra la soluzione di riferimento, che è in `s8-start`: senza modello, a regole, 12 trovati su 12 e 1 sbagliato su 40. Indovinate quale ticket sbaglia, e perché.

## Test finale (25 minuti)

Sulla piattaforma del corso, sezione "Verifiche e Gradimento": prima la verifica finale, poi il questionario di gradimento. Da soli, senza IA e senza cercare online, come il test di ingresso del primo giorno.

## La vostra roadmap (20 minuti)

Da soli, 15 minuti. Un file nel vostro branch, `docs/roadmap-<nome>.md`, o un documento vostro se preferite tenerlo fuori dal repository:

```markdown
# La mia roadmap: <nome>

## Da lunedì
Una pratica del corso che userò subito, e su che cosa.
(Esempi: il PRD prima del codice, un test visto fallire, un CLAUDE.md nel mio repository, nessun diff senza leggerlo.)

## Entro un mese
Una cosa da provare nel mio team, con un numero per capire se funziona.

## Entro tre mesi
Un componente IA che potremmo progettare come abbiamo fatto con la classificazione:
il problema, il criterio di accettazione, il rischio principale.

## Cosa mi serve
Permessi, strumenti, tempo, persone da convincere.

## Il rischio che mi preoccupa di più
E come lo terrei sotto controllo.
```

Poi 5 minuti in plenaria: due o tre di voi leggono "Da lunedì".

## Chiusura

Le regole che sono tornate in ogni lezione:

- nessun diff si accetta senza averlo letto;
- un test conta se l'avete visto fallire;
- prima la specifica, poi il codice;
- con l'IA i casi di errore sono metà del lavoro;
- il modello propone, la persona decide.

Il repository resta pubblico: potete ripartire da qualsiasi tag (`s1-start` … `s8-start`) e rifare i lab da soli.

Per continuare:

- documentazione di Claude Code: https://code.claude.com/docs
- il protocollo MCP: https://modelcontextprotocol.io
- il glossario e le slide del corso: i link sono nell'agenda.
