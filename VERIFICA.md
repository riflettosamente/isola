# VERIFICA — Regressione strumenti: due correzioni (commit storico e stato reale dei test)

**Data:** 18-12-2026 · **nessun codice applicativo modificato · nessuna soluzione applicata · 21 verifiche eseguite localmente, 0 FAIL.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Correzione 1 — confronto Git sul commit corretto

### 1.1 Il commit

| | |
|---|---|
| **hash completo** | **`da7e08b9eb037546a0f96d04fff26a62c884187c`** |
| soggetto | *«Correggere il routing tra MemoryVision e azioni fisiche»* |
| data | 2026-12-18 16:58:57 +0100 |
| esiste? | **SÌ** — verificato con `git log -1 <hash>` (clone completo, 260 commit) |
| relazione con HEAD | **ancestro diretto** (`git merge-base --is-ancestor` → vero) |
| distanza | **63 commit** fino a HEAD (`248b2d3`) |

**Correzione della correzione:** nella versione precedente avevo usato `9590128`
(«Estrarre la validazione pura dei piani (#5)») come sostituto. Quel commit è in
realtà **il figlio immediato di `da7e08b9`** (è il primo della lista
`da7e08b9..HEAD`): il mio confronto partiva quindi **un commit dopo** quello
richiesto e ne saltava uno solo. Ora il confronto parte da `da7e08b9`.

### 1.2 `git diff --stat da7e08b9…HEAD`

```
ROADMAP_ISOLA.md                      |   21 +-
VERIFICA.md                           |  329 +++---
docs/VERIFICA_MENTE_CORPO_CHAT.md     |  163 ++   (nuovo)
isola_controllore.py                  | 1979 ++++++++++------------------
isola_conversazione.py                |   66 +-
isola_customtkinter.pyw               |  664 ++++--------
isola_pianificatore.py                |  616 +------
isola_validazione_piano.py            |  149 ++   (nuovo)
tests/test_isola_validazione_piano.py |  123 ++   (nuovo)
9 files changed, 2197 insertions(+), 1913 deletions(-)
```

**Il Controllore è il file più toccato (1979 righe cambiate)**: la finestra
temporale della regressione coincide con la migrazione «mente-corpo».

### 1.3 Attribuzione delle regressioni — baseline corretta (`da7e08b9…HEAD`)

| regressione | commit introduttivo (verificato con `git log -S`) | riferimenti |
|---|---|---|
| **D1** — gate che rifiuta il tool fisico con flag `False` | **`be2434b`** *«Portare la decisione delle azioni nel turno di Isola (#6)»*, raffinato da **`f5e0dae`** | `isola_controllore.py:3258`, `:3354`, `:3799`, `:3807` |
| **D2** — `_voce_isola` offre tutti i tool con flag `False` | **`be2434b`** (nasce il flag) + filtro **mai introdotto** nel resto della finestra | `:3599` |
| **D3** — system prompt cambiato (blocco «[Decisione ed esecuzione delle azioni fisiche]») | **`4dc800f`** *«Rendi esplicito il passaggio dalla decisione fisica al tool»* (unico commit che lo introduce, dentro la finestra) | `isola_conversazione.py:316` |
| **D4** — `_richiesta_corrente` campo singolo, senza lock | **`be2434b`** (`+self._richiesta_corrente = testo`, `+flag = True`) | `:3759`, `:3799`, `:3807` |
| **D5** — +3 thread e 4 turni interni a priorità chat (`threading.Thread` **8 → 11**) | **`07f0e2a`**, **`131e81c`**, **`d5ac76a`**, **`2aa1986`**, **`7bf7ec2`** (tutti con `strumenti_consentiti`) · **`c849c41`/`0481594`** (decisioni progressive nel turno) · **`087c7b8`/`6fbd11f`** (serializzazione) | filtri `:1568, :1968, :2115, :2693` |
| (nota) | **`71b413d`** *«Rimuove l'ingresso H24 legacy del CicloPonte»* → causa il crash delle nostre suite (`CicloPonte` senza `richiedi_iniziativa`) | — |
| (nota) | **`9590128`** estrae `isola_validazione_piano.py` (−616 righe dal Pianificatore) | — |

---

## 2. Correzione 2 — stato reale della suite dei 21 test

**La suite NON è disponibile su GitHub.** Fatti verificati:

| verifica | esito |
|---|---|
| `tools/test_diagnosi_tool.py` esiste **nel workspace** | **SÌ** — 419 righe, 15.013 byte, Python 3.11.2 |
| il workspace è un repository git? | **NO** — `git rev-parse --show-toplevel` → *fatal: not a git repository*; **nessun remote** configurato |
| cosa è tracciato su GitHub | **32 file**; l'unico test è `tests/test_isola_validazione_piano.py` — **la cartella `tools/` non esiste affatto nel repository** |
| è stato committato? | **NO** — e **non è committabile da qui** (niente `.git`, niente remote, niente credenziali) |

**Dichiarazione esplicita:** `tools/test_diagnosi_tool.py` **non è riproducibile
dal repository GitHub**. Chi clona `riflettosamente/isola` **non la trova**.

### 2.1 Come sono stati eseguiti i 21 test (riproducibili solo in questo workspace)

```bash
# ambiente: Python 3.11.2, dipendenze esterne STUBATE nel test
# (pydantic, requests, PySide6, bs4, duckduckgo_search) — nessuna rete, nessun LM Studio
python3 tools/test_diagnosi_tool.py
# atteso:  DIAGNOSI TOOL — RISULTATO: 21 OK, 0 FAIL
```

Il file (419 righe) fa, in ordine: **T2** gate di `avvia_azione_fisica` con
flag `False`/`True` su un `Controllore` costruito con `__new__` + attributi finti ·
**T3** `_inoltra()` con `_chat` intercettato (turno singolo e **due thread** sullo
stesso Controllore, per la sovrascrizione di `_richiesta_corrente`) · **T4**
`Conversazione.rispondi()` reale con LLM finto e 3 strumenti registrati ·
**T5** corpo di `_voce_isola` (statico) + rifiuto del handler con flag `False` ·
**C1** due thread sulla **stessa** `Conversazione` · **C2** coda `IsolaLLM` reale
con `requests.post` finto e 6 thread (serializzazione, payload, echi).

**Per renderla riproducibile da GitHub** serve committare e pushare il file —
operazione che **non posso eseguire da questo workspace** (nessun repository git).
Finché non avviene, i risultati dei 21 test vanno letti come **eseguiti qui, non
verificabili da chi clona**. *(Da decidere: aggiungere `tools/` al repository, o
spostare la suite in `tests/` accanto a `test_isola_validazione_piano.py`.)*

---

## 3. Risultati (eseguiti in questo workspace)

**`python3 tools/test_diagnosi_tool.py` → 21 OK, 0 FAIL**

| blocco | esito |
|---|---|
| **T2a** flag `False` → `{"avviata": false, "motivo": "Lo strumento è disponibile solo durante una richiesta chat di Emi."}` · **T2b** flag `True` → gate non scatta | **OK** |
| **T3a** entrambe le `_chat()` con flag `True` e richiesta corretta · **T3b sovrascrizione di `_richiesta_corrente` fra due turni concorrenti** · **T3c flag azzerato da un altro turno** | **OK** |
| **T4a-c** payload con tutti i tool, nessun filtro, blocco prompt presente | **OK** |
| **T5a-e** `_voce_isola`: no flag, no filtro, `rispondi(solo_isola=True)`, handler rifiutato | **OK** |
| **C1a-c** stessa `Conversazione` su 2 thread: 0 eccezioni, nessun incrocio | **OK** |
| **C2a-e** coda `IsolaLLM` con 6 thread: max parallelo **1**, payload invariati, 6 echi = 6 richieste | **OK** |

**T3b/T3c restano confermati tra i problemi dimostrati** (come richiesto): campi
singoli senza lock, `_richiesta_corrente` (`:3759`) e `_azione_chat_abilitata`
(`:3799`) azzerati dal `finally` (`:3807`) alla fine del turno altrui; i gate
(`:3258`, `:3354`) possono leggere il valore di un altro turno.

**Altre suite locali (allineate al workspace):** `test_condivisa 111` ·
`test_afk 62` · `test_problemi 35` · `test_memvisiva 44` · `test_ricordi 79` ·
`test_h24 64` · `test_p5 69` · `test_p6 47` · `test_separazione 30` ·
`test_diag 37` · `test_pannelli 833 OK / 13 FAIL` (identici al baseline).
**Anche queste suite vivono solo nel workspace**: su GitHub esiste solo
`tests/test_isola_validazione_piano.py`.

---

## 4. Sintesi: dimostrato vs ipotesi

**Dimostrato:** D1 (gate con flag `False`) · D2 (offerta senza filtro in
`_voce_isola`) · **D4/T3b-T3c (concorrenza sui campi di stato)** · T4 (nessun
filtro nella chat ordinaria) · C1 (istanza `Conversazione` condivisa sicura) ·
C2 (coda `IsolaLLM` serializzata e non alterata).
**D3 e D5** sono fatti di codice (commit e conteggi), il loro **effetto sul
modello** resta un'ipotesi.

**Ipotesi aperte (richiedono il PC):** P1 nessun `tool_calls` · P2 il prompt
(`4dc800f`) altera il comportamento · P3 i nuovi thread ritardano la coda ·
P4 `max_tokens=1024` tronca gli argomenti · P5 il rifiuto di D1 si verifica in
esecuzione reale.

**Esclusi:** registrazione strumenti · filtro `strumenti_consentiti` sulla chat
ordinaria · flag `False` nella risposta a Emi · perdita di `tool_calls` nel
formato standard · blocco di `save_visual_note` (non legge il flag) · rilascio
del flag (`try/finally`) · annullamento reciproco chat/turni interni · struttura
del ciclo dei tool.

**Per `save_visual_note`:** D1-D5 **non** lo spiegano → causa resta P1/P2.

---

## 5. Soluzioni e limiti

**Nessuna soluzione applicata**, come richiesto (nessun codice applicativo
modificato in questo giro). Restano in attesa della conferma di **P1/P5**:
B1 (`tool_calls` in entrambe le posizioni), B2 (`max_tokens` dedicato con i
tool), allineamento offerta/flag.

**Limiti:** prove con oggetti/LLM finto, **nessuna con LM Studio o finestra
reale**; suite **non disponibili su GitHub** (vedi sez. 2); concorrenza esercitata
con 2 e 6 thread; le suite `test_condivisa/afk/problemi/h24/p6` restano non
allineate al codice importato (lacuna già documentata).

---

## 6. Stato

**Due correzioni applicate: confronto Git rifatto su `da7e08b9eb037546a0f96d04fff26a62c884187c`
(63 commit fino a HEAD) con attribuzione aggiornata; stato reale della suite
documentato (locale, non su GitHub, non riproducibile da chi clona). 21/21 verifiche
eseguite localmente. T3b/T3c confermati come problema dimostrato. Nessun codice
modificato, nessuna soluzione applicata.**
