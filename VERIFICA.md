# VERIFICA — H24 Fase 2: PARTE A (concorrenza) + PASSO 3 (ripresa)

**Data:** 16-12-2026 · **Parte A completata · Passo 3 di 5 completato**
**Test: 77/77** (47 Parte A + passo 3 · 30 regressione passi 1/2/2b)
`tsc` ✅ · `build` ✅ · **Fermo qui: passo 4 e 5 non toccati.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

# PARTE A — la finestra esisteva davvero

## A.1 Conferma del problema

**Sì, lasciava una finestra.** Con il passo 2b, se il thread Qt aveva già
`_mx_avanzamento` quando Emi scriveva:

```
t0  thread Qt entra nella sezione critica (_sospeso = False)
t1  Messaggio di Emi → thread di invio si BLOCCA sul lock
t2  thread Qt esegue complete_current_step()      ← il passo FINISCE
t3  thread Qt rilascia il lock
t4  thread di invio imposta _sospeso = True       ← torna
```

**Un passo completato a `t2`, cioè DOPO l'arrivo del messaggio a `t1`.**
Inoltre il latch diventava visibile solo a `t4`: con un `tick` a 500 ms e la
coda del thread di invio, il ritardo poteva essere di decine di millisecondi.

## A.2 Protezione applicata — minima

**1. Latch senza lock.** `segnala_attivita_chat()` scrive
`self._messaggio_arrivato = time.monotonic()` **prima** di chiamare
`_sospendi_se_autonomo()`. È un float: scrittura atomica, visibile subito,
**non attende nessuno** — nemmeno se il thread Qt ha il lock in mano.

**2. Controlli a filo.** Dentro la sezione critica, `_avanza_azioni()` ora:
- calcola `autonomo` (requester `== "isola"` e stato non terminale) **prima di tutto**, leggendo l'episodio una volta sola;
- se `autonomo and _messaggio_arrivato and not _sospeso` → sospende **subito** (il caso in cui l'invio non ha ancora potuto prendere il lock);
- **controlla di nuovo il latch a filo** con `begin_current_step()` **e** con `complete_current_step()` — sono gli ultimi due punti prima del motore.

**3. Auto-pulizia del latch.** Se non c'è un'attività autonoma viva **e** la
conversazione è finita, il latch viene azzerato: altrimenti resterebbe appeso per
ore e il prossimo episodio partirebbe già sospeso a distanza di tempo.

## A.3 Residuo — non eliminabile, e lo dico apertamente

**Un passo che è già DENTRO `complete_current_step()` quando il messaggio arriva
viene concluso.** Interromperlo a metà richiederebbe di toccare il motore delle
azioni (vietato) e corromperebbe `current_index` e la posizione scritta.

La finestra è passata da **«tutta la sezione critica + l'attesa sul lock»** a
**«qualche bytecode fra l'ultimo controllo e la chiamata»**, più l'unico passo
già in esecuzione. Test A4 lo documenta esplicitamente invece di fingere che non
esista.

## A.4 Test Parte A ✅ (4 + residuo)

- **A1** lock preso dal thread Qt → `segnala_attivita_chat` resta **bloccata**, ma `_messaggio_arrivato` è **già impostato** (latch lock-free)
- **A2** dopo `segnala_attivita_chat()`: **2000 tick** → `begin` invariato, `complete = 0`
- **A3** stress: thread che scrive messaggi + thread che avanza, **0,6 s, 0 violazioni**
- **A4** *residuo documentato*: un passo dentro `complete_current_step` **si conclude** (`complete = 1`), ma **il passo successivo non parte** (`begin = 0`)

---

# PARTE B — Passo 3: ripresa e abbandono

## B.1 Implementazione — `isola_controllore.py` (`0.5.1 → 0.6.0`)

| dove | cosa |
|---|---|
| costante | `ATTESA_RIPRESA_S = 60.0` (valore iniziale, tarabile) |
| `__init__` | `_messaggio_arrivato` · `_ripresa_in_corso` |
| `segnala_attivita_chat()` | latch lock-free (Parte A) |
| `_avanza_azioni()` | `autonomo` + latch a filo (Parte A) |
| `tick()` | **`_valuta_ripresa_autonoma()`** dopo il gate di `chat_attiva` |
| **nuova** `_valuta_ripresa_autonoma()` | le condizioni di attivazione |
| **nuova** `_esegui_valutazione()` | thread `isola-ripresa`, pianificatore prenotato/rilasciato, `finally` |
| **nuova** `_chiedi_ripresa()` | costruisce obiettivo/passi/conversazione → `IsolaPlanner.valuta_ripresa` |
| **nuova** `_applica_esito_ripresa()` | i quattro esiti |
| **nuova** `_libera_sospensione()` | compensa la scadenza, azzera latch e `_sospeso` |

**Condizioni di attivazione, in ordine:** `_sospeso` · non `_ripresa_in_corso` ·
`not sta_scrivendo` · **silenzio continuo ≥ 60 s** (`_ultimo_messaggio` si
rinfresca a ogni messaggio) · episodio autonomo vivo. `requester != "isola"` →
**R-P5, fuori** (la sospensione viene solo sciolta).

**Quattro esiti:**

| esito | comportamento |
|---|---|
| `riprendi` | `_libera_sospensione()` → si riparte da `current_index`, scadenza compensata, **nessun passo ripetuto** |
| `riprendi` **ma Emi sta scrivendo** | **RESTA SOSPESO**, si rivaluta al prossimo riposo — mai una ripresa a metà conversazione |
| `abbandona` | `azioni.cancel()` **subito** (C-4), anche con chat attiva → resoconto **`ANNULLATO`**, mai `COMPLETATO` |
| `None` / JSON invalido / eccezione / pianificatore assente | **default `riprendi`** (R-P1) + `_ripresa_in_corso = False` in `finally` |

**Sicurezze:** un solo verdetto alla volta (`_ripresa_in_corso`) · pianificatore
sempre rilasciato (`finally` annidato) · se **l'episodio è cambiato** durante la
valutazione, **non si annulla mai** qualcosa che non è più quello valutato ·
`_libera_sospensione` prende `_mx_avanzamento` (3° punto) per compensare senza
competere col thread Qt, nell'ordine **compensa → latch → `_sospeso`**.

## B.2 Test Passo 3 ✅ (43)

**B1 attivazione (10)** — soglia 60 s · non sospeso → no · silenzio < 60 s → no ·
≥ 60 s → thread avviato · attesa verdetto · pianificatore prenotato **e** rilasciato ·
`_ripresa_in_corso` azzerato in `finally` · `riprendi` → `_sospeso` giù, latch a 0,
**episodio intatto**
**B2 Emi ricomincia durante il verdetto (3)** → resta sospeso, flag pulito, nessuna ripresa
**B3 abbandona immediato (4)** → `cancel()` anche con chat attiva, `ANNULLATO`, tappo rilasciato, motivo nel cancel
**B4 i quattro esiti (5)** → `None` → riprendi · esito invalido → riprendi · eccezione → riprendi + flags puliti · pianificatore rilasciato · assente → riprendi senza thread
**B5 doppio avvio e R-P5 (5)** → nessun secondo thread · episodio di Emi → nessuna valutazione · terminato → idem · dopo il verdetto la sospensione è sciolta · **nuovo messaggio → nuova sospensione**
**B6 episodio cambiato (2)** → id diverso → **nessun `cancel()` sull'episodio nuovo**, ma il tappo si libera
**B7 integrazione (5)** → `tick()` lo chiama **dopo** il gate di `chat_attiva` · costante 60 s · argomenti: obiettivo dal `goal`, 1 fatto / 1 mancante
**B8 invarianze (5)** → versione `0.6.0` · lock in **3** punti · gate/saluto/resoconti/H24/`_parla_in_chat`/`segnala_riposo_chat` intatti · prompt esterni assenti · `py_compile` 24 file

## B.3 Regressione passi 1 / 2 / 2b ✅ (30)

- **Passo 1** (13): sanitize · ritorno · prompt proprio · argomenti · budget/lock · `None` sui tre modi di fallire · divieto ID/dialoghi · `judge_reply`/`plan_action`/`plan_next_phase` intatti · banner `0.11.4`
- **Passo 2** (12): sospeso al messaggio · `_sospeso_da` invariato · latch · R-P5 · stato non terminale · 5 tick fermi · decisioni progressive libere · compensazione **percorso reale (scarto 60 s)** · **fallback nel tick (30 s)** · episodio di Emi completa e parla
- **Passo 2b** (3): invio bloccato col lock preso → poi prosegue · lock in **3** punti
- **Invarianze** (3): versioni `0.11.4` / `0.6.0` · funzioni intatte · `py_compile` 24 file

## B.4 Un'invariante emersa dai test (importante)

Il primo tentativo di regressione è **fallito**: simulavo la ripresa azzerando
solo `_sospeso`, e l'episodio **risospendeva** subito perché il latch era ancora
acceso.

**Invariante: chi abbassa `_sospeso` deve azzerare anche
`_messaggio_arrivato` — lo fa solo `_libera_sospensione()`.**
Non esiste nessun altro punto nel codice che abbassa `_sospeso` (verificato), quindi
il percorso reale è al sicuro; ma è una regola da rispettare in futuro, e il test
l'addestra (`_libera_sospensione` + fallback nel tick).

## B.5 Limiti residui

1. **Residuo Parte A** — un passo già dentro `complete_current_step()` si concligue (§A.3).
2. **`ATTESA_RIPRESA_S = 60 s`** è un valore iniziale, non misurato: da tarare sui test di PC.
3. **Stato intermedio CHIUSO** — con il passo 3, `_sospeso` viene finalmente abbassato: l'attività riprende o viene abbandonata. **La preview torna utilizzabile per sessioni H24.**
4. **Passo 4 non toccato** — i rumori e l'iniziativa (`CicloPonte`) non guardano ancora `chat_attiva`: durante una conversazione un rumore *potrebbe* ancora avviare un episodio (il motore lo rifiuta se `_episodio_attivo()`, ma il caso limite resta).
5. **Passo 5 non toccato** — `contesto_assenza` non esiste ancora: Isola non racconta ancora ciò che ha fatto durante l'assenza.

## B.6 File modificati in questo giro

**Solo `isola_controllore.py`** — `0.5.1 → 0.6.0` (changelog nel docstring con le due
sezioni `2c` e `3`).
**Non toccati:** `isola_pianificatore.py` (passo 1), motore azioni, UI Qt, prompt
esterni, Fase 1, Fase 3, memoria, resoconti, TAB Azioni, gate, saluto.

## B.7 In attesa

**Passo 4 — shell/CicloPonte:** blocco di rumori e iniziative durante la
conversazione, senza compromettere il ricongiungimento.
**Passo 5 — contesto dell'assenza** (resoconto spontaneo).

**Mi fermo qui.** In attesa della vostra verifica per il passo 4.
