# VERIFICA — TAB AZIONE senza dicitura tecnica + un solo saluto dopo lo spostamento

**Data:** 16-12-2026 · **2 file sorgente (`0.9.1 → 0.9.2`) · `test_fumetti` 34/34 · totale 612 verifiche, 0 FAIL · 13 errori preesistenti invariati.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Modifica 1 — TAB AZIONE: rimossa «PASSAGGI REGISTRATI»

**File:** `isola/isola_finestra_qt_modificato.py` (`0.9.1 → 0.9.2`), funzione `_aggiorna_azione()`, ramo `if progressivo:` (riga ~1860).

**Prima:**
```python
lay.addWidget(self._titolo_gruppo(
    f"PASSAGGI REGISTRATI  ·  {len(completati_progressivi)} completati",
    QT_MUTED))
```
**Ora:** riga rimossa (commento al suo posto). **Restano invariati** l'intero ciclo
`for i, p in enumerate(completati_progressivi, start=1)`, il testo di ogni passo
(`display`/`testo`), i dettagli (`meta.intent`, `meta.luogo` per `muovi`), il
contenitore `if progressivo:` / `if completati_progressivi or piano:` e lo
`addSpacing(6)`. Nessuna altra etichetta toccata.

Nessun test citava quella dicitura (verificato prima: 0 occorrenze in `tools/` e `src/`).

---

## 2. Modifica 2 — doppia comunicazione dopo uno spostamento

**File:** `isola/isola_controllore.py` (`0.9.1 → 0.9.2`), funzione `_saluta_ricongiungimento()`.

**Ciclo ricostruito:** il fronte è `(stato precedente ≠ CONSENTITA) → (stato attuale = CONSENTITA)` **con la stanza di ISOLA cambiata** (cioè è Isola ad essersi mossa). Il saluto scatta subito dopo `_avanza_azioni()` nel `tick()`.

**Intervento (un solo blocco, inserito prima del guard `sta_scrivendo`):** si legge l'**origine dell'episodio che ha compiuto il movimento** (`requester` + `richiesta`, con `partenza` come contesto del movimento):

| caso | condizione | comportamento |
|---|---|---|
| **(a) spostamento chiesto da Emi** | `requester == "emi"` **oppure** `richiesta` non vuota | **nessun secondo saluto**: la risposta iniziale in chat (ramo azione di `_inoltra`) resta l'unica; il fronte è **già consumato** alla lettura, quindi nessun ritentativo al tick dopo |
| **(b) spostamento autonomo** (rumore, iniziativa) | `requester == "isola"` e `richiesta` vuota | **saluto spontaneo invariato** |

**Non è disattivato nulla globalmente**: il metodo tiene tutti i guard originali
(prima lettura, ancora separati, già insieme, Emi entrata da Isola, voce in corso)
e la modifica è **prima** solo del blocco che decide se parlare.

---

## 3. Verifiche — test automatici (`tools/test_fumetti.py`, **34 OK / 0 FAIL**)

**TAB AZIONE (sez. 6):**

| # | verifica | esito |
|---|---|---|
| 6a | dicitura «PASSAGGI REGISTRATI» assente dal sorgente | **OK** |
| 6b | ciclo dei passaggi completati invariato | **OK** |
| 6c | testo (`display`/`testo`) e dettagli (`intent`, `→ luogo`) invariati | **OK** |
| 6d | l'elenco resta dentro il ramo progressivo | **OK** |

**SALUTO DI RICONGIUNGIMENTO (sez. 7):**

| # | verifica | esito |
|---|---|---|
| 7a | **richiesta di spostamento nella stanza di Emi → una sola risposta in chat** (nessun secondo saluto) | **OK** |
| 7b | il fronte resta consumato (nessun ritentativo al tick successivo) | **OK** |
| 7c | **spostamento autonomo dopo un rumore con ricongiungimento → saluto spontaneo ancora presente** | **OK** |
| 7d | già insieme → nessun fronte, nessun saluto (invariato) | **OK** |
| 7e | ancora separati → nessun saluto (invariato) | **OK** |
| 7f | è Emi entrata dalla stanza di Isola → nessun saluto (invariato) | **OK** |

Più le 24 verifiche precedenti su a capo/paragrafi/markup/animazione e le
invarianze (versioni, pannello Pensieri intatto, costanti `ANIM_*` invariate,
prompt/motore/conversazione/memoria non toccati, `py_compile`).

### Regressione

| suite | esito |
|---|---|
| `test_fumetti.py` | **34 OK, 0 FAIL** |
| `test_pannelli.py` (statica + simulazione finestra) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `test_condivisa.py` | **111 OK, 0 FAIL** |
| `test_afk.py` | **62 OK, 0 FAIL** |
| `test_problemi.py` | **35 OK, 0 FAIL** |
| `test_ricordi.py` | **79 OK, 0 FAIL** |
| `test_memvisiva.py` | **44 OK, 0 FAIL** |
| `test_h24.py` · `test_p5.py` · `test_p6.py` · `test_separazione.py` · `test_diag.py` | **64 · 69 · 47 · 30 · 37 — 0 FAIL** |
| **totale suite** | **612 OK, 0 FAIL** |

Le suite che controllano la presenza di `def _saluta_ricongiungimento`
(`test_diag`, `test_h24`, `test_p5`, `test_p6`, `test_separazione`) restano verdi:
la funzione esiste e la sua firma è invariata.

---

## 4. Prove runtime reali — **NON ESEGUITE**

**Non eseguito in questa sessione:**
- una richiesta vera di spostamento nella stanza di Emi con la **finestra accesa**
  (per osservare che in chat arrivi **una sola** risposta);
- uno spostamento autonomo reale con **LM Studio** acceso (per vedere il saluto
  spontaneo prodotto da Gemma);
- la resa visiva del TAB AZIONE a video.

**Non dichiaro quindi verificato** il comportamento reale con modello e finestra:
tutte le verifiche qui sono **automatiche** (sorgente + oggetti finti + suite di
regressione). Restano aperte tutte le prove pratiche di `ANALISI` sez. 4.

---

## 5. Limiti

1. Il distinguo fra (a) e (b) si basa su `requester`/`richiesta` dell'episodio:
   un episodio AFK o autonomo con `richiesta` valorizzata **verrebbe trattato come
   richiesta** e non saluterebbe. Oggi `start_afk()` e `start_generated()` di
   Isola impostano `richiesta=""`, quindi il caso non si presenta — ma è il
   limite del criterio.
2. Se fra il movimento e il tick in cui scatta il fronte parte un **nuovo**
   episodio autonomo, l'origine letta sarebbe quella nuova (il saluto verrebbe
   emesso): accadrebbe solo con più tick di ritardo, perché il controllo è nel
   primo tick utile dopo l'avanzamento.
3. Il saluto passa comunque per `_voce_isola` (una chiamata a Gemma): la modifica
   decide **se** chiamarla, non cosa viene detto.
4. `PASSAGGI REGISTRATI` resta solo nel mio test (asserzione che non c'è più) e
   negli archivi storici di `docs/VERIFICA_archivio.md` (invariati).

---

## 6. Stato

**Due interventi completati: `isola_finestra_qt_modificato.py 0.9.2` (intestazione
tecnica rimossa, passaggi mantenuti) e `isola_controllore.py 0.9.2` (un solo
messaggio dopo lo spostamento richiesto da Emi, saluti spontanei intatti).
`test_fumetti` 34/34, regressione 612/612, i 13 errori preesistenti invariati.**

**Non eseguito e quindi non dichiarato verificato:** qualsiasi prova a finestra
accesa o con LM Studio.
