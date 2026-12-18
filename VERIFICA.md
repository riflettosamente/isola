# VERIFICA — `threading.local()` pigro: rischio confermato e correzione 1.5.2

**Data:** 18-12-2026 · **1 sorgente modificato (`isola_controllore.py 1.5.1 → 1.5.2`) · `test_diagnosi_tool` 35/35 · nessun fallimento introdotto.**
**Nessun test con LM Studio: rimandato, come richiesto, a una sessione separata sul PC.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. La domanda di Emi e la conclusione

> Due thread che accedono contemporaneamente per la prima volta a `_slot_turno()`
> potrebbero creare due oggetti distinti e sovrascrivere il riferimento `_turno`?

**SÌ: il rischio è concreto.** Misurato, non ipotizzato.

Il ramo pigro era un check-then-set su `self.__dict__`:

```python
slot = self.__dict__.get("_turno")
if slot is None:
    slot = threading.local()
    self.__dict__["_turno"] = slot   # <-- l'ultimo scrive, il primo perde il riferimento
return slot
```

Tra il `get` (entrambi vedono `None`) e i due `set` il GIL può passare il
controllo: l'ultimo `set` **vince**, e il thread che ha creato l'altro oggetto
continua a scrivere in uno `threading.local()` **orfano**, mentre gli handler —
che richiamano `_slot_turno()` — leggono il **vincitore**. Conseguenza: la
richiesta scritta dal turno perdente **non è visibile**, e il gate si comporta
come se non ci fosse un turno di chat (rifiuto o valore vuoto).

**Misura (600 round × 8 thread, `sys.setswitchinterval(1e-6)` per forzare
l'interleaving):**

| pattern | round con oggetti distinti |
|---|---|
| pigro `get → set` (il precedente) | **25 / 600** |
| in quei 25 round, scrittura non raggiungibile tramite il riferimento finale | **25 / 25** |
| corretto (`setdefault`) | **0 / 600** |

---

## 2. Correzione minima applicata

1. **`__init__`**: il riferimento nasce lì, come proposto —
   `self._turno = threading.local()`. Il percorso di produzione **non tocca mai**
   il ramo pigro.
2. **Ramo di compatibilità** (necessario perché i test costruiscono il
   `Controllore` con `__new__`, senza `__init__`): la creazione passa da
   `get → set` a **`dict.setdefault`**, che per una dict ordinaria è un'unica
   operazione in C **senza rilascio del GIL** → due thread che arrivano insieme
   ricevono **lo stesso oggetto**.

```python
slot = self.__dict__.get("_turno")
if slot is not None:
    return slot
return self.__dict__.setdefault("_turno", threading.local())
```

**Nessun lock, nessuna coda, nessun nuovo decisore.** Tutto il resto della
soluzione B è **invariato** (`_inoltra` wrapper + `finally`, `_inoltra_turno`,
i due handler che leggono dallo slot).

---

## 3. File modificati e versioni

| file | da → a | delta |
|---|---|---|
| `isola/isola_controllore.py` | `1.5.1` → **`1.5.2`** | **+29 / −7 righe** vs upstream HEAD: una riga in `__init__`, 3 nel ramo pigro, 2 docstring, resto changelog + versione |
| `tools/test_diagnosi_tool.py` | 27 → **35 verifiche** | nuova sezione **R** (R0a-R0c, R1-R3) |
| `tools/test_afk · test_condivisa · test_h24 · test_p5 · test_problemi` | asserzioni | solo `version: 1.5.2` del Controllore |

**Non toccati:** prompt, schema degli strumenti, `isola_llm.py`, altri moduli,
`save_visual_note`, guard `invia_in_thread()` (che continua a scartare i messaggi
concorrenti).

**Verifica di perimetro:** diff contro upstream HEAD (`a36fddd`) → le uniche righe
di codice cambiate sono `self._turno = threading.local()` in `__init__` e il
`return self.__dict__.setdefault(...)`; **nessuna `Lock()` aggiunta**;
`_chat`, `contesto_assenza`, `registra_decisione_afk`, `registro_azioni`,
`invia_in_thread`, `_avanza_azioni` sono **identiche** a upstream (confronto
md5 dei corpi). `py_compile` su 20 file: **OK**.

> Nota: upstream HEAD (`a36fddd` *Add files via upload*) contiene già la
> soluzione B 1.5.1 — quindi il delta locale di questo giro è **solo** la
> correzione 1.5.2.

---

## 4. Test eseguiti

### 4.1 Suite `tools/test_diagnosi_tool.py` → **35 OK, 0 FAIL**

| # | verifica | esito |
|---|---|---|
| **R0a** | replica del pattern pigro `get → set`, 8 thread × 600 round | **OK** — **25/600** round con oggetti distinti (rischio confermato) |
| **R0b** | in quei round, la scrittura del thread perdente non è raggiungibile dal riferimento finale | **OK** — **25/25** |
| **R0c** | `_slot_turno()` corrente, ramo di compatibilità forzato (`__dict__.pop("_turno")`) | **OK** — **0/600** divergenze |
| **R1** | `__init__` contiene `self._turno = threading.local()` | **OK** |
| **R1b** | nessun `self.__dict__["_turno"] =` residuo; presente il `setdefault` | **OK** |
| **R1c** | nessun lock introdotto per lo slot | **OK** |
| **R2** | oggetti costruiti **senza** `__init__`: stesso slot, nessuna eccezione | **OK** |
| **R3** | due turni sovrapposti (barriera + 50 ms) sullo stesso Controllore: ognuno rilegge **la propria** richiesta con `chat=True` | **OK** — `{'A': ('richiesta A', True), 'B': ('richiesta B', True)}` |
| B1 | due `_inoltra()` reali concorrenti: nessuna contaminazione | **OK** |
| B2a-c | `avvia_azione_fisica` e `gestisci_chiarimento_attivita` ricevono la richiesta del proprio turno | **OK** |
| B2d-e | fuori turno entrambi rifiutano; leggono solo lo slot | **OK** |
| T2 · T4 · T5a-e | gate, payload con tutti i tool, wrapper con `finally`, `_voce_isola` | **OK** |
| C1a-c | stessa `Conversazione` su 2 thread | **OK** |
| C2a-e | coda `IsolaLLM` (6 thread): max parallelo **1**, payload invariati, 6 echi | **OK** |

### 4.2 Regressione — fallimenti preesistenti vs introdotti

| suite | esito | classe |
|---|---|---|
| `test_diagnosi_tool` | **35 OK, 0 FAIL** | verdi |
| `test_pannelli` (statica) | **833 OK, 13 FAIL — identici al repository di partenza** | preesistenti |
| `test_ricordi` · `test_diag` | **79/0 · 37/0** | verdi |
| `test_p5` | **67 OK, 2 FAIL** — `T4c` (contesto in `_chat`), `V6 lock sempre 3` | **preesistenti**: `with self._mx_avanzamento` è **7** sia in upstream sia nel mio file; il test si aspetta 3 → asserzione non allineata all'import |
| `test_problemi` | **31 OK, 4 FAIL** — `3a`, `3b`, `4a`, `4b` | preesistenti (post-import) |
| `test_memvisiva` | **42 OK, 2 FAIL** — `6a` (`0.2.0` vs reale `0.3.0`), `6c` (`0.5.2`/`1.5.1` vs `0.6.2`/`2.3.0`) | preesistenti (versioni dell'import) |
| `test_separazione` | **29 OK, 1 FAIL** — `8 versioni` (stesso motivo) | preesistente |
| `test_condivisa` · `test_afk` · `test_h24` · `test_p6` | crash su simboli rimossi upstream (`richiedi_iniziativa`, `AFK_SYSTEM_PROMPT`, `RIPRESA_SYSTEM_PROMPT`, `_iniziativa` nella shell) | preesistenti |

**0 fallimenti introdotti da questa modifica**, provato in tre modi: delta di 29+/7−
righe confinato a `__init__`/`_slot_turno`/changelog; nessuna `Lock()` aggiunta e
conteggio `with self._mx_avanzamento` invariato (7 = 7); le 6 funzioni vicine
sono **bit-identiche** a upstream. Le asserzioni di versione toccate riguardano
solo il Controllore.

---

## 5. Limiti

1. **Nessun test runtime con LM Studio o finestra reale** — rimandato alla
   sessione separata sul PC, come richiesto.
2. **R0a/R0c sono misure probabilistiche**: l'interleaving è forzato con
   `sys.setswitchinterval(1e-6)`, quindi la frequenza reale in produzione è più
   bassa, non nulla. **R0c** (0/600) è un'osservazione, non una prova formale di
   atomicità: la garanzia poggia su `__init__` (che elimina il ramo pigro in
   produzione) e sulla natura di `dict.setdefault` su dict ordinarie.
3. R3 usa un Controllore senza `__init__` (ramo di compatibilità) e due thread:
   copre l'interleaving, non il carico reale.
4. Le suite non allineate all'import restano tali (9 problemi in §4.2): il
   riallineamento è fuori perimetro.
5. **`save_visual_note` non è toccato né risolto** (cause P1/P2 del report
   precedente).

---

## 6. Stato

**Correzione 1.5.2 applicata e verificata: il rischio segnalato da Emi era
concreto (25/600 round divergenti con il pattern precedente) ed è eliminato —
lo slot nasce in `__init__` e il ramo di compatibilità usa `dict.setdefault`
(0/600 divergenze). `test_diagnosi_tool` 35/35, regressione senza fallimenti
introdotti, delta confinato a 29+/7− righe nel solo `isola_controllore.py`.**

**Non eseguito e quindi non dichiarato superato:** il test reale con LM Studio.
