# VERIFICA — H24 Fase 2: PARTE A (verdetto) + PASSO 4 (iniziative e rumori)

**Data:** 16-12-2026 · **Parte A completata · Passo 4 di 5 completato**
**Test: 93/93** (45 regressione passi 1/2/2b/3 · 26 Parte A · 22 Passo 4)
`tsc` ✅ · `build` ✅ · **Fermo qui: passo 5 non iniziato.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

# PARTE A — il verdetto «riprendi» non bastava più con `chat_attiva`

## A.1 Il difetto

`_applica_esito_ripresa()` controllava **solo** `cognizione.chat_attiva`. Ma
quello si spegne a **8 s** (`ATTESA_RIPOSO_MS`) anche fra due messaggi
consecutivi: con Emi che scrive ogni 10 s, la valutazione partiva a 61 s di
silenzio, Emi ricominciava, `chat_attiva` si spegneva 8 s dopo — e **l'attività
riattivava a metà conversazione**.

## A.2 Correzione

```python
silenzio = time.monotonic() - self._ultimo_messaggio
if self.cognizione.chat_attiva or silenzio < ATTESA_RIPRESA_S:
    LOGGER.info("ripresa rimandata: silenzio di %.0f s (servono %.0f)", …)
    return                                  # RESTA SOSPESO
self._libera_sospensione()
```

- **Stessa soglia dell'attivazione** (60 s) sia per aprire che per confermare:
  il verdetto deve trovare **60 secondi consecutivi** dall'ultimo messaggio.
- **Nessuna nuova valutazione prima dei 60 s**: il gate c'è già in
  `_valuta_ripresa_autonoma()` (`time.monotonic() - _ultimo_messaggio <
  ATTESA_RIPRESA_S → return`) — verificato che è invariato, quindi **nessun
  ciclo a vuoto**, solo una nuova richiesta quando la soglia è di nuovo
  raggiunta.
- **`abbandona` resta IMMEDIATO** (C-4): il ramo non è stato toccato, si
  applica anche con silenzio corto.

## A.3 Test Parte A ✅ (26)

- **A1** — la valutazione parte a 61 s, poi **Emi scrive durante la
  valutazione** (`chat_attiva` già spenta, silenzio ≈ 0) → `_sospeso` **RESTA
  True**, latch intatto, `_ripresa_in_corso` azzerato, nessun annullamento,
  pianificatore rilasciato
- **A2** — subito dopo: **nessun secondo giro** · a **59 s**: ancora nessun ·
  a **61 s**: secondo giro, e questa volta la sospensione si scioglie
- **A3** — `chat_attiva` ancora vera al verdetto con **120 s** di silenzio →
  resta sospeso (ramo OR)
- **A4** — `abbandona` con **5 s** di silenzio → **annullato subito**, `ANNULLATO`
- **A5** — default `riprendi` invariato su `None` ed esito invalido
- **A6** — invarianze: soglia nel verdetto, `chat_attiva` ancora presente,
  gate di attivazione intatto, gate/saluto/resoconti/H24, `py_compile` 24 file

*Nota sui test:* i primi 8 tentativi sono falliti perché provavo il verdetto con
silenzio < 60 s — **ma a 61 s non ci arriva nemmeno** (è il gate giusto). Ho
riscritto lo scenario sul caso reale: *Emi scrive **durante** la valutazione*.

---

# PARTE B — Passo 4: nessuna attività autonoma durante la conversazione

## B.1 Analisi dei percorsi (prima di toccare nulla)

| percorso | che cosa fa | rischio reale |
|---|---|---|
| `Controllore._iniziativa_autonoma()` → `CicloPonte.richiedi_iniziativa()` | iniziativa H24 | **corsa**: il `tick` controlla `chat_attiva` *prima*, poi 300 s, poi il thread — un messaggio in mezzo apre la porta |
| `CicloPonte._iniziativa()` → `plan_action` → `start_generated` | stesso flusso, ma dopo **decine di secondi** di pianificazione | **corsa lunga**: il messaggio arriva *duranter* `plan_action` |
| `CicloPonte._pianifica_rumore()` → `plan_action` → `start_generated` | rumore → ricongiungimento | **corsa**: lo stimolo viene preso quando le stanze sono diverse, ma alla risposta del pianificatore possono essere **tornate uguali** |
| `CicloPonte._valuta()` → `_applica_esito()` | messaggi di Emi dal ponte, `requester="emi"` | **nessuno** — è il percorso di Emi, fuori da R-P5 |

**Sul sistema dei rumori la conclusione è diversa da quanto mi aspettassi, e la
scrivo perché sia controllabile:**

1. `percezione_sonora()` torna stringa **solo se `stato == DIVERSE`**
   (`isola_posizioni.py:223`). Quindi **durante una conversazione nella stessa
   stanza il rumore non può partire: è strutturalmente inerte.**
2. Mettere `emi_attivo()` sul rumore lo **ritarderebbe di fino a 60 s** nel caso
   in cui i due si separino subito dopo un messaggio — e quello è esattamente
   il **ricongiungimento**, che il vincolo vieta di modificare.
3. **Il buco vero** non è «quando partire» ma «se partire ancora»: lo stimolo
   può essere diventato obsoleto fra l'invio e la risposta del pianificatore.

**Intervento scelto: rivalidare lo stimolo, non temporizzarlo.** Prima di
`start_generated` si richiama `percezione_sonora()`: se le posizioni sono tornate
uguali il rumore non c'è più e non si parte. **Nessuna soglia, nessun ritardo,
ricongiungimento invariato.**

## B.2 Cosa è cambiato

**`isola_controllore.py` — `0.6.0 → 0.6.1`**

| dove | cosa |
|---|---|
| `_applica_esito_ripresa()` | Parte A (soglia 60 s nel verdetto) |
| **nuova** `emi_attivo()` | **punto unico**: `chat_attiva` **oppure** silenzio < `ATTESA_RIPRESA_S` (60 s, **non** 8 s) |

**`isola_customtkinter.pyw` — `1.3.1 → 1.3.2`**

| dove | cosa |
|---|---|
| **nuova** `CicloPonte._emi_attivo()` | delega a `Controllore.emi_attivo()` — **la soglia sta in un solo posto**; fallback sul segnale locale senza Controllore, e in dubbio nessun blocco |
| `richiedi_iniziativa()` | rifiuta se `emi_attivo()` — è la **porta unica** delle iniziative (docstring: «Unica porta dell'iniziativa autonoma»), quindi il controllo non è duplicato altrove |
| `_iniziativa()` | **secondo controllo dopo `plan_action`**, prima di `start_generated`, con `finally` che libera i flag |
| `_pianifica_rumore()` | **rivalidazione dello stimolo** prima di `start_generated` |

**In condizioni normali non cambia nulla:** `_iniziativa_autonoma()` esige già
`INIZIATIVA_RIPOSO_S = 300 s` di silenzio, che implica `emi_attivo() == False`.
I due guard chiudono **solo** le corse.

## B.3 Test Passo 4 ✅ (22)

- **P4.1 `emi_attivo()` (5)** — `chat_attiva` vera → attivo · **10 s → attivo
  (60 s, non 8 s)** · 59 s → attivo · 61 s → non attivo · costante 60 s
- **P4.2 porta unica (4)** — Emi attivo → `richiedi_iniziativa` **rifiuta**
  senza thread né flag · non attivo → la richiesta parte col thread
- **P4.3 corsa lunga (3)** — `plan_action` fa diventare Emi attivo →
  **nessun `start_generated`**, flag rilasciati dal `finally`
- **P4.4 rumore (2)** — stimolo ancora presente → **avvio consentito
  (ricongiungimento intatto)** · stimolo sparito → **nessun avvio**
- **P4.5 R-P5 (3)** — `_emi_attivo()` usato in **esattamente 2 punti**
  (iniziative + rumore) · percorso Emi (`_valuta`/`_applica_esito`) **senza** il
  guard · `requester="emi"` invariato
- **P4.6 invarianze (5)** — versioni `0.6.1`/`1.3.2` · `emi_attivo` dichiarato ·
  **nessun `emi_attivo` in `_percezione_e_movimento`** (conferma che il
  ricongiungimento non è temporizzato) · gate/saluto/resoconti/H24/Fase 1 ·
  `py_compile` 24 file

## B.4 Regressione ✅ (45) — passi 1, 2, 2b, 3

- **Passo 1 (13)** — sanitize, prompt proprio, argomenti, budget/lock, `None`
  sui tre modi di fallire, divieto ID/dialoghi, metodi precedenti, banner
- **Passo 2 (9)** — sospeso al messaggio, `_sospeso_da` invariato, R-P5,
  terminato, 5 tick fermi, stato intatto, decisioni progressive libere,
  **compensazione 60 s**, episodio di Emi completa e parla
- **Passo 2b (4)** — invio bloccato col lock → poi prosegue, lock in 3 punti,
  **500 tick dopo l'arrivo con nessun begin**
- **Passo 3 (14)** — gate 60 s, prenotazione/rilascio, `finally`, `riprendi`,
  `abbandona`, `None`, invalido, eccezione, pianificatore assente, R-P5,
  nessun secondo thread
- **Invarianze (5)** — versioni `0.11.4` / `0.6.1` / `1.3.2`, funzioni intatte,
  `py_compile`

**Totale: 45 + 26 + 22 = 93/93.** `tsc` ✅ · `npm run build` ✅ (1.746 kB) ·
27 sorgenti.

## B.5 Limiti residui

1. **Residuo della Parte A (concorrenza)** — un passo già dentro
   `complete_current_step()` si concligue: non interrompibile senza toccare il
   motore.
2. **`ATTESA_RIPRESA_S = 60 s`** resta un valore iniziale, non misurato.
3. **Rumore:** la rivalidazione copre il caso «tornati insieme». Il caso
   «ancora separati ma Emi ha scritto 10 s fa» **non** viene bloccato: è il
   ricongiungimento, e va così. Se un giorno volete bloccarlo anche lì, basta
   una riga (`self._emi_attivo()` in `_pianifica_rumore`) — **ma cambia il
   comportamento del ricongiungimento**, quindi lo decido solo con voi.
4. **Passo 5 non toccato** — `contesto_assenza` non esiste: Isola non racconta
   ancora ciò che ha fatto durante l'assenza.

## B.6 File modificati in questo giro

| file | versione |
|---|---|
| `isola_controllore.py` | `0.6.0 → 0.6.1` |
| `isola_customtkinter.pyw` | `1.3.1 → 1.3.2` |

**Non toccati:** `isola_pianificatore.py`, motore azioni, `isola_posizioni.py`,
UI Qt, prompt esterni, Fase 1, Fase 3, memoria, resoconti, TAB Azioni,
`isola_conversazione.py`.

## B.7 In attesa

**Passo 5 — contesto dell'assenza**: `contesto_assenza()` + `da_ts` in
`Memoria.messaggi()` + il blocco in `system_prompt()`, perché Isola possa
raccontare spontaneamente (e solo se lo ritiene) ciò che ha fatto mentre Emi
era assente.

**Mi fermo qui.** In attesa della vostra verifica per il passo 5.
