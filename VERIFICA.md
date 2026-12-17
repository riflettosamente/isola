# VERIFICA — Tre problemi dei test reali: MemoryVision, goal_mismatch, doppia risposta

**Data:** 16-12-2026 · **3 file sorgente modificati · suite nuova `test_problemi` 35/35 · totale 515 verifiche, 0 FAIL (più i 13 FAIL preesistenti di `test_pannelli`).**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Problema 1 — MemoryVision: osservazione ancora poetica

### 1.1 Percorso che ha prodotto il file

| percorso | esito | verifica |
|---|---|---|
| **`check_visual_memories()`** → `_analyze_image_in_background()` (`isola_strumento_memoria_visiva.py:428` → `:263`) | produce **solo** `TITOLO/OSSERVAZIONE/IMPRESSIONE/EMOZIONE` (`normalizza_analisi` `:175` + `formatta_nota` `:92`) | **non è quel percorso**: qui `DESCRIZIONE:` non può comparire |
| **`save_visual_note()`** (`:305`) → `content` (`:345-356`) → scrittura (`:357`) | **unico** produttore di `DESCRIZIONE:` (`content += f"{SEZ_DESCRIZIONE} {description}\n"`) | **È QUESTO** |
| **`identify_image()`** (`isola_strumento_visione_web.py:492`) | sola lettura/osservazione, **nessuna scrittura** | escluso |
| **download web** (`isola_strumento_visione_web.py:1163`) | scrive `--- MEMORIA VISIVA AUTONOMA (Isola) ---` | escluso (contenuto diverso) |
| **`owui_tool_memoria_visiva.py`** (vecchia tool, stesso formato vecchio) | **non registrata** in nessuna parte | percorso morto |

**Perché il testo era poetico e misto**: lo schema registrato per Gemma
(`isola_customtkinter.pyw`, blocco `save_visual_note`) **non conteneva
`impressione`** e descriveva `description` come *«Il testo completo della
descrizione: cosa si vede, **cosa si prova**»* → il modello non aveva dove
separare e la funzione, con `impressione=""`, cadeva **sempre** nel ramo vecchio
(`:348-356`). Non era un difetto di `normalizza_analisi()`/`formatta_nota()`:
**non erano state chiamate.**

### 1.2 Correzione (`isola_customtkinter.pyw` `1.4.1 → 1.4.2`)

Blocco `save_visual_note` dello schema:

- **+ parametro `impressione`** (`type: string`, *«IMPRESSIONE DI ISOLA:
  atmosfera, sensazioni, associazioni personali, significati evocativi. La tua
  voce poetica va SOLO qui, mai dentro l'osservazione (facoltativo).»*);
- **`description` riscritta**: *«OSSERVAZIONE: solo ciò che si vede nei pixel —
  persone, animali, oggetti, posizioni, posture, abiti, colori, scritte, numeri,
  dettagli piccoli; segnala ciò che è incerto. Nessuna interpretazione, nessuna
  poesia, nessun riferimento personale.»*;
- **tool description** che annuncia le due sezioni.

Nessun cambi a `_PROMPT_ANALISI`, alla logica del tool, ai vecchi ricordi.
**Compatibilità conservata**: senza `impressione` la funzione scrive ancora il
formato precedente (test 1l) e i vecchi `.txt` restano leggibili e non
riscritti (test 1m).

---

## 2. Problema 2 — Pianificatore/Controllore: azione rifiutata (`goal_mismatch`)

### 2.1 Ciclo ricostruito

1. **Richiesta annullata**: *«Chat in arrivo: annullate N richieste cognitive»*
   viene da `isola_llm.esegui()` — quando arriva un messaggio di chat tutte le
   richieste cognitive in coda o in corso (`annulla_cognitivi = priorita ==
   PRIORITA_CHAT`) vengono marcate. È **priorità della chat, per disegno**:
   non l'ho toccata (test 2g).
2. **Perché `goal_mismatch`**: `_phase_matches_goal()`
   (`isola_azioni.py`) richiedeva un'**intersezione esatta dei token**, e
   `_phase_tokens()` **non fa stemming**: «osservazione» e «osservare»,
   «immagini» e «immagine», sono token **diversi** → una fase che *riformulava*
   il compito veniva letta come estranea.
3. **Effetto del rifiuto**: `_applica_decisioni_progressive()`
   (`isola_controllore.py:1412`) su `goal_mismatch` → `cancel()` → **l'attività
   viene abbandonata** (né completata né ritentata) con avviso in chat.
   Nel caso testato **la prima fase — l'osservazione — era già stata eseguita**:
   il rifiuto ha colpito la **fase successiva**, lasciando l'attività incompleta.
4. **Il rifiuto non impedisce l'osservazione già avviata**, ma impedisce di
   continuarla e la chiude come «incompleta».

### 2.2 Correzione (`isola_azioni.py` `0.10.2 → 0.10.3`)

In `_phase_matches_goal()`, dopo il confronto esatto: **confronto dei prefissi
di 4 caratteri**. La riformulazione morfologica passa; una fase davvero estranea
non ha nessun prefisso in comune e resta rifiutata. `_phase_similarity()`
(quindi `repeated_phase`) **invariata** (test 2h). Nessun classificatore, nessun
nuovo controllo: stesso metodo, una tolleranza in più.

### 2.3 Interruzione di Emi preservata

La priorità della chat e l'annullamento delle richieste cognitive sono **invariati**
(`isola_llm.py` non toccato): Emi può ancora interrompere un'attività e riprendere
la conversazione (test 2g).

---

## 3. Problema 3 — Chat/Tab Azioni: doppia risposta

### 3.1 Due emisioni, **una** esecuzione

L'azione viene eseguita **una volta sola** (il motore). Le risposte in chat erano
**due, su due percorsi distinti**:

| # | percorso | momento |
|---|---|---|
| 1 | `_inoltra()` → `self._chat(testo, contesto_decisione=…)` (`isola_controllore.py:2997`) | risposta immediata all'avvio |
| 2 | `_avanza_azioni()` → `parla = self._parla_in_chat(episodio)` (`:1691`) → `_voce_isola(…)` | a ogni `STEP_COMPLETED` e a `EPISODE_COMPLETED`, cioè quando il TAB AZIONI avanza/termina |

`_parla_in_chat()` restituisce `True` per `requester="emi"`, quindi **ogni**
avanzamento e il completamento producevano un secondo messaggio sulla stessa
richiesta.

### 3.2 Correzione (`isola_controllore.py` `0.8.3 → 0.8.4`)

- `__init__`: **`self._risposte_chat: set[str]`** — episodi per cui la chat ha
  **già** risposto all'avvio.
- **`_risposte()`** — accessor **lazy**: crea il campo al primo uso. Serve perché
  le sottoclassi di test costruiscono `Controllore` senza `__init__` (l'ho scoperto
  facendo fallire `test_h24` e `test_p5`: `AttributeError: 'T' object has no
  attribute '_risposte_chat'` — **regressione trovata e corretta**).
- **`_inoltra()`**, ramo azione riuscita: `self._risposte().add(event.episode_id)`.
- **`_avanza_azioni()`**: se l'episodio è già in `_risposte_chat`, gli echi di
  **`STEP_COMPLETED` e `EPISODE_COMPLETED` non vengono inviati in chat** (restano
  nel log e nel TAB AZIONE). **`WAITING_EMI` resta parlato**: è una *domanda*,
  non un secondo eco.
- **`_salva_resoconto()`**: `discard(id)` — la memoria si svuota **in un solo
  punto**, all'episodio terminale.

**TAB AZIONI non toccato** (legge ancora `current_view()` del motore: stato,
avanzamento, esito). Chat, Pensieri, Memoria, H24, `requester="isola"` invariati
(test 3g).

---

## 4. Test eseguiti

### 4.1 Automatici (tutti eseguiti qui, con stub, nessun LM Studio)

| suite | esito |
|---|---|
| **`tools/test_problemi.py` (NUOVA)** | **35 OK, 0 FAIL** |
| `tools/test_memvisiva.py` | **44 OK, 0 FAIL** |
| `tools/test_condivisa.py` | **110 OK, 0 FAIL** |
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| **totale suite** | **515 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `py_compile` dei 4 file toccati | **OK** |

**`test_problemi.py` — cosa copre:**

- **Problema 1 (14):** schema con `impressione` · `description` = solo pixel e
  senza «cosa si prova» · tool description con le due sezioni · **schema dei
  parametri == parametri della funzione** (l'invarianza che avrebbe intercettato
  il bug) · `identify_image` non scrive `.txt` · unico scrittore di
  `DESCRIZIONE:` · percorso di acquisizione con `normalizza`+`formatta` ·
  acquisizione automatica in formato a due sezioni · nessun `DESCRIZIONE` ·
  `save_visual_note` con/senza `impressione` · vecchio ricordo leggibile,
  non riscritto, non rianalizzato.
- **Problema 2 (8):** fase estranea **rifiutata** · riformulazione
  morfologica **accettata** · desinenze diverse **accettate** · fase senza
  alcun legame (nemmeno morfologico) **rifiutata** · `append_phase` integrato
  accetta la riformulata · e rifiuta la estranea con `goal_mismatch` · chat che
  annulla le cognitive **invariata** · `repeated_phase` invariato.
- **Problema 3 (8):** all'avvio **una** risposta e episodio registrato · tipo
  `azione` · eco `STEP/EPISODE_COMPLETED` silenziato se già risposto ·
  `WAITING_EMI` **non** silenziato · TAB AZIONI intatto · memoria svuotata a
  episodio terminale · `requester="isola"` ancora silenzioso · un solo percorso
  di eco (`_voce_isola`).
- **Invarianze (5):** versioni · moduli vietati invariati · worker e priorità
  intatti · `webui.db`/archivi intatti · nessun sistema nuovo · `py_compile`.

**Regressione**: le 8 suite esistenti sono state rieseguite dopo le modifiche
(con `test_pannelli` invariato). Durante il lavoro ho **rotto e poi corretto**
`test_h24` e `test_p5` (accesso diretto a `_risposte_chat` senza `__init__`):
corretto con l'accessor lazy, entrambe tornate verdi.

### 4.2 Prove pratiche con LM Studio — **NON ESEGUITE**

- **Non rifatto**: il test con immagine reale per verificare che Gemma ora usi
  `impressione` e scriva `OSSERVAZIONE`/`IMPRESSIONE DI ISOLA`.
- **Non rifatto**: il test «osserva CQ10PWPBFPMPC56279GPTW2DF0.jfif» per
  verificare in esecuzione che la seconda fase venga accettata.
- **Non rifatto**: la prova di doppia risposta in chat con la finestra reale.
- Restano aperte **tutte** le prove pratiche di `ANALISI` sez. 4.

---

## 5. Problemi residui

1. **Effetto dello schema su Gemma non verificato in esecuzione**: la correzione
   è nello schema (test statici + dinamici sul tool), ma bisogna vedere se il
   modello riempie davvero `impressione` e tiene l'osservazione sui pixel.
2. **`_phase_matches_goal` copre solo il disallineamento morfologico**: una fase
   che riformula con parole **completamente diverse** viene ancora rifiutata e
   l'attività viene **abbandonata** (`cancel()`), non ritentata. È la scelta
   conservativa di progetto; se in provini succede, la scelta da discutere è se
   riproporre la fase invece di annullare.
3. **Un'attività la cui chat ha già risposto non annuncia più il completamento**:
   il risultato è nel TAB AZIONE; se Emi vuole saperlo in chat deve chiedere.
   `WAITING_EMI` invece continua a parlare (le domande non sono eco).
4. **`_risposte_chat`** cresce con gli episodi e si svuota solo in
   `_salva_resoconto`: se un episodio non arriva mai a uno stato terminale per
   quel percorso, l'id resta in memoria (una stringa per episodio, limitato alla
   sessione).
5. **`test_p6` 9b resta aleatoria** (random indipendente): in questa sessione
   **47/0**, ma l'asserzione è nota per fallire anche sul repository di
   partenza — **non la dichiaro stabile**.
6. `ANALISI_riutilizzo_cervello.txt` non aggiornato (tabella versioni arretrata).

---

## 6. Vincoli rispettati

- ✅ corrette le **cause nei sorgenti**, non solo i prompt (lo schema è ciò che
  il modello riceve, non un prompt di ragionamento)
- ✅ **chat, Pensieri, Memoria, Desideri, Intuizioni** non modificati
- ✅ **nessun nuovo motore cognitivo, classificatore o sistema parallelo** (test 4e)
- ✅ **nessun refactoring**: 3 file, interventi puntuali
- ✅ **vecchi ricordi visivi non modificati né convertiti** (test 1m)
- ✅ **`webui.db` e archivi intatti** (test 4d)
- ✅ **worker `isola_llm.py` e priorità intatti** (test 2g, 4c) — `isola_llm.py 0.1.2` invariato
- ✅ `isola_cognitive_engine.py 0.7.2` e `isola_conversazione.py 0.5.1` invariati

---

## 7. File modificati e versioni

| file | da → a | intervento |
|---|---|---|
| `isola/isola_customtkinter.pyw` | `1.4.1` → **`1.4.2`** | schema `save_visual_note`: + `impressione`, description allineate (problema 1) |
| `isola/isola_azioni.py` | `0.10.2` → **`0.10.3`** | `_phase_matches_goal()`: tolleranza morfologica sui prefissi (problema 2) |
| `isola/isola_controllore.py` | `0.8.3` → **`0.8.4`** | `_risposte_chat` + `_risposte()` lazy + gate in `_avanza_azioni` + add in `_inoltra` + discard in `_salva_resoconto` (problema 3) |
| `tools/test_problemi.py` | — | **nuovo, 35 verifiche** |
| `test_h24 · p5 · p6 · separazione · condivisa · memvisiva` | asserzioni | allineate alle 3 versioni |

---

## 8. Stato

**Tre problemi corretti nei sorgenti: `1.4.2` (schema MemoryVision),
`0.10.3` (goal_mismatch morfologico), `0.8.4` (una sola risposta in chat).
`test_problemi` 35/35, regressione 515/515, `test_pannelli` invariato.**

**Non eseguito e quindi non dichiarato superato:** le **prove pratiche con
LM Studio** dei tre problemi e tutte le prove di `ANALISI` sez. 4.
