# VERIFICA — Autonomia H24 Fase 2: analisi preliminare

**Data:** 16-12-2026 · **SOLO ANALISI STATICA — NESSUN FILE MODIFICATO.**
**Conferme di Fase 1 ricevute:** iniziative autonome dopo l'inattività · eseguite
dal motore esistente · silenti in chat · TAB Azioni intatto · rapporti tecnici spariti.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Il flusso attuale, passo per passo

### 1.1 Arriva un messaggio di Emi mentre Isola ha un'attività autonoma

```
FinestraQt._invia
 └→ Controllore.invia_in_thread        gate di presenza (PRIMA di tutto)
     └→ thread invio → _invia_sotto → _inoltra(testo)
          1. segnala_attivita_chat()        → cognizione.chat_attiva = True
          2. _segna_ponte(testo)
          3. _e_interrupt? → azioni.cancel()   ← UNICO caso che interrompe
          4. episodio staged in attesa → judge_reply (chiarimento progressivo)
          5.  ★ SE status ∈ {IN_CORSO, IN_ATTESA_DI_DECISIONE}
                 → return self._chat(testo)      ← l'episodio NON viene toccato
```

**Risposta alla domanda 1 e 2: l'attività NON viene sospesa né interrotta.
Continua in background.** È scritto nel codice, `isola_controllore`:

> *«Se Isola sta eseguendo un'attività, Emi può continuare a parlarle. Solo
> l'annullamento esplicito interrompe l'episodio.»*

E nel `tick()`:

> *«--- AZIONI: avanzano SEMPRE, anche mentre Isola scrive ---»*

`_avanza_azioni()` è chiamato **prima** dei controlli `sta_scrivendo` e
`chat_attiva`: quei controlli fermano solo i **pensieri** e l'**iniziativa**,
non il motore.

### 1.2 Il tick (timer Qt, 500 ms) — ordine reale

```
tick()
 1. _applica_decisioni_progressive()     ← decisioni Gemma, sempre
 2. _avanza_azioni()                     ← AZIONI: sempre, anche in chat ★
 3. _saluta_ricongiungimento()
 4. if sta_scrivendo: return             ← fermo i pensieri
 5. if chat_attiva: (dopo 8 s → segnala_riposo) return   ← fermo i pensieri
 6. if _in_corso: return
 7. if is_locked_by_webui(): return
 8. _iniziativa_autonoma()               ← qui Emi deve essere inattivo
 9. thread del pensiero
```

### 1.3 Thread in gioco

| thread | cosa fa | guarda `chat_attiva`? |
|---|---|---|
| Qt main (500 ms) | `tick` → `_avanza_azioni`, pensieri, iniziativa | **sì** (passi 5 e 8) |
| `isola-ponte` (2,5 s) | `CicloPonte.tick` → audit, **rumore**, ponte | ❌ **NO** ★ |
| `isola-rumore` | `plan_action` + `start_generated` | ❌ **NO** ★ |
| `isola-pianificatore` | iniziativa H24, rivalutazioni | sì (arriva solo da `_iniziativa_autonoma`) |
| invio chat | `conversazione.rispondi` | — |

## 2. Problemi effettivamente riscontrati

| # | problema | evidenza |
|---|---|---|
| **P1** | **L'attività prosegue durante la conversazione**, nessuna sospensione | `_inoltra` → `_chat` senza toccare l'episodio; `_avanza_azioni` prima di `chat_attiva` |
| **P2** | **Un rumore può avviare un nuovo episodio mentre Emi conversa** — l'unico vero buco | `_percezione_e_movimento` / `_pianifica_rumore` non leggono `chat_attiva`, e girano sul thread ponte |
| **P3** | **Non esiste uno stato di sospensione** | `EpisodeStatus` = `IN_CORSO · IN_ATTESA_DI_EMI · IN_ATTESA_DI_DECISIONE · COMPLETATO · ANNULLATO` (`isola_azioni:71`) |
| **P4** | **Nessuna valutazione di pertinenza**: un episodio obsoleto prosegue e può finire `COMPLETATO` a sproposito | per `IN_CORSO` non esiste alcun controllo; `judge_reply`/`plan_next_phase` scattano solo su `IN_ATTESA_DI_*` |
| **P5** | Alla ripresa il **passo in corso si completa senza durata** | `_azione_scadenza` è un timestamp assoluto: alla ripresa è già scaduto → `complete_current_step` scatta al primo tick |
| **P6** | `current_view()` legge `episode` **senza lock** mentre il motore lo muta | `registro_azioni()` lo chiama dal thread di invio durante `rispondi` |

**Non è un problema:** la **conservazione dei passi**. `plan` (da eseguire) +
`current_index` (+ `completed_steps` negli episodi staged) vivono nel dict
dell'episodio: se smetti di farlo avanzare, **nessun progresso va perduto**.

## 3. Cosa è già disponibile e riusabile

| pezzo | dove | serve per |
|---|---|---|
| Conservazione passi `plan` + `current_index` | `isola_azioni` | sospensione **senza** nuova persistenza |
| Blocco iniziative in chat | `tick()` passi 5 e 8 | già fatto per il Pianificatore |
| **Coda unica a priorità** `IsolaLLM` (chat 0, pianificatore 1, pensiero 2) | `isola_llm` | **nessuna sovrapposizione di generazione**: la chat annulla le richieste cognitive in coda — è già la regola |
| `Memoria._db_lock` (RLock rientrante) | `isola_memoria` | scritture SQLite sicure fra thread (P6 mitigato) |
| `judge_reply(testo, question, goal, conversation)` | `isola_pianificatore:704` | giudizio su un episodio, **già usato** per il chiarimento progressivo |
| `plan_next_phase(goal, …, completed_steps, …)` | `isola_pianificatore:582` | «come proseguo?» su episodi staged |
| `richiedi_rivalutazione` → `_rivaluta_fase` → `accoda_decisione_progressive` → `_applica_decisioni_progressive` | `CicloPonte` / `Controllore` | flusso di rivalutazione **già cablato** |
| `_e_interrupt` → `azioni.cancel()` | `isola_controllore` | annullamento esplicito, già funzionante |
| `_parla_in_chat` + `_voce_isola` | `isola_controllore` | separazione chat / TAB Azioni / resoconti, già fatta |

**Risposta alla domanda «sovrapposizione risposta/attività»:** la generazione è
già serializzata dal gestore unico a priorità — **non serve nulla**. L'unica
sovrapposizione reale è la **lettura** di `current_view()` (P6).

## 4. Proposta minima per la Fase 2

Cinque passaggi, **ciascuno verificabile da solo**, nell'ordine.

### Passo 1 — Sospendere l'avanzamento durante la conversazione
In `_avanza_azioni()`, **dopo** il ramo `IN_ATTESA_DI_DECISIONE` e **prima** del
ramo `IN_CORSO`: se `cognizione.chat_attiva` (o `sta_scrivendo`) → `return`.
Nessun nuovo stato nel motore: l'episodio resta `IN_CORSO`, i passi restano dove sono.
⚠️ **Non bloccare `_richiedi_decisione_progressiva`**: le decisioni Gemma devono
continuare ad applicarsi (sono in `tick()` passo 1, ma la richiesta è dentro
`_avanza_azioni` sul ramo `IN_ATTESA_DI_DECISIONE`).
*Verifica:* durante una chat, `current_view().progress_current` non cambia.

### Passo 2 — Compensare il tempo di sospensione
Alla ripresa, spostare `_azione_scadenza` in avanti della durata della sospensione
(un timestamp `sospeso_da` in `Controllore`). Così il passo in corso riprende con
il tempo che gli resta invece di concludersi all'istante (P5).
*Verifica:* sospensione di 60 s → alla ripresa il passo non scatta subito.

### Passo 3 — Chiudere il buco del ponte (P2)
In `_percezione_e_movimento()` (o all'inizio di `CicloPonte.tick()`): se
`self._controllore` esiste e `chat_attiva` → non sottomettere il rumore.
⚠️ **Non rompere il ricongiungimento:** quando il gate è chiuso `chat_attiva`
**non** si alza (`segnala_attivita_chat` è in `_inoltra`, che il gate non fa
raggiungere), quindi con stanze diverse il rumore continua a funzionare ✓.
*Verifica:* durante una conversazione, nessun `start_generated` da rumore;
con gate chiuso, il ricongiungimento parte come prima.

### Passo 4 — Pertinenza alla ripresa
Quando la conversazione finisce (`segnala_riposo_chat`) e l'episodio è ancora
`IN_CORSO`, valutarlo **una volta** prima di farlo ripartire, con il Pianificatore
esistente (`judge_reply` già usato, o `plan_next_phase`):
- ancora pertinente → si riprende dal Passo 1/2;
- non pertinente → `azioni.cancel("…")` → resoconto **`ANNULLATO`**, mai `COMPLETATO`.
⚠️ da chiamare **dopo** il riposo e con `prenota_pianificatore`, mai mentre Emi
sta scrivendo (altrimenti la chat trova il planner occupato).
*Verifica:* conversazione lunga su altro argomento → episodio `ANNULLATO` e
l'autonomia torna libera.

### Passo 5 — (solo se serve visibilità) Stato esplicito
Un campo `sospeso: bool` o uno stato `SOSPESO` in `EpisodeStatus`, per non far
apparire l'attività come «in corso» nel TAB Azioni mentre Emi parla.
**Non serve alla logica** (il Passo 1 basta): va deciso voi, e tocca
`isola_azioni.py`.

**Ordine consigliato: 1 → 2 → 3 → 4, il 5 solo se lo chiedete.**

## 5. Rischi e casi limite

| # | rischio | nota |
|---|---|---|
| **R1** | Bloccare `_avanza_azioni` per interto ferma anche `_richiedi_decisione_progressiva` | bloccare **solo** il ramo `IN_CORSO`, non quello `IN_ATTESA_DI_DECISIONE` |
| **R2** | Rompere il ricongiungimento al gate chiuso | vedi Passo 3: `chat_attiva` non si alza col gate chiuso — **da non toccare** |
| **R3** | **Blocco dell'autonomia**: un episodio sospeso e obsoleto fa da tappo — `richiedi_iniziativa` rifiuta se `_episodio_attivo()` | rende il Passo 4 **necessario**, non opzionale |
| **R4** | `judge_reply` occupa il pianificatore | va chiamato al riposo, con `prenota_pianificatore`; altrimenti la chat riceve `planner_occupato` (gestito, ma fastidioso) |
| **R5** | `judge_reply` è pensato per giudicare una **risposta a una domanda**, non la pertinenza di un'attività | estensione d'uso, non nuovo motore. Alternativa più fedele: `plan_next_phase` («come proseguo?») e trattare «fermati» come abbandono. **Da decidere in implementazione** |
| **R6** | Passo in corso alla sospensione → completato senza durata | è il Passo 2 |
| **R7** | `current_view()` senza lock (P6) | con il Passo 1 la lettura avviene quando il motore è fermo: **mitigato da solo** |
| **R8** | Se Emi annulla (`_e_interrupt`) un episodio autonomo in corso | già gestito: `ANNULLATO`, resoconto fedele. Invariato |

## 6. Vincoli rispettati

- ✅ Solo analisi, **nessun file modificato**
- ✅ Nessun nuovo motore cognitivo: si riusano `Controllore`, `Pianificatore` e
  il motore azioni, con i pezzi già elencati al §3
- ✅ Memoria e resoconti **intatti** (`_salva_resoconto`, etichette, SQLite)
- ✅ UI Qt non toccata · ✅ prompt esterni non toccati · ✅ Fase 3 non toccata

## 7. In attesa

Nessuna implementazione prima del vostro via. La domanda che va decisa **prima**
del Passo 4 è **R5**: con quale funzione del Pianificatore valutiamo la
pertinenza — `judge_reply` (esistente, ma nata per le risposte) o
`plan_next_phase` (nata per proseguire, ma pensata per gli episodi staged)?
