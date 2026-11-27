# ADR-001: classificazione in background dopo l'apertura del ticket

Stato: accettata (esempio di riferimento del docente)
Data: 06/11/2026

## Contesto

La classificazione chiama un modello esterno. Laura chiede la conferma di apertura in meno di 1 secondo, la proposta all'operatore entro 1 minuto e un costo sotto i 50 € al mese (`docs/richieste/classificazione-risposte-po.md`). Numeri da `docs/stime-costo-latenza.md`.

## Opzioni

| Opzione | Pro | Contro |
| --- | --- | --- |
| A: chiamata sincrona dentro `POST /tickets` | Semplice, la proposta c'è subito | Il richiedente aspetta il modello; se il modello è giù, l'apertura rallenta o fallisce |
| B: classificazione in background dopo il salvataggio | L'apertura non dipende dal modello | Un pezzo in più da testare; la proposta arriva qualche secondo dopo |

## Numeri

Costo per ticket = 900 × 3,00 / 1.000.000 + 220 × 15,00 / 1.000.000 = 0,0027 + 0,0033 = **0,006 €**

Costo mensile = 0,006 × 180 × 21 = **22,68 €**, uguale nelle due opzioni.

| Voce | A: sincrona | B: background |
| --- | --- | --- |
| Costo mensile | 22,68 € | 22,68 € |
| Latenza vista dal richiedente | p50 2,4 s, p95 7,5 s, fino a 10 s col timeout | come oggi, sotto 1 s |
| Latenza vista dall'operatore | 0 dopo l'apertura | p50 2,4 s, p95 7,5 s |
| Picco di 45 ticket all'ora | 45 richieste lente in un'ora | 45 lavori in coda, meno di uno al minuto |

## Decisione

Opzione B: con la chiamata sincrona il p95 di 7,5 secondi viola il vincolo di 1 secondo per il richiedente. In background la proposta arriva all'operatore ben dentro il minuto.

## Conseguenze

- Il costo non decide: 22,68 € al mese stanno sotto il budget in entrambi i casi.
- Serve uno stato "in_classificazione" visibile all'operatore finché la proposta non arriva.
- Per il volume attuale bastano i `BackgroundTasks` di FastAPI; con più di qualche migliaio di ticket al giorno, o se servono ripetizioni dopo un errore, si passa a una coda vera.
- Da misurare: latenza reale p95 e percentuale di timeout nelle prime due settimane.
