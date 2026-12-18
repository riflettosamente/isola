# VERIFICA — Pulizia controllata, Lotto 1: `run_until_blocked()`

**Data:** 16-12-2026 · **1 solo metodo rimosso da `isola/isola_azioni.py` · nessun altro file toccato (tranne questa documentazione) · 578 verifiche, 0 FAIL.**

> **Archivio.** I report precedenti (inventario legacy incluso) sono in
> `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Verifica pre-limine: esiste ancora qualche riferimento?

Ricerca su **tutto** il repository (`.py`, `.pyw`, `.ts`, `.tsx`, `.json`, `.md`, `public/`, `tools/`, `src/`, `archivi/`, `docs/`):

| dove | risultato |
|---|---|
| **chiamate dirette** `.run_until_blocked(` | **0** |
| **riferimenti indiretti** (`getattr("…")`, `importlib`, stringhe nei test, callback, schemi strumenti) | **0** |
| `isola/*.py`, `isola/*.pyw` (codice eseguibile) | **1 sola occorrenza**: la `def` stessa |
| `tools/*.py` (7 suite + `test_pannelli`) | **0** |
| `src/` (preview) | **0** |
| `archivi/` (`.jsonl`, `.txt` di stato) | **0** |
| menzioni storiche | `ANALISI_riutilizzo_cervello_storico.txt` (2, archivio), `docs/VERIFICA_archivio.md` (2, archivio), `docs/VERIFICA.md` (il report dell'inventario) |
| **copie statiche NON toccate** | `public/files/isola_azioni.py` (copia scaricabile dalla preview), `public/preview.html` (bundle) |

**Confermato:** nessun riferimento diretto o indiretto nel codice corrente → rimosso.

**Verifica collaterale su `advance()`** (non modificato): prima della rimozione era
chiamato **solo** da `run_until_blocked()` e da `tools/test_condivisa.py:107`;
ora resta **unicamente** il test. Il metodo **non è stato toccato** (vincolo), ma
è un fatto da tenere per un eventuale lotto successivo.

---

## 2. Cosa è stato rimosso

**File:** `isola/isola_azioni.py` (prima: righe 1082-1092)

```python
def run_until_blocked(self, max_steps: int = 200) -> List[ActionEvent]:
    events: List[ActionEvent] = []
    for _ in range(max_steps):
        episode = self._episode
        if not episode or episode.get("status") != EpisodeStatus.IN_PROGRESS.value:
            break
        event = self.advance()
        events.append(event)
        if not event.ok or event.status != EpisodeStatus.IN_PROGRESS.value:
            break
    return events
```

**11 righe** (firma + docstring implicita + corpo), rimpiazzate da un commento
che documenta la rimozione e il motivo.

**Non modificato nulla d'altro:** `advance()`, `begin_current_step()`,
`complete_current_step()`, `start_generated()`, `start_staged()`, `start_afk()`,
`append_phase()`, `_complete_episode()`, `_salva_attivita_condivisa()`,
episodi, attività condivise, posizioni, comportamento delle azioni.
**Nessun altro file sorgente toccato.**

**Versione lasciata a `0.11.0`** (non bumpata): un bump avrebbe richiesto di
modificare le asserzioni in `tools/test_condivisa.py`, `test_problemi.py` e
`test_afk.py`, **vietate da questo lotto** («non intervenire su altri file»).
Il bump è demandato al lotto successivo.

---

## 3. Verifiche eseguite

| verifica | esito |
|---|---|
| `python3 -m py_compile isola/isola_azioni.py` | **OK** |
| `ast.parse` sul file intero | **OK** |
| conteggio `def` del modulo | 29 (prima 30) |
| ricerca residua `run_until_blocked` nel codice | **solo il commento che documenta la rimozione** (riga 1083) + le copie statiche `public/files/` e `public/preview.html`, non toccate per vincolo |
| ricerca residua nei test (`tools/*.py`) | **0** |

### 3.1 Test pertinenti al motore Azioni

| suite | esito |
|---|---|
| `tools/test_condivisa.py` (episodi, passi, attività condivisa, `advance()` in `esegui()`) | **111 OK, 0 FAIL** |
| `tools/test_afk.py` (`start_afk`, episodi AFK, validazioni) | **62 OK, 0 FAIL** |
| `tools/test_problemi.py` (`_phase_matches_goal`, `append_phase`, `start_afk`) | **35 OK, 0 FAIL** |
| **sottototale motore** | **208 OK, 0 FAIL** |

### 3.2 Regressione completa

| suite | esito |
|---|---|
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| `tools/test_memvisiva.py` | **44 OK, 0 FAIL** |
| **totale suite (incluse quelle del motore)** | **578 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — identici al repository di partenza** |

---

## 4. Osservazioni per i lotti successivi (nessuna azione qui)

1. **`advance()`** dopo questa rimozione non ha più chiamanti a runtime: resta
   usato solo da `tools/test_condivisa.py`. Da valutare in un lotto dedicato
   (non toccato, vincolo rispettato).
2. **`public/files/isola_azioni.py`** contiene ancora la copia con il metodo:
   è un file **scaricabile** dalla preview, non codice eseguito. Allinearlo (o
   meno) è una decisione di consegna, non di pulizia del codice.
3. Restano in lista dall'inventario: i 3 `owui_tool_*`, `isola_finestra_qt.py`,
   `stessa_stanza()`, `diagnostics()`, `verifica_webui_db_non_toccato()`,
   `_carica_stato()`, `resume_generated()` (con il vincolo §6.1) e le funzioni
   interne della finestra CTk di `isola_ui`.

---

## 5. Limiti

- Verifiche **statiche + test automatici**: **nessuna** esecuzione con LM Studio
  o con la finestra reale in questa fase, e **nessuna** è stata necessaria
  (la rimozione non tocca il flusso runtime).
- L'assenza di riferimenti è una prova di repository, non una garanzia su usi
  esterni al repo (script non presenti nel backup): come per l'inventario, vale
  finché non compare un chiamante.

---

## 6. Stato

**Lotto 1 completato: `run_until_blocked()` rimosso da `isola_azioni.py`
(11 righe), sintassi verificata, zero riferimenti residui nel codice,
578/578 verifiche verdi, `test_pannelli` invariato (833/13).
Nessun altro file sorgente modificato.**
