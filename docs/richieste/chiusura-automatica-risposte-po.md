# Risposte del product owner sulla chiusura automatica

Da: Laura, responsabile del supporto interno
Oggetto: Re: domande sulla chiusura automatica

Ciao,
rispondo alle domande aperte del PRD di esempio.

**I festivi contano?** No, contano solo i giorni lavorativi: niente sabati, domeniche e festività nazionali. Per la prima versione basta una lista fissa: 1/1, 6/1, 25/4, 1/5, 2/6, 15/8, 1/11, 8/12, 25/12, 26/12. Pasquetta la aggiungiamo a mano ogni anno.

**Il richiedente viene avvisato prima?** Non nella prima versione. Però il commento di chiusura deve spiegare che può riaprire il ticket rispondendo entro 10 giorni.

**La data di risoluzione?** Oggi non c'è. Va registrata quando il ticket passa a "risolto". Per i ticket già risolti prima della modifica usate la data di ultimo aggiornamento.

**Chi conta come "risposta del richiedente"?** Un commento il cui autore è l'email del richiedente, scritto dopo la risoluzione. I commenti degli operatori non bloccano la chiusura.

**Come si lancia?** Un comando che IT farà girare ogni notte, per esempio `python scripts/chiudi_risolti.py`. Non serve uno scheduler dentro l'applicazione. Il comando deve dire quanti ticket ha chiuso, senza scrivere email nei log.

**Come capisco che funziona?** Nessun ticket chiuso per errore: un ticket con una risposta del richiedente non si chiude mai. Se il comando gira due volte nella stessa notte, il risultato è lo stesso.

Laura
