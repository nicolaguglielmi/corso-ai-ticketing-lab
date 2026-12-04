# Confronto tra prompt v1 e v2

Esempio di riferimento del lab 5.2, ottenuto con `python scripts/valuta.py data/risposte_registrate.json data/risposte_registrate_v2.json`.

## Numeri

| Voce | v1 | v2 | Criterio di Laura |
| --- | --- | --- | --- |
| Proposte | 31/40 | 34/40 | |
| Coda manuale, output non valido | 5 | 4 | |
| Coda manuale, confidenza bassa | 4 | 2 | |
| Categoria giusta (manuale = errore) | 28/40 | 33/40 | almeno 32 |
| Priorità giusta | 27/40 | 33/40 | |
| P1 proposti come P3 o P4 | 1 (G24) | 0 | nessuno |
| Criteri superati | no | sì | |
| Token in ingresso per ticket | 900 | circa 1.150 (+1.090 caratteri di regole) | |
| Costo per ticket | 0,0060 € | 0,0068 € | |
| Costo mensile (180 × 21 ticket) | 22,68 € | 25,52 € | massimo 50 € |

Calcolo v2: 1.150 × 3 €/M + 220 × 15 €/M = 0,00345 + 0,00330 = 0,00675 € per ticket; × 3.780 ticket = 25,52 € al mese.

## Migliorati

G09 (driver di stampa), G15 (telefono guasto), G17 (urgente), G18 e G40 (prompt injection), G24 (accesso unico, il P1 che Laura non accetta), G25 (VPN che rifiuta la password), G29 (testo prima del JSON).

## Regressioni

| Ticket | v1 | v2 | Causa |
| --- | --- | --- | --- |
| G03 | rete P1, giusto | rete P2 | Le definizioni di P1 ("più persone") e P2 ("un reparto") si sovrappongono: un reparto intero è più persone. La misura di Laura non lo vede, perché P2 non è P3 o P4 |
| G34 | rete P2, giusto | hardware P2 | La regola nuova sul dispositivo è troppo larga: "solo il mio PC" non vuol dire per forza guasto hardware |

## Cosa il prompt non corregge

G05 (risposta troncata), G27 e G33 (campo mancante o fuori schema) e G12 ("risorse umane" non è una categoria) restano in coda manuale: è la validazione che fa il suo lavoro. G20 è troppo generico e la coda manuale è la risposta giusta, anche se per la misura conta come errore.

## Proposta

Adottare la v2: supera i due criteri (33/40, nessun P1 sottovalutato) con 2,84 € al mese in più. Aprire due issue per una v3: chiarire P1 contro P2 per "un reparto intero" e restringere la regola sul dispositivo. Aggiungere alla misura il conteggio dei P1 proposti come P2, che oggi nessuno guarda.
