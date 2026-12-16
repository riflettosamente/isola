# VERIFICA — H24 Fase 2, PASSO 2b: concorrenza invio / avanzamento

**Data:** 16-12-2026 · **Passo 2b — COMPLETATO** (passi 1 e 2 approvati)
**Test: 56/56** (32 passo 1+2 · 24 concorrenza) · `tsc` ✅ · `build` ✅
**Fermo qui: non procedo al passo 3 senza nuova approvazione.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. La corsa: era possibile?

**Sì.** Due thread, nessuna sincronia:

| thread | percorso |
|---|---|
| **invio** (`invia_in_thread` → `_invia_sotto` → `_inoltra`) | `segnala_attivita_chat()` → `_sospendi_se_autonomo()` → scrive `_sospeso = True` |
| **Qt** (timer 500 ms → `tick` → `_avanza_azioni`) | legge `_sospeso` → calcola `episodio/plan/indice/passo` → `begin_current_step()` / `complete_current_step()` |

**Finestra critica:** il thread Qt legge `_sospeso` (**False**) e *poi* fa
`begin`/`complete`. Se in mezzo il thread di invio scrive `True`, **un passo
comincia o finisce dopo che il messaggio di Emi è arrivato** — esattamente ciò
che viete di vietare.

**Seconda corsa, meno evidente:** `_sospendi_se_autonomo()` legge
`azioni.episode` **mentre** il thread Qt lo muta (`current_index`, `status`):
poteva leggere un episodio a metà e decidere di **non** sospendere.

## 2. Protezione applicata — minima

**Un solo lock condiviso**, `self._mx_avanzamento = threading.Lock()`, usato in
**esattamente due punti** (verificato: `with self._mx_avanzamento` → 2 occorrenze):

```python
def _sospendi_se_autonomo(self):            # thread invio
    with self._mx_avanzamento: … lettura episodio + scrittura flag …

def _avanza_azioni(self):                   # thread Qt
    … current_view() · _richiedi_decisione_progressiva() …   # FUORI, prima
    with self._mx_avanzamento:
        if self._sospeso: return            # controllo
        … compenso _azione_scadenza …       # dentro (è una transizione di stato)
        … begin_current_step / complete_current_step …
    … eventi · _salva_resoconto · _voce_isola …              # FUORI, dopo
```

**Garanzia ottenuta:** da quando `segnala_attivita_chat()` **torna**, nessun passo
autonomo comincia o finisce più. Il thread di invio **attende** la fine del passo
in corso, poi alza il flag.

**Fuori dal lock, deliberatamente:** `current_view()`,
`_richiedi_decisione_progressiva()` (le decisioni progressive restano libere),
la gestione degli eventi, `_salva_resoconto` (SQLite + rigenerazione proiezione)
e `_voce_isola`. Così il lock non copre mai I/O di rete o di disco.

## 3. Lock prolungati o deadlock — analisi

**Nessun lock annidato.** Dentro `_mx_avanzamento` si chiama solo il motore
azioni, che **non richiede indietro** il Controllore. E `_mx_avanzamento` viene
preso solo da:
- `_sospendi_se_autonomo` — chiamato da `segnala_attivita_chat`, che è la **prima**
  istruzione di `_inoltra`: nessun lock in mano (né `_db_lock` di Memoria, né
  `_lock_pianificatore` del CicloPonte);
- `_avanza_azioni` — chiamato da `tick()`, nessun lock in mano.

→ **nessuna inversione di ordine, lock non rientrante, due soli punti: niente deadlock.**

**Durate:**

| verso | durata |
|---|---|
| invio → lock | microsecondi (letture dict + un bool) |
| Qt → lock | al massimo il tempo di `complete_current_step()` (scrittura atomica con `fsync`) +, **una volta per episodio**, `_salva_resoconto` resta fuori |

Nessun blocco prolungato: il peggiore è qualche millisecondo sul thread Qt,
che è comunque il thread che possiede il lock più a lungo — e l'invio attende
proprio quel lasso.

## 4. Test eseguiti ✅ — 56/56

**Concorrenza (24)**
- **3.1** lock preso dal Qt → `segnala_attivita_chat` **bloccata** 0,3 s, poi
  prosegue e alza `_sospeso`
- **3.2** lock preso dall'invio → `_avanza_azioni` **bloccata** 0,3 s, poi
  prosegue; lock rilasciato a fine chiamata
- **3.3** `_richiedi_decisione_progressiva` chiamato **fuori** dal lock
  (`locked=False`) · `_salva_resoconto` chiamato **fuori** (`locked=False`)
- **3.4** **stress: 200 giri** con thread che gira in loop e
  `segnala_attivita_chat()` lanciato a caso → **0 violazioni**: dopo la
  sospensione né `begin` né `complete` sono mai più aumentati
- **3.5** invarianti del passo 2: 5 tick sospesi `begin=0 complete=0` ·
  compensazione (scadenza +60 s, nessun complete immediato, `_sospeso_da` azzerato) ·
  R-P5 episodio di Emi non sospeso e completa in chat
- **3.6** versione `0.5.1` · lock usato in **2 punti** · gate, saluto,
  resoconti, H24 intatti · `py_compile` 24 file

**Passo 1 + passo 2 rieseguiti (32)**
- pianificatore: sanitize (4) · ritorno e prompt (6) · nessuna decisione (2) ·
  onestà del prompt (2) · metodi precedenti intatti (1)
- sospensione: al messaggio (3) · R-P5 e stati (3) · 5 tick fermi + stato
  intatto (2) · decisioni non bloccate (1) · compensazione (3) · controllo
  preesistente (1) · episodio di Emi (1)
- invarianze: versioni `0.11.4` / `0.5.1` · gate/saluto/resoconti/H24 ·
  `py_compile` 24 file

**Progetto:** `tsc --noEmit` ✅ · `npm run build` ✅ (1.726 kB) · 27 sorgenti.

## 5. Modifiche — esatto

**`isola_controllore.py`** — `0.5.0 → 0.5.1` (changelog nel docstring, corretto
dopo aver notato una imprecisione nella mia prima stesura: la compensazione
della scadenza sta **dentro** la sezione critica, non fuori).

| dove | cosa |
|---|---|
| `__init__` | `self._mx_avanzamento = threading.Lock()` |
| `_sospendi_se_autonomo()` | corpo racchiuso in `with self._mx_avanzamento` |
| `_avanza_azioni()` | `evento = None` + `with self._mx_avanzamento:` che contiene flag, compenso, lettura episodio, `begin`, `complete`; dopo il blocco: `if evento is None or not evento.ok: return` |

**Non toccato:** `isola_pianificatore.py` (passo 1), motore azioni, UI Qt, prompt
esterni, `segnala_riposo_chat`, iniziativa H24, gate, saluto, resoconti,
R-P5 (`requester == "isola"`).

## 6. Cosa NON coperto ancora (atteso dai passi successivi)

1. **Stato intermedio del passo 3** — invariato: `_sospeso` si alza e nessun
   codice lo abbassa. **La preview non va usata per sessioni H24 reali.**
2. **Corsa sull'iniziativa (C-1/S3)** — `tick` controlla `chat_attiva` *prima*
   di `_iniziativa_autonoma`, ma un messaggio può arrivare fra i due. È il
   **passo 4** (shell/CicloPonte), **non toccato qui**.
3. **Rumori** — `_percezione_e_movimento` non guarda ancora `chat_attiva`:
   passo 4.

## 7. In attesa

Passo 3 — valutazione della ripresa e quattro esiti (`ATTESA_RIPRESA_S = 60 s`,
`valuta_ripresa`, `riprendi` / `abbandona` → `ANNULLATO` / errore → `riprendi` /
messaggio durante il verdetto → resta sospeso, `finally` su `_ripresa_in_corso`).

**Mi fermo qui, come richiesto.**
