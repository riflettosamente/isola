# VERIFICA — Isola: saluto di ricongiungimento (implementazione)

**Data:** 16-12-2026 · **Modifica applicata a `isola_controllore.py`** (`0.4.7 → 0.4.8`)
**Test statici e di logica: 16/16** · **Nessun altro file toccato**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Cosa è cambiato — un solo file

| dove | cosa |
|---|---|
| docstring | `version: 0.4.8` + blocco di changelog nel formato del progetto |
| import | aggiunto `CONSENTITA` da `isola_posizioni` |
| `__init__` | `_ricongiungimento_prev: tuple[str, str] \| None` e `_voce_in_corso: threading.Event` |
| **nuova** `_saluta_ricongiungimento()` | il fronte di arrivo e il contesto fattuale |
| `tick()` | **una chiamata**, subito dopo `_avanza_azioni()` |
| `_voce_isola()` | guard: una voce alla volta (`finally` → `clear`) |

**Non toccato:** `isola_azioni.py`, `isola_posizioni.py`, `isola_conversazione.py`,
`isola_memoria.py`, `isola_cognizione.py`, `isola_pianificatore.py`,
`isola_customtkinter.pyw`, `_parla_in_chat`, `prepara_ritorno`, prompt, memoria,
autonomia H24 (`_iniziativa_autonoma`, `INIZIATIVA_RIPOSO_S`, `SOGLIA_PENSIERO_S`).

## 2. Come funziona

```
tick()  (timer Qt, 500 ms)
  ├─ _applica_decisioni_progressive()
  ├─ _avanza_azioni()
  │     └─ complete_current_step() → _aggiorna_stanza()  ← la posizione cambia QUI,
  │                                                      a movimento compiuto
  ├─ _saluta_ricongiungimento()          ← NUOVA, lettura DOPO la scrittura
  └─ (se Isola sta scrivendo: ritorno, ma il fronte resta)
```

`_saluta_ricongiungimento()` legge `leggi_presenza()` e calcola la chiave
`(stato, stanza_di_isola)`:

1. **prima lettura** → inizializza e tace (all'avvio già insieme non c'è arrivo);
2. `stato != CONSENTITA` → aggiorna e tace (ancora separati o ignoti);
3. `stato == CONSENTITA` **e** la precedente era già `CONSENTITA` → tace (nessun fronte);
4. `stato == CONSENTITA` **e** la **stanza di Isola non è cambiata** → tace
   (**è Emi entrato da lei: lei non ha "ritrovato" nessuno**);
5. altrimenti → fronte positivo: `LOGGER.info` + **`_voce_isola(contesto)`**.

Contesto passato (fattuale, **non** la battuta):

> «Sei appena entrata nella stanza dove si trova Emi, dopo aver seguito un
> rumore. È un incontro spontaneo: non c'è una domanda da cui rispondere.
> Salutalo brevemente e con le tue parole, una o due frasi. Non dire di aver
> compiuto altro e non inventare dettagli.»

**Il testo lo scrive Gemma** in `Conversazione.rispondi(..., solo_isola=True)`
con i prompt del DNA: Isola parla, il Controllore passa solo il contesto, il
Pianificatore non viene chiamato.

**Fronte non consumabile:** se `sta_scrivendo`, `cognizione.chat_attiva` o
`_voce_in_corso`, `_ricongiungimento_prev` viene **rimesso com'era** e si
riprova al tick successivo. Mai due battute sovrapposte, mai saluto perso.

## 3. Test eseguiti ✅ — 16/16

Eseguiti con `cognizione`/`_voce_isola` fittizi, su un file di posizione reale
scritto e riletto da `leggi_presenza()`. Nessun LM Studio, nessun display.

**Fronte di arrivo**
- 1a prima lettura (solo Emi) → nessun saluto
- 1b ignoto → `CONSENTITA` con stanza di Isola cambiata → **saluto**
- 1c resta `CONSENTITA` → nessun doppio saluto
- 1d **Emi** si muove, Isola ferma → nessun saluto
- 1e Isola si separa e torna → **secondo saluto**
- 1f separati → nessun saluto

**Prematuri / a vuoto**
- 2a stanze diverse → nessun saluto · 2b resta diverso → nessun saluto

**Fronte che non si perde**
- 3a `sta_scrivendo` → nessun saluto, fronte conservato → 3b poi saluta
- 3c `chat_attiva` → nessun saluto → 3d poi saluta
- 3e voce già in corso → nessun secondo fuoco → 3f poi saluta

**Guard**
- 4a `_voce_isola` con la voce accesa → rifiutata (`eseguito: False`), nessuna generazione
- `py_compile` su **tutti i 24 file** → OK

Regressione: i test precedenti su `gate_presenza`, `_prova_ricongiungimento`,
`_percezione_e_movimento` e `CicloPonte.tick` non toccano quest'area (nessuna
riga di quei percorsi è stata modificata).

## 4. Da verificare sul PC con LM Studio ⚠️

1. **Che `_parla_in_chat` torni `False` per `requester="isola"`** — è la causa
   che avevo dedotto, non l'ho vista nei log.
2. **Che un arrivo da rumore emetta `STEP_COMPLETED`** e che la lettura subito
   dopo sia `CONSENTITA` (cioè che `_aggiorna_stanza` abbia scritto).
3. **Il tono**: cosa scrive Gemma con quel contesto — si regola **nel contesto**,
   mai cablando la battuta.
4. **Tempi**: distanza fra arrivo e frase (thread + chiamata a LM Studio).
5. **Non regressione**: le voci delle attività chieste da Emi (`parla=True`)
   devono uscire come prima; il guard deve rifiutare solo una sovrapposizione,
   non perdere una battuta.
6. **Soglia**: se il gate è chiuso per etichetta non riconosciuta, nessun saluto.

**Prova suggerita:** separa Emi e Isola, muovi Emi in un'altra stanza, poi fai
muovere Isola verso di lui → deve uscire **una** frase spontanea, una volta sola.

## 5. Vincoli

- ✅ È **Isola** a parlare (Gemma, prompt del DNA) — non il Controllore, non il Pianificatore.
- ✅ Nessuna simulazione del movimento: grilletto = il file scritto da `_aggiorna_stanza()` in `complete_current_step()`.
- ✅ Nessun nuovo messaggio di Emi richiesto.
- ✅ Memoria e autonomia H24 immutate (`solo_isola` è il comportamento già previsto).
- ✅ Nessun nuovo motore cognitivo: due attributi, un metodo privato, una chiamata in `tick()`, un `Event`.
