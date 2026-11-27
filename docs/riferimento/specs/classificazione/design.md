# Design: classificazione automatica dei ticket

PRD di riferimento: `docs/specs/classificazione/prd.md`

## Componenti

| Componente | File | Responsabilità |
| --- | --- | --- |
| Mascheramento | `app/classificazione/mascheramento.py` | Toglie email, telefoni e dati sanitari da titolo e descrizione |
| Interfaccia del provider | `app/classificazione/provider.py` | `ClassificatoreProvider.classifica(testo_prompt) -> str`; errori: `TimeoutProvider`, `ProviderNonDisponibile` |
| Adapter | `app/classificazione/provider_simulato.py` (poi quello reale) | Parla con il servizio; restituisce il **testo grezzo**, senza validarlo |
| Prompt | `prompts/classificazione_v1.md` | Istruzioni versionate, caricate dal file |
| Validazione | `app/classificazione/schema.py` | `valida_risposta_modello(testo)`: proposta o `None` |
| Servizio | `app/classificazione/servizio.py` | Orchestra i passi, applica soglia e fallback, scrive audit e log |
| Coda | `BackgroundTasks` di FastAPI (vedi ADR-001) | La classificazione parte dopo la risposta al richiedente |

La validazione sta **fuori** dall'adapter: cambiando provider si riscrive solo l'adapter, i controlli restano uguali.

## Sequenza

```mermaid
sequenceDiagram
  participant R as Richiedente
  participant API
  participant S as Servizio
  participant M as Mascheramento
  participant A as Adapter
  participant P as Modello
  participant V as Validazione
  participant O as Coda operatore
  R->>API: POST /tickets
  API-->>R: 201 (sotto 1 s)
  API->>S: classifica in background
  S->>M: titolo + descrizione
  M-->>S: testo mascherato
  S->>A: prompt v1 + testo
  A->>P: richiesta
  alt risposta entro 10 s
    P-->>A: testo grezzo
    A-->>S: testo grezzo
    S->>V: valida
    alt valida e confidenza >= 0,7
      S->>O: proposta "da_confermare"
    else non valida o confidenza bassa
      S->>O: stato "manuale"
    end
  else timeout o provider non disponibile
    A-->>S: errore
    S->>O: stato "manuale"
  end
```

## Log e audit

Per ogni richiesta, mai il testo del ticket:

| Campo | Esempio |
| --- | --- |
| id_ticket | 1042 |
| esito | proposta, confidenza_bassa, output_non_valido, timeout, provider_non_disponibile |
| latenza_ms | 2380 |
| token_ingresso, token_uscita | 912, 214 |
| versione_prompt | classificazione_v1 |
| modello | simulato-1 |

L'audit trail sul ticket registra la proposta, la decisione dell'operatore e chi l'ha presa.

## Decisioni

| Decisione | Alternativa scartata | Perché |
| --- | --- | --- |
| Classificazione in background dopo il salvataggio | Chiamata sincrona | p95 di 7,5 s contro il vincolo di 1 s (ADR-001) |
| Nessuna estrazione di JSON da testo libero | Estrarre il primo `{...}` | Più semplice da testare; si misura quante risposte si perdono e si rivede con il prompt v2 |
| Bozza senza link | Link ammessi | Difesa contro la prompt injection (G40 del golden dataset) |
