# VERIFICA — Soluzione alla concorrenza T3b/T3c: analisi delle alternative

**Data:** 18-12-2026 · **sola analisi: nessun codice, prompt o configurazione modificato · nessuna soluzione applicata.**
**`save_visual_note` resta un problema SEPARATO e NON è risolto da questa analisi.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Anatomia del problema (fatti, dal codice)

### 1.1 Chi scrive e chi legge

| campo | scrittori | lettori |
|---|---|---|
| `_richiesta_corrente` | **solo `_inoltra()`** (`:3759`, azzerato `:3808`) | `avvia_azione_fisica:3264`, `gestisci_chiarimento_attivita:3372` |
| `_azione_chat_abilitata` | **solo `_inoltra()`** (`:3799`, azzerato `:3807`) | `avvia_azione_fisica:3258`, `gestisci_chiarimento_attivita:3354` |

Sono **stato di turno** (nascono e muoiono con un turno) conservato su un
**oggetto singleton** (il Controllore), letto da handler che possono girare in un
turno diverso da quello che li ha scritti.

### 1.2 Thread effettivi

| thread | cosa esegue |
|---|---|
| `_thread_invio` (`:3823`) | `_invia_sotto()` → `_inoltra()` — **unico percorso di produzione** (`invia()` **non ha chiamanti**: verificato) |
| thread della finestra | `tick()` (`isola_finestra_qt_modificato:1622`) → `_avanza_azioni` → `_voce_isola` |
| thread dedicati | `_esegui_turno_ripresa` (`:2570`), iniziativa (`:1988`), percezioni (`:2136`), decisione progressiva (`:1612`) |
| worker LLM | `isola_llm` (unico) |

### 1.3 Raggiungibilità: cosa chiude oggi la corsa

- **`invia_in_thread:3821`** → `if self._thread_invio and self._thread_invio.is_alive(): return` → un secondo messaggio durante un turno **viene SCARTATO** (non accodato): i due `_inoltra` **non si sovrappongono** per questa via.
- I turni interni e `_voce_isola` girano su thread **diversi** e **non scrivono** questi due campi: condividono solo `Conversazione` (test C1: sicuro).
- **Conclusione:** T3b/T3c sono **difetti reali del disegno dello stato**, ma con gli ingressi attuali la sovrascrizione **non è raggiungibile dalla finestra** — lo è solo se: (a) si wiresse `invia()`, (b) un percorso futuro chiamasse `_inoltra` direttamente, (c) il test sintetico che l'ha dimostrata.
- **Nota collaterale:** il guard **perde** i messaggi concorrenti: è una serializzazione accidentale con un effetto collaterale (messaggio di Emi perso), non una coda.

---

## 2. Alternative a confronto

| | **A — Serializzare i turni** | **B — Contesto per richiesta (stato non condiviso)** | **C — Richiesta come parametro del tool** | **D — Rimuovere il gate** |
|---|---|---|---|---|
| **idea** | un lock/coda attorno al turno (`_inoltra` → `rispondi`) | i due campi diventano **per-thread** (`threading.local()`): ogni turno ha il suo slot, impostato e azzerato in `try/finally` | la richiesta passa nello **schema** del tool e torna nei parametri | niente gate |
| **garanzia 1 (nessuna sovrascrizione)** | ✅ | ✅ (slot separati per costruzione) | ✅ | ❌ |
| **garanzia 2 (richiesta giusta per `avvia_azione_fisica`)** | ✅ (turno unico) | ✅ (letta dallo stesso thread che ha eseguito `rispondi`) | ⚠️ dipende dal modello (può ometterla o sbagliarla) | ❌ |
| **garanzia 3 (chat vs turni interni)** | ✅ ma **accodandoli** | ✅ per costruzione: i turni interni hanno un thread e slot vuoto → gate rifiuta come oggi | ⚠️ serve un altro criterio | ❌ |
| **rischio principale** | il lock avvolge `rispondi()` (LLM, decine di secondi) → **tick/UI in attesa**, iniziativa H24 e percezioni in coda, rischio di stallo con la preemzione della chat | se un giorno un turno girasse su un thread riusato, lo slot andrebbe azzerato comunque dal `finally` (mitigato); stato meno ispezionabile da `self` | cambia **schema e prompt** (vincolo: non toccare), il modello potrebbe non restituirlo, e il vincolo «solo in chat» andrebbe riformulato | perde il vincolo «solo durante una richiesta chat di Emi» |
| **impatto sui moduli** | `isola_controllore.py` (+lock/attesa), probabili test più fragili, possibile interazione con H24 | **solo `isola_controllore.py`** (definizione slot + 2 gate + `_inoltra`) | shell (schema) + handler | shell + handler |
| **impatto su H24/AFK/percezioni/memoria** | **alto** (ritardi e code) | **nessuno** | nessuno | nessuno |
| **secondo sistema decisionale** | no | no | no | no |

**Perché A è meno adatta di quanto sembri:** la serializzazione **esiste già**
(guard `:3821`) e il suo effetto collaterale è che i messaggi concorrenti
**vengono persi**. Formalizzarla significherebbe scegliere tra: (i) tenere lo
scarto (nessun guadagno per T3b/T3c, che restano coperti solo se un nuovo
ingresso chiama `_inoltra`) o (ii) mettere una coda vera, cambiando il
comportamento di H24 (i messaggi non verrebbero più persi) — una modifica
comportamentale **fuori perimetro**. Inoltre il lock su `rispondi()` rischia di
bloccare il tick mentre aspetta l'LLM.

---

## 3. Soluzione raccomandata: **B — contesto per richiesta (slot per thread)**

### 3.1 Disegno

```python
# isola_controllore.py, __init__
self._turno = threading.local()          # slot per-thread, nessun lock

# _inoltra()  (unico scrittore, come oggi)
self._turno.richiesta = testo
self._turno.chat = True
try:
    ...                                   # _chat → rispondi → ciclo tool
finally:
    self._turno.richiesta = ""
    self._turno.chat = False              # azzeramento SEMPRE, come oggi

# gate nei due handler (sostituisce getattr(self, "_azione_chat_abilitata", False))
if not getattr(self._turno, "chat", False):  → rifiuto
richiesta = str(getattr(self._turno, "richiesta", "") or "")
```

### 3.2 Perché soddisfa i quattro obiettivi

1. **Nessuna sovrascrizione**: lo slot è del thread, non dell'istanza → due
   turni concorrenti non possono più leggersi l'un l'altro (la prova T3b diventa
   impossibile per costruzione).
2. **Richiesta giusta**: `avvia_azione_fisica` legge la richiesta **del thread
   in cui sta girando il ciclo tool**, che è lo stesso thread di `_inoltra` che
   l'ha scritta → associazione garantita, non sperata.
3. **Chat vs turni interni**: i turni interni girano su thread propri → il loro
   slot è vuoto → il gate rifiuta **esattamente come oggi**; nessuna coda, nessun
   lock, nessun ritardo per iniziativa autonoma, percezioni o ripresa.
4. **Nessun secondo decisore**: la decisione resta di Isola in `Conversazione`;
   non si aggiunge logica, solo la **sede** dello stato.

### 3.3 Cosa NON cambia

`invia_in_thread` (guard `:3821`, scarto dei messaggi concorrenti) · priorità e
worker `isola_llm` · `plan_action`, movimento, posizioni · iniziativa AFK
(`start_afk`, `decidi_afk` remoto), percezioni, memoria, attività condivisa ·
prompt e schema degli strumenti · `_voce_isola` e i turni interni.

### 3.4 Rischi residui della scelta B

1. Stato **meno ispezionabile**: i test che leggono `self._azione_chat_abilitata`
   vanno aggiornati (oggi: solo `tools/test_diagnosi_tool.py`).
2. Se un handler venisse invocato **fuori** da un turno (test, percorso futuro),
   lo slot è vuoto → rifiuto, come il default attuale: **comportamento sicuro**.
3. Se in futuro i turni girassero su un **pool di thread riusati**, il `finally`
   resta l'unica garanzia: va mantenuto (come già oggi).
4. Non risolve ciò che il guard **nasconde**: il messaggio concorrente viene
   comunque **scartato** da `:3821` — è una questione separata (H24), non toccata.

---

## 4. Test necessari PRIMA dell'implementazione

| # | test | verifica |
|---|---|---|
| **B1** | due thread, ciascuno con il proprio turno, handler intercettato | ogni handler legge la **propria** richiesta → T3b diventa impossibile |
| **B2** | `avvia_azione_fisica` dentro il turno A e dentro il turno B | richiesta di A rispettivamente di B, **mai incrociata** (garanzia 2) |
| **B3** | chiamata **fuori** da un turno (slot vuoto) | rifiuto identico all'attuale («solo durante una richiesta chat») |
| **B4** | turno interno con `strumenti_consentiti=[...]` | slot vuoto → tool fisico **rifiutato**, come oggi |
| **B5** | `_voce_isola` (flag assente) | rifiuto invariato |
| **B6** | invariati: iniziativa AFK, percezioni sonore, memoria/`ORIGINE_AFK`, attività condivisa, priorità chat, guard `:3821` | nessun cambi di comportamento |
| **B7** | regressione completa (`test_diagnosi_tool` con asserzioni aggiornate, `test_condivisa`, `test_afk`, `test_problemi`, `test_h24`, `test_p6`, `test_pannelli` 833/13) | 0 FAIL |
| **B8** | **PC (da dichiarare)**: messaggio vero → tool eseguito, riga in `isola_tool_audit.jsonl` con la richiesta corretta | prova reale |

---

## 5. Fuori perimetro

- **`save_visual_note`**: problema **separato**, **non risolto** da questa
  analisi (le cause restano P1/P2 del report precedente: modello o posizione dei
  `tool_calls`).
- Nessuna modifica a prompt, schema degli strumenti, `isola_llm.py`, H24, AFK,
  percezioni, memoria, attività condivise.
- Nessuna coda, nessun lock, nessun secondo sistema decisionale introdotti.

---

## 6. Stato

**Analisi conclusa: alternative A/B/C/D confrontate con garanzie, rischi e
impatto sui moduli; raccomandata la soluzione B (stato per richiesta, slot per
thread) con i suoi 4 rischi residui; 8 test (B1-B8) definiti per prima
dell'implementazione. Nessuna modifica applicata.**
