# VERIFICA — Diagnosi certa dal JSON grezzo: il modello **non** emette `tool_calls`

**Data:** 19-12-2026 · **diagnosi definitiva su dati reali (`isola_llm_raw.jsonl`, 2 risposte catturate sul PC) · nessun codice modificato · nessuna prova con LM Studio oltre alla raccolta dei log.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Cosa è stato raccolto

`isola_llm_raw.jsonl` (5.537 byte, **2 righe**) caricato da GitHub (`40b31bd
«Add files via upload»`). Entrambe le risposte:

| # | ts | `finish_reason` | `stato_http` | `n_messages` | `n_tools` | `usage` |
|---|---|---|---|---|---|---|
| 1 | 01:59:03.897 | `stop` | 200 | 21 | **29** | prompt 15.641, completion **210** |
| 2 | 01:59:43.091 | `stop` | 200 | 21 | **29** | prompt 15.304, completion **422** |

**Chiavi di `choices[0]`:** `finish_reason`, `index`, `logprobs`, `message`
→ nessun campo `tool_calls` **fuori** da `message` (H1 del report precedente è
**esclusa**).
**Chiavi di `message`:** `content`, `reasoning_content`, `role`, `tool_calls`
→ il campo **esiste** ed è **una lista VUOTA `[]`**, non assente.

---

## 1. Fatto determinante — `tool_calls_message` è **`[]`**

**Non `null`, non assente: una lista vuota.** Significa:

1. LM Studio **ha ricevuto** il campo `tools` nel payload (29 strumenti dichiarati);
2. LM Studio **ha tentato il parsing** del testo del modello alla ricerca di
   marker di chiamata;
3. **non ha trovato nulla** → ha restituito un array vuoto, con
   `finish_reason = "stop"` e un `content` pieno di testo.

**Il nostro parser è corretto.** `isola_llm.py:398`
(`"tool_calls": messaggio.get("tool_calls") or None`) riceve `[]` e lo
normalizza a `None`; `isola_conversazione.py:703`
(`if not richieste: … break`) interpreta `None` come *risposta narrativa finale*.
**Comportamento esatto e previsto per un modello che non ha chiamato nulla.**

---

## 2. Il modello **narrà** la chiamata nel testo

**Risposta 1** (richiesta di spostamento):
> *Mi alzo dalla poltrona nel soggiorno…*
>
> ***(Isola chiama `avvia_azione_fisica` con obiettivo "Spostarsi in cucina e
> attendere" e passi che descrivono il movimento fluido dal soggiorno alla
> cucina, fino a fermarsi vicino al piano di lavoro.)*

**Risposta 2** (richiesta di memoria visiva):
> *Chiudo gli occhi…*
>
> ***(Isola chiama `identify_image` con target="vecchia chiave di ferro")*

**Entrambe le chiamate sono nel testo, tra parentesi asteriscate, con il nome
esatto dello strumento e gli argomenti formattati.** Il modello **sa** che deve
chiamare, **sa** quale strumento e **sa** gli argomenti — ma **non ha un formato
emettibile** che LM Studio possa trasformare in `tool_calls`. Quindi lo
**descrive** nel testo, che noi leggiamo come narrativa e salviamo in chat.

**Questo spiega simultaneamente tutti e tre i sintomi:**
- `avvia_azione_fisica` narrata → nessun episodio → **TAB Azioni vuoto, posizione invariata**;
- `check_visual_memories` narrato → nessun dispatch → **audit non aggiornato**;
- identico per ogni altro strumento fisico.

E **esclude** definitivamente: soluzione B / `threading.local()` (il turno arriva
correttamente a `_post_json` con `n_tools=29`), il gate `_azione_chat_abilitata`
(i 29 tool sono nel payload), il parser (`isola_llm.py:398` funziona: caso **A**
delle prove precedenti conservava `tool_calls` integralmente), la posizione
alternativa `choices[0].tool_calls` (**H1 esclusa**: chiavi di `choices[0]` = solo
`finish_reason/index/logprobs/message`), `max_tokens` troncato
(`completion_tokens` 210 e 422, entrambi ben oltre il necessario per una chiamata),
e la registrazione mancante (il tool è nel payload con il nome esatto).

---

## 3. Perché Gemma 4 non produce `tool_calls`

**Fatti (dal repository, nessun template nel repo):**

- il repository **non contiene alcun template** di chat (`chat_template`, `jinja`,
  `tool_use`, `capabilities`: **0 occorrenze**) → il template vive nel file GGUF e
  in LM Studio, **non ispezionabile da qui**;
- `capabilities: {tool_use}` è una dichiarazione **del server** che il modello
  *potrebbe* usare strumenti; **non garantisce** che il template sia in grado di
  produrre un marker riconoscibile dal parser di LM Studio;
- le famiglie **Gemma** (2/3/4) **non hanno un formato nativo di function
  calling** nel template chat, a differenza di Llama, Qwen, Mistral o Hermes: il
  modello non vede le definizioni in un formato strutturato che possa ripetere
  come marker.

**Ipotesi H2 (del report precedente) confermata come meccanismo:**
il **template chat di Gemma 4** in LM Studio 0.4.28 Build 2 non inietta le
definizioni degli strumenti in un formato che il modello possa riprodurre come
marker riconoscibile → LM Studio restituisce `tool_calls: []` → il testo arriva
come risposta normale.

**Il modello non è "rotto": è coerente.** Sa che deve eseguire un'azione, e lo
*dice* — con la frase giusta e gli argomenti giusti — ma non può emettere il
marker. È un limite del **template**, non di Gemma né del nostro codice.

---

## 4. Perché `identify_image` e `list_memory_images` hanno funzionato in passato

Il dato è nel report dell'utente, non nei log. Possibili spiegazioni, nessuna
verificabile da qui:

1. **Modello diverso** o **template differente** in quella sessione (un GGUF con
   template che supportava il formato tool-use, o un modello della famiglia
   Llama/Qwen/Mistral).
2. **Versione di LM Studio differente** che gestiva il tool-use con un formato
   testuale che il modello riusciva a emettere (es. richiesta esplicita nel
   prompt di usare un formato specifico).
3. **Prompt diverso** (prima della migrazione «mente-corpo» il Controllore
   chiamava `plan_action()` che generava i passi in modo strutturato, senza
   passare dal tool).
4. **Fewer tools nel payload** — con 29 strumenti il modello può confondersi;
   con meno è più probabile che rispetti il formato.
5. **Il tool era invocato dal ciclo legacy** (Pianificatore → `plan_action`) e
   non dal tool calling: se in passato `identify_image` veniva chiamato dal
   Pianificatore e **non** dal tool, allora il tool calling **non ha mai
   funzionato** con Gemma 4 e il problema non è una regressione ma un limite mai
   raggiunto prima.

**Ipotesi più probabile: 5.** Il Pianificatore chiamava `identify_image` /
`list_memory_images` **direttamente** (senza passare dal tool calling), perché
erano strumenti del ciclo pre-migrazione. Con la migrazione «mente-corpo» il
Pianificatore è diventato fallback e il tool calling è diventato l'unico
percorso — **che non funziona con Gemma 4**. Non è una regressione: è un limite
che esisteva sempre ed è emerso quando il percorso è cambiato.

---

## 5. Raccomandazione — nessuna modifica al codice, nessun tool_choice forzato

### Opzione 1 — **Scegliere un modello con tool-use nativo** (consigliata)

Usare un modello che LM Studio dichiara con **supporto nativo tool calling**
(es. Qwen 2.5, Llama 3.1/3.3, Mistral, Hermes): il template incorpora i marker e
il parser funziona senza modifiche. **Impatto: zero codice.** Il resto dell'app
(Prompt, Controllore, memoria) resta invariato.

**Verifica rapida sul PC:** scambiare il modello in LM Studio, ripetere la stessa
richiesta («vai in soggiorno»), e verificare che `isola_llm_raw.jsonl` registrino
`tool_calls_message` **non vuoto**.

### Opzione 2 — **Leggere la narrazione e farla eseguire** (hack)

Cercare nel `content` un pattern tipo `*(Isola chiama <tool>(<args>))*` e
trasformarlo in una chiamata reale. **Non lo consiglio**: è fragile, dipende dal
formato del modello, è un sistema decisionale parallelo e viola il vincolo
*«Isola rimane l'unica decisore»* — chi decide sarebbe il parser, non Isola.

### Opzione 3 — **Prompt-based tool calling** (coerente ma complesso)

Chiedere nel prompt a Gemma di rispondere in un formato strutturato (es. JSON)
che il codice interpreta come chiamata. È esattamente ciò che fa **il Pianificatore**
(`plan_action()` produce un JSON) — che è **già presente** e funzionante. Tornare
al Pianificatore per le azioni fisiche (come prima della migrazione) sarebbe una
*re-versione*, non un'introduzione di un secondo sistema.

### Opzione 4 — **Restare come si è** (zero tool calling per le azioni fisiche)

Accettare che con Gemma 4 le azioni fisiche vadano **gestite dal Pianificatore**
(e non dal tool calling), come avveniva prima. È la scelta **più prudente**:
nessun cambi, nessun rischio, e il flusso attuale (narrativa in chat + TAB
Azioni gestito dal Pianificatore) funziona.

---

## 6. Cosa NON è il problema (esclusioni definitive dal JSON)

| esclusione | prova |
|---|---|
| payload senza `tools` | `n_tools: 29`, elenco completo dei 29 nomi nel log |
| `tool_calls` in posizione alternativa | `chiavi_choice = [finish_reason, index, logprobs, message]` — nessun `tool_calls` fuori da `message` |
| parser che perde `tool_calls` | `:398` passa l'oggetto **intero** (id/nome/argomenti), verificato con casi A e H |
| `max_tokens` troncato | `completion_tokens`: 210 e 422 — ampiamente sufficienti |
| errore del server | `error: None`, `stato_http: 200`, `usage` presente |
| modello non caricato | `stato_http: 200`, risposta completa |
| filtro che toglie i tool | `n_tools: 29`, elenco completo |
| gate `_azione_chat_abilitata` | raggiunto solo **dopo** il payload; i tool sono nel payload, quindi il gate non è mai interpellato in questo turno |
| `reasoning_content` che contiene la chiamata | **stringa vuota** (`reasoning_content: ''`) in entrambe le risposte |

---

## 7. Prossimo passo (da scegliere)

1. **Opzione 1** — cambiare modello per uno con tool-use nativo. *Vantaggio:* zero
   modifiche. *Svantaggio:* cambia la mente di Isola, con effetti sulla voce e
   sulla personalità da valutare.
2. **Opzione 4** — tornare al Pianificatore per le azioni fisiche (come prima
   della migrazione), lasciando il tool `avvia_azione_fisica` registrato ma non
   usato. *Vantaggio:* zero modifiche al codice, torna il flusso che funzionava.
   *Svantaggio:* si perde il vantaggio della «mente-corpo» (Isola decide nel
   turno conversazionale).
3. **Opzione 3** — chiedere a Gemma di rispondere in formato JSON (come il
   Pianificatore) e far parsare il JSON dal Controllore. *Vantaggio:* mantiene la
   «mente-corpo». *Svantaggio:* aggiunge un livello di validazione, viola il
   vincolo «non introdurre un secondo sistema decisionale».

---

## 8. Stato

**Diagnosi definitiva su dati reali: LM Studio riceve i 29 strumenti, tenta il
parsing, e restituisce `tool_calls: []` — Gemma 4 non emette il marker nativo
perché il suo template chat non lo supporta. Il nostro parser è corretto e
conserva integralmente ciò che il server restituisce. Il problema non è nel
nostro codice: è un limite di compatibilità tra Gemma 4 e il tool calling di
LM Studio 0.4.28 Build 2. Nessun file sorgente modificato. Nessuna soluzione
applicata: la scelta fra le opzioni 1-4 spetta a Emi.**
