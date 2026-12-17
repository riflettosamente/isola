# VERIFICA — Isola Pensiero: diagnosi mirata del malfunzionamento

**Data:** 16-12-2026 · **SOLA ANALISI — NESSUN FILE MODIFICATO, nessuna correzione applicata.**
**Sintomo:** il pannello «Isola Pensiero» mostra di continuo *«LM Studio ha restituito una risposta non valida. Controlla il log.»* · chat, desideri, intuizioni, memoria, azioni e H24 funzionano.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Punto esatto in cui nasce il problema

**`isola_cognitive_engine.py` → `generate_thought_via_lm_studio()`**, ramo finale del grande `try`:

```python
except (ValueError, KeyError, TypeError):
    return ("Errore", "#ff4a4a",
            "LM Studio ha restituito una risposta non valida. Controlla il log.",
            None, None)          # ← nessun LOGGER, nessun str(error)
```

**Perché è l'unico punto che può produrre quel testo** (dimostrato leggendo i percorsi):

| dove | cosa succede | il pannello vedrebbe |
|---|---|---|
| `IsolaLLM._lavoratore` (`isola_llm.py`) | `except Exception` → **`LOGGER.exception("Errore non gestito in %s", req)`** → `req.risultato = None` | **nulla** (il worker ignora `None`) |
| `IsolaLLM._esegui` | solo `requests.RequestException` → log + `return None` | **nulla** |
| `Controllore._genera` | `except Exception` → **`LOGGER.exception("Generazione del pensiero fallita")`** | **nulla** |
| `generate_thought_via_lm_studio` | `except (ValueError, KeyError, TypeError)` → **nessun log** | **il messaggio generico** ✅ |

Quindi: **il messaggio che vedi è prodotto esclusivamente dal ramo che non
registra nulla.** Il consiglio «Controlla il log» è inapplicabile **per
costruzione**: in quel ramo non c'è traceback da leggere.

**Seconda conseguenza:** il `return` è **prima** di `_save_thought` → il pensiero
non viene archiviato, il ciclo riprova alla scadenza successiva e ricasca →
per questo «continua ad uscire».

*(Correzione alla mia ipotesi precedente: avevo indicato come primo sospetto
`isola_llm.py:453`, `raise ValueError(f"Errore stream LM Studio: …")`. **È
escluso**: quella eccezione nasce nel thread worker, viene catturata da
`_lavoratore` con log, e l'esito è `None` → silenzio, non questo messaggio.)*

## 2. Percorso della richiesta e della risposta, fase per fase

| # | fase | dove | esito possibili | traccia nel log |
|---|---|---|---|---|
| **1** | costruzione della richiesta | `generate_thought_via_lm_studio` (thread chiamante): `payload` con `model`, system+user prompt, `stream: True` | — | no |
| **2** | coda e worker | `Cognizione._stream_chat_completion` → `IsolaLLM.pensiero` → `esegui` → `PriorityQueue` → `_lavoratore` → `_esegui` → `_post_stream` | `requests.RequestException` → log + `None` | **sì** (`Richiesta a LM Studio fallita`) |
| **3** | HTTP + streaming | `raise_for_status` · `_forza_utf8` · `iter_lines` · `data:` · `[DONE]` | `HTTPError`/`Timeout` → come sopra | **sì** |
| **4** | frame SSE | `json.loads(line)` → **`JSONDecodeError` catturato a parte** (`isola_llm.py:448`) → DEBUG + `continue` | non arriva al chiamante | **sì** (DEBUG) |
| **5** | errore nel frame | `chunk.get("error")` → `raise ValueError` (`:453`) → catturato dal worker | → `None` → silenzio | **sì** (`Errore non gestito in …`) |
| **6** | estrazione contenuto | `choice.get("message")` · `_extract_final_content` (difensivo: str/lista/altro → `""`) · `fix_mojibake` (cattura `UnicodeEncode/DecodeError`) | `AttributeError` se `choice` non è un dict → esce dal ramo → log di `_genera` | **sì** |
| **7** | anti-duplicato | `_read_jsonl` (cattura `JSONDecodeError`/`OSError`) · `_normalized_similarity` | `AttributeError` se un campo non è stringa | sì (altrove) |
| **8** | classificazione | `_classify_emotion`, `_detect_intuition_type` (regex su stringa) | sicuri | — |
| **9** | **interpretazione semantica** | `interpret_thought_semantically` (`isola_cognizione`): **seconda chiamata** a LM Studio (`llm.interprete`, non-stream, priorità bassa) → `_extract_json_object` → campi | qui dentro c'è più codice che altrove; nessun log specifico del ramo | solo «nessun JSON nella risposta» (INFO) |
| **10** | salvataggio | `_save_thought` → `_atomic_write_jsonl` | `TypeError` da `json.dumps` → **nel ramo che non logga** | no |
| **11** | post-salvataggio | `try` interno con `except Exception` → `LOGGER.exception("Finalizzazione pensiero fallita…")` | tutto loggato | **sì** |

**Letture fatte prima del `try`** (quindi, se esplodono, finiscono nel log di
`_genera` e **non** producono il messaggio generico): `load_dna`,
`get_internal_memory_context`, `update_focus`, `get_recent_discussion`,
`get_memoryvision_context`, `perform_web_search`, `get_recent_actions_context`,
`get_websearch_memory`, `get_theme_context`, `_stato_corporeo`,
`build_temporal_directive`, `_budgeti_pensiero`.

**Esclusi con il codice davanti:**

- `random.choices` con pesi a zero → i pesi sono `1.0/(i+1) × recency`
  (recency ∈ 0,8–3,0) e `1.0/count`: **sempre positivi**; i pool vuoti escono prima.
- `int(record.get("use_count"/"reinforcement_count"))` → quelle chiamate stanno
  in `get_internal_memory_context`, **fuori** dal `try`.
- `json.loads` sullo SSE → catturato a parte.
- `json.loads` dell'interprete → dentro `_esegui`, catturato → `None`.
- **modello/URL**: coincidono (motore `gemma4-12b-qat-uncensored-hauhaucs-balanced`
  = default di `IsolaLLM`; la shell non passa né `url` né `modello`).

## 3. Causa dimostrata o ipotesi?

**Non ancora dimostrata — e questa è la risposta onesta.**

Quello che **è dimostrato**:
1. il messaggio nasce solo in un ramo che **non registra l'eccezione**;
2. **nessun altro percorso** può produrre quel testo;
3. quindi **i log attuali non consentono** di risalire alla causa: non per un
   difetto di lettura mio, ma perché l'informazione viene **scartata**.

**Ipostesi ancora da verificare** (in ordine, tutte dentro il `try`):

| # | ipotesi | come si esclude |
|---|---|---|
| **H1** | `_save_thought` → `json.dumps` su un valore non serializzabile (`TypeError`) | log con la nuova strumentazione |
| **H2** | `interpret_thought_semantically` su una risposta dalla forma inattesa (`esito` non-dict → `AttributeError`, o campo mancante) | idem |
| **H3** | un campo non-stringa in un record degli archivi dentro `_normalized_similarity`/`_classify_emotion` (`AttributeError`) | idem |
| **H4** | `choice` con una forma diversa da `{finish_reason, message}` | idem |

Nota: `AttributeError` **non** è fra le tre eccezioni catturate → andrebbe a
`_genera` con traceback. Se quindi il pannello mostra il messaggio generico,
**H3 e H4 sono probabilmente escluse**: restano **H1 e H2**.

## 4. Strumentazione diagnostica minima proposta (nessun cambio di comportamento)

**Punto unico** — lo stesso `except`, che oggi butta via tutto:

```python
except (ValueError, KeyError, TypeError):
    LOGGER.exception(
        "Pensiero non generato | fase=generazione | modalita=%s | "
        "tentativo=%s | trigger=%s | finish=%s | choice=%s",
        modalita, attempt, trigger_source,
        locals().get("finish_reason"), repr(choice)[:200])
    return ("Errore", "#ff4a4a",
            "LM Studio ha restituito una risposta non valida. Controlla il log.",
            None, None)
```

- **fase** e **tipo/messaggio dell'eccezione** → `LOGGER.exception` porta il
  traceback completo;
- **risposta malformata in forma sicura**: `repr(choice)[:200]` — solo la
  struttura di risposta, **mai** il system prompt (contiene il DNA), mai la
  cronologia, mai percorsi o identificativi oltre al `trigger_source` che è già
  nel log;
- **il testo mostrato in pannello non cambia** → nessun cambio di
  comportamento del motore Pensieri.

**Facoltativo, solo se H1/H2 non bastano** — due log di passaggio, sempre INFO,
con lo stesso criterio di sicurezza:

```python
LOGGER.info("Pensiero: risposta ricevuta | finish=%s | len=%d",
            choice.get("finish_reason"), len(thought_text))
LOGGER.info("Pensiero: interpretazione | json=%s | len=%d",
            bool(interpretation), len(thought_text))
```

**Non propongo** di salvare l'intero payload o il prompt: eccederebbe il bisogno
e metterebbe il DNA e la cronologia in chiaro nel log.

## 5. Proposta di correzione circoscritta — **non applicata**

| # | cosa | file | rischio |
|---|---|---|---|
| **1** | `LOGGER.exception` + contesto nel ramo che oggi tace | `isola_cognitive_engine.py` | nessuno: solo log |
| **2** | *(se serve)* i due log di passaggio della sez. 4 | `isola_cognitive_engine.py` | nessuno: solo log |
| **3** | *(dopo la diagnosi)* la correzione funzionale reale, che dipenderà da H1/H2 | da decidere | da decidere |

**Nessuna modifica al ciclo cognitivo, ai prompt, a LM Studio, alla chat, alla
memoria, ai desideri, alle intuizioni, alle azioni o all'autonomia H24.**
Nessun nuovo motore, classificatore o sistema alternativo. Nessun refactoring.

## 6. Vincoli rispettati

- ✅ Solo analisi: **nessun file modificato**
- ✅ comportamento del motore Pensieri invariato
- ✅ ciclo cognitivo, chat, memoria, desideri, intuizioni, azioni, H24 invariati
- ✅ prompt e configurazioni LM Studio non toccati
- ✅ nessun nuovo motore/classificatore/sistema
- ✅ nessun refactoring

## 7. Cosa serve da voi per chiudere la diagnosi

1. **Una riga del log** dopo il prossimo tentativo fallito: se c'è
   `Errore non gestito in …` o `Richiesta a LM Studio fallita: …` → il problema è
   nel worker (silenzio, **non** questo messaggio). Se **non c'è nulla** → è
   confermato che siamo nel ramo che non logga, e serve l'item 1.
2. **`curl http://localhost:1234/v1/models`** → l'id caricato deve essere
   `gemma4-12b-qat-uncensored-hauhaucs-balanced` (coincidenza verificata nel
   codice, ma non sul vostro server).
3. Il log di **LM Studio** per eventuali frame `{"error": …}`.

**In attesa della vostra approvazione per l'item 1** (e dell'esito del punto 1
sopra, che potrebbe bastare da solo).
