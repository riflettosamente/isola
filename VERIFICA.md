# VERIFICA — Lotto 3: rimozione moduli OWUI legacy

**Data:** 16-12-2026 · **3 file eliminati da `isola/` · nessun altro file toccato · 578 verifiche, 0 FAIL · i 13 errori preesistenti di `test_pannelli` identici.**

> **Archivio.** I report precedenti (analisi Lotto 2 inclusa) sono in
> `docs/VERIFICA_archivio.md`, invariati.

---

## 1. File eliminati (esclusivamente questi tre)

| file | righe | byte | versione dichiarata | sostituito da |
|---|---|---|---|---|
| `isola/owui_tool_memoria_cognitiva.py` | 660 | 27.733 | `3.2.0` | `isola_strumento_memoria_cognitiva.py` |
| `isola/owui_tool_memoria_visiva.py` | 210 | 8.504 | `1.2.0` | `isola_strumento_memoria_visiva.py` |
| `isola/owui_tool_visione_web.py` | 1.325 | 52.031 | `2.10.0` | `isola_strumento_visione_web.py` |

**Totale: 2.195 righe / ~88 KB.** Verifica post-rimozione: i tre nomi non compaiono più in `isola/` (elenco cartella controllato); **21 file Python** restano nella cartella.

**Non eliminato e non modificato (vincoli):** `public/files/` (**5 file OWUI intatti**, verificati byte), `tools/test_pannelli.py`, i tre `isola_strumento_*`, ogni altro sorgente, prompt, memoria, configurazioni, `isola_pensiero.pyw`, `isola_ui.py`.

---

## 2. Verifiche eseguite

### 2.1 Riferimenti residui ai tre moduli

| dove | esito |
|---|---|
| codice (`isola/*.py`, `*.pyw`) | **0** |
| test (`tools/*.py`) | **0 chiamate/import**; restano solo le **stringhe** in `test_pannelli:1655-1657` (lista `spariti`, file non toccato per vincolo) |
| `src/` (preview) | **0** |
| commenti nei moduli attuali | **3**, solo documentari: «FASE 4-C: migrato da owui_tool_…» nei docstring di `isola_strumento_*` (file non modificabili) |
| esclusi per vincolo | `public/files/*` (copie scaricabili), `docs/VERIFICA_archivio.md`, `public/preview.html` |

Nessun `getattr`, nessuna stringa dinamica, nessuno schema per Gemma, nessun callback che richiami i tre nomi.

### 2.1.b Effetto sulla preview (verificato, non previsto dall'analisi)

`src/data/isola.ts:5` usa **`import.meta.glob("../../isola/*.{py,pyw,txt}")`**:
l'indice della scheda **sorgenti** legge la cartella `isola/` **a ogni build**.
Conseguenze verificate:

- i tre file **spariscono dall'indice della preview** (comportamento voluto:
  l'indice riflette `isola/`, come recita il commento «cambio un .py → rinfresca»);
- **nessun errore** di build o di runtime: il glob non richiede che tutti i
  file esistano;
- il bundle è passato da 1.881 kB a **1.789 kB** (−92 kB ≈ le 88 kB dei tre
  file): conferma che il contenuto veniva incorporato in build;
- **le copie in `public/files/` restano** e restano scaricabili da
  `/api/download?nome=…` (non sono mai state nell'indice);
- **`public/preview.html`** (artefatto di una build precedente, non rigenerata
  in questo lotto) contiene ancora l'indice vecchio con i tre nomi: si allinea
  alla prossima `tools/build_preview.sh`.

### 2.2 Verifica sintattica dei moduli attuali

`python3 -m py_compile isola/*.py isola/*.pyw` → **TUTTI OK (21 file)**.

### 2.3 Test pertinenti

| suite | esito |
|---|---|
| `test_ricordi.py` (legge `isola_strumento_memoria_visiva`, `owui_tool_*` nel §4) | **79 OK, 0 FAIL** |
| `test_memvisiva.py` (Fase 1 memoria visiva) | **44 OK, 0 FAIL** |
| `test_condivisa.py` (motore azioni) | **111 OK, 0 FAIL** |
| `test_afk.py` | **62 OK, 0 FAIL** |
| `test_problemi.py` | **35 OK, 0 FAIL** |
| **sottototale** | **331 OK, 0 FAIL** |

### 2.4 Regressione

| suite | esito |
|---|---|
| `test_h24.py` | **64 OK, 0 FAIL** |
| `test_p5.py` | **69 OK, 0 FAIL** |
| `test_p6.py` | **47 OK, 0 FAIL** |
| `test_separazione.py` | **30 OK, 0 FAIL** |
| `test_diag.py` | **37 OK, 0 FAIL** |
| **totale (incluse le pertinenti)** | **578 OK, 0 FAIL** |
| `test_pannelli.py` | **833 OK, 13 FAIL** |

### 2.5 I 13 errori preesistenti: **invariati, uno per uno**

```
owui_tool_memoria_cognitiva: doveva essere eliminato, ma e' importabile
owui_tool_memoria_visiva: doveva essere eliminato, ma e' importabile
owui_tool_visione_web: doveva essere eliminato, ma e' importabile
owui_filter_systemprompt_txt: doveva essere eliminato, ma e' importabile
isola_owui_function: doveva essere eliminato, ma e' importabile
chat: la posizione di Emi NON entra nel system prompt
FASE 7 continuita': AttributeError: 'Controllore' object has no attribute 'azioni'
tab memoria: AttributeError: 'types.SimpleNamespace' object has no attribute 'Ignored'
ritorno e active_episode: AttributeError: 'types.SimpleNamespace' object has no attribute 'episode_id'
piano: 0 righe (solo intent=muovi)
telemetria muovi: IndexError: list index out of range
tab Azione colonna destra: NameError: name 'QSizePolicy' is not defined
FASE 1 presenza: AttributeError: 'Controllore' object has no attribute 'azioni'
```

**Confermata la previsione del Lotto 2:** i 5 fallimenti OWUI nascono dalle copie
in `public/files/` (il test fa `sys.path.insert(0, public/files)`), **non** dai
file di `isola/`: rimuovendo questi ultimi **nessuno dei 13 è cambiato**.

### 2.6Nota su due esecuzioni fallite (ambiente, non regressione)

Al primo giro `test_p5` e `test_separazione` (5a, 5b) sono falliti. Causa
verificata: `time.monotonic() = 75,5 s` → i test chiamano
`contesto_assenza(…, time.monotonic() - 120)` → valore **negativo** → la funzione
torna `""` **per disegno** (vincolo già documentato: `time.monotonic()` è il
tempo di boot). **Atteso che l'uptime superasse i 120 s, entrambe le suite sono
tornate verdi** (`test_p5 69/0`, `test_separazione 30/0`, ripetute). Nessun
sorgente era cambiato fra le due esecuzioni.

---

## 3. Cosa NON è stato fatto

- ❌ nessuna modifica a `public/files/` (le 5 copie OWUI restano, come da vincolo)
- ❌ nessuna modifica a `tools/test_pannelli.py`
- ❌ nessuna modifica ai `isola_strumento_*`, ad altri sorgenti, ai prompt, alla memoria, alle configurazioni
- ❌ nessuna altra pulizia in questo lotto (gli altri candidati dell'inventario — `isola_finestra_qt.py`, `stessa_stanza()`, `diagnostics()`, `verifica_webui_db_non_toccato()`, `_carica_stato()`, `resume_generated()`, le funzioni della finestra CTk — **restano al loro posto**)
- ❌ nessuna esecuzione con LM Studio (non necessaria: rimozione di codice non registrato e non importato)

---

## 4. Limiti residui

1. **`public/files/owui_tool_*.py` + `owui_filter_systemprompt_txt.py` + `isola_owui_function.py` restano**: sono risorse servite da `/api/download` e sono la causa dei 5 FAIL OWUI. Il loro destino è una decisione di **consegna** (Lotto 2, §5), non di pulizia del codice.
2. I 3 commenti «migrato da owui_tool_…» nei docstring dei moduli attuali restano (file non modificabili in questo lotto): sono storici, non riferimenti funzionali.
3. L'assenza di riferimenti è una prova di repository: non esclude usi esterni al backup.
4. `test_p6 9b` resta aleatoria (47/0 in questa sessione, nota già documentata).

---

## 5. Stato

**Lotto 3 completato: rimossi esclusivamente `isola/owui_tool_memoria_cognitiva.py`,
`isola/owui_tool_memoria_visiva.py`, `isola/owui_tool_visione_web.py` (2.195 righe).
Zero riferimenti residui nel codice, `py_compile` OK sui 21 file rimanenti,
578/578 verifiche verdi, i 13 errori di `test_pannelli` invariati.
Nessun file in `public/files/`, nessun test, nessun altro sorgente modificato.**
