# VERIFICA — Isola Pensiero: strumentazione diagnostica applicata

**Data:** 16-12-2026 · **Modifica diagnostica applicata · `isola_cognitive_engine.py 0.7.1 → 0.7.2`**
**Test: 234/234** (24 diagnostica · 30 separazione · 47 passo 6 · 64 passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **La causa NON è stata corretta** (come richiesto).

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Modifica esatta — `isola_cognitive_engine.py`, `generate_thought_via_lm_studio()`

### 1.1 Inizializzazione sicura **prima** del `try`

```python
        # --- DIAGNOSTICA PENSIERI (Isola Pensiero, 16-12-2026) ---
        fase = "preparazione"
        tentativo: int = 0          # nasce dentro il for: potrebbe non
        finish_reason = None        # essere mai assegnato se l'eccezione
        choice = None               # arriva prima del primo giro
        try:
            choice = None
            …
```

`tentativo` è inizializzato a `0` **prima** del ciclo: se l'eccezione arriva
prima del primo tentativo, nel log compare `tentativo=0` invece di un
`NameError` nella diagnostica stessa.

### 1.2 Marcatore di fase (5 punti, nessuna modifica di logica)

| fase | dove |
|---|---|
| `preparazione` | inizializzazione |
| `richiesta` | prima del `for` — quindi anche durante la chiamata a LM Studio |
| `stream` | dopo la risposta ricevuta |
| `estrazione` | prima di `choice.get("message")` / `_extract_final_content` |
| `interpretazione` | prima di `interpret_thought_semantically` |
| `salvataggio` | prima di `_save_thought` |

Più `tentativo = attempt` e `finish_reason = choice.get("finish_reason")`
dentro il ciclo (solo se `choice` è un dict).

### 1.3 Il ramo che taceva

```diff
-        except (ValueError, KeyError, TypeError):
+        except (ValueError, KeyError, TypeError) as errore:
+            try:
+                LOGGER.exception(
+                    "Pensiero non generato | fase=%s | tentativo=%d | "
+                    "trigger=%s | finish=%s | %s: %s",
+                    fase, tentativo, trigger_source,
+                    finish_reason if finish_reason is not None else "-",
+                    type(errore).__name__, errore)
+            except Exception:
+                try:
+                    LOGGER.error("…diagnostica non disponibile (fase=%s, tentativo=%d)", …)
+                except Exception:
+                    pass
             return ( "Errore", "#ff4a4a",
                       "LM Studio ha restituito una risposta non valida. Controlla il log.",
                       None, None )
```

- **`LOGGER.exception` dentro l'`except`** → registra **tipo, messaggio e
  traceback completo** (`exc_info`).
- **Guard annidato**: se anche solo `LOGGER.exception` dovesse fallire, il
  fallback è a sua volta protetto → **la diagnostica non può generare una seconda
  eccezione** né sostituire quella reale.
- **Messaggio UI invariato, letteralmente** (testato).

### 1.4 Cosa NON viene registrato

Solo `fase`, `tentativo`, `trigger_source`, `finish_reason`, tipo e messaggio
dell'eccezione. **Nessun prompt, nessun DNA, nessuna cronologia della chat,**
nessun `system_prompt`/`user_content` — verificato da test (sez. D4).

**Non toccati:** logica di generazione · `_stream_chat_completion()` ·
`isola_cognizione.py` · `isola_llm.py` · chat · memoria · desideri · intuizioni ·
azioni · autonomia H24 · prompt · configurazioni LM Studio.

## 2. Verifiche richieste ✅

| richiesta | esito |
|---|---|
| **traceback registrato** | ✅ `exc_info` presente nel record, con `ValueError` e il messaggio dell'eccezione |
| **fase e tentativo registrati** | ✅ `fase=richiesta · tentativo=1` (eccezione nel ciclo) e `fase=preparazione · tentativo=0` (eccezione prima del ciclo) |
| **la diagnostica non genera una seconda eccezione** | ✅ con `LOGGER.exception` **e** `LOGGER.error` forzati a esplodere, il metodo **non lancia nulla** e restituisce comunque la tupla UI |
| **messaggio UI invariato** | ✅ identico anche con il log rotto: `("Errore", "#ff4a4a", "LM Studio ha restituito una risposta non valida. Controlla il log.", None, None)` |
| **nessun contenuto personale** | ✅ nel log non compaiono `system_prompt`, `user_content`, `storia`, `Tracce di conversazione`, `Il tuo corpo` |

## 3. Test — 234/234 ✅

| suite | esiti |
|---|---|
| **`tools/test_diag.py`** (nuova) | **24** — D1 traccia completa · D2 eccezione prima del ciclo · D3 nessuna seconda eccezione · D4 nessun contenuto personale · D5 invarianze |
| `tools/test_separazione.py` | 30 |
| `tools/test_p6.py` | 47 |
| `tools/test_h24.py` | 64 |
| `tools/test_p5.py` | 69 |

`tsc --noEmit` ✅ · `npm run build` ✅ (1.794 kB) · **27 sorgenti** · 5 file di
test in `tools/`, tutti eseguibili senza LM Studio.

## 4. ⚠️ Risultato emerso dagli stessi test: la causa è probabilmente individuata

Il test **D2** non applica nessun patch: lascia esplodere il codice reale. Ed esplode qui:

```
TypeError: IsolaCognitiveEngine._budgeti_pensiero() takes 4 positional arguments but 5 were given
```

**Perché:** `def _budgeti_pensiero(modalita, max_pensiero, default, retry)` è
definito **senza `self` e senza `@staticmethod`** (riga 1999), ma viene chiamato
come `self._budgeti_pensiero(modalita, max_pensiero, …)` → Python passa `self` →
**5 argomenti contro 4** → `TypeError`.

**Perché spiega tutto il sintomo:**

- la chiamata è **la prima istruzione dentro il `try`** → l'eccezione viene
  catturata dal ramo che **non loggava** → messaggio generico, log vuoto ✅
- avviene **a ogni tentativo** di pensiero → «continua ad uscire» ✅
- nessun altro percorso la usa → chat, desideri, intuizioni, memoria, azioni e
  H24 **funzionano tutti** ✅
- il `return` è prima di `_save_thought` → **nessun pensiero viene mai salvato** ✅

**Non è una mia regressione:** ho scaricato l'originale da
`github.com/riflettosamente/isola` e il difetto c'è **anche lì**, con la stessa
forma (`def _budgeti_pensiero` senza decoratore, chiamato con `self`, 17
`@staticmethod` in entrambi i file).

**Stato: NON CORRETTO** — come richiesto, in questa fase si ottiene prima
l'errore reale dai log. La strumentazione ora lo renderà visibile **alla prima
esecuzione**: nel log comparirà
`Pensiero non generato | fase=preparazione | tentativo=0 | … | TypeError: …_budgeti_pensiero()…`
con il traceback completo.

## 5. Cosa serve da voi

1. **Un giro su PC** col pannello Pensieri → il log deve contenere la riga di
   cui sopra. Se c'è, la causa è confermata e passiamo alla correzione
   (`@staticmethod`, una riga).
2. Se la riga **non** c'è o riporta un'eccezione diversa, quella è la causa
   reale e la diagnostica l'ha già isolata con `fase`, `tentativo` e traceback.
3. `curl http://localhost:1234/v1/models` per l'id del modello (coincidenza col
   codice verificata, sul server no).

## 6. Vincoli rispettati

- ✅ logica di generazione dei Pensieri **invariata**
- ✅ `_stream_chat_completion()` non toccato
- ✅ `isola_cognizione.py` e `isola_llm.py` non toccati
- ✅ chat, memoria, desideri, intuizioni, azioni, H24 non toccati
- ✅ nessun refactoring né modifica collaterale: **un solo blocco** (`except …`)
  più i marcatori di fase e l'inizializzazione, tutti diagnostici
- ✅ **causa non corretta** in questa fase

## 7. Prossimo passo

In attesa dell'esito del giro su PC per procedere — se confermato, la correzione
di `_budgeti_pensiero` è **una riga** (`@staticmethod`), con test di regressione
sulle cinque suite.
