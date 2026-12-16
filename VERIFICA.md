# VERIFICA — H24 Fase 2: integrazione delle decisioni

**Data:** 16-12-2026 · **SOLO ANALISI STATICA — NESSUN FILE MODIFICATO.**
**In attesa di approvazione: nessuna implementazione avviata.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Requisito 1 — valutazione della pertinenza

### 1.1 La soluzione: un metodo sul Pianificatore **esistente**

Non uso `judge_reply()` né `plan_next_phase()`: sono nati per un altro scopo, come
giusto rilevate. La soluzione minima è **un metodo in più sulla stessa classe**,
che riusa *integralmente* la meccanica già presente:

```
IsolaPlanner.valuta_ripresa(*, obiettivo, passi_fatti, passi_mancanti,
                            motivo_sospensione, conversazione)
   → {"esito": "riprendi" | "abbandona", "motivo": "<breve>"}
```

| pezzo riusato | dove | perché è lo stesso meccanismo |
|---|---|---|
| `_ask_json(system, user, budgets, temperature)` | `isola_pianificatore:409` | unica porta verso il modello, con lock e coda |
| `self._request_lock` | `:359` | serializza con rumori, iniziative e chat |
| coda a priorità `IsolaLLM` (chat 0, pianificatore 1) | `isola_llm` | la chat **prende la precedenza** e annulla la valutazione in corso → non si blocca mai Emi |
| stile del prompt in codice | `PLAN_SYSTEM_PROMPT` (`:55`), `JUDGE_SYSTEM_PROMPT` (`:129`) | costante nel file, **non** un prompt esterno |
| sanitizzazione dell'output | `sanitize_judgement` (`:322`) | stesso schema: si chiude con una funzione di pulizia piccola |

**Non è un nuovo motore cognitivo**: nessun nuovo modulo, nessuna nuova classe,
nessuna nuova coda, nessun nuovo archivio. È il quarto metodo sulla stessa
classe, che fa una singola chiamata JSON con una domanda breve.

Costante nuova, nel file: `RIPRESA_SYSTEM_PROMPT` (una decina di righe):
*«Isola stava svolgendo un'attività quando Emi è tornato. Decidi se vale la
pena riprenderla: rispondi `riprendi` se è ancora coerente con la situazione
attuale, `abbandona` se non ha più senso. Non decidi tu se è stata completata:
quello lo sa il motore.»* + `{"esito": ..., "motivo": ...}`.

**Regola di fallimento (importante):** se la chiamata fallisce, è occupata,
annullata dalla chat o restituisce un JSON invalido → **`riprendi`**.
Motivo: un errore non deve mai distruggere lavoro reale, e riprendere è
**auto-guariente** — l'attività prosegue e finisce, quindi il tappo
dell'autonomia si toglie da solo. Un `abbandona` sbagliato, invece, perderebbe
i progressi per sempre.

### 1.2 Come il Controllore gestisce ripresa e annullamento

Nuovi attributi in `Controllore.__init__` (nessun sistema nuovo, solo stato):

```
_attesa_ripresa: bool          # episodio sospeso in attesa del verdetto
_ripresa_in_corso: bool        # un solo verdetto alla volta
```

**Sospensione** — in `_avanza_azioni()`, *dopo* il ramo `IN_ATTESA_DI_DECISIONE`
e *prima* di `IN_CORSO`:

```
if self._attesa_ripresa: return          # niente avanzamento finché non si decide
```

Il motore **non viene toccato**: l'episodio resta `IN_CORSO`, `plan` e
`current_index` restano dov'erano → **nessun progresso perduto, nessuna ripetizione**.

**Scadenza compensata** — alla ripresa, `_azione_scadenza` viene spostato in
avanti della durata della sospensione: altrimenti il passo in corso si
completerebbe al primo tick senza aver durato.

**Verdetto** — in `segnala_riposo_chat()` (è il momento esatto in cui la
conversazione finisce):

```
1. se c'è un episodio IN_CORSO con requester != "emi":
      _attesa_ripresa = True
      thread "isola-ripresa": prenota_pianificatore() → valuta_ripresa()
2. esito "riprendi"    → _attesa_ripresa = False  (il motore riparte da solo)
3. esito "abbandona"   → azioni.cancel("non più pertinente")
                         → _salva_resoconto → ANNULLATO, MAI COMPLETATO
4. qualunque esito / errore → _attesa_ripresa = False in finally
```

Il `finally` è obbligatorio: senza, un errore lascerebbe `_attesa_ripresa`
per sempre e **l'autonomia resterebbe bloccata** (rischio R3 dell'analisi
precedente).

## 2. Requisito 2 — il resoconto spontaneo dell'assenza

### 2.1 Come Isola riceve il contesto

**Fonte: i resoconti già in SQLite, letti con una finestra temporale.**
Niente nuovo da scrivere — `_salva_resoconto` continua a produrre il resoconto
completo, invariato.

Nuovo, nel Controllore:

```
contesto_assenza(dal: str) -> str
```

Legge `memoria.messaggi(origine="azione", limite=5, recenti=True)` e **tiene solo
i resoconti con `ts > dal`**, estraendo **solo** ciò che è narrativo:

```
- Origine: iniziativa autonoma di Isola
- Obiettivo: Preparare una tazza di te
- Passi completati: Vado in cucina; Prendo la teiera; …
- Esito: annullata, non conclusa          ← onesto, mai "COMPLETATO" se non lo è
```

**Escluso esplicitamente:** `ID episodio`, `Passi pianificati`, la dicitura
`Esito verificato dal motore`, i numeri di passo. (Il grezzo resta in SQLite per
il TAB Azioni; qui non entra.)

### 2.2 Il punto esatto del flusso in cui Isola decide

```
FinestraQt → invia_in_thread → _inoltra(testo)
   │  ★ PRIMA di segnala_attivita_chat(): dal = self._ultimo_messaggio   (finestra)
   │     (dopo: _ultimo_messaggio si aggiorna → la finestra si CHIUDE da sola)
   ├─ … gate, interrupt, episodio …
   └─ _chat(testo, assenza=contesto_assenza(dal))
        └─ conversazione.rispondi(..., contesto_assenza=…)
             └─ system_prompt()  +=  blocco [Cosa hai fatto mentre Emi era assente]
                                        + istruzione: opzionale, naturale, niente ID
             └─ GEMMA GENERA  ← ★ è qui che Isola decide se raccontare
        └─ _mostra_risposta(risposta)
```

- **Il Pianificatore e il Controllore non scrivono in chat**: passano solo un
  contesto, esattamente come già fanno con `contesto_decisione`.
- **Isola decide liberamente**: il blocco è materiale, non un ordine.
- **Non è obbligatorio a ogni ritorno**: la finestra si chiude al primo messaggio
  (perché `_ultimo_messaggio` viene aggiornato all'inizio di `_inoltra`), quindi
  il blocco compare **una volta sola** per ogni assenza. Se tace, tace.
- **Linguaggio naturale**: il blocco contiene frasi già in italiano (i `display`
  dei passi sono testo narrativo del motore), non strutture.

### 2.3 Due dettagli di implementazione da non sbagliare

1. **`monotonic` vs orologio.** I `ts` in SQLite sono orologio di parete
   (`"%Y-%m-%d %H:%M:%S"`); `_ultimo_messaggio` è `time.monotonic()`. **Non sono
   confrontabili.** Serve un marcatore a orologio di parete (es.
   `_ultimo_messaggio_orologio`), altrimenti la finestra non filtra niente.
2. **Primo messaggio della sessione**: `_ultimo_messaggio` parte da `0.0` → la
   finestra ingloberebbe *tutto* lo storico. Va limitata all'avvio della
   sessione (`avvia()` registra l'orologio di partenza).

## 3. Modifiche necessarie, per modulo

| file | modifica | tipo |
|---|---|---|
| `isola_pianificatore.py` | **+1 metodo** `valuta_ripresa` · **+1 costante** `RIPRESA_SYSTEM_PROMPT` · **+1** funzione di sanitizzazione | versione `0.11.3 → 0.11.4` |
| `isola_controllore.py` | `_avanza_azioni` (fermo su `_attesa_ripresa`) · `segnala_riposo_chat` (thread di valutazione) · **+1** `_valuta_ripresa_autonoma()` · **+1** `contesto_assenza()` · finestra a orologio in `_inoltra` · `_chat` passa l'assenza | versione `0.4.9 → 0.5.0` |
| `isola_conversazione.py` | `rispondi(..., contesto_assenza="")` + blocco in `system_prompt()` | versione `0.4.9 → 0.5.0` |
| `isola_azioni.py` | **nessuna** — ripresa = smettere di bloccare; annullamento = `cancel()` già esistente | invariato |
| `isola_memoria.py` · resoconti · TAB Azioni | **nessuna** | invariato |
| UI Qt · prompt esterni · Fase 1 · Fase 3 | **nessuna** | invariato |

**Nota (fuori scope, solo segnalazione):** `PLANNER_VERSION = "v0.11.1-progressivo"`
(`isola_pianificatore:35`) non coincide più col banner `0.11.3-decision-only`.
Da allineare quando toccherete quel file.

## 4. Rischi

### Duplicazione
- **R-D1 · tre rappresentazioni dello stesso episodio.** Oggi il resoconto
  completo compare (a) in `storia()` come **parole di Isola** (`label="Isola"`),
  (b) in `registro_azioni()` come riepilogo sintetico con ID, e (c) — col nuovo
  requisito — nel blocco dell'assenza in forma narrativa. Isola potrebbe
  mescolarle.
  *Opzione A (minima, proposta):* nessuna modifica, si affida all'istruzione
  «niente ID, niente elenchi». *Opzione B:* filtrare `origine="azione"` da
  `storia()` — tocca però anche `judge_reply` (`storia_attesa`) e
  `_rivaluta_fase`, quindi **esce dal vincolo «non modificare la memoria»** e la
  propongo solo come decisione vostra separata.
- **R-D2 · doppio racconto nella stessa conversazione:** evitato dalla finestra
  che si chiude al primo messaggio.
- **R-D3 · con il TAB Azioni:** canali distinti (TAB = engine diretto, chat =
  contesto) → **nessuna duplicazione di visualizzazione**.

### Sovrapposizione
- **R-S1** la valutazione occupa il pianificatore → se Emi scrive, la chat
  (priorità 0) **annulla** la valutazione → esito `None` → default `riprendi` →
  niente blocco per Emi.
- **R-S2** thread: valutazione in thread dedicato (stesso schema di
  `isola-pianificatore`), `_avanza_azioni` resta nel thread Qt → nessuna corsa.
- **R-S3** due verdetto contemporanei: impedito da `_ripresa_in_corso`.

### Perdita d'informazione
- **R-P1** errore di valutazione → default `riprendi` (auto-guariente).
- **R-P2** `finally` che ripulisce `_attesa_ripresa` → altrimenti l'autonomia
  resta bloccata per sempre.
- **R-P3** `abbandona` su un'attività in realtà ancora valida → perdita dei
  progressi. *Mitigazione:* la domanda al modello è deliberatamente prudente
  («abbandona solo se non ha più senso»), e `motivo` viene salvato in log.
- **R-P4** finestra sbagliata (monotonic vs orologio) → o resoconti mai offerti
  o tutto lo storico offerto. Punto 2.3.
- **R-P5** episodio con `requester="emi"`: **fuori scope**, non viene valutato
  né sospeso diversamente da oggi.

## 5. Passaggi implementativi (ciascuno verificabile da solo)

| # | passo | verifica |
|---|---|---|
| **1** | `isola_pianificatore.py`: `valuta_ripresa()` + `RIPRESA_SYSTEM_PROMPT` + sanitizzatore | test con LLM finto: `riprendi` / `abbandona` / JSON invalido → default |
| **2** | `isola_controllore.py`: `_attesa_ripresa` in `_avanza_azioni` + compensazione `_azione_scadenza` | chat lunga → `current_view().progress_current` **fermo**, nessun passo perso, nessun passo che scatta alla ripresa |
| **3** | `isola_controllore.py`: valutazione al riposo → ripresa / `cancel()` | attività pertinente → riprende dal passo giusto; non pertinente → resoconto **`ANNULLATO`**, mai `COMPLETATO`; errore → riprende comunque |
| **4** | `isola_customtkinter.pyw`: blocco del rumore durante `chat_attiva` (Passo 3 dell'analisi precedente) | durante la chat nessun `start_generated` da rumore; col gate chiuso il ricongiungimento **funziona ancora** |
| **5** | `contesto_assenza()` + kwarg in `rispondi`/`system_prompt` | blocco presente al **primo** messaggio dopo l'assenza e **assente** al secondo; senza ID né elenchi; senza nulla da raccontare → blocco non presente |
| **6** | Verifica integrata sul PC | scenario completo: Emi va via → Isola agisce → Emi torna → risposta naturale (o silenzio) → al riposo l'attività riprende o viene annullata correttamente |

**Ordine consigliato:** 1 → 2 → 3 → 4 → 5. I passi 1–3 sono il cuore del
requisito 1; il 4 è il buco già individuato; il 5 è il requisito 2 e **dipende
dal 3** (senza finestra di sospensione, l'assenza da raccontare non è ben
definita).

## 6. Vincoli rispettati

- ✅ Solo analisi, nessun file modificato
- ✅ Nessun nuovo motore cognitivo: il Pianificatore resta l'unico, con un
  metodo in più che riusa `_ask_json`, il lock e la coda esistenti
- ✅ Nessun nuovo sistema di memoria: si leggono i resoconti già in SQLite
- ✅ UI Qt non toccata · ✅ prompt esterni non toccati
- ✅ resoconti e TAB Azioni **invariati** (`_salva_resoconto` non si avvicina)
- ✅ Fase 1 non toccata · ✅ Fase 3 non toccata

## 7. Due decisioni che servono da voi

1. **R-D1 — cosa fare di `storia()`**: Opzione A (nessuna modifica, solo
   istruzione) o Opzione B (filtrare `origine="azione"` da `storia()`, che però
   tocca `judge_reply` e `_rivaluta_fase` ed esce dal vincolo sulla memoria)?
   **Propongo l'A** per questa fase.
2. **R-P5 — episodi richiesti da Emi**: restano fuori dalla sospensione (come
   oggi) o vogliamo trattarli allo stesso modo?

In attesa del vostro via sui passi 1–5.
