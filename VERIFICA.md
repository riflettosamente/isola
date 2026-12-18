# VERIFICA — Riorganizzazione autonomia AFK: nuovo flusso decisionale

**Data:** 16-12-2026 · **7 file sorgente modificati · suite nuova `test_afk` 49/49 · totale 565 verifiche, 0 FAIL (più i 13 FAIL preesistenti di `test_pannelli`).**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. File modificati e versioni

| file | da → a | cosa |
|---|---|---|
| `isola/isola_pianificatore.py` | `0.12.0-condivisa` → **`0.13.0-afk`** | + `AFK_SYSTEM_PROMPT`, `sanitize_afk()`, **`decidi_afk()`** (una sola chiamata) |
| `isola/isola_azioni.py` | `0.10.3` → **`0.11.0`** | + **`start_afk()`**: un obiettivo, un passo, separato dai percorsi di Emi |
| `isola/isola_customtkinter.pyw` | `1.4.2` → **`1.5.0`** | `_iniziativa()` riscritto · + `_ultime_battute()`, `_testo_attivita_condivisa()` · **rimossi i due rifiuti automatici** per attività condivisa |
| `isola/isola_controllore.py` | `0.8.4` → **`0.9.0`** | + `ORIGINE_AFK`, **`registra_decisione_afk()`** · `contesto_assenza()` ricorda le decisioni |
| `isola/isola_conversazione.py` | `0.5.1` → **`0.5.2`** | `storia()`: la decisione AFK non entra nella cronologia |
| `isola/isola_memoria.py` | `0.2.4` → **`0.2.5`** | `rigenera_proiezione()`: stesso filtro |
| `isola/isola_finestra_qt_modificato.py` | `0.8.1` → **`0.9.0`** | `_aggiorna_azione()`: ramo AFK compatto (dove necessario) |
| `tools/test_afk.py` | — | **nuovo, 49 verifiche** |
| `test_p6 · test_condivisa` | asserzioni | **aggiornate dove il flusso vecchio è superato** (vedi §5) |
| altri test (`h24, p5, separazione, memvisiva, ricordi, problemi`) | asserzioni | solo allineamento versioni |

**Non toccati:** `isola_llm.py 0.1.2` (worker e priorità), `isola_cognitive_engine.py 0.7.2` (Pensieri, spunti), `isola_pensiero.pyw`, gestione posizioni, sospensione/riprresa di Emi, `webui.db`, archivi `.jsonl`, vecchi ricordi visivi, UI (tranne il ramo AFK del TAB).

---

## 2. Funzioni

**Riutilizzate senza modifiche:** `leggi_attivita_condivisa()` (ora **contesto**, non divieto) · `contesto_iniziativa_autonoma()` (spunti) · `contesto_assenza()` e `_voce_assenza()` (recupero al ritorno) · `leggi_presenza()` · `_step_from_plan()` (validazione del passo) · `_ask_json()` e `fascia_giornata()` · `_attivita_condivisa()` (lettore) · `start_generated`/`start_staged`/`append_phase`/`plan_action`/`plan_next_phase` per le richieste di Emi.

**Aggiunte:** `AFK_SYSTEM_PROMPT` · `sanitize_afk()` · `IsolaPlanner.decidi_afk()` · `IsolaActionEngine.start_afk()` · `CicloPonte._ultime_battute()` · `CicloPonte._testo_attivita_condivisa()` · `ORIGINE_AFK` · `Controllore.registra_decisione_afk()` · ramo AFK in `_aggiorna_azione()`.

**Modificate:** `_iniziativa()` (shell, riscritto) · `contesto_assenza()` (controllore, + fonte AFK) · `storia()` (conversazione, +1 filtro) · `rigenera_proiezione()` (memoria, +1 filtro) · `_aggiorna_azione()` (Qt, ramo aggiunto).

**Dimesse (solo nel flusso AFK):**
- `plan_action(origine="iniziativa")` — **non più chiamato** da `_iniziativa()` (resta `plan_action` per le richieste di Emi, invariato);
- i **due rifiuti automatici** per attività condivisa aperta in `richiedi_iniziativa()` e `_iniziativa()` — il residuo è ora **contesto** per Gemma, non un divieto;
- il messaggio di ripiego *«Ho tempo libero e nessuno mi ha chiesto niente…»*.

**Non eliminate** (verificate prima di toglierle): `leggi_attivita_condivisa`, `chiudi_attivita_condivisa`, `dichiara_conclusione`, `_chiudi_attivita_condivisa`, `contesto_assenza`, `start_generated`, `start_staged`, `plan_next_phase`, `append_phase`, `judge_reply`.

---

## 3. Nuovo flusso effettivo

```
Emi inattiva (300 s di riposo, come prima)
  └─ richiedi_iniziativa()          invariata: chat attiva? episodio? planner occupato? chiuso?
       └─ _iniziativa()  [thread, UNA chiamata]
            1. leggi_presenza()                     → posizione di Isola
            2. _ultime_battute()                    → ultime battute REALI da conversazione.storia()
            3. _attivita_condivisa()                → residuo persistente (se c'è)
            4. contesto_iniziativa_autonoma()       → memorie, desideri, intuizioni, ricordi
            5. pianificatore.decidi_afk(...)        → UNA richiesta a Gemma
                 input: conversation + attivita_condivisa + ORARIO/fascia + spunto
                 output: {decisione, attivita, frase, azione}   ← frase formulata da Gemma
            6. se Emi ha scritto nel frattempo      → ESCE: nessun avvio, nessuna registrazione
            7. controllore.registra_decisione_afk()→ SQLite, origine "decisione_afk"
            8. se azione=false o attivita vuota     → ESCE: nessun episodio vuoto
            9. azioni.start_afk(obiettivo, frase, condivisa)  → 1 episodio AFK, 1 passo
      TAB AZIONI: _aggiorna_azione() mostra decisione + attività + frase + stato (sostituisce)
      Chat: NESSUN messaggio (l'attività resta nel TAB, come per le iniziative di Isola)
```

**Le due situazioni**, senza categorie rigide: `condivisa` (dalle battute risulta che facevate qualcosa insieme → Gemma prosegue il residuo, non apre attività estranie, non la dà per conclusa) e `tempo_libero` (conversazione → scelta libera, **anche nessuna attività**).

---

## 4. Test eseguiti e risultati

### 4.1 Automatici (eseguiti qui, stub, **nessun LM Studio**)

| suite | esito |
|---|---|
| **`tools/test_afk.py` (NUOVA)** | **49 OK, 0 FAIL** |
| `tools/test_problemi.py` | **35 OK, 0 FAIL** |
| `tools/test_condivisa.py` | **111 OK, 0 FAIL** |
| `tools/test_memvisiva.py` | **44 OK, 0 FAIL** |
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| **totale suite** | **565 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `py_compile` dei 7 file toccati | **OK** |

**I 9 casi richiesti (tutti eseguiti):**

| # | caso | esito |
|---|---|---|
| 1 | **leggono insieme → AFK continua la lettura** | **OK** — `start_afk(condivisa=True)`, obiettivo sul capitolo, battute e residuo nel prompt (2a, 2a2, 2a3) |
| 2 | **conversano → tempo libero, Isola sceglie** | **OK** — `start_afk(condivisa=False)` con l'attività scelta (2b) |
| 3 | **residuo persistente: Gemma lo valuta, nessun blocco automatico** | **OK** — la porta si apre, il residuo arriva come contesto, `plan_action` non è usato (3a, 3b, 3c) |
| 4 | **Emi torna mentre Gemma elabora → nessun avvio** | **OK** — zero `start_afk`, **e zero registrazioni** (4a, 4b) |
| 5 | **Emi torna con attività in corso → sospensione** | **OK** — porta unica chiusa con chat attiva (5a); gate di interruzione invariato (5b) |
| 6 | **Emi richiede un'azione → comportamento invariato** | **OK** — `plan_action`, `plan_next_phase`, `append_phase`, `start_generated`, `start_staged` intatti (4h, 4i) + suite `condivisa`/`problemi` verdi |
| 7 | **decide di non fare nulla → nessun episodio vuoto** | **OK** — nessun `start_afk`, flag rilasciati, errore zero (7a); la decisione resta registrata (7b) |
| 8 | **decisione in SQLite, non come battuta** | **OK** — origine `decisione_afk`, con decisione/attività/frase/ts (6a-6c); `storia()` e `rigenera_proiezione()` la escludono (6d-6g); `messaggi()` intatto (6f) |
| 9 | **TAB AZIONI** | **OK (statico)** — decisione, attività, frase, stato; firma + `_svuota` (nessun accumulo); ramo separato con `return` (7a-7c) |

Più: contesto AFK completo in una sola chiamata (1a-1e), frase non template (1f-1g), `contesto_assenza` che ricorda la decisione al ritorno (6h), validazioni di `start_afk` identiche al motore (4f, 4g), invarianze (4j-4p).

### 4.2 Prove pratiche con LM Studio — **NON ESEGUITE**

- **Non provato**: che Gemma produca `decisione`/`attivita`/`frase` corretti nel mondo reale (qualità della frase, distinzione condivisa/tempo libero con battute vere).
- **Non provato**: l'AFK a finestra accesa (avvio, sospensione al ritorno di Emi, rendering del TAB).
- Restano aperte **tutte** le prove pratiche di `ANALISI` sez. 4.

---

## 5. Aggiornamenti ai test (flusso superato, non regressioni nascoste)

Due suite contenevano asserzioni del **flusso precedente**, ora superato; sono state **riscritte**, non cancellate:

- **`test_p6` sez. 6**: *«plan_action chiamato una volta · origine='iniziativa'»* → *«UNA decidiAFK, zero plan_action»* + verifica dei quattro contesti passati insieme; sez. 7: *«un solo plan_action»* → *«una decidi_afk, zero plan_action»*, e la gestione dell'assenza ora è `if not esito:` / `if not avviata:`.
- **`test_condivisa`**: *«con attività condivisa la porta RIFIUTA»* → *«la porta NON rifiuta più: la valuta Gemma»*; *«H24 ripresa: plan_action richiamato»* → *«decisiAFK, zero plan_action»*; *«H24 resta BLOCCATA»* → *«il residuo non blocca»*.

Nessun'altra asserzione è stata toccata: `test_p5` (T3b/T3c), `test_separazione`, `test_h24`, `test_ricordi`, `test_memvisiva`, `test_problemi` sono verdi **senza modifiche di logica**.

---

## 6. Criticità ancora aperte

1. **Nessuna prova con LM Studio**: il cuore del flusso (la qualità della `frase`, la distinzione condivisa/tempo libero su battute vere) **non è verificato in esecuzione**. Qui c'è la logica, non il modello.
2. **`decidi_afk` su una cronologia corta**: se la chat è vuota (primo avvio, memoria cancellata) Gemma decide senza battute: il contesto resta orario + spunti + residuo. Comportamento sicuro (`None` → nessun avvio), ma la qualità è ignota.
3. **Una decisione che non avvia nulla non lascia traccia nel TAB** (solo in memoria): se `azione=false` il pannello mostra l'ultima attività o «nessuna azione». Da decidere se è sufficiente.
4. **Il residuo condiviso non viene chiuso dal flusso AFK**: se Gemma sceglie `tempo_libero` mentre un'attività condivisa è aperta, questa **resta aperta** (come richiesto: non si dà per conclusa). Può restare così a lungo: la chiusura resta solo la dichiarazione esplicita di Emi. Da osservare in provini.
5. **`contesto_assenza()` fa una query in più** (stessa finestra, costo trascurabile): con `Memoria` reale è un `SELECT` su indici già usati; con fakes che restituiscono lo stesso set di righe le voci AFK possono duplicarsi — **diluite per etichetta**, ma non testate su un fake di quel tipo.
6. **Ramo AFK nel TAB**: se il Controllore non ha ancora `afk` (shell non collegata, finestra aperta prima di qualsiasi decisione) il pannello resta su quello normale — nessun errore, nessun blocco.
7. **`test_p6` 9b resta aleatoria** (random indipendente): in questa sessione **47/0**; nota già documentata, **non la dichiaro stabile**.
8. `ANALISI_riutilizzo_cervello.txt` non aggiornato (tabella versioni arretrata).

---

## 7. Stato

**Nuovo flusso AFK implementato e testato: 7 file, `decidi_afk()` unico passaggio,
`start_afk()` separato, decisione in SQLite con origine propria, TAB compatto,
nessuna seconda risposta in chat. `test_afk` 49/49, regressione 565/565,
`test_pannelli` invariato.**

**Non eseguito e quindi non dichiarato verificato:** il comportamento reale con
LM Studio e la prova a finestra accesa.
