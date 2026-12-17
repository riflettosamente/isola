# VERIFICA — MEMORYVISION Fase 1: correzione e verifica finale

**Data:** 16-12-2026 · **correzione circoscritta: 1 documento + 4 nuove verifiche statiche, nessun file sorgente toccato · `test_memvisiva` 44/44 · 480 verifiche nelle suite eseguite, 0 FAIL.**

> **Archivio.** Il report della Fase 1 (con l'affermazione errata su
> `cancel_check`) è in `docs/VERIFICA_archivio.md`, invariato.

---

## 1. Cosa è stato corretto in questo giro

| file | toccato? | cosa |
|---|---|---|
| `docs/VERIFICA.md` | **sì** | riscritto il paragrafo sul worker (affermazione errata corretta) e aggiornato l'esito delle verifiche |
| `tools/test_memvisiva.py` | **sì** | **+4 verifiche** (6h, 6i, 6j, 6k) sul percorso MemoryVision e sul trasporto; totale **40 → 44** |
| ogni file sorgente `isola/*` | **NO** | nessuna modifica: `isola_llm.py 0.1.2`, `isola_strumento_memoria_visiva.py 0.2.0`, `isola_customtkinter.pyw 1.4.1`, `isola_cognitive_engine.py 0.7.2`, `isola_conversazione.py 0.5.1` **invariati** |
| vecchi ricordi visivi | **NO** | nessun `.txt` letto e riscritto in questo giro |

**Nessun refactoring, nessun nuovo sistema di cancellazione, nessuna modifica al
trasporto HTTP, nessuna anticipazione della Fase 2.**

---

## 2. Correzione al paragrafo del worker

**Prima (ERRATO):** *«`interprete()` non accetta oggi `cancel_check` usato dal
tool»*.

**Verificato sul sorgente (`isola_llm.py`):**

```python
def interprete(self, payload: dict, cancel_check: Optional[Callable[[], bool]] = None) -> Any:
    """Non-streaming, bassa priorita'. Puo' essere annullato."""
    return self.esegui(payload, PRIORITA_INTERPRETE, stream=False, cancel_check=cancel_check)
```

**Corretto:** `interprete()` **accetta già** `cancel_check` e **lo inoltra** a
`esegui()`, che lo conserva sulla `Richiesta` (`self.cancel_check`, riga 118).
Quindi il **parametro è supportato** e il tool *potrebbe* passarlo.

**Distinzione essenziale — supporto del parametro ≠ possibilità di interrompere:**

| livello | cosa succede | dove |
|---|---|---|
| **parametro** | `interprete(payload, cancel_check=…)` → `esegui(…, cancel_check=…)` → `Richiesta.cancel_check` | `isola_llm.py:248-254`, `:183`, `:207`, `:118` |
| **prima del trasporto** | il worker salta la richiesta **se è già annullata quando sta per partire** | `isola_llm.py:309` `if req.annulla.is_set():` |
| **durante il trasporto — streaming** | `cancel_check` e `req.annulla` vengono consultati **a ogni chunk** e lo stream si interrompe | `isola_llm.py:423-428` (`_post_stream`) |
| **durante il trasporto — NON streaming** | **`_post_json()` non contiene nessun controllo**: la chiamata `requests.post(…, stream=False)` va a compimento, la cancellazione viene raccolta solo **dopo** | corpo di `_post_json` (verificato: **zero** occorrenze di `annulla` / `cancel_check`) |

**Conseguenza per la richiesta visiva:** essa usa `stream=False`, quindi — anche
se il tool passasse `cancel_check` — **una volta partita la richiesta HTTP non
sarebbe interrompibile**: l'annullamento avrebbe effetto solo alla chiamata
successiva. Non è un difetto del tool, è il limite del trasporto non-streaming.
**Non ho introdotto alcun sistema di cancellazione né modificato il trasporto**:
la Fase 1 usa il tool così com'è.

---

## 3. Verifica del percorso MemoryVision (eseguite)

| punto richiesto | verifica eseguita | esito |
|---|---|---|
| **`_memoria_visiva.llm = llm` eseguito prima dell'uso dello strumento** | lettura di `isola_customtkinter.pyw`: iniezione alla **riga 1156**, callback `_memoria_visiva.check_visual_memories` (1174) e `_memoria_visiva.save_visual_note` (1210), `conversazione.registra_strumento(...)` nel ciclo su `_elenco` (1234) → **l'iniezione precede la registrazione**, quindi precede qualsiasi invocazione dello strumento. Verifica automatica **6h** | **OK** |
| **`_chiama_llm()` usa il worker quando disponibile** | codice: `llm = getattr(self, "llm", None)` → `llm.interprete(payload)`; **6e** (`llm.interprete(payload)` presente nel sorgente) + prova dinamica **5a** (la chiamata passa dal worker) | **OK** |
| **payload multimodale invariato a LM Studio** | prova dinamica con `IsolaLLM` **reale** e `requests.post` intercettato: **5b** = 2 parti, `image_url` con `base64,`, `stream: False`; **5c** = `isola_llm.py` intatto (`version: 0.1.2`, `def interprete(` invariato); corpo di `_post_json` inoltra `json=req.payload` | **OK** |
| **percorso standalone ancora funzionante** | **5e**: senza `self.llm` la chiamata HTTP diretta parte (`post_chiamate == 1`) e il formato a due sezioni viene prodotto comunque | **OK** |
| *(nuovo)* **parametro `cancel_check` supportato** | **6i**: `cancel_check` nella firma di `interprete` e `cancel_check=cancel_check` nel corpo | **OK** |
| *(nuovo)* **trasporto non interrompibile** | **6j**: nel corpo di `_post_json` **zero** occorrenze di `annulla`/`cancel_check` · **6k**: l'unico controllo prima del trasporto è `if req.annulla.is_set():` nel worker | **OK** |

---

## 4. Test effettivamente eseguiti e risultati

**In questo giro:**

| suite | esito |
|---|---|
| `tools/test_memvisiva.py` (ora **44** verifiche) | **44 OK, 0 FAIL** |
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| `tools/test_condivisa.py` | **110 OK, 0 FAIL** |
| **totale suite** | **480 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `py_compile` dei file toccati | **OK** |

**Nota di onestà su due esecuzioni fallite durante il controllo.** A inizio
controllo `test_p5` (T3b) e `test_separazione` (5a, 5b) sono falliti con
`AttributeError: 'NoneType' object has no attribute 'get'`. Causa verificata e
**non legata a questa modifica**: quei test chiamano
`contesto_assenza(orologio, time.monotonic() - 120)` e la macchina aveva un
**uptime < 120 s** → `dal_monotonic` negativo → `contesto_assenza()` ritorna `""`
**per disegno** (vincolo già documentato nell'archivio, PARTE Z: *«time.monotonic()
è il tempo di BOOT … diventa negativo e contesto_assenza() ritorna ""»*). Rilevato
`time.monotonic() = 127 s` al momento del fallimento. **Rieseguite con uptime
> 120 s: `test_p5 69/0` e `test_separazione 30/0`, due volte.** Nessun sorgente
era cambiato fra le due esecuzioni.

---

## 5. Limiti ancora presenti

1. **Il trasporto non-streaming non è interrompibile** (sez. 2): la richiesta
   visiva, una volta partita, arriva a compimento. Se si vorrà fermarla,
   servirà un intervento **separato** su `isola_llm.py` — **non fatto, non
   anticipato**.
2. **Nessuna prova con LM Studio reale**: la qualità della separazione
   osservazione/impressione e il rispetto dei quattro marcatori vanno visti con
   Gemma accesa.
3. **Vecchi `.txt` nel formato precedente**: restano tali fino a una riscrittura
   manuale (nessuna conversione automatica); la cartella resta **mista**.
4. **`save_visual_note` non verifica la coerenza** fra osservazione e
   impressione: il controllo è nel prompt.
5. **Fase 2 non anticipata**: `get_memoryvision_context()` legge ancora il
   `.txt` come testo unico e **non distingue** le due sezioni.
6. **`test_p5` / `test_separazione` sono sensibili all'uptime della macchina**
   (vincolo noto dei test, non del prodotto): su una macchina accesa da meno di
   120 s falliscono senza che nulla sia cambiato.
7. `ANALISI_riutilizzo_cervello.txt` non aggiornato (tabella versioni arretrata).

---

## 6. Stato

**Correzione completata: paragrafo worker riscritto con la distinzione fra
supporto del parametro e reale possibilità di interrompere il trasporto;
4 nuove verifiche sul percorso MemoryVision; `test_memvisiva` 44/44;
regressione 480/480 + `test_pannelli` invariato; nessun sorgente toccato,
nessun ricordo visivo modificato, Fase 2 non anticipata.**

**Non eseguito e quindi non dichiarato superato:** la prova **con LM Studio
acceso** (prompt a due sezioni, comportamento reale di Gemma), la finestra
reale, e le prove pratiche di `ANALISI` sez. 4.
