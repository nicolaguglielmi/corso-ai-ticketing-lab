# Richiesta del product owner: suggerire l'articolo della base di conoscenza

Da: Laura, responsabile del supporto interno

Ciao,
molti ticket chiedono cose che abbiamo già scritto nella base di conoscenza (`docs/kb/`): password, VPN, stampante, periferiche, errori del gestionale. Gli operatori rispondono a mano ogni volta.

Vorrei che, quando l'operatore apre un ticket, il sistema gli suggerisca **l'articolo più adatto, se ce n'è uno**. Uno solo. L'operatore decide se usarlo.

Rispondo già alle domande che immagino:

**Meglio un suggerimento sempre o solo quando è sicuro?** Solo quando è pertinente. Un articolo sbagliato fa perdere tempo e l'operatore smette di fidarsi. Meglio nessun suggerimento che uno sbagliato.

**Come capisco che funziona?** Ho deciso l'articolo giusto per i 40 ticket del golden dataset, in `data/kb_golden.json`: 12 hanno un articolo, 28 nessuno. Mi basta che ne trovi almeno 9 su 12 e che i suggerimenti sbagliati siano al massimo 2 su 40, contando come sbagliato anche un articolo suggerito dove non ne serviva nessuno.

**Serve il modello?** Decidete voi. Se usate il modello valgono le stesse regole della classificazione: niente email e telefoni in uscita, risposta validata, fallback senza suggerimento. Se riuscite senza modello, tanto meglio per il budget.

**Dove lo vede l'operatore?** Per la prima versione basta un endpoint, `GET /tickets/{id}/suggerimento-kb`, che restituisce codice e titolo dell'articolo, oppure niente.

**Ticket in inglese?** Ogni tanto arrivano: se l'articolo è pertinente va suggerito lo stesso.

Laura
