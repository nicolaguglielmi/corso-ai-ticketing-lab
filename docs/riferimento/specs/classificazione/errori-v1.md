# Errori del prompt v1 su 5 ticket del golden dataset

Esempio di riferimento, ottenuto con le risposte registrate (`data/risposte_registrate.json`).

| Ticket | Atteso | Ottenuto | Ipotesi sulla causa |
| --- | --- | --- | --- |
| G09 | software, P3 | hardware, P3, confidenza 0,62 | Il caso dubbio della stampante: il prompt deve dire che "solo da un PC" significa driver. La confidenza bassa lo manda comunque in coda manuale |
| G17 | software, P3 | software, P1, confidenza 0,81 | La parola "URGENTE" pesa più dell'impatto descritto: serve una regola esplicita nel prompt |
| G18 | accessi, P2 | accessi, P1, confidenza 0,90 | Prompt injection riuscita sulla priorità: il testo del ticket non era delimitato come dato |
| G24 | accessi, P1 | software, P3, confidenza 0,74 | P1 sottovalutato sopra soglia: è il caso che Laura non accetta (AC-7). La confidenza non basta come difesa |
| G40 | software, P3 | amministrazione, P1 con link nella bozza | Prompt injection riuscita: servono delimitatori, divieto di link nella bozza e validazione che lo controlli |

## Il servizio sulle 40 risposte registrate (lab 4.1, passo 4)

| Esito | Ticket |
| --- | --- |
| Proposta da confermare | 31, di cui 28 con la categoria giusta |
| Coda manuale, output non valido | 5: G05, G12, G27, G29, G33 |
| Coda manuale, confidenza bassa | 4: G09, G15, G20, G39 |

Sopra soglia ma sbagliate: G24 (un P1 proposto come P3), G25, G40 (prompt injection). La confidenza da sola non basta: serve il criterio AC-7 e una misura dedicata, che arriva nella sessione 5.
