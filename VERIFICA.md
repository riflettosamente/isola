# VERIFICA — Pulizia codice Python, Lotto 5

**Data:** 16-12-2026 · **1 metodo rimosso (`Memoria.verifica_webui_db_non_toccato()`) · nessun'altra cancellazione · 578 verifiche, 0 FAIL · 13 errori preesistenti invariati.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Rimosso

| file | membro | righe |
|---|---|---|
| `isola/isola_memoria.py` | `Memoria.verifica_webui_db_non_toccato()` | 7 (def + docstring + dict) |

**Corpo rimosso** (dichiarativo, nessuna I/O):

```python
return {"database": DATABASE_OWUI_VIETATO, "aperto": False,
        "nota": "mai aperto da questo modulo (per costruzione)"}
```

**Evidenze prima della rimozione:** **0 chiamate** in `isola/`, `tools/`, `src/`
(l'unica occorrenza era la `def` stessa); nessun `getattr`, nessun test, nessun
callback. Restano solo menzioni storiche in `docs/VERIFICA_archivio.md` e la copia
scaricabile `public/files/isola_memoria.py:711` (**non toccata**, vincolo).

**Non toccato:**

- **protezione reale di `webui.db`**: `isola_webui.py` resta con
  `sqlite3.connect("file:…?mode=ro", uri=True)` (`:95`) + `PRAGMA query_only = ON`
  (`:97`) + errore se il file manca — **verificato presente e invariato**;
- **`DATABASE_OWUI_VIETATO`** (`isola_memoria.py:121`): **resta e resta usato**
  — `:674` (rifiuto del percorso nel caricamento) e `:822` (stampa diagnostica).
  La rimozione del metodo **non** ha orfano la costante;
- logica di memoria, azioni, posizioni, UI, file della preview, copie scaricabili.

Un solo commento documenta la rimozione nel punto esatto (riga 771).

---

## 2. Candidati verificati in questo lotto (nessuna rimozione)

| candidato | richiami diretti | usi dinamici / callback | test | dipendenze | **stato** |
|---|---|---|---|---|---|
| `Presenza.stessa_stanza` (`isola_posizioni.py:76`) | 0 chiamate con `()` | **è una `@property`**: si legge `p.stessa_stanza` | **`test_pannelli:6044, 6053, 6064`** (3 asserzioni) | nessuna | **DA PRESERVARE** — *correzione dell'inventario precedente, che l'aveva classificata NON REFERENZIATA perché cercava `stessa_stanza(`* |
| `ChatBridge.diagnostics` (`isola_chat_ponte.py:364`) | 1: `isola_pensiero.pyw:4834` | nessun altro | 0 | solo l'archetipo (**non importato da nessuno**) | **LEGACY** — da rivalutare con il destino di `isola_pensiero.pyw` |
| `Impulsi._carica_stato` (`impulsi_isola.py:217`) | **0** | nessuno (`__init__` non lo chiama) | 0 (i test di `impulsi` toccano `frase_desiderio`, `LIMITE_FRASE`, `ESPRESSIONI_DESIDERIO`) | nessuna | **NON REFERENZIATO + DIFETTO LATENTE — DA APPROFONDIRE** (vedi §3) |
| `ActionEngine.resume_generated` (`isola_azioni.py:807`) | 1: `isola_pensiero.pyw:4127, 4684` | nessun altro | 0 | solo l'archetipo | **LEGACY** (rischio medio-alto: ANALISI §6.1, ciclo imprevisto→ripresa non collegato) |
| vecchi metodi CTk di `isola_ui.py`: `_chiudi`, `_programma_ridimensiona`, `_ridimensiona_fumetti`, `_giu` | 0 chiamate con `()` | **tutti e quattro usati come callback Tk**: `protocol("WM_DELETE_WINDOW", self._chiudi)` (`:688`), `tela.bind("<Configure>", self._programma_ridimensiona)` (`:1024`), `self.after(120, self._ridimensiona_fumetti)` (`:2107`), `self.after_idle(_giu)` + `self.after(60, _giu)` (`:2120-2121`) | `test_pannelli` ne verifica il sorgente | nessuna | **DA PRESERVARE** — *falsi positivi dello scan statico, che cercava `nome(`* |

**Nessuno di questi è stato eliminato o modificato in questo lotto.**

---

## 3. `Impulsi._carica_stato`: analisi della perdita di ripristino (non corretta)

**Cosa fa lo stato persistente.** `Impulsi` deduplica i desideri già pubblicati in
`isola_desideri.jsonl` (`STATE_FILE`): `_salva_stato()` (`:229`) **scrive** gli ID
visti ed è chiamato in tre punti (`:259`, `:292`, `:300`). `_carica_stato()`
(`:217`) **leggerebbe** quel file e restituirebbe l'insieme degli ID.

**Il fatto:** `_carica_stato()` **non viene mai invocata** (0 riferimenti;
`__init__` inizializza `self._pubblicati = None` e non legge nulla).

**Conseguenza verificata leggendo `passaggio()`** (`:236`):

```python
if self._pubblicati is None:
    # PRIMO AVVIO: si segna tutto SENZA pubblicare...
    self._pubblicati = {id di TUTTI i record attuali}
    self._salva_stato(); return 0
```

Quindi, **dopo un riavvio**:

1. lo stato su disco (`isola_desideri.jsonl`) viene **riscritto ma mai letto**;
2. il codice cade nel ramo «primo avvio» e marca come **già visti tutti i
   pensieri presenti in quel momento**;
3. **i pensieri arrivati mentre Isola era spenta non verranno mai pubblicati**
   (sono marcati al riavvio senza passare dal publisher) — che è esattamente ciò
   che il file di stato serviva a evitare: alla prima vera esecuzione il ramo
   «primo avvio» è corretto (niente diluvio storico), ai riavvivi successivi
   dovrebbe leggere lo stato e pubblicare solo i **nuovi**.

**Nota di equilibrio:** il comportamento attuale non è un crash né una perdita di
dati (i desideri non vengono duplicati, anzi: vengono **saltati**), ma è una
**perdita di pubblicazione** silenziosa. Correggerlo significherebbe chiamare
`_carica_stato()` in `passaggio()` prima del ramo «primo avvio» — **non fatto e
non corretto in questo lotto**, come richiesto.

---

## 4. Verifiche eseguite

| verifica | esito |
|---|---|
| Riferimenti residui a `verifica_webui_db_non_toccato` nel codice | **0** (solo il commento che documenta la rimozione) |
| Compilazione sintattica `py_compile isola/*.py isola/*.pyw` | **OK — 20 file** |
| Protezione `webui.db` (`mode=ro` + `PRAGMA query_only`) | **presente e invariata** (`isola_webui.py:95, 97`) |
| `DATABASE_OWUI_VIETATO` ancora usato | **SÌ** (`isola_memoria.py:674, 822`) |
| Altri file sorgente modificati | **nessuno** |

### 4.1 Regressione (test eseguiti)

| suite | esito |
|---|---|
| `test_condivisa.py` | **111 OK, 0 FAIL** |
| `test_afk.py` | **62 OK, 0 FAIL** |
| `test_problemi.py` | **35 OK, 0 FAIL** |
| `test_ricordi.py` | **79 OK, 0 FAIL** |
| `test_memvisiva.py` | **44 OK, 0 FAIL** |
| `test_h24.py` | **64 OK, 0 FAIL** |
| `test_p5.py` | **69 OK, 0 FAIL** |
| `test_p6.py` | **47 OK, 0 FAIL** |
| `test_separazione.py` | **30 OK, 0 FAIL** |
| `test_diag.py` | **37 OK, 0 FAIL** |
| **totale suite** | **578 OK, 0 FAIL** |

### 4.2 Errori preesistenti (riportati separatamente, non causati da questo lotto)

`tools/test_pannelli.py` → **833 OK, 13 FAIL** — **identici** a quelli del
repository di partenza (5 OWUI da `public/files/`, posizione di Emi nel system
prompt, 2 × `Controllore.azioni`, 2 × `SimpleNamespace`, piano/telemetria,
`QSizePolicy`). Non toccato, come da vincolo.

---

## 5. Tabella dei candidati ancora da valutare

| # | candidato | stato | nota |
|---|---|---|---|
| 1 | `Impulsi._carica_stato()` | **DA APPROFONDIRE** | difetto latente di ripristino (§3); non eliminare né correggere senza una decisione esplicita |
| 2 | `ActionEngine.resume_generated()` | **LEGACY** | solo archetipo; vincolato ad ANALISI §6.1 (ciclo imprevisto→ripresa) |
| 3 | `ChatBridge.diagnostics()` | **LEGACY** | solo archetipo |
| 4 | `isola_ui._chiudi`, `_programma_ridimensiona`, `_ridimensiona_fumetti`, `_giu` | **DA PRESERVARE** | callback Tk attivi — *falsi positivi dell'inventario* |
| 5 | `Presenza.stessa_stanza` | **DA PRESERVARE** | `@property` usata da `test_pannelli` — *correzione dell'inventario* |
| 6 | copie OWUI in `public/files/` (5) | **DA APPROFONDIRE** | risorse servite da `/api/download`; causa dei 5 FAIL OWUI |
| 7 | `impulsi_isola._carica_stato` (interno) | vedi #1 | stesso caso |
| 8 | resti della finestra CTk / `isola_ui` | **DA PRESERVARE** | vincolo + `TICK_MS` + 173 asserzioni di `test_pannelli` |

---

## 6. Limiti

1. **Analisi statica + test automatici**: nessuna prova con LM Studio o finestra
   reale (non necessaria per questa rimozione).
2. Gli usi esterni al backup non sono escludibili.
3. La correzione del ripristino di `Impulsi` **non è stata fatta** (esplicitamente
   fuori perimetro): il comportamento descritto al §3 resta tale e quale.
4. `public/files/`, `tools/test_pannelli.py`, `isola_pensiero.pyw`, `isola_ui.py`
   e gli altri moduli **non toccati**.

---

## 7. Stato

**Lotto 5 completato: rimosso esclusivamente `Memoria.verifica_webui_db_non_toccato()`
da `isola/isola_memoria.py` (0 chiamate, dict statico). Protezione di `webui.db`
e costante `DATABASE_OWUI_VIETATO` intatte. Cinque candidati verificati e
documentati (due reclassificati come DA PRESERVARE per usi reali, uno con difetto
latente segnalato). `py_compile` OK sui 20 file, 578/578 verifiche verdi,
13 errori preesistenti invariati. Nessun'altra cancellazione.**
