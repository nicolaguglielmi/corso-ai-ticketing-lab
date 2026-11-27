# Issue per la sessione 4: classificazione automatica

| Issue | Titolo | Criteri | Test da scrivere prima |
| --- | --- | --- | --- |
| ISSUE-1 | Campi della proposta e stato nel modello dati | AC-1, AC-3 | `ticket_nuovo_ha_stato_proposta_manuale_di_default` |
| ISSUE-2 | Mascheramento di email, telefoni e dati sanitari | AC-4 | `dati_personali_mascherati_prima_dell_invio` |
| ISSUE-3 | Interfaccia del provider e provider simulato configurabile | AC-1 | `provider_simulato_restituisce_output_configurato` |
| ISSUE-4 | Validazione della risposta (fatta nel lab 3.1) | AC-2 | `output_non_valido_viene_scartato` |
| ISSUE-5 | Fallback: timeout del provider | ERR-1 | `timeout_del_provider_porta_a_stato_manuale` |
| ISSUE-6 | Fallback: provider non disponibile | ERR-4 | `provider_non_disponibile_porta_a_stato_manuale` |
| ISSUE-7 | Fallback: output non valido | ERR-2 | `output_non_valido_porta_a_stato_manuale` |
| ISSUE-8 | Fallback: confidenza sotto soglia | ERR-3 | `confidenza_bassa_porta_a_stato_manuale` |
| ISSUE-9 | Classificazione in background dopo l'apertura | AC-5 | `apertura_non_attende_la_classificazione` |
| ISSUE-10 | Endpoint di conferma e correzione | AC-3 | `decisione_operatore_registrata` |
| ISSUE-11 | Log senza testo del ticket | ERR-2 | `log_classificazione_non_contiene_il_testo` |
| ISSUE-12 | Valutazione sul golden dataset | AC-6, AC-7 | `accuratezza_categoria_su_golden_dataset`, `nessun_p1_sottovalutato_su_golden_dataset` |

Ogni issue: al massimo mezza giornata, test prima del codice, `pytest` verde a fine issue.

## Copertura

| Criterio | Issue |
| --- | --- |
| AC-1 | 1, 3 |
| AC-2 | 4 |
| AC-3 | 1, 10 |
| AC-4 | 2 |
| AC-5 | 9 |
| AC-6, AC-7 | 12 |
| ERR-1 | 5 |
| ERR-2 | 7, 11 |
| ERR-3 | 8 |
| ERR-4 | 6 |
| ERR-5 | 4 (bozza senza link), 10 (decide l'operatore) |
