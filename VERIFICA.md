# VERIFICA — Fase AFK 1.5.0: due correzioni mirate

**Data:** 16-12-2026 · **3 file sorgente modificati · `test_afk` 62/62 (era 49) · totale 578 verifiche, 0 FAIL (più i 13 FAIL preesistenti di `test_pannelli`).**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. File modificati e versioni

| file | da → a | correzione |
|---|---|---|
| `isola/isola_pianificatore.py` | `0.13.0-afk` → **`0.13.1`** | **(2)** `sanitize_afk()` rigorosa |
| `isola/isola_customtkinter.pyw` | `1.5.0` → **`1.5.1`** | **(1)** `_iniziativa()`: motore **prima**, memoria **poi** + difesa sulle risposte malformate |
| `isola/isola_controllore.py` | `0.9.0` → **`0.9.1`** | **(1)** `registra_decisione_afk(..., avviata, motivo)`: stato mai anticipato |
| `tools/test_afk.py` | 49 → **62 verifiche** | nuove sezioni 8 (stato di avvio) e controlli 1j2-1j5 (validazione) |
| 8 file di test | asserzioni | solo allineamento versioni |

**Non toccati:** flusso delle richieste dirette di Emi (`plan_action`, `plan_next_phase`, `append_phase`, `start_generated`, `start_staged`), Pensieri (`isola_cognitive_engine.py 0.7.2`), H24, sospensione/riprresa, memoria esistente (formato dei record AFK **invariato**), `isola_llm.py 0.1.2` (worker e priorità), nessuna nuova chiamata a Gemma.

---

## 2. Correzione 1 — memoria della decisione e avvio effettivo

**Prima (difetto):** in `_iniziativa()` `avviata` veniva calcolato come `azione and attivita` e la memoria/TAB venivano scritti **prima** di `start_afk()`: se il motore rifiutava, il registro diceva «avviata» e il TAB «attività avviata».

**Ora (`isola_customtkinter.pyw 1.5.1`, `isola_controllore.py 0.9.1`):**

```
1. validazione della risposta (azione booleana, decisione nei due valori)
2. controlli Emi / episodio attivo          → come prima
3. PRIMA  start_afk()  → event.ok
4. POI    registra_decisione_afk(decisione, attivita, frase,
                                avviata=event.ok, motivo=event.reason)
```

| esito | memoria (riga `Avvio:`) | TAB AZIONI (`stato`) |
|---|---|---|
| motore accetta | `Avvio: si` | **attività avviata** |
| motore rifiuta | `Avvio: non partita (active_episode)` | **attività non partita** |
| Gemma non sceglie nulla | `Avvio: nessuna attivita` | **nessuna attività** |

- La **decisione resta sempre registrata** (anche quando non si fa nulla).
- **Mai** «avviata» prima della conferma del motore: l'ordine è verificato da test (`["start_afk", "registra"]`).
- **Formato della memoria AFK invariato**: stesse quattro etichette (`Decisione AFK:` · `Attivita':` · `Isola:` · `Avvio:`); cambia **solo** il valore della riga `Avvio:`, che è lo strettamente necessario a correggere lo stato di avvio.
- Doppia difesa: una risposta con `azione` non booleana o `decisione` fuori campo **non avvia nulla e non viene registrata**.

---

## 3. Correzione 2 — validazione rigorosa di `sanitize_afk()`

**Prima (difetto):** `azione = bool(raw.get("azione", …))` → `bool("false")` è **True** (avvierebbe un'attività che il modello aveva negato); una `decisione` mancante o fuori campo veniva **trasformata in `tempo_libero`**.

**Ora (`isola_pianificatore.py 0.13.1`):**

| campo | regola | esito |
|---|---|---|
| `decisione` | stringa **e** ∈ {`condivisa`, `tempo_libero`} | altrimenti **`None`** (mai conversione automatica) |
| `azione` | **booleano JSON effettivo** (`isinstance(…, bool)`) | `"true"`, `"false"`, `1`, assente → **`None`** |
| `attivita` / `frase` | clip come prima; `azione=true` senza attività → `azione=false` | invariato |
| risposta malformata | `None` | `_iniziativa()` esce: **nessun avvio, nessuna registrazione** |

La distinzione **condivisa / tempo_libero** resta intatta e i due valori sono gli unici ammessi.

---

## 4. Test eseguiti e risultati

### 4.1 Automatici (eseguiti qui, stub, **nessun LM Studio**)

| suite | esito |
|---|---|
| **`tools/test_afk.py`** | **62 OK, 0 FAIL** (era 49 → **+13**) |
| `tools/test_problemi.py` | **35 OK, 0 FAIL** |
| `tools/test_condivisa.py` | **111 OK, 0 FAIL** |
| `tools/test_memvisiva.py` | **44 OK, 0 FAIL** |
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** (1 esecuzione su 2 a 46/1 con `9b`, nota aleatoria già documentata) |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| **totale suite** | **578 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `py_compile` dei 3 file toccati | **OK** |

**Test nuovi per la correzione 1 (sezione 8, con Controllore e Memoria REALI):**

| # | verifica | esito |
|---|---|---|
| 8a | avvio rifiutato → la decisione resta e la riga dice `Avvio: non partita (active_episode)` | **OK** |
| 8b | TAB: `stato == "attività non partita"` | **OK** |
| 8c | ordine **motore poi memoria** (`["start_afk", "registra"]`) — mai anticipato | **OK** |
| 8d | l'attività rifiutata non compare fra quelle avviate | **OK** |
| 8e | avvio riuscito → `Avvio: si` + `attività avviata` | **OK** |
| 8f | Gemma non sceglie → decisione conservata con `nessuna attivita` | **OK** |
| 8g | `azione` = stringa `"true"` → **nessun avvio, nessuna registrazione** | **OK** |
| 8h | `decisione` fuori campo → **nessun avvio, nessuna registrazione** | **OK** |
| 8i | nessuna decisione utilizzabile → nessun avvio, nessuna registrazione | **OK** |

**Test nuovi per la correzione 2 (1j-1j5, più quelli preesistenti):** decisione fuori campo → `None` · decisione mancante → `None` · `azione` stringa (`"false"`, `"true"`) → `None` · `azione` assente o numerica → `None` · distinzione condivisa/tempo libero intatta · `None`/stringa di risposta → `None` (1i) · senza attività → `azione=false` (1h) · distinzione fra le due situazioni nel prompt (1k).

**Invariati e rieseguiti verdi:** i 9 casi della Fase AFK (lettura condivisa proseguita, tempo libero, residuo non più bloccato, Emi torna durante l'elaborazione → nessun avvio e **nessuna registrazione**, sospensione, richieste di Emi invariate, nessun episodio vuoto, decisione fuori dalla cronologia, TAB), più le invarianze 4j-4p.

### 4.2 Verifiche runtime con LM Studio — **NON ESEGUITE**

**Non eseguito:** nessuna prova con LM Studio in questa sessione (nessuna nuova chiamata a Gemma, nessuna finestra). Quindi **non dichiaro verificato** il comportamento reale del modello su `decisione`/`azione`/`frase`, né l'AFK a finestra accesa. Restano aperte tutte le prove pratiche di `ANALISI` sez. 4.

---

## 5. Limiti residui

1. La riga `Avvio:` è l'unico campo della memoria AFK cambiato: i record **vecchi** (`Avvio: si/nessuna attivita`) restano leggibili e non vengono riscritti.
2. Se il motore rifiuta, **la decisione viene registrata ma l'attività non resta tracciata altrove** (nessun retry): il TAB e la memoria dicono «non partita», la ripresa resta manuale.
3. `sanitize_afk` è ora severa: una risposta di Gemma con `decisione` scritta diversamente (es. `shared`) viene **scartata** → nessun avvio, nessuna registrazione (comportamento sicuro, ma può silenziare un errore di formato del modello: va osservato in provini).
4. Nessuna prova runtime con LM Studio (vedi 4.2).
5. `test_p6` 9b resta aleatoria; `ANALISI_riutilizzo_cervello.txt` non aggiornato.

---

## 6. Stato

**Due correzioni mirate completate: `isola_pianificatore.py 0.13.1` (validazione rigorosa),
`isola_customtkinter.pyw 1.5.1` + `isola_controllore.py 0.9.1` (stato di avvio coerente
col motore). `test_afk` 62/62, regressione 578/578, `test_pannelli` invariato,
formato della memoria AFK invariato.**

**Non eseguito e quindi non dichiarato verificato:** qualsiasi prova runtime con LM Studio.
