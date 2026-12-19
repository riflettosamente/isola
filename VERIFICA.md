# VERIFICA — Chiamate narrate ma non eseguite: percorso effettivo e punto di rottura

**Data:** 18-12-2026 · **diagnosi esclusivamente in lettura: nessun file modificato** (nessun prompt, nessuno schema, nessun handler, nessun `isola_llm.py`/`isola_conversazione.py` toccato).
**Nessuna implementazione: si aspetta approvazione.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Sintomi da spiegare

| sintomo | osservato sul PC |
|---|---|
| richiesta di spostamento in soggiorno | Isola **narra** `avvia_azione_fisica`, posizione invariata, **TAB Azioni vuoto** |
| richiesta di consultare la memoria visiva | Isola **narra** `check_visual_memories`, **`isola_tool_audit.jsonl` non aggiornato** |
| storicamente | `identify_image` e `list_memory_images` hanno prodotto **chiamate reali registrate** in audit |
| soluzione B (`threading.local()`) | implementata, **il problema persiste** → non era la causa |

**Deduzione strutturale immediata.** L'audit è scritto **solo** dentro
`Conversazione.esegui_strumento()` (`isola_conversazione.py:534`, chiamata a
`:723`). Audit vuoto ⇒ **il dispatch non è mai avvenuto** ⇒ la catena si rompe
**prima o ad `:701`**, non nel Controllore e non negli handler. Questo scarta
anche la soluzione B come causa del sintomo (coerente con quanto osservato).

---

## 1. Percorso effettivo, con file e righe

```
Conversazione.rispondi()                       isola_conversazione.py
  661  usa_strumenti = bool(strumenti)          ← strumenti = _elenco_strumenti() (:485)
  675  "stream": not usa_strumenti              ← con tool: NON in streaming
  678  payload["tools"] = strumenti
  686  self.llm.esegui(payload, PRIORITA_CHAT, stream=payload["stream"], cancel_check=…)
       │
IsolaLLM                                       isola_llm.py
  177  esegui()      → coda a priorità
  299  _lavoratore() → 309 if req.annulla.is_set(): risultato=None
  328  _esegui()     → 333 stream → _post_stream | 335 → _post_json
  ---
  371  requests.post(chat_url, json=req.payload, stream=False, timeout=…)
  378  response.raise_for_status()
  379  dati = response.json()                   ← ULTIMO punto con il JSON INTEGRO
  381  scelta    = (dati.get("choices") or [{}])[0]
  382  messaggio = scelta.get("message") or {}
  384  "finish_reason": scelta.get("finish_reason")
  386  "content":  fix_mojibake(_coerce(messaggio.get("content")))
  390  "reasoning_content": _coerce(messaggio.get("reasoning_content"))
  398  "tool_calls": messaggio.get("tool_calls") or None      ← UNICA posizione letta
       │
  701  richieste = messaggio.get("tool_calls") or []
  703  if not richieste:                        → contenuto = message.content → BREAK
  709  # solo qui il modello "ha chiamato"
  720      argomenti = json.loads(funzione.get("arguments") or "{}")  # TypeError → {}
  723      risultato = self.esegui_strumento(nome, argomenti)
  534      → _registra_audit(...)               ← qui nasce isola_tool_audit.jsonl
```

---

## 2. Dove può interrompersi — prove eseguite sul parser

Simulazioni di risposta (nessun file toccato, `requests.post` intercettato in
memoria) su `_post_json()`:

| # | forma della risposta | `content` restituito | `tool_calls` restituito | `finish_reason` | esito del ciclo |
|---|---|---|---|---|---|
| A | `message.tool_calls` **(formato atteso)** | `""` | **conservato integralmente** (id, nome, argomenti) | `tool_calls` | dispatch + audit ✅ |
| B | **`choices[0].tool_calls`** (posizione alternativa) | `"narrando"` | **`None` — PERSO** | `tool_calls` | **narrazione, nessun audit** ⚠️ |
| C | `message.tool_calls = []` (lista vuota) | `"uso check_visual_memories"` | `None` | `stop` | narrazione, nessun audit (comportamento corretto ma silenzioso) |
| D | `content` come lista di parti | `"ciao mondo"` (`_coerce` ricuce) | `None` | `stop` | ok |
| E | `content = None` | `""` | `None` | `stop` | ok |
| F | `choices = []` (malformato) | `""` | `None` | `None` | `"risposta vuota"` (il turno non esplode) |
| G | corpo senza `choices` | `""` | `None` | `None` | `"risposta vuota"` |
| H | `finish_reason="length"` + `tool_calls` parziali | testo | **conservato**, argomenti troncati | `length` | `json.loads` fallisce → `{}` → handler **richiamato** → **l'audit avrebbe una riga** |

**Stream (caso limite).** `_post_stream()` legge solo `delta.content` e
`delta.reasoning_content` (`:462-469`): nella prova con chunk
`delta.tool_calls` frazionati ha restituito `content="Uso "`,
**`tool_calls=None`**, `finish_reason="tool_calls"` → **una chiamata in streaming
è persa per intero**. Oggi non accade perché `:675` forza `stream=False` quando
ci sono tool — ma è il motivo per cui **B non può essere curata "a caso"**: se un
domani un percorso manda tool in streaming, la chiamata sparisce senza errori.

**Tre letture corrette, una fragile.** `finish_reason` (`:384`) e `content`
(`:386`) sono letti bene; **`tool_calls` è letto in un solo posto (`:398`)**.

---

## 3. Evidenze aggiuntive nel codice (non di parsing)

### 3.1 Registrazione: i due strumenti non sono nella stessa condizione

| blocco | righe shell | strumenti | protezione |
|---|---|---|---|
| memoria_visiva | `_elenco` **938 → 1034** | `check_visual_memories`, `save_visual_note`, `rename_visual_memory` | **un solo `try` ampio**: `except Exception: LOGGER.exception("Strumento memoria_visiva non disponibile")` (`:1033-1034`) |
| visione_web | **1159 → 1231** | 7, tra cui `identify_image`, `list_memory_images` | altro `try` (→ `:1231`) |
| memoria_cognitiva | **1061 → 1143** | 11 | altro `try` (→ `:1143`) |
| **`avvia_azione_fisica`** | **1434** (registro **fuori** da ogni `try`, verificato) | — | sempre registrato |
| totale | | **29** | |

**Conseguenza per `check_visual_memories`:** se il blocco 938-1034 solleva
eccezione (import, Valves, `_memoria_visiva.llm = llm`, o una delle 3
registrazioni), i **3 tool spariscono in silenzio** dal payload → il modello, che
li conosce perché nominati nel DNA, **li narra** → audit vuoto → TAB vuoto.
**Questo sintomo è identico a "il modello non chiama"**: senza il JSON grezzo non
si distinguono.

**Conseguenza per `avvia_azione_fisica`:** è registrato fuori da ogni `try` ed è
**presente nel payload** (verificato in dinamica nelle suite di diagnosi:
`tools = ['avvia_azione_fisica', …]`). Quindi la sua rottura **non è di
registrazione**: resta parsing (caso B) o scelta del modello (caso C).

**Asimmetria utile:** gli strumenti che hanno funzionato in passato stanno nel
blocco **visione_web (1159-1231)**, quello che oggi falla nel blocco
**memoria_visiva (938-1034)** → blocchi diversi, `try` diversi.

### 3.2 Forma dello schema

`avvia_azione_fisica` è l'unico strumento con **`passi`: array di oggetti**
(5 proprietà annidate) e **senza `required`** (shell 1435-1478).
`identify_image`/`list_memory_images`/`check_visual_memories` hanno solo
parametri `string`/`integer` semplici. Se il collo di bottiglia fosse la
**difficoltà del formato nativo Gemma 4 con parametri annidati**, il sintomo
colpirebbe per primo `avvia_azione_fisica` — che infatti è tra i due rotture.
**Non è una prova**: è una differenza oggettiva fra ciò che funziona e ciò che falla.

---

## 4. Diagnosi

**Catena integra fino a `isola_llm.py:379`.** La rottura è tra la riga **379** e
la riga **701** di `isola_conversazione.py`, cioè nella **scelta di quali campi
del JSON leggere**, oppure **nella risposta stessa** (che non contiene chiamate).
Non è nel Controllore, non negli handler, non nello slot thread-local, non nel
`validate_plan`: **nessuno di questi viene raggiunto**, perché l'audit — che è
l'unica prova di raggiungimento — è vuoto.

Due famiglie di cause, **non distinguibili dal solo codice**:

| # | causa | meccanismo nel codice | plausibilità |
|---|---|---|---|
| **H1** | La chiamata **c'è**, ma il server la mette dove `:398` non guarda | provato in laboratorio: caso **B** → `tool_calls=None`, `content="narrando"` | alta per il meccanismo (perdita silenziosa certa), ignota per i fatti |
| **H2** | La chiamata **non c'è**: il modello ha scritto testo (`finish_reason="stop"`, nessun o vuoto `tool_calls`) | caso **C** — comportamento corretto ma muto | alta; è ciò che il testo di Isola sembra dire |
| **H3** | `check_visual_memories` **non era nel payload** (blocco 938-1034 fallito in silenzio) | `try/except` con sola log-line | **specificità forte**: il sintomo memoria_visiva non richiede H1/H2 |
| **H4** | LM Studio scarta i `tools` per questo modello (richiesta accettata, risposta senza chiamate) | identico a H2 lato nostro | media; serve il log del server |

**Ipotizzabili ed escluse:**
- **troncamento `max_tokens=1024` (caso H)**: **escluso** — l'handler sarebbe
  comunque invocato con `{}` e **l'audit avrebbe una riga**;
- **dispatch rotto / nome non corrispondente**: **escluso** — caso **A** dimostra
  che quando il campo è nella posizione attesa, `id`/nome/argomenti passano
  intatti e `esegui_strumento` registrerebbe `MISSING` anche per un nome errato;
- **soluzione B / `threading.local()`**: **esclusa** (il gate non viene raggiunto).

---

## 5. Punto consigliato per la diagnostica temporanea

### 5.1 Raccomandazione primaria — zero codice (da fare subito sul PC)

**Catturare la risposta grezza fuori dal progetto**: log interno di LM Studio o
proxy locale sulla porta `1234`. Il JSON grezzo di **una** di quelle due risposte
chiude H1 vs H2 vs H4 senza toccare il repository. È l'unico passo che rispetta integralmente tutti i vincoli di questa fase.

### 5.2 Punto in-app, se serve una prova dentro Isola (da approvare)

**Punto esatto: `isola_llm.py`, tra la riga 379 e la 381** — cioè dopo
`dati = response.json()` e **prima** di `scelta = …`: è l'ultimo istante in cui il
corpo della risposta esiste integro; tutto ciò che viene dopo ha già scelto cosa
leggere.

```python
379            dati = response.json()
      >>>  # DIAGNOSTICA TEMPORANEA (ISOLA_RAW_LLM=1): dump grezzo pre-parsing
381        scelta = (dati.get("choices") or [{}])[0]
```

Secondario, se il primario mostra che il caso passa dallo streaming:
`_post_stream`, prima del `return` (`:471`), accumulando anche i frammenti di
`delta.tool_calls`.

**Condizioni di sicurezza della diagnostica** (da rispettare quando verrà implementata):
- accesa **solo da variabile d'ambiente** (`ISOLA_RAW_LLM=1`), spenta di default;
- file dedicato (`uploads/diagnostica/isola_llm_raw.jsonl`), **mai** dentro gli
  archivi `.jsonl` del motore;
- campi minimi: `finish_reason`, chiavi di `choices[0]`, chiavi di `message`,
  `tool_calls` grezzo, `len(content)` + prime N caratteri, `usage`;
- **cappello dimensionale** (numero righe e byte) e rotazione, scrittura
  `try/except: pass` per non toccare mai il turno;
- **inerte**: nessun ramo del programma legge quel file, nessun comportamento
  cambia; destinata a essere rimossa dopo la diagnosi.

**Fuori perimetro, come richiesto:** nessuna modifica a prompt, descrizioni o
schema degli strumenti, Controllore, Pianificatore, handler; nessun nuovo sistema
decisionale o livello di validazione; nessun cambi del comportamento di Isola;
nessuna modifica a `isola_llm.py` o `isola_conversazione.py` **in questa fase**.

---

## 6. Cosa è stato eseguito e cosa no

**Eseguito (in questa sessione, senza toccare file):**
- lettura integrale del percorso (`:661-:731`, `:371-:401`, `:440-:471`);
- **8 risposte simulate** a `_post_json` (tabella §2) → formato atteso conservato,
  posizione alternativa **persa**, lista vuota → narrazione, malformati → non
  esplodono, troncamento → audit presente;
- **1 risposta SSE simulata** a `_post_stream` → `delta.tool_calls` **perso**;
- verifica statica dei blocchi di registrazione e dei `try` (righe §3.1);
- confronto di forma degli schemi (`passi` array di oggetti vs parametri semplici).

**NON eseguito:** **nulla con LM Studio reale**. H1, H2, H3, H4 restano
**non distinti**: il codice dimostra *come* una chiamata può perdersi in silenzio,
non *quale* dei quattro casi sia accaduto sul PC di Emi.

---

## 7. Prossimo passo (in attesa di approvazione)

1. **Approvazione per la raccolta del JSON grezzo** (5.1, zero codice) o per il
   dump temporaneo in `:379` (5.2, che richiede il via a toccare `isola_llm.py`).
2. Con quel JSON in mano la diagnosi diventa certa e la correzione è una riga,
   non un'ipotesi.
