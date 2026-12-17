# VERIFICA — Passo 5: correzioni A (filtro temporale) e B (etichetta rigorosa)

**Data:** 16-12-2026 · **Correzioni applicate · `isola_controllore.py 0.7.0 → 0.7.1`**
**Test: 133/133** (69 passo 5 + A + B · 64 regressione passi 1/2/2b/3/4)
`tsc` ✅ · `build` ✅ · **Fermo qui.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## A. Filtro temporale delle attività ancora in corso

**Prima:** `_attivita_autonoma_in_corso()` guardava solo `requester == "isola"`,
stato non terminato e obiettivo presente — quindi poteva includere un'attività
**iniziata prima dell'assenza** di Emi.

**Ora** (`_attivita_autonoma_in_corso(dal_orologio)`):

```python
inizio_assenza = _epoch_da_locale(dal_orologio)   # finestra locale -> epoch
if inizio_assenza is None:        return ""        # finestra illeggibile
…
creato = _epoch_da_iso(episodio.get("created_at"))  # ISO UTC -> epoch
if creato is None:                return ""        # mancante / illeggibile
if creato < inizio_assenza:       return ""        # iniziata PRIMA dell'assenza
```

**Conversione dei timestamp.** Due helper, nessun confronto fra stringhe diverse:

| helper | cosa fa |
|---|---|
| `_epoch_da_iso()` | `created_at` (ISO, `utc_now()` di `isola_azioni.py`) → epoch. Accetta `+00:00`, `Z` e forma *naive* (assunta UTC, come la scrive il motore) |
| `_epoch_da_locale()` | `"%Y-%m-%d %H:%M:%S"` (locale, come `time.strftime`) → epoch. `strptime` restituisce un datetime **naive** e `.timestamp()` lo interpreta come **ora locale** — che è esattamente il formato con cui è stato scritto |

Entrambi finiscono su **epoch**, che non dipende dal fuso: **mai una stringa
UTC confrontata con un orario locale**. `datetime` è stato aggiunto agli import
del Controllore (non c'era).

**Se `created_at` manca o non è interpretabile → l'attività non viene inclusa.**
Meglio un silenzio che un'affermazione non verificata.

## B. Etichetta rigorosa delle iniziative autonome

**Prima** (`_salva_resoconto`, riga 1439):

```python
autonomo = str(episodio.get("requester") or "emi") != "emi"   # troppo permissivo
```

**Ora:** tre casi distinti, non due.

```python
richiedente = str(episodio.get("requester") or "").strip().lower()
autonomo   = richiedente == "isola"          # solo questo entra nel contesto
…
"Origine: iniziativa autonoma di Isola"   se richiedente == "isola"
"Origine: richiesta di Emi"               se richiedente == "emi"
"Origine: richiedente non specificato"    in ogni altro caso
```

Anche la ricerca della «Richiesta di Emi» in cronologia è diventata rigorosa:
prima partiva per `not autonomo` (cioè per *qualsiasi* requester non-emi), ora
solo per `richiedente == "emi"`.

### Compatibilità verificata

- **Percorsi di avvio:** ho ispezionato **tutte** le chiamate a
  `start_generated` / `start_staged` nei 27 file. I soli valori reali sono
  **`"isola"`** (rumore → `_pianifica_rumore`, iniziativa H24 → `_iniziativa`) e
  **`"emi"`** (`_applica_esito` con `origine="emi"`, `_inoltra` con
  `requester="emi"`). Nessun altro valore esiste nel runtime.
- **Resoconti già registrati:** **non vengono riscritti** (nessuna modifica ai
  dati). Resta valida l'etichetta con cui sono stati salvati. Poiché i percorsi
  reali passavano solo `"isola"`/`"emi"`, i resoconti vecchi con
  «iniziativa autonoma di Isola» sono davvero autonomi.
- **Percorso da percezione:** il rumore passa da `_pianifica_rumore` con
  `requester="isola"` esplicito → continua a essere etichettato correttamente e
  a entrare nel contesto.
- **`_voce_assenza`** legge l'etichetta testuale: con B i nuovi resoconti con
  richiedente sconosciuto portano «richiedente non specificato» e vengono
  **esclusi** dal contesto.

## Test ✅ — 69 (passo 5 + A + B)

**A — filtro temporale (15):** iniziata **durante** l'assenza → inclusa ·
**prima** → esclusa · `requester "emi"` → esclusa · `requester` `rumore`/`noise`/
`""`/`None`/`OWUI` → **esclusi** · `created_at` **mancante** → esclusa ·
`created_at` **non interpretabile** (4 forme) → esclusa · terminato → esclusa ·
senza obiettivo → esclusa · finestra vuota → esclusa · finestra illeggibile →
esclusa · **`Z`/`+00:00`/naive danno lo stesso epoch** · **`12:00+02:00` ==
`10:00 UTC`** · stessa istanza fra finestra locale e `created_at` UTC → inclusa ·
finestra futura → esclusa · `_epoch_da_locale` interpreta come ora locale

**B — etichetta (7):** `isola` → iniziativa autonoma · `emi` → richiesta di Emi ·
`rumore` → **non** è un'iniziativa autonoma · `None` → idem · entrambi etichettati
«richiedente non specificato» · `_voce_assenza` esclude i non-autonomi e include
quelli di Isola

**Passo 5 precedente (47):** `da_ts` su Memoria reale (6) · estrazione voci (6) ·
contesto (12) · integrazione (5) · invarianze (10) — invariati

**Invarianze (9):** versione `0.7.1` · motore azioni intatto (`utc_now` identico) ·
sospensione/riprresa 60 s intatte · **`storia()` e cronologia intatte** ·
gate/saluto/resoconti/lock/H24 intatti · lock sempre 3 · `datetime` importato ·
UI Qt e prompt intatti · `py_compile` 24 file

## Regressione ✅ — 64 (passi 1, 2, 2b, 3, 4)

**Totale 69 + 64 = 133/133.**

## Test diventati permanenti

Gli script erano finiti in `/tmp` e venivano ripuliti a ogni turno. Ora sono nel
progetto, ripetibili a ogni modifica:

| file | contenuto |
|---|---|
| `tools/test_h24.py` | regressione passi 1, 2, 2b, 3, 4 (**64**) |
| `tools/test_p5.py` | passo 5 + correzioni A e B (**69**) |

```
python3 tools/test_h24.py     # 64 OK
python3 tools/test_p5.py      # 69 OK
```

Nessuna dipendenza esterna: le parti grafiche sono stubate, non serve LM Studio.
Non entrano nel bundle (Vite parte da `src/`).

*Sei fallimenti iniziali erano bug dei test, non del codice:* un fixture senza
`created_at` (che la correzione A **giustamente** escludeva) · un `utc_ora()` che
non applicava l'offset · un confronto `12:00+02:00` contro `12:00 UTC` invece che
contro `10:00 UTC` · un'asserzione che cercava l'obiettivo sbagliato · un caso
che controllava il resoconto invece che l'episodio · `_mostra_risposta` mancante
nel fake.

## Versioni e file modificati

| file | versione |
|---|---|
| `isola_controllore.py` | `0.7.0 → 0.7.1` |
| `tools/test_h24.py` | **nuovo** |
| `tools/test_p5.py` | **nuovo** |

**Invariati:** `isola_azioni.py` (motore) · `isola_conversazione.py` (0.5.0) ·
`isola_memoria.py` (0.2.2) · `isola_pianificatore.py` (0.11.4) ·
`isola_customtkinter.pyw` (1.3.2) · UI Qt · prompt esterni · cronologia e `storia()` ·
sospensione/riprresa H24 · ricongiungimento · **nessun dato in SQLite toccato**.

## Limiti residui

1. **`limite=40`** e la riga di troncamento onesta restano (dal passo 5).
2. **Soglia d'assenza = 60 s** invariata.
3. **R-D1** resta in piedi: il resoconto tecnico completo entra ancora in `storia()`.
4. **`created_at` con orologio di sistema stravolto** (orologio indietro) farebbe
   escludere un'attività appena iniziata: nessun controllo di coerenza fra
   `created_at` e l'orologio di parete — sarebbe un altro ordine di grandezza.
5. **Da provare su PC:** un'attività autonoma avviata durante l'assenza e ancora
   in corso al ritorno di Emi, per vedere il blocco con la voce «ancora in corso».

**Fermo qui.** Non inizio altre fasi né altre modifiche.
