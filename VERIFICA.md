# VERIFICA — Lotto 2: analisi moduli OWUI legacy (nessuna cancellazione)

**Data:** 16-12-2026 · **sola analisi · nessun file eliminato, nessun file modificato · `test_pannelli` invariato (13 FAIL preesistenti).**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Metodo

Riferimenti **concreti**, non solo assenza di import: ricerche su `isola/`, `tools/`, `src/`, `public/`, `docs/`, `archivi/`; confronto funzione-per-funzione fra vecchio e nuovo modulo; lettura del `sys.path` dei test; lettura della rota di download della preview; verifica delle copie in `public/preview.html`.

---

## 1. Tabella dei tre moduli

| modulo | righe | strumenti pubblici (`Tools`) | dipendenze | import nel repo | stato |
|---|---|---|---|---|---|
| `isola/owui_tool_memoria_cognitiva.py` (`version: 3.2.0`) | 660 | `leggi_conversazione`, `save_or_update_log`, `read_log_file`, `list_memories`, `find_memory_by_keyword`, `check_awakening` + **5 `async def`** (`leggi_ultimi_pensieri`, `leggi_ultime_intuizioni`, `marca_intuizione_esplorata`, `semina_pensiero`, `battito_finestra`) | `pydantic`, `requests` | **0** | **LEGACY — sostituito** |
| `isola/owui_tool_memoria_visiva.py` (`version: 1.2.0`) | 210 | `save_visual_note`, `rename_visual_memory`, `check_visual_memories` (3) | `pydantic`, `requests` | **0** | **LEGACY — sostituito** (scrive il formato **pre-Fase 1**) |
| `isola/owui_tool_visione_web.py` (`version: 2.10.0`) | 1325 | `search_web`, `read_web_page`, `list_memory_images`, `identify_image`, `visual_search`, `identify_reverse_image`, `search_and_save_image` (7) | `pydantic`, `requests`, `bs4`, `duckduckgo_search` | **0** | **LEGACY — sostituito** |

**Import diretti e indiretti su tutto il repository: 0.** Nessun `import owui_` / `from owui_` in `isola/`, `tools/`, `src/`. Nessun `getattr("owui_…")`, nessuna stringa di quel tipo nei test, negli schemi degli strumenti o nei callback.
L'unico riferimento testuale in `tools/` è **negativo**: `test_pannelli:1675` → `ok("from owui_tool_" not in _shell, "shell: zero import owui_*")`.

> Nota: importare i vecqui da `isola/` in questo ambiente fallisce per `No module named 'pydantic'` (non installato; i test lo stubano) — **non** per un problema dei moduli.

---

## 2. Sostituzioni effettive nei moduli attuali

| vecchio | nuovo | strumenti pubblici | funzioni/strumenti **mancanti nel nuovo** |
|---|---|---|---|
| `owui_tool_memoria_cognitiva` (18 `def` + 5 `async`) | `isola_strumento_memoria_cognitiva.py` (22 `def` + 5 `async`, 784 righe) | **uguali** (6 + 5 async) | **nessuna** |
| `owui_tool_memoria_visiva` (6 `def`) | `isola_strumento_memoria_visiva.py` (12 `def`, 468 righe, `0.2.0`) | **uguali** (3) | **nessuna** |
| `owui_tool_visione_web` (23 `def`) | `isola_strumento_visione_web.py` (23 `def`, 1333 righe) | **uguali** (7) | **nessuna** |

**Differenze funzionali (tutte a favore del nuovo):**

- `isola_strumento_memoria_cognitiva`: **+** `identita_discussione` e 4 helper privati (`_data_di`, `_file_del_giorno`, `_nome_discussione`) — diario con data ricavata dal nome file.
- `isola_strumento_memoria_visiva`: **+** `_chiama_llm` (worker unico), **+** Fase 1 (due sezioni `OSSERVAZIONE`/`IMPRESSIONE DI ISOLA`, `formatta_nota`, `leggi_nota`, `normalizza_analisi`, `_contenuto_da_worker`). Il vecchio (`1.2.0`) produce ancora il formato **`TITOLO/DESCRIZIONE/EMOZIONE`** → **tenerlo in giro è un rischio concreto**: un uso manuale di quel file rigenererebbe note nel formato vecchio.
- `isola_strumento_visione_web`: **insieme di funzioni identico** (nessuna perdita né aggiunta).
- I nuovi dichiarano l'origine nei docstring: «FASE 4-C: migrato da owui_tool_…».

**Conclusione funzionale: i tre nuovi sono un soprainsieme esatto dei vecchi.**

---

## 3. I 13 errori preesistenti di `test_pannelli` e i moduli OWUI

**Come risolve i path il test** (`tools/test_pannelli.py:21-24`):

```python
ROOT = Path(__file__).resolve().parent.parent
FILES = ROOT / "public" / "files"
sys.path.insert(0, str(FILES))       # ← si importa da public/files, NON da isola/
```

**I 13 errori:**

| # | errore | dipende dai moduli OWUI? |
|---|---|---|
| 1 | `owui_tool_memoria_cognitiva: doveva essere eliminato, ma e' importabile` | **SÌ** — ma la copia importata è `public/files/owui_tool_memoria_cognitiva.py` |
| 2 | `owui_tool_memoria_visiva: …` | **SÌ** — `public/files/` |
| 3 | `owui_tool_visione_web: …` | **SÌ** — `public/files/` |
| 4 | `owui_filter_systemprompt_txt: …` | **SÌ** — file **solo** in `public/files/` (non esiste in `isola/`) |
| 5 | `isola_owui_function: …` | **Sì** — idem, solo in `public/files/` |
| 6 | `chat: la posizione di Emi NON entra nel system prompt` | no |
| 7 | `FASE 7 continuita': 'Controllore' object has no attribute 'azioni'` | no |
| 8 | `tab memoria: SimpleNamespace … 'Ignored'` | no |
| 9 | `ritorno e active_episode: SimpleNamespace … 'episode_id'` | no |
| 10 | `piano: 0 righe (solo intent=muovi)` | no |
| 11 | `telemetria muovi: IndexError` | no |
| 12 | `tab Azione colonna destra: NameError QSizePolicy` | no |
| 13 | `FASE 1 presenza: 'Controllore' object has no attribute 'azioni'` | no |

**Test che importano i vecchi moduli: nessuno.** L'unico uso è la lista `spariti` (`test_pannelli:1650-1663`) che si aspetta `ModuleNotFoundError`.

**Simulazione dell'eliminazione:**

- **Eliminando `isola/owui_tool_*.py` → nessuno dei 13 cambia** (il test non ha `isola/` nel `sys.path`; i fallimenti nascono da `public/files/`). Verificato: da `isola/` i tre moduli non sono importabili in questo ambiente solo per `pydantic` assente, e il test non li raggiunge comunque.
- **Eliminando le copie in `public/files/` → quei 5 diventerebbero `OK`** (il test accetta `ModuleNotFoundError`), ma: (a) il test **non va toccato** in questa fase, (b) quelle copie sono una **risorsa distribuita** (vedi §4).

---

## 4. Codice eseguibile vs test vs copie statiche vs documentazione

| livello | dove | cosa c'è | è usato? |
|---|---|---|---|
| **codice eseguibile** | `isola/owui_tool_*.py` (3 file) | moduli legacy completi | **NO**: 0 import, 0 riferimento indiretto, non registrati nella shell, non negli schemi per Gemma |
| **test** | `tools/test_pannelli.py:1650-1675` | lista `spariti` + asserzione negativa sullo shell | **SÌ**, ma importa da `public/files/`, non da `isola/` |
| **copie statiche** | `public/files/owui_tool_memoria_cognitiva.py`, `owui_tool_memoria_visiva.py`, `owui_tool_visione_web.py`, `owui_filter_systemprompt_txt.py`, `isola_owui_function.py` | 5 copie scaricabili | **SÌ, come risorse distribuite**: `src/app/api/download/route.ts` legge `public/files/<nome>` (con difesa traversal) e lo serve con `Content-Disposition: attachment`; inoltre Next serve `public/` anche come file statici (`/files/…`). **Non** risultano nell'indice della preview (`src/data/isola.ts`, `src/data/registro.ts` non li nominano) |
| **documentazione** | `docs/VERIFICA_archivio.md`, `isola/ANALISI_riutilizzo_cervello*.txt`, `public/preview.html` (1 occorrenza: «migrato da owui_tool_…» nel bundle di un vecchio report) | menzioni storiche | solo testo |

**`src/`: zero riferimenti a `owui_tool_`.** Gli unici `owui` in `src/data/registro.ts` sono i **prompt** `01..05_owui_prompt_*.txt` (file di testo, non questi moduli) — cose diverse da non confondere.

---

## 5. Raccomandazione finale per ciascun modulo

| modulo (in `isola/`) | raccomandazione | motivazione | rischio di rimozione |
|---|---|---|---|
| `owui_tool_memoria_cognitiva.py` | **ELIMINABILE** | 0 import, soprainsieme esatto in `isola_strumento_memoria_cognitiva`, nessun test lo importa | **basso**; nessuno dei 13 FAIL cambia |
| `owui_tool_memoria_visiva.py` | **ELIMINABILE** (con una nota di merito) | idem; in più conserva il **formato pre-Fase 1**: tenerlo espone a note nel formato vecchio | **basso**; nessuno dei 13 FAIL cambia |
| `owui_tool_visione_web.py` | **ELIMINABILE** | idem; insieme di funzioni identico al nuovo | **basso**; nessuno dei 13 FAIL cambia |
| `public/files/owui_tool_*.py` (3) + `owui_filter_systemprompt_txt.py` + `isola_owui_function.py` | **DA APPROFONDIRE** | **risorse distribuite** lette da `/api/download`; sono la **causa** dei 5 FAIL OWUI; non sono codice eseguito | decisione di **consegna** (preview), non di pulizia del codice: richiede il via sia per il contenuto scaricabile sia per l'effetto sui 13 FAIL |

**Prerequisito comunque consigliato prima di un Lotto 3:** decidere il destino delle copie in `public/files/` (e solo poi valutare se allineare o meno l'indice della preview). Finché restano lì, i 5 fallimenti OWUI **non cambiano**.

---

## 6. Limiti

1. **Nessuna cancellazione e nessuna modifica** in questa fase: nessun file sorgente, nessun test, nessuna copia statica toccati (i 13 FAIL sono ancora esattamente gli stessi).
2. L'assenza di import è una prova di repository: non esclude usi esterni al backup (script non presenti nel repo).
3. Le copie in `public/files/` sono state analizzate per riferimenti e per il consumatore (`/api/download`), **non** aperte o rigenerate.
4. **Nessuna esecuzione con LM Studio** in questa fase (non necessaria: analisi puramente statica su file e test già esistenti).

---

## 7. Stato

**Lotto 2 completato come sola analisi: i tre `owui_tool_*.py` in `isola/` sono
ELIMINABILI (0 import, soprainsieme esatto nei `isola_strumento_*`, nessun test
li importa, nessuno dei 13 FAIL dipende da loro); le copie in `public/files/`
restano DA APPROFONDIRE perché sono risorse servite da `/api/download` e sono
la causa di 5 dei 13 FAIL. Nessun file eliminato o modificato.**
