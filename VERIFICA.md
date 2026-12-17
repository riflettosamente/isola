# VERIFICA — Passo 6: correzioni mirate dopo revisione

**Data:** 16-12-2026 · **Correzioni applicate · `isola_cognitive_engine.py 0.7.0 → 0.7.1`**
**Test: 180/180** (47 passo 6 + correzioni · 64 regressione passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **Nessun test manuale su Windows eseguito.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.
> Anche `isola/ANALISI_riutilizzo_cervello.txt` aggiornato.

---

## 1. Difetto 1 — `_riga_attivita()` statico con `self`

**Cosa ho trovato, onestamente.** Nel codice consegnato al passo 6 il metodo
era un **metodo d'istanza senza decoratore**:

```python
def _riga_attivita(self, testo: str) -> str:      # nessun @staticmethod
```

chiamato come `self._riga_attivita(r.get("testo"))` → **funzionava**, quindi il
`TypeError` descritto in revisione **non si era verificato in quella forma**.
Non c'era nessun `@staticmethod` da correggere.

**Correzione comunque applicata**, perché la forma corretta è univoca e il
metodo non usa `self`:

```python
@staticmethod
def _riga_attivita(testo: str) -> str:            # firma senza self
```

La chiamata `self._riga_attivita(r.get("testo"))` resta valida per uno static
method → un solo argomento, nessuna ambiguità in nessuna delle due letture.

**Verifica** (test 9a, con un motore isolato che ha *solo* `isola.db`):

```
[Dove sono] posizione di Isola non registrata: …
[Cosa ho gia' fatto] sistemare la biblioteca — completata
```

obiettivo **ed** esito presenti, e **nessun residuo tecnico**: assenti
`ID episodio`, `Passi completati`, `Esito verificato`.

## 2. Difetto 2 — recupero delle intuizioni (`intuition_desire`)

**Questo era reale, ed è la causa per cui le intuizioni non entravano mai.**

Ho scaricato il formato autentico da `archivi/isola_intuizioni.jsonl` del backup
(**50 record**):

| | valori reali |
|---|---|
| **chiavi** | `id, timestamp, source, category, category_free, **intuition_desire**, status, use_count, score, …` |
| **status** | `RESTING` (49), `AVAILABLE` (1) |
| **category** | `IMMAGINAZIONE` (38), **`DESIDERIO` (7)**, `CURIOSITA` (4), `DUBBIO` (1) |

Il contenuto sta **tutto in `intuition_desire`**. La vecchia lista di chiavi era
`("text", "thought", "intuition", "content", "message")` → **ogni intuizione
aperta veniva recuperata vuota** e poi scartata dal filtro di lunghezza: la fonte
Traccia non ha mai prodotto nulla.

**Correzione:**

```python
def primo(records, chiavi=("intuition_desire", "text", "thought",
                          "intuition", "content", "message")):
```

Più un'affinamento sul criterio di esclusione: oltre a `status == "ARCHIVED"`
(stesso criterio di `Controllore.desideri()`), ora **un record con `archived_at`
valorizzato è considerato archiviato**, anche se lo `status` non lo dice.

**Verifica** (test 9b, con i record reali):

- contenuto dell'intuizione aperta recuperato (`intuition_desire` presente nel blocco)
- **desiderio aperto riconosciuto**: `category=DESIDERIO` → etichetta `Desiderio aperto`
- record con `status=ARCHIVED` **escluso**
- **nessun record o archivio modificato**: `mtime` **e** contenuto identici

## 3. Refuso trovato dal test

`_riga_attivita()` produceva `compleata` invece di `completata`. Corretto, con
un'asserzione che verifica **sia** la forma giusta **sia** l'assenza di quella
sbagliata.

## 4. Test eseguiti — 180/180 ✅

| suite | esiti | contenuto |
|---|---|---|
| `tools/test_p6.py` | **47 OK** | 37 del passo 6 + **10 nuovi** (sez. 9: difetto 1, difetto 2, record reali, nessuna modifica, ciclo pensieri + RNG invariati) |
| `tools/test_h24.py` | **64 OK** | regressione passi 1, 2, 2b, 3, 4 |
| `tools/test_p5.py` | **69 OK** | passo 5 + correzioni A e B |

**`tsc --noEmit` ✅ · `npm run build` ✅ · 27 sorgenti.**

## 5. `tools/test_p6.py` — nel repository

**Non è locale ad ARENA:** i tre file di test sono nel repository, in `tools/`:

```
python3 tools/test_h24.py     # 64 OK
python3 tools/test_p5.py      # 69 OK
python3 tools/test_p6.py      # 47 OK
```

Nessuna dipendenza esterna, nessun LM Studio (parti grafiche stubate). Non
entrano nel bundle: Vite parte da `src/`.

## 6. Non modificato (come richiesto)

`isola_pianificatore.py` · `isola_controllore.py` · `isola_azioni.py` ·
`isola_conversazione.py` · `isola_memoria.py` · `isola_posizioni.py` ·
UI PySide6/Qt · prompt esterni · **regole H24** · resoconti · struttura della memoria.

**Modificato: un solo file sorgente**, `isola_cognitive_engine.py` (0.7.1), più
i file di test e la documentazione.

## 7. Limiti residui

1. **I record usati nei test sono reali nel *formato*** (chiavi, status,
   category, `intuition_desire` presi dall'archivio autentico), ma il testo è
   abbreviato per dimensione e i record vivono nel test, non in un
   `isola_intuizioni.jsonl` di produzione — quel file non è nel repository.
2. **`AVAILABLE` (1 record) e `RESTING` (49)**: entrambi considerati *aperti*.
   Se in produzione lo stato di un desiderio si esprime solo con
   `archived_at`, il criterio copre il caso; non ho potuto verificare altri
   valori di `status`.
3. **Nessun test manuale su Windows**: da verificare in produzione che le
   intuizioni e i desideri compaiano davvero nello spunto di un'iniziativa.
4. La correzione 1, nella forma in cui era nel mio codice, **non correggeva un
   bug reale** (il metodo funzionava): l'ho comunque messa in forma statica
   perché è la forma corretta. Il bug **reale** era il difetto 2.

**Fermo qui.** Nessun altro passo dell'autonomia H24 avviato.
