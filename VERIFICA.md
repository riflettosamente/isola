# VERIFICA — Diagnosi tool calling: «Isola, vai in Cucina a fare un giro»

**Data:** 18-12-2026 · **sola analisi: nessun file sorgente modificato · nessuna chiamata a Gemma · nessun test runtime con LM Studio.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Perimetro

Codice aggiornato (`isola_conversazione.py v0.6.2`, `isola_customtkinter.pyw v2.3.0`).
Verifiche: **statiche** (lettura di ogni passaggio della catena) + **dinamiche su
oggetti finti** (payload ricostruito davvero, con `Conversazione` reale e un LLM
finto). **Nessuna prova su LM Studio reale**: ciò che richiede il PC è segnalato
come tale in sez. 4.

---

## 1. La catena, punto per punto

| tappa | dove | esito |
|---|---|---|
| **① Registrazione** | `isola_customtkinter.pyw:1434-1478` → `conversazione.registra_strumento("avvia_azione_fisica", …, controllore.avvia_azione_fisica)` | **OK** — non dentro un `try` (il `try` di `:1326` chiude a `:1354`); `self.strumenti` **non viene mai riassegnato** → nessuna sovrascritta/filtro a valle |
| **Schema JSON** | `isola_conversazione.registra_strumento()` costruisce `{"type":"function","function":{name, description, parameters:{type:"object", properties:…}}}` | **OK, formato OpenAI tools** · nota: **nessun array `required`** (valido ma permissivo: `obiettivo`/`passi` non obbligatori per il modello) |
| **② System prompt condizionale** | `isola_conversazione.py:316` `if "avvia_azione_fisica" in self.strumenti:` → blocco *«[Decisione ed esecuzione delle azioni fisiche]… non sostituire la chiamata con una descrizione narrativa»` | **OK — verificato dinamicamente nel payload ricostruito** |
| **③ Payload** | `rispondi()` righe 653-678 | **OK — vedi sez. 2** |
| **Filtro `strumenti_consentiti`** | usato **solo** in 4 turni interni (`decidi_prossima_fase` `:1568`, `decidi_iniziativa_autonoma` `:1968`, `decidi_reazione_percezione` `:2115`, `decidi_ripresa_attivita` `:2693`) | **OK** — la chat normale passa `None` → **il tool non viene filtrato** |
| **④ LM Studio / Gemma4** | endpoint `http://localhost:1234/v1`, modello `gemma4-12b-qat-uncensored-hauhaucs-balanced`, `stream=False` con tools → percorso `_post_json` | **non verificabile qui** (sez. 4) |
| **⑤ Risposta** | `isola_llm._post_json():398` `tool_calls: messaggio.get("tool_calls") or None` | **parziale** — vedi sez. 3, rischio R2 |
| **⑥ Dispatch + audit** | `esegui_strumento()` `:491` → `MISSING`/`SUCCESS`/`ERROR` sempre registrati in `_registra_audit()` `:534` | **OK** — nessun errore silenzioso; ma **l'audit registra solo ciò che arriva**: nessuna riga = nessuna tool_call |
| **⑦ Handler** | `controllore.avvia_azione_fisica` (`isola_controllore.py:3240`) — valida il piano e consegna al motore | **OK** (non raggiunto nel caso segnalato) |

---

## 2. Payload ricostruito (dinamico, `Conversazione` reale + LLM finto)

Turno: *«Isola, vai in Cucina a fare un giro. Quando sei arrivata, guardati un po' intorno.»*
(LLM finto che risponde in narrazione **senza** `tool_calls`, cioè il caso segnalato):

```
turno eseguito: True | motivo: "" | chiamate LLM: 1
tools:            ['avvia_azione_fisica']          ← il tool È nel payload
stream:           False                            ← corretto: con tools si risponde senza streaming
tool_choice:      ASSENTE in tutto il codice       ← default del server = "auto"
parametri:        model=gemma4-12b-qat-uncensored-hauhaucs-balanced
                  temperature=0.8  top_k=40  top_p=0.92  min_p=0.08  max_tokens=1024
system prompt:    blocco condizionale presente ✓ («avvia_azione_fisica», «non sostituire la chiamata»)
messaggi:         [('system', 1077)]               (storia vuota nel finto)
audit:            NON creato                       ← nessuna tool_call: nessuna riga
risposta:         salvata in memoria (narrativa)
```

**Il payload è corretto e completo.** Nota critica: **questo test riproduce esattamente
il sintomo** — turno concluso, risposta narrativa salvata, **nessun audit, nessun TAB**.

---

## 3. Punti di rottura, in ordine di probabilità

| # | punto | perché è credibile | prova necessaria |
|---|---|---|---|
| **R1** | **Il modello non produce `tool_calls`** (scelta `tool_choice` assente → server in modalità *auto*; oppure il server **non espone `tools`** per quel modello, cosa che LM Studio fa **senza errore**) | coerente con: narrativa, audit vuoto, TAB spento, corpo fermo | **PC**: una risposta grezza (`/v1/chat/completions` con `tools`) + stato del server |
| **R2** | **`tool_calls` in posizione non letta**: `_post_json` legge **solo** `choices[0].message.tool_calls` (`isola_llm.py:398`). Se il server li mette in `choices[0].tool_calls` (formato usato da alcuni server compatibili) → `None` → il ciclo lo tratta come risposta narrativa finale | silenzioso, stesso identico sintomo | **PC**: ispezionare il JSON grezzo della risposta |
| **R3** | **Argomenti troncati**: `max_tokens=1024` con `passi` lunghi (fino a 24) → `arguments` non validi → `json.loads` fallisce → `argomenti = {}` → handler rifiuta | in questo caso l'audit **avrebbe** una riga `ERROR` | **PC**: righe di audit con esito ERROR |
| **R4** | **Limite giri**: dopo `MAX_GIRI_STRUMENTI = 4` il turno **rimuove** `tools` (`:736`) e costringe una risposta narrativa | solo se ci sono state chiamate prima | conteggio `out["strumenti"]` |

**Percorsi che terminano SENZA passare da `esegui_strumento()` (tutti intenzionali):**
1. `if not richieste: contenuto = …; break` (`:701`) — il modello risponde in narrazione → **è il caso segnalato**;
2. `giri_strumenti >= 4` → `payload.pop("tools")` (`:736`);
3. `esito` falsy → `out["motivo"] = "nessuna risposta dal modello"`;
4. `strumenti_consentiti` che esclude il tool (solo turni interni).

**Collegamento nome → handler:** `registra_strumento` usa lo stesso `nome` per la
chiave e per `function.name` → nessuna possibilità di disallineamento. **Errori di
dispatch registrati**: `MISSING` (strumento non registrato), `ERROR` (eccezione),
`SUCCESS` — sempre, con argomenti sanificati, in append, mai bloccanti.

---

## 4. Esito delle verifiche obbligatorie

| verifica | esito | tipo |
|---|---|---|
| `avvia_azione_fisica` registrato all'avvio | **OK** (`shell:1434`, fuori da `try`, `self.strumenti` mai riscritto) | statico |
| schema JSON valido e compatibile OpenAI | **OK** (`type:function` + `function{name,description,parameters}`; **mancano `required`**) | statico + dinamico |
| registro non sovrascritto/filtrato | **OK** (unico filtro `strumenti_consentiti`, non usato in chat) | statico + dinamico |
| payload ricostruito, `tools` contiene il tool | **OK** (`['avvia_azione_fisica']`) | **dinamico** |
| parametri, opzioni, `stream` | **OK** (`stream=False`, `temperature .8`, `top_k 40`, `top_p .92`, `min_p .08`, `max_tokens 1024`) | **dinamico** |
| assenza di `tool_choice` | **confermata assente in tutto il codice** → default server (*auto*): il modello **può** rifiutarsi di chiamare | statico |
| system prompt condizionale incluso | **OK** (blocco presente nel payload) | **dinamico** |
| compatibilità formato LM Studio / limiti del modello | **NON VERIFICABILE QUI** — richiede il PC (esposizione `tools`, eventuale settaggio che li disabilita, `max_tokens` sufficiente) | **da PC** |
| `tool_calls` conservato integralmente (id, nome, argomenti) | **OK solo se** il server lo mette in `choices[0].message.tool_calls`; il parser **non** legge `choices[0].tool_calls` (R2) | statico + **da PC** |
| parser su risposte malformate | **OK sugli argomenti** (`json.loads` → `{}` + audit `ERROR`); **NON robusto** su posizioni alternative del campo (R2) | statico |
| ciclo può terminare narrativamente senza strumenti | **SÌ, 4 percorsi** (sez. 3) — è ciò che è successo | statico + **dinamico** |
| nome→handler e errori di dispatch | **OK** (`MISSING`/`ERROR`/`SUCCESS`, mai eccezioni fuori) | statico |

---

## 5. Vincoli architetturali rispettati

Nessun file modificato in questa fase · nessun secondo sistema decisionale ·
nessuna chiamata LLM aggiunta (il test usa un LLM **finto**) · nessuna azione forzata ·
Pianificatore, movimento, Controllore, memoria **intatti**.

## 6. Limiti

1. **Nessuna prova con LM Studio reale**: R1, R2 e R3 **non sono confermati né
   esclusi** — sono ipotesi ordinate per probabilità, ognuna con la prova che la
   discrimina sul PC.
2. Il payload è stato ricostruito con **storia vuota** (cronologia finta) e con lo
   **schema del solo tool** (non tutti i 24): la forma è identica, ma non è il
   turno reale.
3. Non ho potuto ispezionare `isola_tool_audit.jsonl` della sessione reale (non
   presente in questo ambiente): la diagnosi su «audit vuoto» si fonda sul meccanismo
   del codice, non sul file della prova di Emi.
4. `required` assente nello schema: non è un guasto, ma riduce la pressione sul
   modello per produrre `obiettivo`/`passi`.

---

## 7. Stato della diagnosi

**Diagnosi completata: la catena è integra fino al payload (verificato in
dinamica); la rottura è a valle — nella risposta del modello o nel suo parsing
(R1/R2/R3). Nessun file sorgente modificato, nessuna chiamata a Gemma.**

**Non eseguito e quindi non dichiarato verificato:** qualsiasi prova su LM Studio
o sul PC di Emi.

---

## 8. Proposta di riparazione — **NON APPLICATA** (solo proposta)

Ordine deliberato: **prima si misura, poi si tocca il codice.** Ogni passo
dichiara file, motivo, rischio e cosa NON fa.

### Fase A — Diagnosi sul PC (prima di qualsiasi modifica, nessun codice)

| # | prova | cosa risponde |
|---|---|---|
| A1 | **JSON grezzo** della risposta a quel messaggio (POST `/v1/chat/completions` con `tools`, log del body) | se `tool_calls` **c'è** ma in `choices[0].tool_calls` → **R2**; se **non c'è** → **R1** |
| A2 | `GET /v1/models` + impostazioni del server/modello (voce *Tools* di LM Studio, flag del modello GGUF) | se i tool non sono esposti → **R1 lato server**, nessuna modifica di codice può risolverlo |
| A3 | `isola_tool_audit.jsonl` della sessione reale | **riga assente** → R1/R2 (nessuna chiamata è arrivata) · **riga `ERROR`** → R3 (argomenti troncati) |
| A4 | `max_tokens` effettivi della risposta (`finish_reason`) | `length` → R3 confermato |

**Perché prima:** R1, R2 e R3 hanno la **stessa firma osservata** (narrativa, audit
vuoto, TAB spento) e rimedi diversi. Senza A1-A3 si rischia di curare il sintomo.

### Fase B — Correzioni di codice (solo dopo A, una alla volta)

| passo | file:funzione | cosa | rischio | NON fa |
|---|---|---|---|---|
| **B1** (se R2) | `isola_llm.py` → `_post_json()` `:398` | leggere `tool_calls` da **entrambe** le posizioni: `messaggio.get("tool_calls") or scelta.get("tool_calls") or None` | **basso**, additivo e retrocompatibile | non cambia priorità, worker, streaming, contratto di ritorno |
| **B2** (se R3) | `isola_conversazione.py` → `rispondi()` `:670` | quando `usa_strumenti` è vero, `max_tokens` dedicato (es. 2048) invece di `MAX_TOKENS=1024` | **basso**, tocca solo i turni **con** tool (i turni normali restano in streaming, identici) | non aggiunge chiamate, non tocca i prompt |
| **B3** (se R1, **solo dopo A2**) | **nessun codice**: impostazione server/modello sul PC | abilitare l'esposizione dei tool per `gemma4-12b-qat-…` | — | — |
| **B4** (opzionale, diagnosi) | `isola_conversazione.py` → `_registra_audit()` | una riga `NOCALL` quando il payload conteneva `tools` e nessuna `tool_calls` è arrivata | basso, **solo osservazione**: non esegue nulla | non esegue, non forza, non riprova |

**Se A1 mostra che il modello non produce mai `tool_calls`** (R1 puro), l'unica
leva accettabile è **B3** (impostazioni) oppure una **revisione del blocco
condizionale del system prompt** (`isola_conversazione.py:316`) — quest'ultima va
**approvata esplicitamente**, perché tocca il comportamento conversazionale.

### Fase C — Verifiche

1. **Automatiche (nuove, in `tools/`)**: `_post_json` con `tool_calls` in
   **entrambe** le posizioni (finto server) · payload con `tools` → `max_tokens`
   dedicato · turno senza `tool_calls` → narrativa invariata · audit `NOCALL`
   (se B4 approvato) · regressione completa (`test_pannelli` 833/13 invariato).
2. **PC (dichiarare esplicitamente):** stesso messaggio due volte → (i) body grezzo,
   (ii) TAB AZIONE che si attiva, (iii) righe in `isola_tool_audit.jsonl`
   (`avvia_azione_fisica`, esito), (iv) **un solo** spostamento e posizione
   aggiornata una volta, (v) **caso di rifiuto**: se Isola rifiuta, **nessuna**
   azione deve partire (B1-B4 non devono mai forzarla).

### Cosa NON fare (vincoli)

- ❌ `tool_choice: "required"` o chiamata forzata a `avvia_azione_fisica`:
  **forzerebbe l'esecuzione di azioni che Isola ha deciso di rifiutare**.
- ❌ un fallback che «esegue comunque» quando il modello non chiama: romperebbe
  *Isola è l'unica decisore*.
- ❌ una seconda chiamata a Gemma per chiedere «perché non hai chiamato il tool»:
  vieta l'aggiunta di chiamate LLM.
- ❌ modificare `plan_action`, la logica di movimento, la memoria o gli audit
  esistenti; riscrivere `isola_tool_audit.jsonl`.
- ❌ toccare i prompt della conversazione senza approvazione esplicita.

### Decisioni aperte (servono a Emi)

1. **A2**: se il server non espone i tool, la riparazione è un'impostazione, non
   del codice — serve conferma di chi accende LM Studio.
2. **B4**: aggiungere o meno la riga `NOCALL` in audit (è diagnostica, non
   funzione).
3. **Revisione del blocco condizionale** (solo se R1 puro): approvazione esplicita.
4. **`required` nello schema** di `avvia_azione_fisica`: valutare se aggiungere
   `["obiettivo"]` (aumenta la pressione sul modello a produrre argomenti validi;
   non costringe a eseguire).

**Stato: nessuna fase applicata.** In attesa di A1-A3 (o del via per B1/B2).
