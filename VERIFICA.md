# VERIFICA — Soluzione B implementata: contesto per richiesta con `threading.local()`

**Data:** 18-12-2026 · **1 sorgente modificato · `test_diagnosi_tool` 27/27 · B7: nessun fallimento introdotto.**
**`save_visual_note` resta un problema SEPARATO, non toccato.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. File modificati e versioni

| file | da → a | cosa |
|---|---|---|
| `isola/isola_controllore.py` | `1.5.0` → **`1.5.1`** | rimossi `_richiesta_corrente` e `_azione_chat_abilitata`; + **`_slot_turno()`** (slot `threading.local`, creato pigramente) · `_inoltra()` diventa wrapper che imposta/azzera lo slot in `finally`, corpo spostato in **`_inoltra_turno()`** · i **2 handler** leggono solo lo slot |
| `tools/test_diagnosi_tool.py` | 21 → **27 verifiche** | T3 riscritto come **due `_inoltra` reali concorrenti**; nuova sezione **B2**; T5a/T5a2 sul wrapper |
| `tools/test_afk · test_condivisa · test_h24 · test_p5 · test_problemi` | asserzioni | solo allineamento `version: 1.5.1` del Controllore |

**Non modificati:** prompt, schema degli strumenti, `isola_llm.py`, `isola_conversazione.py`, `isola_azioni.py`, `isola_pianificatore.py`, `isola_memoria.py`, `isola_customtkinter.pyw`, `isola_finestra_qt_modificato.py`, `isola_cognitive_engine.py`, `save_visual_note`, **guard `invia_in_thread():3821` (scarto invariato)**, H24, AFK, percezioni, attività condivise.

---

## 2. Soluzione applicata

```python
# __init__ (pigro, come _risposte()) — NESSUN lock, NESSUNA coda
def _slot_turno(self) -> threading.local: ...

# _inoltra(): ingresso/uscita del turno
slot = self._slot_turno(); slot.richiesta = testo; slot.chat = True
try:    return self._inoltra_turno(testo)      # corpo invariato
finally: slot.richiesta = ""; slot.chat = False

# i due handler: lettura SOLO dal proprio thread
if not getattr(self._slot_turno(), "chat", False):  → rifiuto
richiesta = str(getattr(self._slot_turno(), "richiesta", "") or "")
```

- **Inizializzazione all'inizio del percorso e azzeramento sempre nel `finally`**, vale anche per le uscite anticipate (gate, rifiuti, episodio attivo).
- **Ogni handler legge esclusivamente il contesto del proprio turno chat**: lo slot è del thread che esegue `rispondi()`, lo stesso di `_inoltra()` che lo ha scritto.
- **Nessun lock, nessuna coda, nessun secondo decisore**: la decisione resta di Isola in `Conversazione`; è cambiata solo la *sede* dello stato.
- **Invariati per costruzione:** turni interni su thread propri → slot vuoto → entrambi gli handler rifiutano; `_voce_isola` idem; H24, AFK, percezioni, memoria, attività condivise, priorità worker senza cambi.

---

## 3. Test eseguiti — risultati effettivi

### 3.1 `tools/test_diagnosi_tool.py` → **27 OK, 0 FAIL**

| blocco | verifica | esito |
|---|---|---|
| **B1** (T3b/T3c riscritti) | **due chiamate CONCORRENTI reali a `_inoltra()`**, richieste diverse, stesso Controllore: ciascuno ha visto `chat=True` e **la propria** richiesta, all'ingresso e dopo la finestra di concorrenza | **OK — 0 contaminazioni** |
| **B2a** | `avvia_azione_fisica` nel turno A → memoria: `Richiesta di Emi: richiesta A di Emi` | **OK** |
| **B2b** | turno B → `richiesta B di Emi`, **nessuna traccia della A** | **OK** |
| **B2c** | `gestisci_chiarimento_attivita` nel turno C → `resume_staged_decision("chiarimento per la C")` | **OK** |
| **B2d** | slot vuoto → **entrambi gli handler rifiutano** | **OK** |
| **B2e** | entrambi leggono **solo** `_slot_turno()`, nessun vecchio campo | **OK** |
| T2a-b | gate con slot attivo/inattivo | **OK** |
| T4a-c | payload con tutti i tool, nessun filtro, blocco prompt | **OK** |
| T5a/T5a2 | `_voce_isola` non imposta il contesto · `_inoltra` imposta e azzera lo slot nel `finally` | **OK** |
| T5b-e | senza filtro, `rispondi(solo_isola=True)`, handler rifiutato | **OK** |
| C1a-c | stessa `Conversazione` su 2 thread: 0 eccezioni, nessun incrocio | **OK** |
| C2a-e | coda `IsolaLLM` (6 thread): max parallelo **1**, payload invariati, 6 echi = 6 richieste | **OK** |

### 3.2 Regressione B7 — fallimenti preesistenti vs introdotti

| suite | esito | classe |
|---|---|---|
| `test_pannelli.py` | **833 OK, 13 FAIL — identici al repository di partenza** | **preesistenti, invariati** |
| `test_diagnosi_tool.py` | **27 OK, 0 FAIL** | verdi |
| `test_problemi.py` | **31 OK, 4 FAIL** (`3a`, `3b` su avvio in chat, `4a`, `4b` versioni) | **preesistenti** (registrati dopo l'import) |
| `test_condivisa.py` | crash: `'CicloPonte' object has no attribute 'richiedi_iniziativa'` | **preesistente** (`71b413d` ha rimosso la porta dalla shell) |
| `test_afk.py` | crash: `cannot import name 'AFK_SYSTEM_PROMPT'` | **preesistente** (simbolo rimosso dal Pianificatore upstream) |
| `test_h24.py` | crash: `cannot import name 'RIPRESA_SYSTEM_PROMPT'` | **preesistente** (idem) |
| `test_p6.py` | crash: `'CicloPonte' object has no attribute '_iniziativa'` | **preesistente** (`_iniziativa` è passata al Controllore) |
| `test_ricordi.py` · `test_diag.py` | **79/0 · 37/0** | verdi |
| `test_memvisiva.py` | **42 OK, 2 FAIL** (`6a` aspetta memoria_visiva `0.2.0`, realtà `0.3.0`; `6c` aspetta conversazione `0.5.2`/shell `1.5.1`, realtà `0.6.2`/`2.3.0`) | **preesistenti** (versioni cambiate dall'import) |
| `test_separazione.py` | **29 OK, 1 FAIL** (`8 versioni`, stesso motivo: `0.6.2`/`2.3.0`) | **preesistente** (idem) |

**Nessun fallimento è stato introdotto da questa modifica.** Le uniche
asserzioni toccate in questo lotto sono le **versioni del Controllore**
(`1.5.1`) in 5 file di test; i 9 problemi sopra derivano dall'import del
repository upstream (simboli rimossi: `richiedi_iniziativa`, `AFK_SYSTEM_PROMPT`,
`RIPRESA_SYSTEM_PROMPT`, `_iniziativa` nella shell) e da versioni non
rallineate (`0.3.0`, `0.6.2`, `2.3.0`).

### 3.3 Verifica finale sui vecchi campi condivisi

| verifica | esito |
|---|---|
| assegnazioni/letture di `_azione_chat_abilitata` / `_richiesta_corrente` come stato | **0** |
| residui nei sorgenti | **2**, nel **changelog** che documenta la rimozione (`isola_controllore.py:69-70`) — documentazione, non codice |
| residui nei test | **1**: `test_diagnosi_tool.py:375`, l'**asserzione di assenza** |
| `py_compile` su `isola/*.py isola/*.pyw` | **OK** (20 file) |

---

## 4. Limiti delle verifiche

1. **Nessuna prova con LM Studio o finestra reale**: tutto eseguito con oggetti finto/LLM finto → **non è verificato** il comportamento reale con Gemma (B8 aperto: messaggio vero → riga in `isola_tool_audit.jsonl` con la richiesta corretta).
2. **Concorrenza esercitata con 2 thread** e finestra di 250 ms: prova l'interleaving, non il carico reale.
3. **Le suite non allineate al repository importato restano tali** (9 problemi in §3.2): il riallineamento è fuori perimetro di questo lotto.
4. **`save_visual_note` non è toccato e non è risolto** (cause P1/P2).
5. Il **guard `invia_in_thread():3821`** continua a **scartare** i messaggi concorrenti: la soluzione B elimina la contaminazione dello stato, **non** la perdita dei messaggi (questione H24, non toccata).

---

## 5. Stato

**Soluzione B implementata: slot thread-local per richiesta, wrapper `_inoltra` con `finally`, 2 handler aggiornati. `test_diagnosi_tool` 27/27 (B1, B2a-e, T2-T5, C1, C2); regressione B7 con **0 fallimento introdotto**; residui ai vecchi campi **0 nel codice**. Nessun lock, coda, prompt, schema o `isola_llm.py` toccato; guard `invia_in_thread` invariato; `save_visual_note` fuori perimetro.**

**Non eseguito e quindi non dichiarato superato:** qualsiasi prova runtime con LM Studio o finestra reale.
