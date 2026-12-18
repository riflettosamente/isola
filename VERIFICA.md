# VERIFICA — Controllo delle modifiche dall'ultimo aggiornamento e valutazione

**Data:** 18-12-2026 · **solo analisi e verifica: nessun sorgente modificato in questo giro · nessuna prova runtime con LM Studio.**

> **Archivio.** I report precedenti (analisi TAB Azioni inclusa) sono in
> `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Perimetro del controllo

| cosa | esito |
|---|---|
| Nuovi commit upstream rispetto all'import (`248b2d3`) | **nessuno** — HEAD invariato |
| Fedeltà dell'import: albero del repo vs `isola/` | **identico** per tutti i 22 moduli (`diff -rq`: differiscono solo `VERIFICA.md`, `ROADMAP_ISOLA.md`, `docs/`, `tests/`, che ho mappato nei percorsi del progetto) |
| Storia disponibile | 30 commit, da `a0a06b6` a `248b2d3` |
| Fonti usate per la valutazione | `docs/ROADMAP_ISOLA.md` (registro operativo), `docs/VERIFICA_MENTE_CORPO_CHAT.md`, `VERIFICA_MEMORYVISION_JFIF.md`, `VERIFICA_MEMORYVISION_ROUTING.md`, lettura diretta dei sorgenti, `git log` |

---

## 1. Cosa è cambiato rispetto al mio ultimo report

### 1.1 Migrazione «mente-corpo» (tema dominante, 9 commit)

- **Il Controllore è il decisore; il Pianificatore è solo fallback.** `isola_controllore.py:44` — *«Il normale messaggio di Emi non passa più da `plan_action()` prima della…»*; `:55` — *«Le richieste di Emi usano una sola `plan_action()` e `start_generated()`»*; `isola_pianificatore.py:10` — *«…del CicloPonte non intercettati dal Controllore»*. Coerente con la ROADMAP §3: *«Nel runtime Qt il Pianificatore non è il decisore di Isola»*.
- **Le decisioni AFK/H24 sono uscite dalla shell.** Non esistono più `def richiedi_iniziativa`, `def decidi_afk`, `def _iniziativa` **nessuna** in `isola_customtkinter.pyw` (0 def). Nuove porte nel Controllore: `_avvia_turno_iniziativa()` (`:1843`), `decidi_iniziativa_autonoma()` (`:1993`), `_iniziativa_autonoma()` (`:2936`). La decisione avviene **nel turno cognitivo interno di `Conversazione`** (ora locale, fascia, posizione, contesto), come da ROADMAP §1.
- **Le fasi progressive non passano più dal Pianificatore.** `plan_next_phase()` **non è più chiamato** (solo 2 occorrenze, entrambe in commenti: `isola_controllore.py:25`, shell `:26`). Al suo posto: **strumento `decidi_prossima_fase`** registrato in shell `:1504` → `controllore.decidi_prossima_fase` (`:3426`). **`_applica_decisioni_progressive` è sparito del tutto** (0 def, 0 chiamate); `_richiedi_decisione_progressiva()` **resta** (`:1462`, chiamato `:1796` e `:2878`).

### 1.2 Due miei rilievi risolti (quelli della mia analisi)

| mio rilievo | correzione trovata | evidenza |
|---|---|---|
| **UI Qt non registrava i movimenti di Emi** → `percezione_sonora()` cadeva sul fallback | la finestra Qt ora chiama `registra_spostamento_emi()` | `isola_finestra_qt_modificato.py:1455-1456` |
| **Percezioni duplicate/obsolete** (un evento riemesso a ogni tick) | **un solo evento pendente**, con lock | `isola_posizioni.py:201` *«un solo movimento reale ancora percepibile»*, `:224-225` `_EVENTI[:] = [evento]` + `_EVENTI_LOCK`, versione `0.5.0` |

### 1.3 Altre modifiche

- **Nuovo modulo** `isola/isola_validazione_piano.py` (`validate_plan`, `sanitize_step`, `sanitize_ripresa`, `sanitize_judgement`) estratto da Pianificatore/Controllore, con test dedicato `tests/test_isola_validazione_piano.py` (unittest).
- **Pulizia legacy**: `1bdf35b` rimuove le decisioni legacy dal Pianificatore · `ebc5439` pulisce il fallback del CicloPonte · `e0deff3` completa la rimozione del vecchio corpo di ripresa · `e79446c` chiarisce i metodi legacy non più usati.
- **Ripresa AFK**: `3cf7651` backoff fra tentativi ravvicinati · `7bf7ec2`/`4e78966`/`19093c0` decisione di ripresa trasferita a Isola e registrata come strumento · `d298e6b` correzione di una decisione AFK non valida · `4e7a399` tool delle decisioni autonome monouso.
- **Turni interni serializzati**: `087c7b8`/`6fbd11f` serializzazione del Ponte e dei turni cognitivi · `fa72128` stato dei turni esposto al runtime · `6b9f248` contesto completo preservato nei turni interni · `fc3794a`/`e26e376` messaggi Ponte non consumati durante i turni autonomi.
- **Escaping**: `248b2d3` (ultimo commit) corregge l'escaping delle istruzioni sulle azioni fisiche in `isola_conversazione.py` (2 righe).
- **Documenti nuovi**: `docs/ROADMAP_ISOLA.md` (registro operativo con legenda che distingue test automatici / verifica statica / LM Studio / PC di Emi), `docs/VERIFICA_MENTE_CORPO_CHAT.md`, `docs/VERIFICA_MEMORYVISION_JFIF.md`, `docs/VERIFICA_MEMORYVISION_ROUTING.md`.
- **Reintegrità**: `isola_finestra_qt.py` è di nuovo presente; `motivo_blocco()` è tornato in `isola_cognizione.py`; restano assenti `run_until_blocked()` e i tre `owui_tool_*` (pulizie confermate).

### 1.4 Cosa è sopravvissuto del mio lavoro (verificato)

| mio intervento | stato |
|---|---|
| doppia risposta in chat (`_risposte_chat`, gate in `_avanza_azioni`) | **presente** (4 occorrenze in `isola_controllore.py`) |
| attività condivisa (`leggi_attivita_condivisa`, `chiudi_attivita_condivisa`, `segna_passaggio_attivita`, `dichiara_conclusione`) | **presente** |
| memoria AFK (`ORIGINE_AFK`, `registra_decisione_afk`) | **presente** |
| `start_afk()` (decisione singola AFK) | **presente** (2 occorrenze in `isola_azioni.py`) |
| rimozioni (`run_until_blocked`, 3 `owui_tool_*`) | **confermate assenti** |

---

## 2. Valutazioni

### 2.1 Punti di forza

1. **La direzione è esattamente quella dell'analisi**: un solo decisore (Controllore + turno cognitivo), Pianificatore ridotto a fallback, decisioni AFK/H24 fuori dalla shell. Riduce i due problemi che avevo segnalato (doppio decisore, chiamate ripetute a Gemma per fase).
2. **I miei due rilievi su movimento e rumore sono stati risolti** (registrazione movimenti dalla Qt, unico evento pendente) — erano i punti che avevo classificati come «collegamento mancante» e «percezioni duplicate».
3. **Modulo di validazione estratto e testato** (`isola_validazione_piano.py` + `tests/`): separazione dei vincoli di piano dal decisore, con test unitari propri.
4. **La ROADMAP adotta la disciplina richiesta**: legenda che distingue test automatici / verifica statica / LM Studio / PC, divieto di segnare «completato» solo perché i test stub sono verdi, regola «aggiornare questo stesso documento» — coerente col metodo che avevo ereditato.
5. **Le pulizie confermate** (nessun ritorno di codice morto) e i miei interventi sopravvissuti senza conflitti.

### 2.2 Criticità e rischi

| # | criticità | evidenza | gravità |
|---|---|---|---|
| C1 | **Documentazione stantia nella shell**: lo changelog `1.5.0`/`1.5.1` (testo mio) descrive `_iniziativa()` + `decidi_afk()`, funzioni **non più presenti** (0 `def` in tutta la shell). Chi legge la testata della shell descrive un flusso che non esiste più. | `isola_customtkinter.pyw` (5 occorrenze di `decidi_afk`/`richiedi_iniziativa`, tutte in commenti) | **alta** (inganna chi legge il codice) |
| C2 | **Le nostre 7 suite su 11 non sono allineate**: 4 crash (`AttributeError: 'CicloPonte' object has no attribute 'richiedi_iniziativa'`), 6 falli su stringhe di versione, 2 falli comportamentali (`test_problemi 3a/3b`, `test_p5 T4c`) | esecuzione di `tools/test_*.py` | **alta** (verifica automatica parzialmente cieca) |
| C3 | **1 test del repo fallito**: `test_isola_validazione_piano.test_refusal_is_normalized_and_category_is_allowlisted` si aspetta `condizioni: ['una','due','tre']`, il codice restituisce `['una','due']` | `tests/test_isola_validazione_piano.py:53` | **media** (difetto del repo importato, non dell'import) |
| C4 | **`public/files/` non sincronizzato**: il registro stampa `isola_strumento_memoria_visiva v0.1.0` mentre il codice è `0.3.0`; i download servono i byte vecchi | `tools/registro.py` legge `public/files/`, l'indice sorgenti legge `isola/` | **media** (preview incoerente) |
| C5 | **4 criticità aperte dichiarate nella ROADMAP** e non risolte: C1 gate di presenza senza via di ritorno, C2 gate non uniforme Qt/Ponte OWUI, A1 posizione iniziale di Isola, C3 risposta a episodio in attesa | `docs/ROADMAP_ISOLA.md` §8 | **alta** (bloccanti dichiarati) |
| C6 | **Nessuna prova con LM Studio o sul PC** su nessuno dei cambi di questa serie | ROADMAP §1-§3: tutte le voci restano in «Da verificare sul PC» | **da dichiarare sempre** |

### 2.3 Stato dei test (distinzione esplicita)

**Automatici (eseguiti qui, stub):**

| gruppo | esito |
|---|---|
| `tools/test_ricordi.py` · `tools/test_diag.py` | **79/0 · 37/0** |
| `tools/test_pannelli.py` | **833 OK, 13 FAIL — identici al repository di partenza** |
| `tools/test_fumetti` · `test_memvisiva` · `test_p5` · `test_problemi` · `test_separazione` | falli su **stringhe di versione** (6) + **2 comportamentali** (`test_problemi 3a/3b` sull'avvio in chat, `test_p5 T4c`) |
| `tools/test_afk` · `test_condivisa` · `test_h24` · `test_p6` | **crash**: `richiedi_iniziativa()` non esiste più in `CicloPonte` |
| `tests/test_isola_validazione_piano.py` (repo) | **11 eseguiti, 1 fallito** (C3) |

**Prove reali con LM Studio / finestra / PC di Emi: NON ESEGUITE in questa sessione**
(e la ROADMAP le dichiara tutte ancora aperte). **Non dichiaro quindi verificato
nessun comportamento reale** dei cambi importati.

---

## 3. Raccomandazioni (nessuna eseguita in questo giro)

1. **Riallineare le 7 suite** ai nuovi API: versioni (controllore `1.5.0`, shell `2.3.0`, azioni `0.12.0`, finestra `1.0.0`, posizioni `0.5.0`, pianificatore `0.15.0`), porta H24 nel Controllore (`_avvia_turno_iniziativa`/`decidi_iniziativa_autonoma`), doppia risposta. È il lavoro che rende di nuovo verde la verifica automatica.
2. **Aggiornare il changelog della shell** (C1): le voci `1.5.0`/`1.5.1` vanno riscritte o spostate in archivio, perché descrivono funzioni rimosse.
3. **Sincronizzare `public/files/`** con `isola/` (C4) — attenzione: una copia indiscriminata creerebbe `public/files/isola_finestra_qt.py`, che `test_pannelli:4225` pretende **assente**; serve una sincronizzazione mirata.
4. **Chiudere il test fallito** del modulo di validazione (C3): decidere se `MAX_CONDIZIONI` debba essere 3 (codice) o 2 (test).
5. **Riprendere le 4 criticità della ROADMAP** (C5), in particolare il gate di presenza senza via di ritorno, che blocca la comunicazione quando le stanze differiscono.

---

## 4. Stato

**Controllo completato: nessun nuovo commit upstream; import fedele al 100% sui 22
moduli; analisi delle modifiche fatta sul codice e sulla ROADMAP; miei due rilievi
su movimento/rumore risolti; miei interventi sopravvissuti senza conflitti.
Nessun sorgente modificato in questo giro.**

**Limiti:** valutazione basata su lettura statica, `git log` e test con stub;
**nessuna prova con LM Studio, finestra reale o PC di Emi** — quindi nessun
comportamento dei cambi importati è dichiarato verificato in esecuzione.
