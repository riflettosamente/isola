# VERIFICA — H24 Fase 2: revisione finale prima dell'implementazione

**Data:** 16-12-2026 · **SOLO ANALISI STATICA — NESSUN FILE MODIFICATO.**
**In attesa dell'approvazione finale: nessuna implementazione avviata.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Correzione fondamentale: sospensione immediata

### 1.1 I due momenti, separati

| momento | cosa | dove |
|---|---|---|
| **SOSPENSIONE** | arriva il messaggio di Emi → `_sospeso = True` | `Controllore.segnala_attivita_chat()` (prima riga di `_inoltra`) |
| **VALUTAZIONE** | silenzio continuo ≥ `ATTESA_RIPRESA_S` → `valuta_ripresa()` | `Controllore.tick()`, ogni 500 ms |

Prima mettevo la sospensione al riposo: **sbagliato**, perché tra un messaggio e
l'altro l'attività sarebbe ripartita. Ora la sospensione è un **latch** che si
alza col messaggio e si abbassa **solo** con il verdetto.

### 1.2 Macchina a stati (solo `Controllore`, nessuno stato nuovo nel motore)

```
_sospeso: bool          attività autonoma sospesa per la conversazione
_ripresa_in_corso: bool un solo verdetto alla volta

Emi scrive (gate aperto) + episodio IN_CORSO requester=="isola"
      → _sospeso = True                       ← SOSPENSIONE IMMEDIATA
Emi scrive ancora (N messaggi consecutivi)
      → _sospeso è già True: nessun cambi      ← RESTA SOSPESA
silenzio ≥ ATTESA_RIPRESA_S, _sospeso, non _ripresa_in_corso
      → thread: prenota_pianificatore → valuta_ripresa()
verdetto "riprendi"  e chat_attiva == False  → _sospeso = False   ← RIPRESA
verdetto "riprendi"  e chat_attiva == True   → RESTA SOSPESO, si rivaluta al prossimo riposo
verdetto "abbandona"                         → azioni.cancel() → ANNULLATO; _sospeso = False
errore / annullato dalla priorità della chat  → default "riprendi"; _ripresa_in_corso = False (finally)
```

**Punto di controllo:** `_avanza_azioni()`, **dopo** il ramo
`IN_ATTESA_DI_DECISIONE` e **prima** di `IN_CORSO`:

```
if self._sospeso: return        # niente begin/complete finché non si decide
```

Il motore **non viene toccato**: episodio resta `IN_CORSO`, `plan` e
`current_index` dov'erano → nessun progresso perduto, nessuna ripetizione.
Più la **compensazione di `_azione_scadenza`** alla ripresa (altrimenti il passo
in corso scatta al primo tick).

### 1.3 Messaggi consecutivi — verificato

`_sospeso` viene **imposto** a ogni messaggio e **cancellato solo dal verdetto**:
tre messaggi a 5 s di distanza lo lasciano `True` per tutto. Non c'è alcun percorso
che lo abbassi in mezzo alla conversazione — l'unico che lo tocca è il ramo
`riprendi`, e quello è vincolato a `chat_attiva == False`.

Il dubbio era: `segnala_riposo_chat()` scatta a **8 s** (`ATTESA_RIPOSO_MS`) fra
due messaggi e spegne `chat_attiva`. Se la ripresa dipendesse da `chat_attiva`,
con messaggi ogni 10 s l'attività riattiverebbe più volte.
**Per questo la ripresa non guarda `chat_attiva`: guarda il silenzio continuo
≥ `ATTESA_RIPRESA_S` (propongo 60 s).** Fino a 60 s di silenzio l'attività
resta sospesa, anche se `chat_attiva` si è già spento a 8 s.

### 1.4 `ATTESA_RIPRESA_S` — una sola costante, da tarare

`60 s` è una proposta, non un numero misurato. Deve essere **maggiore del gap
tipico fra due messaggi di Emi**; più è grande, più l'attività resta ferma dopo
una conversazione. È l'unico parametro nuovo del piano.

## 2. Decisioni recepite

**R-D1 → Opzione A confermata.** `storia()` **non** viene modificata e
`origine="azione"` **non** viene filtrato dalla cronologia. Il contesto del
resoconto spontaneo passa **solo** dal nuovo `contesto_assenza()`. Comportamento
della memoria invariato.

**R-P5 → fuori scope confermato.** La sospensione riguarda **esclusivamente**
`requester != "emi"`. Gli episodi richiesti da Emi mantengono il comportamento
attuale (avanzano durante la conversazione, come oggi). Di conseguenza la
condizione in `segnala_attivita_chat()` è:

```python
if episodio IN_CORSO non terminato and requester != "emi":
    self._sospeso = True
```

## 3. Finestra dei resoconti (limite 5)

### 3.1 Il limite attuale

`contesto_assenza()` era pensato su `memoria.messaggi(origine="azione", limite=5,
recenti=True)`: con un'assenza lunga e **più di 5 episodi**, i più vecchi
verrebbero tagliati **arbitrariamente**.

### 3.2 Soluzione minima proposta

**(a) Un parametro di lettura, non una modifica ai dati.** `Memoria.messaggi()`
accetta già `origine`, `data`, `limite`, `recenti`; la sua `WHERE` è costruita
per clausole (`isola_memoria:378-393`). Basta un parametro in più:

```python
if da_ts:
    clausole.append("ts > ?")
    param.append(da_ts)
```

L'`ORDER BY id DESC` + `LIMIT` + `reverse()` esistente già garantisce **ordine
cronologico** nel risultato. **Nessuna scrittura, nessuna tabella, nessun
resoconto toccato.**

⚠️ **Tocca `isola_memoria.py`** (una riga in un metodo di lettura). Se preferite
non toccarlo nemmeno, esiste la variante (b) senza modifiche: leggere
`limite=60, recenti=True` e filtrare `ts > da_ts` nel Controllore — ma in un'assenza
con più di 60 episodi **perderebbe i più vecchi**, che è esattamente il problema
che state sollevando. **Propongo (a).**

**(b) Tre vincoli sul contenuto, per non superare il contesto:**

| vincolo | valore proposto | effetto |
|---|---|---|
| `RESOCONTI_ASSENZA_N` | 30 | massimo episodi dettagliati (i **più recenti** dell'assenza, riportati in ordine cronologico) |
| `MAX_CHAR_ASSENZA` | 2500 caratteri | tetto sul blocco intero: se si supera, si ferma e si conta il resto |
| taglio per voce | 400 caratteri | un passo narrativo lunghissimo non occupa da solo il blocco |

**Se l'assenza supera i limiti, non si perde in silenzio:** viene aggiunta **una
riga onesta**, es.
`…e altre 7 attività nell'assenza (4 completate, 3 annullate), non elencate.`
Così Isola sa che *qualcosa* c'è stato senza ricevere centinaia di righe, e il
conto resta vero.

**Ordine:** sempre cronologico (l'assenza si racconta dall'inizio alla fine).
**SQLite:** invariato — si legge, non si scrive.

## 4. Verifica del flusso completo

| # | scenario | esito atteso |
|---|---|---|
| **S1** | Emi torna mentre Isola sta eseguendo un passo | `_sospeso=True` **al messaggio**: `begin`/`complete` non partono più, il passo resta dov'era; alla ripresa `_azione_scadenza` è compensato → **nessun passo che scatta, nessuno ripetuto** |
| **S2** | Emi invia più messaggi | `_sospeso` già `True` → nessun cambi; **nessuna riattivazione intermedia** (basta `ATTESA_RIPRESA_S`) |
| **S3** | Emi torna proprio mentre parte un'iniziativa | ⚠️ corsa fra `tick` (controllo `chat_attiva`) e `_inoltra`. **Chiusa con due controlli:** in `CicloPonte.richiedi_iniziativa()` e **subito prima** di `start_generated()` in `_iniziativa`. In più la chat (priorità 0) **annulla** `plan_action` in corso → `outcome=None` → nessun episodio |
| **S4** | Emi scrive durante una valutazione di ripresa | verdetto `riprendi` con `chat_attiva=True` → **resta sospeso**, si rivaluta al prossimo riposo (nessuna ripresa a metà conversazione). `abbandona` si applica comunque: non riprende nulla, e toglie un episodio obsoleto |
| **S5** | La valutazione fallisce o viene annullata dalla priorità della chat | default **`riprendi`** + `_ripresa_in_corso = False` in `finally` → **nessun blocco permanente** |
| **S6** | L'attività non è più pertinente | `abbandona` → `azioni.cancel()` → `_salva_resoconto` → **`ANNULLATO`, mai `COMPLETATO`** |
| **S7** | Assenza lunga, molti episodi | finestra `da_ts` + i tre vincoli del §3 → **nessuna perdita arbitraria**, ordine cronologico, contesto bounded |

### Contro i sei rischi richiesti

| rischio | come è coperto |
|---|---|
| **passi autonomi durante la conversazione** | `_sospeso` su `begin/complete` **+** rumore bloccato da `chat_attiva` **+** due controlli su `richiedi_iniziativa`/`start_generated` (S3) **+** `start_generated` rifiuta se `_episodio_attivo()` |
| **perdita dei progressi** | il motore non viene toccato: `plan` + `current_index` restano; il verdetto `riprendi` non scrive nulla |
| **ripetizione di passi** | idem: si ricomincia da `current_index`, mai da 0; `completed_steps` degli episodi staged intatti |
| **completamenti errati** | `abbandona` → `cancel()` → `ANNULLATO`; `riprendi` → l'episodio continua e `COMPLETATO` sarà **vero**; errore → `riprendi`, mai un `COMPLETATO` finto |
| **duplicazione del resoconto in chat** | R-D1 (Opzione A): `storia()` invariata · il blocco dell'assenza compare **una volta sola** (la finestra si chiude al messaggio successivo) · contenuto solo narrativo, **senza ID né elenchi** · canali distinti dal TAB Azioni |
| **blocchi permanenti dell'autonomia** | `finally` che ripulisce `_ripresa_in_corso` · default `riprendi` · `abbandona` rilascia subito il tappo (`_episodio_attivo()` → False → `richiedi_iniziativa` torna possibile) |

## 5. Ulteriori criticità emerse

- **C-1 · La corsa dell'iniziativa (S3)** non era nel piano precedente: il
  controllo `chat_attiva` nel `tick` è **prima** di `_iniziativa_autonoma`, ma fra
  i due può arrivare un messaggio. Servono i **due** controlli aggiuntivi.
- **C-2 · `segnala_riposo_chat` a 8 s** non è un segnale di «conversazione
  finita»: va usato solo per i pensieri, non per la ripresa. Da qui
  `ATTESA_RIPRESA_S`.
- **C-3 · Ripresa durante una conversazione che ricomincia**: coperta da
  `verdetto "riprendi" e chat_attiva → resta sospeso` (S4). Senza questa riga,
  un verdetto arrivato in ritardo avrebbe riaperto l'attività sotto le mani di Emi.
- **C-4 · `abbandona` durante una conversazione**: applicato comunque. Non è un
  rischio di coerenza (non produce chat) ma va deciso: se preferite **rimandarlo
  al prossimo riposo**, basta una riga in più. **Propongo di applicarlo subito.**
- **C-5 · `da_ts` tocca `isola_memoria.py`** (§3.2a): vi serve l'ok esplicito,
  visto il vincolo storico sulla memoria.
- **C-6 · soglia `ATTESA_RIPRESA_S` non misurata** (§1.4).
- **C-7 (fuori scope, sola segnalazione)** `PLANNER_VERSION = "v0.11.1-progressivo"`
  non coincide col banner `0.11.3-decision-only`.

## 6. Piano implementativo definitivo

Sei passaggi, **ciascuno verificabile da solo**, nessuno tocca i precedenti.

| # | file | cosa | verifica |
|---|---|---|---|
| **1** | `isola_pianificatore.py` | `valuta_ripresa()` + `RIPRESA_SYSTEM_PROMPT` + sanitizzatore (riusa `_ask_json`, `_request_lock`, coda priorità) | LLM finto: `riprendi` / `abbandona` / JSON invalido → default `riprendi` |
| **2** | `isola_controllore.py` | **sospensione immediata**: `_sospeso` in `segnala_attivita_chat()` (solo `requester != "emi"`), hold in `_avanza_azioni` dopo `IN_ATTESA_DI_DECISIONE`, compensazione `_azione_scadenza` | messaggio → `current_view().progress_current` **fermo**; ripresa → nessun passo che scatta, nessuno ripetuto; episodio `requester="emi"` **non** sospeso |
| **3** | `isola_controllore.py` | **valutazione al riposo**: `ATTESA_RIPRESA_S` + thread con `prenota_pianificatore` + 4 esiti + `finally` | pertinente → riprende · non pertinente → `ANNULLATO` · errore → riprende · nuovo messaggio durante il verdetto → resta sospeso |
| **4** | `isola_customtkinter.pyw` | **blocco rumore** su `chat_attiva` + due controlli in `richiedi_iniziativa` / `_iniziativa` (C-1) | durante la chat nessun `start_generated` · col gate chiuso il **ricongiungimento funziona ancora** |
| **5** | `isola_controllore.py` + `isola_conversazione.py` | **`contesto_assenza(da_ts)`** + `da_ts` in `Memoria.messaggi` (se approvato) + kwarg `contesto_assenza` in `rispondi`/`system_prompt` | blocco **sì** al primo messaggio dell'assenza, **no** al secondo · ordine cronologico · >30 episodi → riga `…e altre N` · senza ID/elenchi · niente da raccontare → blocco assente |
| **6** | PC | verifica integrata sui 7 scenari S1–S7 | — |

**Ordine:** 1 → 2 → 3 → 4 → 5. I passi 2 e 3 sono il cuore della correzione
richiesta (sospensione immediata / valutazione al riposo) e **non dipendono dal 5**.

## 7. Vincoli rispettati

- ✅ Solo analisi, nessun file modificato · ✅ nessun nuovo motore cognitivo
- ✅ nessun nuovo sistema di memoria (§3.2 è una `WHERE` su una lettura esistente)
- ✅ UI Qt non toccata · ✅ prompt esterni non toccati
- ✅ resoconti e TAB Azioni invariati · ✅ **Fase 1 non toccata** (`segnala_riposo_chat`,
  pensieri, iniziativa, soglie `INIZIATIVA_*` restano come sono; si aggiunge un
  controllo, non si cambia un comportamento)
- ✅ **Fase 3 non toccata** · ✅ R-D1 (Opzione A) e R-P5 (solo `requester="isola"`) recepiti

## 8. In attesa dell'approvazione finale

Tre punti richiedono il vostro sì **prima** del codice:

1. **C-5** — va bene aggiungere `da_ts` a `Memoria.messaggi()` (una riga, sola
   lettura), oppure preferite la variante (b) senza toccare `isola_memoria.py`?
2. **C-4** — `abbandona` si applica **subito** o si rimanda al prossimo riposo?
3. **§1.4** — `ATTESA_RIPRESA_S = 60 s` va bene come partenza?

Con queste tre risposte il piano è definitivo e si parte dal passo 1.
