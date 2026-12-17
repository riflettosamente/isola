# VERIFICA — MEMORYVISION Fase 1: osservazione e impressione separate

**Data:** 16-12-2026 · **2 file sorgente modificati · suite nuova `test_memvisiva` 40/40 verdi · 476 verifiche nelle suite eseguite, 0 FAIL (più i 13 FAIL preesistenti di `test_pannelli`).**

> **Archivio.** I report precedenti (attività condivise, prosecuzione,
> falsi positivi) sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. File modificati e versioni

| file | da | a | cosa |
|---|---|---|---|
| `isola_strumento_memoria_visiva.py` | `0.1.0` | **`0.2.0`** | separazione OSSERVAZIONE / IMPRESSIONE DI ISOLA · nuovo prompt · formato stabile + `formatta_nota()` / `leggi_nota()` / `normalizza_analisi()` · `_chiama_llm()` (worker o HTTP) · `save_visual_note(..., impressione="")` · lettura compatibile dei vecchi `.txt` |
| `isola_customtkinter.pyw` | `1.4.0` | **`1.4.1`** | **una riga**: `_memoria_visiva.llm = llm` (iniezione del worker unico nel tool visivo) + voce di changelog |
| `tools/test_memvisiva.py` | — | **nuovo** | **40 verifiche** |
| `tools/test_h24.py`, `test_p6.py`, `test_separazione.py`, `test_condivisa.py`, `test_memvisiva.py` | asserzioni `1.4.0` | **`1.4.1`** | allineamento versioni |

**NON modificati (vincoli rispettati):** `isola_llm.py` (**`0.1.2`**, invariato — vedi sez. 4), `isola_cognitive_engine.py` (`0.7.2`), `isola_conversazione.py` (`0.5.1`), `isola_pianificatore.py`, `isola_azioni.py`, `isola_controllore.py`, `isola_memoria.py`, `isola_cognizione.py`, il sistema dei Pensieri, il recupero dei ricordi (`test_ricordi`, `get_memoryvision_context`, `check_visual_memories` in lettura), tutta la UI, `archivi/`. Nessun nuovo motore cognitivo, nessun nuovo sistema di memoria, nessuna cancellazione o conversione in massa dei vecchi ricordi.

---

## 2. Modifiche effettuate

### 2.1 Separazione fra osservazione e impressione

`_analyze_image_in_background()` ora chiede a Gemma **due contenuti distinti**
con marcatori obbligatori:

```
TITOLO: <massimo otto parole>
OSSERVAZIONE:
IMPRESSIONE DI ISOLA:
EMOZIONE: <una o due parole>
```

- **OSSERVAZIONE** — solo ciò che si vede: persone, animali, oggetti e loro
  caratteristiche; posizioni, posture, abiti, colori e relazioni spaziali;
  scritte, numeri, simboli; elementi piccoli e secondari; distinzione esplicita
  fra osservato e incerto («incerto» / «non distinguibile»); **nessuna invenzione
  o deduzione presentata come fatto**.
- **IMPRESSIONE DI ISOLA** — atmosfera, sensazioni ed emozioni, associazioni
  personali, interpretazioni e significati evocativi: **la componente poetica è
  preservata**, ma il prompt vieta di sostituire o alterare l'osservazione e di
  presentare un'impressione come un fatto.
- `max_tokens` 700 → **1100** (due contenuti), temperatura invariata a 0.1.

Se il modello non produce i marcatori, `normalizza_analisi()` conserva **tutto**
il testo come OSSERVAZIONE (nulla viene perso, nulla viene inventato).

### 2.2 Formato di salvataggio (stabile e riconoscibile)

```
TITOLO: <titolo>
OSSERVAZIONE:
<testo oggettivo>
IMPRESSIONE DI ISOLA:
<testo poetico>
EMOZIONE: <emozione>
```

Ordine fisso, marcatori a inizio riga, mai vuoti per le due sezioni nel percorso
di analisi (`formatta_nota(..., completo=True)`). Funzioni di modulo, testabili
senza istanziare il tool: `formatta_nota()`, `leggi_nota()`, `normalizza_analisi()`.
I marcatori sono testo semplice: i componenti attuali (`get_memoryvision_context`
del Motore Cognitivo) leggono il `.txt` come testo libero e restano compatibili —
**verificato leggendo `isola_cognitive_engine.py:933`, senza toccarlo**.

### 2.3 Uniformità di `save_visual_note()`

Nuovo parametro **facoltativo in coda**: `impressione: str = ""`.

| chiamata | file prodotto |
|---|---|
| `save_visual_note(nome, titolo, descrizione, emozione)` — **come prima** | formato precedente `TITOLO/DESCRIZIONE/EMOZIONE`, **identico byte per byte** |
| `save_visual_note(..., impressione="…")` | formato a due sezioni |
| `description` che **contiene già** i marcatori | riconosciuta e **non raddoppiata** (titolo ed emozione completano) |

Nessun parametro nuovo obbligatorio: la firma vecchia resta valida
(verificato con `inspect.signature`).

### 2.4 Recupero dei ricordi esistenti

`check_visual_memories()`:

- **analizza solo le immagini prive di `.txt`** (come prima): nessuna rianalisi
  di massa, nessun `.txt` creato dove già esiste;
- **i vecchi `.txt` si leggono come sono**: nessuna riscrittura, nessuna
  conversione (verificato su byte **e** `mtime_ns` prima/dopo);
- **comportamento per i ricordi privi della nuova struttura**: in uscita compare
  la riga `(nota nel formato precedente — non riscritta)` — segnalazione **solo
  nel testo restituito**, il file non viene toccato;
- `leggi_nota()` classifica: `sezioni` (nuovo) · `precedente` (testo libero o
  `DESCRIZIONE:`) · `vuoto`.

### 2.5 Richieste a LM Studio: verifica del worker unico

**Verificato concretamente, senza improvvisare:** `IsolaLLM.interprete(payload)`
accetta un **dict** e lo passa a `esegui()` → `_esegui()` → `_post_json()`, che
inoltra **`json=req.payload` invariato** (`isola_llm.py:370-377`). Il payload
multimodale (`content` con `text` + `image_url`) passa quindi **senza alcuna
modifica a `isola_llm.py`**: non serve estendere il payload, perché il payload
non viene mai riscritto.

- `_chiama_llm(payload)`: se `self.llm` è iniettato → `llm.interprete(payload)`;
  altrimenti → la chiamata HTTP diretta di prima (**standalone invariato**).
- Risposta del worker riconosciuta dal suo contratto
  `{"message": {"content": …}}` (con tolleranza per la forma `choices`).
- Iniezione fatta dalla shell in **una riga** accanto ai Valves già riallineati:
  `_memoria_visiva.llm = llm`.
- **Test 5**: con `IsolaLLM` reale e `requests.post` intercettato si verifica che
  il payload arriva con **2 parti, `image_url` con `base64,` e `stream: False`**,
  e che da `interprete()` esce il formato a due sezioni.

**Modifiche a `isola_llm.py` NON necessarie per questa Fase.** Se in futuro si
volesse che la richiesta visiva fosse **annullabile dalla chat** o godesse di una
priorità/coda dedicata, lì servirebbe un intervento su `isola_llm.py`
(`interprete()` non accetta oggi `cancel_check` usato dal tool, la priorità
`PRIORITA_INTERPRETE` è fissa): **lo descrivo qui e non lo faccio** — è fuori
dalla Fase 1.

---

## 3. Test effettivamente eseguiti e risultati

`python3 tools/test_memvisiva.py` → **40 OK, 0 FAIL** (stub, nessun LM Studio,
nessuna rete):

| richiesto | verifica | esito |
|---|---|---|
| **creazione nuovo ricordo visivo** | 1a–1h: `.txt` creato, analisi passata dal worker con payload `image_url`+base64, uscita completa | **OK (8)** |
| **due sezioni distinte** | 1b marcatori presenti e in ordine · 1c osservazione con dettaglio oggettivo e «incerto» · 1d impressione con la voce poetica · **1e i due corpi sono distinti, l'impressione non è dentro l'osservazione** | **OK (4)** |
| **precisione e completezza del formato** | 2a–2f: marcatori sempre presenti con `completo=True`, ordine fisso, `formato="sezioni"`, nessuna sezione inventata, `normalizza_analisi` non perde testo | **OK (6)** |
| **salvataggio/aggiornamento con `save_visual_note`** | 3a–3g: chiamata vecchia **identica byte per byte**, con `impressione` due sezioni, aggiornamento sostituisce, firma compatibile, `description` strutturata non raddoppiata | **OK (7)** |
| **lettura vecchio ricordo privo di struttura** | 4a, 4b, 4f: leggibile, segnalato come `precedente`, `leggi_nota` lo classifica | **OK (3)** |
| **consultazione senza sovrascrivere** | 4c byte + `mtime_ns` invariati · 4d nessuna rianalisi (1 chiamata su 4 immagini, quelle con `.txt` zitta) · 4e nessun `.txt` nuovo · 4g messaggio chiaro | **OK (4)** |
| **compatibilità worker LM Studio** | 5a–5e: richiesta dal worker, payload **invariato**, `isola_llm.py` intatto, formato a due sezioni in uscita, percorso diretto standalone | **OK (5)** |
| **invarianze** | 6a–6g: versioni, 3 strumenti pubblici invariati, moduli vietati invariati, iniezione presente, nessuna HTTP diretta col worker, archivi intatti, `py_compile` | **OK (7)** |

**Regressione eseguita (tutte verdi):**

| suite | esito |
|---|---|
| `tools/test_memvisiva.py` (nuova) | **40 OK, 0 FAIL** |
| `tools/test_ricordi.py` (tocca il modulo stesso) | **79 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| `tools/test_condivisa.py` | **110 OK, 0 FAIL** |
| **totale suite** | **476 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `py_compile` sui file toccati | **OK** |

Le tre asserzioni che `test_ricordi` fa su questo modulo sono state verificate
e restano verdi: `mkdir(parents=True, exist_ok=True)` (11a),
`txt_path.write_text(description, encoding="utf-8")` (11b), versione (11c), più
la prova dinamica 11d (**nessun `.txt` inventato quando i file ci sono già**).

---

## 4. Limiti e aspetti rimasti da completare

1. **Nessuna prova con LM Studio reale**: la qualità della separazione
   osservazione/impressione (e la fedeltà del prompt) va vista con Gemma accesa —
   qui c'è solo la logica e il formato. Da verificare: che il modello rispetti i
   quattro marcatori e non mescoli i due blocchi.
2. **La compatibilità con i vecchi `.txt` è di lettura**: i vecchi file restano
   nel formato precedente **finché non vengono riscritti manualmente**. Nessuna
   conversione automatica è prevista (vincolo rispettato), quindi la cartella
   resterà **mista** per un tempo indefinito.
3. **`save_visual_note` con `impressione` non verifica la coerenza** fra le due
   parti: se il modello (o chi scrive) passa un'osservazione che contraddice
   l'impressione, il file la conserva comunque. Il controllo è nel prompt, non
   nel codice.
4. **Un'unica chiamata per i due contenuti**: se la risposta viene troncata
   (`max_tokens` 1100) può mancare l'impressione. Il file resta comunque
   leggibile e completo delle sezioni scritte — ma va ricontrollato a video.
5. **Worker**: la richiesta visiva occupa `PRIORITA_INTERPRETE` e **non è
   annullabile dalla chat** con lo stesso meccanismo delle richieste cognitive
   (vedi sez. 4/2.5). Se serve, è un intervento separato su `isola_llm.py`,
   **non fatto**.
6. **`isola_strumento_visione_web.py` non toccato** (osservazione dal vivo e
   ricerca visiva inversa): fuori dalla Fase 1.
7. **Fase 2 (Motore Cognitivo) e recupero delle immagini non anticipati**, come
   richiesto: `get_memoryvision_context()` legge ancora l'intero `.txt` come testo
   unico e **non distingue** le due sezioni.
8. `ANALISI_riutilizzo_cervello.txt` non aggiornato (tabella versioni arretrata).

---

## 5. Stato

**Fase 1 completata: `isola_strumento_memoria_visiva.py 0.2.0`,
`isola_customtkinter.pyw 1.4.1` (iniezione worker), `test_memvisiva` 40/40,
regressione 476/476 + `test_pannelli` invariato. Nessun file .txt esistente
modificato, nessun modulo vietato toccato.**

**Non eseguito e quindi non dichiarato superato:** la prova **con LM Studio
acceso** del prompt a due sezioni, la finestra reale, e le prove pratiche di
`ANALISI` sez. 4.
