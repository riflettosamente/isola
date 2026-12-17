# VERIFICA — Recupero dei ricordi: revisione finale

**Data:** 16-12-2026 · **4 correzioni circoscritte applicate**
**Test automatici: 326/326** (79 ricordi · 37 diagnostica · 30 separazione · 47 passo 6 · 64 passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **nessuna modifica a strutture dei database, webui.db, Pensieri, H24, Pianificatore, Azioni.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Le quattro correzioni

### 1.1 `isola_customtkinter.pyw` — strumento `ricordi`: tre casi distinti

**Prima:** una ricerca senza risultati cadeva su *«La memoria conversazionale è
ancora vuota»*, che **è falso** se l'archivio ha record.

**Ora**, dentro `if not righe:`:

| caso | messaggio |
|---|---|
| **errore di lettura** | `Memoria non leggibile: <Tipo>: <msg>` (ramo già presente, in testa) |
| **archivio davvero vuoto** + query | *«La memoria di Isola è vuota: non c'è nulla da cercare per '…'.»* |
| **archivio presente, nessuna corrispondenza** | *«Nessuna corrispondenza per '…' nella memoria conversazionale. Prova con un'altra parola…»* |
| senza query e senza dati | il vecchio «ancora vuota», **solo** se l'archivio è realmente vuoto |

Il fatto che l'archivio sia vuoto viene verificato con una lettura di controllo
(`messaggi(limite=1, recenti=True)`), non dedotto dalla ricerca.

### 1.2 `isola_strumento_memoria_cognitiva.py` — `find_memory_by_keyword`

**Prima:** `content = file.read_text(...).lower()` → i frammenti restituivano il
testo **tutto minuscolo**.

**Ora:** il file si legge **originale**; il `.lower()` serve **solo** per il
confronto, su `content` e su `line` separatamente. Maiuscole, nomi propri e
formattazione **conservati**. La ricerca resta case-insensitive.

### 1.3 `isola_conversazione.py` + prompt — giri ≠ chiamate

**Differenza verificata nel codice:**

| contatore | cosa conta | limite |
|---|---|---|
| `giri_strumenti` | **risposte** del modello che contengono `tool_calls` | `MAX_GIRI_STRUMENTI = 4` |
| `out["strumenti"]` | **chiamate** totali (`+= len(richieste)`) | nessun limite |

Un singolo giro può contenere **più strumenti** → il limite è sui **giri**, non
sulle chiamate. Il prompt diceva «massimo 4 **chiamate**»: incoerente.

**Correzione:** prompt → *«massimo **4 GIRI** di risposta: ogni giro può contenere **PIÙ** chiamate, quindi puoi consultare più fonti nello stesso turno… ma non superare i 4 giri, altrimenti i tool ti vengono ritirati»*.

**Codice:** invariato nel meccanismo (i giri restano 4 → cicli impediti, più
fonti nello stesso turno possibili); solo il **log di warning** ora riporta
entrambi i numeri: `Turno con %d giri di strumenti (%d chiamate totali): limite raggiunto`.

### 1.4 Prompt — versione

`03_owui_prompt_strumenti_e_percezione.txt`: **`Versione: 1.1.0 — 03-12-2026` → `Versione: 1.2.0 — 16-12-2026`**. Regola delle quattro fonti e tutte le istruzioni introdotte **invariate**.

## 2. memoryvision — `check_visual_memories()`: cosa fa all'archivio

**Risposta alla domanda: SÌ, la consultazione può modificare l'archivio visivo.**

Leggendo il codice (`isola_strumento_memoria_visiva.py`), a ogni chiamata:

| effetto | dove |
|---|---|
| **crea la cartella** `memoryvision/` se manca | `folder_path.mkdir(parents=True, exist_ok=True)` |
| **scrive un file `.txt`** con la descrizione quando manca | `txt_path.write_text(description, encoding="utf-8")` |
| legge immagini e descrizioni | `iterdir()` su `.png/.jpg/.jpeg/.webp/.gif` |
| restituisce i risultati | `header + "\n".join(results)` |

**Non è stato modificato** — come richiesto, senza una motivazione precisa. Il
comportamento è coerente con la descrizione dello strumento («analizza al volo
quelli privi di descrizione»): **consultare = completare l'archivio**. Le
descrizioni scritte restano nella cartella `memoryvision` e vengono riusate alle
consultazioni successive.

Verificato anche dinamicamente in prova: una consultazione su un'immagine che
**ha già** la sua `.txt` **non** crea né elimina nulla (`11d`, `11e`).

## 3. Test automatici — 326/326 ✅

**`tools/test_ricordi.py` — 79**

| blocco | casi |
|---|---|
| 1 isola.db (10) | query, case-insensitive, jolly inoffensivi, query+origine, record `azione` selezionabili, data e ruolo, nessuna perdita, `da_ts`+`q`, schema invariato |
| 2 webui.db (9) | tutte le battute, data/ruolo, titolo, query su testo e titolo, nessun risultato, file assente, **byte identici (sola lettura)** |
| 3 Markdown (10) | elenco, data, frammento con nome file, data esplicita, testo utile, casi di mancato risultato, `read_log_file` con data e con nome, cartella mancante |
| 4 memoryvision (5) | registrata e chiamabile, nessuna eccezione, trova l'immagine, ricerca sul nome, mancato risultato |
| 5 ciclo tool (5) | `MAX_GIRI_STRUMENTI == 4`, sempre stringa, inesistente, handler che esplode, schemi coerenti |
| 6 prompt (11) | quattro fonti, **4 GIRI non 4 chiamate**, **versione 1.2.0**, divieto di inventare, solo quando serve |
| 7 invarianze (7) | nessuna `DELETE/UPDATE/DROP`, `mode=ro`+`query_only`, `storia()` invariata, Pensieri/H24/Pianificatore/Azioni, resoconti mai cancellati, versioni, `py_compile` 28 file |
| **8 ricordi: tre casi (5)** | messaggi distinti presenti · `not righe → ramo query → ramo data` · «ancora vuota» solo senza query · **stato A (vuoto)** · **stato B (presente, nessuna corrispondenza)** |
| **9 testo originale (5)** | trova con query minuscola · **maiuscole e nomi propri conservati** · query maiuscola · mancato risultato |
| **10 giri vs chiamate (7)** | limite sui giri · contatore giri sulle risposte · chiamate contate a parte · limite invariato · più strumenti nella stessa risposta · **log coerente** · tool ritirati a giri esauriti |
| **11 memoryvision (5)** | può creare la cartella · **può scrivere il `.txt`** · comportamento non modificato da noi · nessun `.txt` inventato · nulla eliminato |

**Regressione:** `test_diag` 37 · `test_separazione` 30 · `test_p6` 47 · `test_h24` 64 · `test_p5` 69.

`tsc --noEmit` ✅ · `npm run build` ✅ (1.805 kB) · 28 sorgenti · **6 suite, tutte nel repository.**

## 4. Verifiche runtime — **NON eseguite**

Da fare sul PC con LM Studio:

1. **strumento `ricordi` vivo** (la closure vive in `costruisci()`, non testabile qui): provare una `query` senza risultati e leggere il messaggio — deve dire «nessuna corrispondenza», non «archivio vuoto».
2. **`find_memory_by_keyword`** su un file reale: maiuscole e nomi propri conservati.
3. **giri vs chiamate**: osservare se in un turno il modello consulta più fonti senza sforare i 4 giri; se li sfora, la regola del prompt va ridotta.
4. **memoryvision su un'immagine senza `.txt`**: la consultazione deve crearlo (effetto voluto, non toccato).
5. **`webui.db` reale**: il test usa un fixture con lo schema OWUI (`chat`, `chat_message`); se il dump ha colonne diverse la query va rivista — **il file però non viene mai scritto**.
6. **Prompt**: la correzione è nel solo file del repo; per applicarla va copiato in `uploads/prompts` (non l'ho fatto).

## 5. Non toccato

Strutture e schema dei database · **webui.db** (rigorosamente in sola lettura, byte identici nei test) · nessuna nuova architettura di memoria · Pensieri · H24 · Pianificatore · Azioni · `storia()` e la cronologia · **le quattro fonti di ricordo inalterate** (stesse funzioni, stessi percorsi: solo più parametri di lettura e più informazioni restituite) · `check_visual_memories()` · nessun refactoring.

## 6. Versioni

| file | versione |
|---|---|
| `isola_customtkinter.pyw` | `1.3.4` |
| `isola_strumento_memoria_cognitiva.py` | `0.3.1` |
| `isola_conversazione.py` | `0.5.1` **invariata** (solo un messaggio di log, nessuna logica) |
| `isola/03_owui_prompt_strumenti_e_percezione.txt` | **`1.1.0 → 1.2.0`** |
| `tools/test_ricordi.py` | aggiornato (79 test) |

**Perimetro rispettato.** In attesa dei vostri test runtime.
