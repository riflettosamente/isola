# VERIFICA — Pulizia codice Python, Lotto 7

**Data:** 16-12-2026 · **1 metodo rimosso (`Cognizione.motivo_blocco()`) · nessun'altra cancellazione · 578 verifiche, 0 FAIL · 13 errori preesistenti invariati.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Registro delle rimozioni già effettuate (come richiesto)

| lotto | cosa | quando | verifica |
|---|---|---|---|
| 1 | `ActionEngine.run_until_blocked()` da `isola_azioni.py` | 16-12-2026 | 0 chiamate; `advance()` invariato |
| **3** | **i tre vecchi moduli OWUI alla radice di `isola/`: `owui_tool_memoria_cognitiva.py` (660 righe), `owui_tool_memoria_visiva.py` (210), `owui_tool_visione_web.py` (1.325)** — **rimozione manuale già effettuata** | 16-12-2026 | 0 import, soprainsieme esatto in `isola_strumento_*`, nessun test li importava, nessuno dei 13 FAIL dipendeva da `isola/`; `ls isola/owui_tool_*` → **0 file** (riverificato in questo lotto) |
| 4 | `isola/isola_finestra_qt.py` (893 righe, `0.2.2`) | 16-12-2026 | 0 import; shell invariata |
| 5 | `Memoria.verifica_webui_db_non_toccato()` | 16-12-2026 | 0 chiamate; protezione `webui.db` intatta |
| **7** | **`Cognizione.motivo_blocco()`** | **16-12-2026** | vedi §2 |

Le copie scaricabili in `public/files/` **non sono mai state toccate** (vincolo).

---

## 2. Rimosso in questo lotto

**`isola/isola_cognizione.py` → `Cognizione.motivo_blocco()`** (7 righe: def,
docstring, 4 righe di corpo).

Corpo rimosso (solo un'etichetta di stato per la status label):

```python
if self._chat_attiva:            return self._motivo_chat or "chat in corso"
if not self.is_locked_by_webui(): return ""
return f"Emi attivo da {self._ferma_da():.0f}s"
```

**Verifiche pre-rimozione (tutte negative):**

| verifica | esito |
|---|---|
| richiami diretti (`motivo_blocco(`) | **0** — solo la `def` (`isola_cognizione.py:233`) |
| usi dinamici (`getattr("motivo_blocco")`, stringhe, callback, `hasattr`) | **0** |
| dipendenze nei test (`tools/`, `src/`) | **0** |
| riferimenti in `docs/` | solo menzioni **storiche** in `docs/VERIFICA_archivio.md` (analisi C8 del 16-12) → conservate |
| copia scaricabile `public/files/isola_cognizione.py:233` | presente, **non toccata** (vincolo) |

**Post-rimozione:** unico residuo = il commento che documenta la rimozione (riga 234).
**`is_locked_by_webui()`, `_ferma_da()`, `pubblica_stato_finestra()` restano definiti e usati** (3 `def` verificati).

---

## 3. Funzioni lasciate intatte (vincolo esplicito)

| funzione | stato verificato |
|---|---|
| `Cognizione.pubblica_stato_finestra()` | **intatta** — `isola_cognizione.py:184`, chiamata da `isola_ui.py:1377` e da `test_pannelli:1033,1039` |
| `Impulsi._carica_stato()` | **intatta** — `impulsi_isola.py:217`, 0 chiamate (difetto latente segnalato al Lotto 5 §3, **non corretto**) |
| `ActionEngine.resume_generated()` | **intatta** — `isola_azioni.py:807`, chiamata solo dall'archetipo |
| `ChatBridge.diagnostics()` | **intatta** — `isola_chat_ponte.py:364`, chiamata solo dall'archetipo |
| `Conversazione.disattiva_proiezione()` | **intatta** — `isola_conversazione.py:739`, **0 chiamate** (vedi §4) |

Nessun altro metodo o modulo modificato.

---

## 4. Candidati ancora da valutare (**nessuno classificato come eliminabile**)

| # | candidato | stato attuale | perché **non** è eliminabile in questo stato |
|---|---|---|---|
| 1 | `Impulsi._carica_stato()` | **DA APPROFONDIRE** | 0 chiamate, **ma** la sua mancata invocazione produce una perdita di pubblicazione al riavvio (Lotto 5 §3): servirebbe prima una decisione su come ripristinare lo stato, non una rimozione |
| 2 | `ActionEngine.resume_generated()` | **LEGACY, da valutare** | unica via di ripresa di un episodio con imprevisto (ANALISI §6.1, **ancora aperto**): finché §6.1 non è chiusa, rimuoverla preclude la correzione |
| 3 | `ChatBridge.diagnostics()` | **LEGACY, da valutare** | chiamata solo dall'archetipo `isola_pensiero.pyw`: il suo destino è legato a una decisione sull'archetipo, non a questa funzione |
| 4 | `Conversazione.disattiva_proiezione()` | **NON REFERENZIATA, da valutare** | 0 chiamate, ma è il complemento di `attiva_proiezione()` e riguarda lo switch della proiezione: da capire se lo switch sia più gestito altrove prima di toccarla |
| 5 | `Presenza.stessa_stanza` | **DA PRESERVARE** | `@property` usata in `test_pannelli:6044,6053,6064` (correzione dell'inventario) |
| 6 | metodi CTk `isola_ui` (`_chiudi`, `_programma_ridimensiona`, `_ridimensiona_fumetti`, `_giu`) | **DA PRESERVARE** | callback Tk attivi (`protocol`, `bind`, `after`, `after_idle`) |
| 7 | copie OWUI in `public/files/` (5 file) | **DA APPROFONDIRE** | risorse servite da `/api/download`; causa dei 5 FAIL OWUI → decisione di consegna |
| 8 | `isola_ui.py` (finestra CTk) | **DA PRESERVARE** | vincolo + `TICK_MS` + 173 asserzioni di `test_pannelli` |

**Funzioni già rimosse nei lotti precedenti** (non rivalutare): `run_until_blocked`, i 3 `owui_tool_*`, `isola_finestra_qt.py`, `verifica_webui_db_non_toccato`, `motivo_blocco`.

---

## 5. Verifiche eseguite

| verifica | esito |
|---|---|
| Riferimenti residui a `motivo_blocco` nel codice | **0** (solo il commento documentale) |
| Compilazione `py_compile isola/*.py isola/*.pyw` | **OK — 20 file** |
| Funzioni del vincolo presenti | **5/5** (`pubblica_stato_finestra`, `_carica_stato`, `resume_generated`, `diagnostics`, `disattiva_proiezione`) |
| Moduli OWUI alla radice | **0 file** (rimozione Lotto 3 confermata) |
| Altri file sorgente modificati | **nessuno** |

### 5.1 Test eseguiti

| suite | esito |
|---|---|
| `test_p6.py` (copre il motore cognitivo) | **47 OK, 0 FAIL** |
| `test_condivisa.py` | **111 OK, 0 FAIL** |
| `test_afk.py` | **62 OK, 0 FAIL** |
| `test_problemi.py` | **35 OK, 0 FAIL** |
| `test_ricordi.py` | **79 OK, 0 FAIL** |
| `test_memvisiva.py` | **44 OK, 0 FAIL** |
| `test_h24.py` | **64 OK, 0 FAIL** |
| `test_p5.py` | **69 OK, 0 FAIL** |
| `test_separazione.py` | **30 OK, 0 FAIL** |
| `test_diag.py` | **37 OK, 0 FAIL** |
| **totale suite** | **578 OK, 0 FAIL** |

### 5.2 Errori preesistenti (separati, non causati da questo lotto)

1. **`tools/test_pannelli.py` → 833 OK, 13 FAIL** — identici al repository di
   partenza (5 OWUI da `public/files/`, posizione di Emi nel system prompt,
   2 × `Controllore.azioni`, 2 × `SimpleNamespace`, piano, telemetria,
   `QSizePolicy`). Test non toccato.
2. **`test_p6` 9b** («desiderio aperto riconosciuto come tale»): **1 esecuzione su
   2 a 46/1** — asserzione aleatoria (scelta fonti con `random.Random()`
   indipendente), nota già documentata e fallita anche sul repository di
   partenza; nell'esecuzione di conferma **47/0**.
3. **`test_p5` / `test_separazione` (5a, 5b)**: falliti a `time.monotonic() = 88,8 s`
   — i test chiamano `contesto_assenza(…, monotonic - 120)` → valore negativo →
   `""` **per disegno** (vincolo del tempo di boot, documentato). **Atteso l'uptime
   > 120 s: `test_p5 69/0`, `test_separazione 30/0`.** Nessun sorgente era cambiato.

---

## 6. Limiti

1. **Analisi statica + test automatici**: nessuna prova con LM Studio o finestra
   reale (non necessaria: rimozione di un metodo non chiamato).
2. Usi esterni al backup non escludibili.
3. I candidati del §4 **non sono stati toccati né classificati come eliminabili**.
4. `public/files/`, `tools/test_pannelli.py`, `isola_pensiero.pyw`, `isola_ui.py`
   non toccati; **nessuna modifica funzionale**.

---

## 7. Stato

**Lotto 7 completato: rimosso esclusivamente `Cognizione.motivo_blocco()` da
`isola/isola_cognizione.py` (0 richiami diretti, 0 usi dinamici, 0 dipendenze nei
test). Le cinque funzioni da lasciare intatte sono tutte presenti. Registro delle
rimozioni aggiornato (lotti 1, 3, 4, 5, 7) e tabella candidati aggiornata senza
classificazioni eliminatorie. `py_compile` OK sui 20 file, 578/578 verifiche verdi,
13 errori preesistenti invariati. Nessun'altra cancellazione.**
