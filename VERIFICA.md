# VERIFICA — H24: recupero dei ricordi, le quattro fonti

**Data:** 16-12-2026 · **Intervento circoscritto · 5 file sorgente + 1 prompt**
**Test: 303/303** (56 nuovi · 37 diagnostica · 30 separazione · 47 passo 6 · 64 passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **nessun database alterato o migrato, nessun archivio nuovo.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Verifiche preliminari (prima di toccare)

| cosa | esito |
|---|---|
| `ricordi` | **non è un modulo**: è una closure registrata nella shell (`isola_customtkinter.pyw`), legge `memoria.messaggi(limite, data, recenti)` → solo data o ultime N battute |
| `ricordi_webui` | `isola_webui.py`, `mode=ro` + `PRAGMA query_only`, restituisce `[ts] ruolo: testo` + `--- chat: titolo ---` |
| `find_memory_by_keyword` | frammenti con **nome file**, **senza data** esplicita |
| `list_memories` | solo **nomi** file, senza data |
| `read_log_file` | accetta **data o nome completo** → già non obbliga a conoscere il nome |
| `check_visual_memories` | **già registrata** (shell, con `save_visual_note` e `rename_visual_memory`), `VISUAL_DIR` riallineato su `uploads/memoryvision` |
| ciclo tool-calling | `MAX_GIRI_STRUMENTI = 4`, `esegui_strumento` restituisce **sempre** una stringa |

## 2. Modifiche

### Database — `isola_memoria.py` (`0.2.3 → 0.2.4`) e `isola_webui.py` (`0.1.0 → 0.1.1`)

**`Memoria.messaggi()`** — nuovo parametro facoltativo **`q`**:

```python
if q:
    clausole.append("instr(lower(testo), lower(?)) > 0")
    param.append(str(q))
```

`instr` e **non** `LIKE`: i caratteri jolly dell'utente (`%`, `_`) non alterano
la ricerca. **Solo lettura**, stessa `WHERE` esistente, nessuno schema toccato,
nessuna migrazione. **Comportamento senza `q` identico a prima.**

**`ricordi_webui()`** — nuovo parametro **`query`**: cerca nel testo, nelle
risposte (`m.output`) e nel titolo della chat (`c.title`), sempre con `instr`.
L'intestazione di chat ora riporta **titolo e, se manca, l'id**.

**`ricordi` (shell)** — nuovo parametro **`query`**, con finestra allargata a
300 righe quando c'è (la ricerca è SQL-side, non deve limitarsi alle ultime N).
Ogni riga riporta **data e ruolo** e **marca i record `origine="azione"`** con
un prefisso `[azione]`: restano nel risultato, non si perdono, ma non passano
per battute di chat.

### Markdown — `isola_strumento_memoria_cognitiva.py` (`0.3.0 → 0.3.1`)

| funzione | cosa |
|---|---|
| **+ `_data_di(nome_file)`** | data dal nome `discussione_DD-MM-YYYY_N.md`, solo parsing |
| **~ `find_memory_by_keyword()`** | ogni frammento riporta **nome file + data** (`In discussione_28-11-2026_1.md (data 28-11-2026):`) · deduplica dei frammenti |
| **~ `list_memories()`** | ogni file riporta **la data** accanto al nome |
| `read_log_file()` | **invariato** — accetta già data o nome completo |

Nessun nuovo archivio, nessuna scrittura, nessun cambio di firma.

### Prompt — `isola/03_owui_prompt_strumenti_e_percezione.txt`

La **regola prioritaria del RICORDO DEL PASSATO** è stata riscritta:

- **prima** puntava solo a `leggi_conversazione` (proiezione, tetto 400 righe);
- **ora** indica quattro fonti nell'ordine — `ricordi(query=…)` (isola.db),
  `ricordi_webui(query=…)` (webui.db, sola lettura), `find_memory_by_keyword` +
  `read_log_file`/`list_memories` (Markdown), `check_visual_memories` solo se il
  ricordo è **visivo** — con **più chiamate** e confronto dei risultati;
- esplicita il **limite di 4 chiamate a turno** (non si aggira);
- vieta di inventare ricordi o trasformare deduzioni in fatti, e impone di
  dichiarare l'assenza di riscontri;
- limita il percorso **solo quando il contesto richiede un ricordo**.

## 3. Test — 303/303 ✅

**`tools/test_ricordi.py` (nuova) — 56**

| blocco | casi |
|---|---|
| **1 isola.db (10)** | senza query tutti i record · query pertinente · case-insensitive · **jolly inoffensivi** · query+origine · **record `azione` selezionabili** · data e ruolo in ogni riga · **nessuna perdita** · `da_ts`+`q` insieme · **stessi campi (schema invariato)** |
| **2 webui.db (9)** | tutte le battute · data e ruolo · titolo chat · query sul testo · query sul titolo · nessun risultato → messaggio chiaro · file assente → messaggio chiaro · **byte identici dopo le chiamate (sola lettura)** |
| **3 Markdown (10)** | elenco · **data** · frammento con nome file · **data esplicita** · testo utile · nessun ricordo → chiaro · query vuota → chiede la parola · **`read_log_file` con la data senza conoscere il nome** · con il nome · cartella mancante → chiaro |
| **4 memoryvision (5)** | `check_visual_memories` registrata e chiamabile · stringa, nessuna eccezione · trova l'immagine con descrizione · ricerca sul nome · nessun ricordo → chiaro |
| **5 ciclo tool (5)** | `MAX_GIRI_STRUMENTI == 4` **invariato** · `registra_strumento` · `esegui_strumento` sempre stringa · inesistente → stringa · handler che esplode → stringa (il turno non muore) · elenco schemi coerente |
| **6 prompt (9)** | più fonti · isola.db con `query` · webui.db sola lettura · Markdown con data · memoryvision · **limite 4 rispettato** · divieto di inventare · solo quando serve · `leggi_conversazione` declassata ma presente |
| **7 invarianze (7)** | nessuna `DELETE/UPDATE/DROP` · `mode=ro`+`query_only` · **`storia()` invariata** · Pensieri/H24/Pianificatore/Azioni intatti · **resoconti mai cancellati** · versioni · `py_compile` 28 file |

**Regressione:** `test_diag` 37 · `test_separazione` 30 · `test_p6` 47 ·
`test_h24` 64 · `test_p5` 69 → **totale 303**.

`tsc --noEmit` ✅ · `npm run build` ✅ (1.802 kB) · 28 sorgenti · 6 suite in `tools/`, **tutte nel repository**, nessun test locale.

## 4. Non toccato

`storia()` e la cronologia della chat · **webui.db** (nessuna migrazione, byte identici) ·
strutture e schema dei database · `isola_conversazione.py` (ciclo tool-calling) ·
Pensieri · H24 · Pianificatore · Azioni · resoconti · `isola_webui.apri()` ·
**nessun nuovo archivio, nessun motore cognitivo, nessun sistema di memoria**.

## 5. Limiti residui e da verificare su PC

1. **`ricordi` non è testato come strumento vivo** — la closure sta dentro
   `costruisci()`, che richiede LLM e cartelle reali. Ho testato la funzione su
   cui si appoggia (`Memoria.messaggi(q=…)`) e verificato per statica che la
   closure passi `q` e marki i record `[azione]`.
2. **`MAX_GIRI_STRUMENTI = 4`**: la nuova regola del prompt chiede «più
   chiamate» ma ne dichiara il limite — se il modello lo sfora, il ciclo gli
   ritira i tool come prima. Da osservare in prova: con 4 fonti e 4 giri,
   potrebbe non fare tutto in un turno. Se succede, la regola andrà ridotta a
   «due o tre fonte pertinenti».
3. **`webui.db` reale** non è su questa macchina: il test usa un fixture con lo
   schema OWUI (`chat`, `chat_message`). Se il vostro dump ha colonne diverse,
   la query va rivista — il file però **non viene mai scritto**.
4. **Prompt**: la correzione è nel **solo file nel repository**. Il runtime
   carica `uploads/prompts`: per applicarla bisogna copiarla lì (non l'ho fatto:
   non modifico i prompt esterni al repo).
5. **Nessuna prova su PC con LM Studio**: come il comportamento del modello alla
   nuova regola, e se sfrutta davvero `query`.

## 6. Versioni

| file | versione |
|---|---|
| `isola_memoria.py` | `0.2.3 → 0.2.4` |
| `isola_webui.py` | `0.1.0 → 0.1.1` |
| `isola_strumento_memoria_cognitiva.py` | `0.3.0 → 0.3.1` |
| `isola_customtkinter.pyw` | `1.3.3 → 1.3.4` |
| `isola/03_owui_prompt_strumenti_e_percezione.txt` | regola riscritta (intestazione invariata) |
| `tools/test_ricordi.py` | **nuovo** |

**Perimetro rispettato:** nessun altro file, nessun'altra funzione, nessun refactoring.
