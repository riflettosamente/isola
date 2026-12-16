# VERIFICA — H24 Fase 2, PASSO 2: sospensione immediata

**Data:** 16-12-2026 · **Passo 2 di 5 — COMPLETATO** (passo 1 approvato)
**Test: 33/33** · Un file modificato · UI Qt, prompt esterni, Fase 1 e Fase 3 intatti.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. File modificato

**`isola_controllore.py`** — versione `0.4.9 → 0.5.0` (changelog nel docstring).

| dove | cosa |
|---|---|
| `__init__` | `_sospeso: bool` · `_sospeso_da: float` |
| `segnala_attivita_chat()` | chiama **`_sospendi_se_autonomo()`** — al arrivo del messaggio, non al riposo |
| **nuova** `_sospendi_se_autonomo()` | alza il flag, solo per `requester == "isola"` e stati **non terminali** |
| `_avanza_azioni()` | **hold** dopo il ramo `IN_ATTESA_DI_DECISIONE` e prima di `IN_CORSO` + **compensazione** della scadenza alla prima ripresa |
| docstring | `0.5.0` + changelog |

**Non toccato:** `segnala_riposo_chat`, `_iniziativa_autonoma`, `INIZIATIVA_*`,
`_saluta_ricongiungimento`, `_salva_resoconto`, `_parla_in_chat`,
`gate_presenza`, `valuta_ripresa` (passo 1), memoria, resoconti, TAB Azioni.

## 2. Come funziona

```
Emi scrive → invia_in_thread → gate → _inoltra → segnala_attivita_chat()
                                              └→ _sospendi_se_autonomo()
                                                   _sospeso = True
                                                   _sospeso_da = ora     ← PRIMO messaggio

tick → _avanza_azioni():
         status == IN_ATTESA_DI_DECISIONE → _richiedi_decisione_progressiva()   ← NON bloccato
         if _sospeso: return                    ← niente begin/complete
         if _sospeso_da: _azione_scadenza += (ora - _sospeso_da); _sospeso_da = 0
         status != IN_CORSO → return
         … begin / complete come prima …
```

- **Il motore non viene toccato**: `plan` e `current_index` restano dov'erano →
  nessun progresso perduto, nessun passo ripetuto.
- **`requester == "isola"`** (correzione su `!= "emi"`): gli episodi di Emi non
  vengono nemmeno valutati (test 2.3).
- **Stati non terminali**: qualsiasi stato tranne `COMPLETATO`/`ANNULLATO`
  → se l'episodio esce da un'attesa e torna `IN_CORSO` durante la conversazione,
  il hold è già al posto giusto.
- **`_sospeso_da` non viene azzerato** dai messaggi successivi: la durata della
  sospensione conta dall'inizio della conversazione, mentre `_ultimo_messaggio`
  (il silenzio) si rinfresca a ogni messaggio — i due contatori sono separati,
  come richiesto.
- **Compensazione**: alla prima ripresa `_azione_scadenza` viene spostato in
  avanti della durata della sospensione, **una volta sola** (`_sospeso_da = 0`).

## 3. Test eseguiti ✅ — 33/33

**2.1 sospensione al arrivo (4)** — autonomo → `_sospeso` + `_sospeso_da` ·
`chat_attiva` alzata · `_ultimo_messaggio` aggiornato
**2.2 messaggi consecutivi (3)** — `_sospeso` resta `True` · **`_sospeso_da`
NON azzerato (Δ = 0,000000 s)** · silenzio rinfrescato
**2.3 R-P5 (4)** — episodio di Emi → **non** sospeso · terminato → nessuna
sospensione · `IN_ATTESA_DI_EMI` → sospeso · nessun episodio → nessuna
**2.4 motore intatto (4)** — 5 tick sospesi: `begin = 0`, `complete = 0`,
`current_index` invariato, `plan` invariato
**2.5 decisioni progressive (1)** — `_sospeso = True` ma la richiesta parte
**2.6 compensazione (5)** — nessun complete durante la sospensione ·
**alla ripresa non completa subito** · scadenza spostata di **60,0 s** ·
`_sospeso_da` azzerato (una volta sola) · secondo tick ancora fermo
**2.7 controllo (2)** — scadenza passata **senza** sospensione → `complete = 1`
(Comportamento preesistente invariato) · passo non iniziato → `begin` + nuova scadenza
**2.8 episodio di Emi (2)** — completa **anche in chat** e produce la sua battuta
**2.9 invarianze (9)** — `segnala_riposo_chat` · iniziativa H24 (300/240 s) ·
saluto di ricongiungimento · resoconti (`label="Isola"`) · `_parla_in_chat` ·
`gate_presenza` · versione `0.5.0` · `py_compile` 24 file

**Progetto:** `tsc --noEmit` ✅ · `npm run build` ✅ (1.720 kB)

## 4. Un difetto trovato dal test (corretto)

Il test 2.3 inizialmente **falliva**: un episodio autonomo in
`IN_ATTESA_DI_EMI` (caso dell'imprevisto, dove Isola chiede aiuto a Emi) **non
veniva sospeso** perché il filtro era `status ∈ {IN_CORSO, IN_ATTESA_DI_DECISIONE}`.

Contenuto reale: se l'episodio esce da quell'attesa e torna `IN_CORSO` mentre
Emi sta ancora scrivendo, sarebbe ripartito da solo.
**Correzione:** si sospende **ogni stato non terminale** (solo `COMPLETATO` e
`ANNULLATO` sono esclusi). Rieseguito: 33/33.

## 5. Effetti collaterali controllati

- **R-P5 rispettato**: episodi `requester="emi"` → nessun flag, avanzano e
  parlano come prima (test 2.8).
- **Nessuna modifica al motore**: `isola_azioni.py` intatto, la sospensione è un
  flag del Controllore.
- **Nessuna corsa**: `_sospeso` è scritto solo dal thread di invio
  (`segnala_attivita_chat`) e letto dal thread Qt (`_avanza_azioni`); in CPython
  l'assegnazione di un bool è atomica. `_sospeso_da` viene azzerato solo dal
  lettore.
- **H24 non toccata**: `richiedi_iniziativa` rifiuta già se `_episodio_attivo()`
  → nessuna nuova iniziativa sovrapposta (verificato: l'episodio sospeso resta
  `IN_CORSO`).

## 6. ⚠️ Stato intermedio — da conoscere prima del passo 3

**Con il solo passo 2, un'attività autonoma sospesa NON riprende mai.**

- `_sospeso` si alza al messaggio e **nessun codice lo abbassa ancora** (lo farà
  il passo 3 con `valuta_ripresa()`).
- Di conseguenza, fino al passo 3: un'attività sospesa resta ferma, e poiché
  l'episodio è ancora `IN_CORSO`, **anche le nuove iniziative autonome sono
  bloccate** (`richiedi_iniziativa` → `_episodio_attivo()` → rifiuta).

È **atteso** dall'ordine che avete approvato (passo 3 dopo nuova verifica), non
un difetto: è il prezzo di non introdurre la valutazione prima di averla
testata. Nessun dato viene perso e il comportamento è reversibile.

**In questo stato la preview non è utilizzabile per una sessione H24 reale**:
consiglio di non fare prove di autonomia finché il passo 3 non è approvato.

## 7. Prossimo passo

**Passo 3 — `isola_controllore.py`: valutazione della ripresa e gestione dei
quattro esiti** — `ATTESA_RIPRESA_S = 60 s`, thread con `prenota_pianificatore`,
`riprendi` / `abbandona` (`cancel()` → `ANNULLATO`) / errore → `riprendi` /
nuovo messaggio durante il verdetto → resta sospeso, `finally` su
`_ripresa_in_corso`. È il passo che chiude lo stato intermedio del §6.

**Mi fermo qui, come richiesto.** In attesa della vostra verifica per il passo 3.
