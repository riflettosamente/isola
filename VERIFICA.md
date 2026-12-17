# VERIFICA — Isola Pensiero: correzione `TypeError` in `_budgeti_pensiero()`

**Data:** 16-12-2026 · **Correzione applicata · `isola_cognitive_engine.py` (una riga)**
**Test: 247/247** (37 diagnostica · 30 separazione · 47 passo 6 · 64 passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **Il problema runtime NON è dichiarato risolto: serve il collaudo su PC.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Modifica esatta

**File: `isola_cognitive_engine.py` — una sola riga.**

```diff
+    @staticmethod
     def _budgeti_pensiero(modalita: str, max_pensiero: int,
                           default: int, retry: int) -> tuple:
```

Firma e corpo **invariati**, verificati da test (`D6b`, `D6c`):
`def _budgeti_pensiero(modalita: str, max_pensiero: int, default: int, retry: int) -> tuple:`,
`if modalita == "flash": return (max_pensiero, max_pensiero)`,
`return (default, retry)`.

**Non toccati:** `generate_thought_via_lm_studio()` · la strumentazione
diagnostica · `isola_cognizione.py` · `isola_llm.py` · altri moduli · nessun
refactoring.

### Nota sul versionario

**La versione è rimasta `0.7.2`.** L'istruzione limitava le modifiche al
decoratore e chiedeva di aggiornare `VERIFICA.md`; quindi non ho toccato né il
`version:` né il changelog del docstring. Se preferite allinearli, è una riga —
dimmelo e la aggiorno (comporterà l'aggiornamento delle aspettative nelle suite).

## 2. Verifiche richieste ✅

| richiesta | esito |
|---|---|
| **invocabile via `self` senza `TypeError`** | ✅ `D6d` — `e._budgeti_pensiero("flash", 120, 1024, 1536)` non lancia più |
| **modalità flash** | ✅ `D6e` → `(120, 120)` |
| **modalità normale** | ✅ `D6f` → `(1024, 1536)` (e `D6g` altre modalità → `(default, retry)`) |
| **diagnostica intatta** | ✅ `D7e` traceback completo · `D7d` messaggio UI letterale · `D7f` nessun contenuto personale · `D5a–D5e` invarianze |

**Il test che conta, D7:** nessun patch sul codice reale — si verifica che il
percorso **superi** il budget e arrivi alla chiamata a LM Studio:

```
Pensiero non generato | fase=richiesta | tentativo=1 | trigger=FLUSSO | finish=-
| ValueError: test-dopo-budget
```

`fase=richiesta` (non `preparazione`), `tentativo=1` (non `0`) e **nessun
`_budgeti_pensiero` nel traceback** → prima della correzione quel punto dava
`TypeError … takes 4 positional arguments but 5 were given` con
`fase=preparazione · tentativo=0`.

## 3. Test eseguiti — 247/247 ✅

### Suite presenti nel repository (`tools/`) — tutte eseguite

| file | esiti | contiene |
|---|---|---|
| `tools/test_diag.py` | **37** | D1–D5 diagnostica · **D6 correzione `@staticmethod`** · **D7 percorso reale** |
| `tools/test_separazione.py` | 30 | separazione archivio azioni / cronologia |
| `tools/test_p6.py` | 47 | passo 6 (spunto cognitivo) |
| `tools/test_h24.py` | 64 | regression passi 1, 2, 2b, 3, 4 |
| `tools/test_p5.py` | 69 | passo 5 + correzioni A e B |

```
python3 tools/test_diag.py        # 37 OK
python3 tools/test_separazione.py # 30 OK
python3 tools/test_p6.py          # 47 OK
python3 tools/test_h24.py         # 64 OK
python3 tools/test_p5.py          # 69 OK
```

Nessuna dipendenza esterna, nessun LM Studio (parti grafiche stubate), non
entrano nel bundle.

### Test locali (non nel repository)

**Nessuno.** Gli script appoggianti usati durante lo sviluppo vivevano in
`/tmp` e sono stati **riproposti dentro `tools/`** proprio perché non erano
riproducibili: oggi **tutto ciò che è stato eseguito è nel repository** e
rieseguibile con i cinque comandi sopra. Nessun risultato dichiarato poggia su
un file locale.

**`tsc --noEmit` ✅ · `npm run build` ✅ (1.792 kB) · 27 sorgenti.**

## 4. Anomalie riscontrate

1. **Il test D2 ha dovuto essere riscritto.** Serviva a simulare un'eccezione
   *prima* del ciclo; con la correzione il codice reale non explode più in quel
   punto, quindi ora simula esplicitamente (`_budget_rotto`) e verifica
   l'inizializzazione di `tentativo = 0`. Il caso reale è coperto da **D7**.
2. **Due aspettative di versione** nelle suite (`test_diag` D5f, più le
   aspettative di `test_p6`/`test_h24`/`test_separazione` che guardano
   `0.7.1`) — **nessuna è stata toccata**, perché la versione non è cambiata.
   Se alzerete il `version:`, andranno aggiornate.
3. **Nessuna anomalia sul codice**: `py_compile` su 24 file, `tsc`, build.

## 5. Stato del problema runtime — **NON dichiarato risolto**

La correzione rimuove una **causa sufficiente** a produrre il sintomo
(`TypeError` a ogni tentativo, dentro il `try`, nel ramo che non loggava). Ma:

- **non l'ho osservata in esecuzione reale** con LM Studio — la dimostrazione è
  statica (la chiamata con `self` + 4 argomenti, e il traceback del test D2 prima
  della correzione);
- **potrebbero esserci altre cause** che la diagnostica isolerebbe ora con
  `fase`, `tentativo` e traceback;
- il pannello **potrebbe continuare a mostrare il messaggio** per un motivo diverso.

**Servono quindi i vostri test su PC:**

1. un giro con il pannello Pensieri → **se non compare più**, problema risolto;
2. **se compare**, leggere la riga
   `Pensiero non generato | fase=… | tentativo=… | … | <Tipo>: <messaggio>`
   con il traceback: quella è la causa reale, già isolata;
3. `curl http://localhost:1234/v1/models` → id `gemma4-12b-qat-uncensored-hauhaucs-balanced`.

## 6. Vincoli rispettati

- ✅ modificato **esclusivamente** `isola_cognitive_engine.py`, una riga
- ✅ firma e corpo della funzione invariati (test `D6b`, `D6c`)
- ✅ `generate_thought_via_lm_studio()` e la diagnostica non toccati (`D5`, `D7e`)
- ✅ `isola_cognizione.py`, `isola_llm.py` e gli altri moduli non toccati
- ✅ nessun refactoring
- ✅ versione non modificata (vedi §1)

**Fermo qui.** Nessun'altra modifica.
