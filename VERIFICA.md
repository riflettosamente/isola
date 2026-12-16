# VERIFICA — A1: correzione minima applicata

**Data:** 16-12-2026 · **Intervento circoscritto: 3 file, scrittura atomica + motivo esplicito**
**Test: 15/15** · Nessun posizionale, nessun sistema di inizializzazione, nessun cambi a movimenti, memoria, H24, Pianificatore o OWUI.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Cosa è cambiato

| file | versione | cosa |
|---|---|---|
| `isola_azioni.py` | `0.9.6 → 0.9.7` | `_aggiorna_stanza()` scrive il txt con **temp + fsync + `os.replace`** · `import os` |
| `isola_finestra_qt_modificato.py` | `0.8.0 → 0.8.1` | `scrivi_posizione()` stessa scrittura atomica · `import os` |
| `isola_posizioni.py` | `0.4.0 → 0.4.1` | `leggi_presenza()` **nomina l'etichetta non valida** invece della stringa fissa |

Il pattern è **quello già in casa**: copiato da `isola_memoria` (righe 561-572),
che lo usa per la proiezione con lo stesso commento di principio.

```python
tmp = percorso.parent / f".{percorso.name}.tmp"
with open(tmp, "w", encoding="utf-8", newline="") as handle:
    handle.write(nuovo); handle.flush(); os.fsync(handle.fileno())
os.replace(tmp, percorso)          # il file nuovo esiste GIA' completo
# su errore: tmp.unlink(missing_ok=True) — nessun relitto
```

**Prima:** `percorso.write_text(...)` = `open(w)` → **prima tronca, poi scrive**.
Per lo spazio di una write, un lettore su un altro thread vedeva un file vuoto →
`_estrai` torna `None` → `posizione_sconosciuta` **pur con Isola nel file**.
È la causa nº4 dell'analisi A1, ed era anche la causa per cui **P2′ consumava i
messaggi di Emi** su una lettura strappata.

Il file temporaneo è nascosto (`.isola_stato_corporeo.txt.tmp`, suffisso `.tmp`):
`IsolaChatBridge.current_chat_file()` filtra per suffisso `.md/.txt`, quindi non
lo raccoglie mai.

### Motivo esplicito (`leggi_presenza`)

Prima: il caso *mancante* nominava i mancanti, il caso *non valido* diceva
«etichetta non riconosciuta (Isola o Emi)». Ora:

```python
colpevoli = [n for n, v in (("Isola", isola), ("Emi", emi))
             if v is None or v.strip().lower() not in valide]
motivo = "etichetta non riconosciuta per " + " e ".join(colpevoli)
```

**Stato invariato**: si resta in `posizione_sconosciuta`, nessuno sblocco, nessun
default. Cambia solo la leggibilità in chat.

## 2. Test eseguiti ✅ — 15/15

**A1.1 motivi espliciti** (6)
file vuoto → ignoto · manca **Emi** → nomina Emi · manca **Isola** → nomina Isola ·
etichetta non valida di **Isola** → nomina solo Isola · idem per **Emi** ·
entrambe valide → `stanze_diverse` invariato

**A1.2 `scrivi_posizione` (finestra Qt)** (4)
aggiorna Emi · **conserva Isola** · nessun `.tmp` rimasto · file leggibile dopo

**A1.3 `_aggiorna_stanza` (motore azioni)** (3)
scrive Isola · **conserva Emi** · nessun `.tmp`

**A1.4 — il test che conta** (1)
un thread lettore ha chiamato `leggi_presenza()` **10.485 volte** mentre un
altro thread ne scriveva **400**: **0 posizioni sconosciute**. Con `write_text` questo
test è quello che falliva.

**A1.5** `py_compile` su **tutti i 24 file**

## 3. Da verificare sul PC ⚠️

1. **`os.replace` su Windows** con un lettore che ha il file aperto: Python
   apre con condivisione permessa, e `isola_memoria` usa già lo stesso schema
   senza problemi — ma è l'unica cosa che qui non posso riprodurre.
2. **Nessun `.tmp` abbandonato** nella cartella `uploads` dopo aver chiuso in
   modo anomalo.
3. Che in chat compaia davvero *«etichetta non riconosciuta per …»* o
   *«posizione non registrata per Emi»* invece del testo generico.
4. Regressioni funzionali: movimento con ritorno (`prepara_ritorno`), clic su
   una stanza, saluto di ricongiungimento (0.4.8).

## 4. Cosa NON è stato toccato

- **Nessun posizionale**: non ho aggiunto nessuna procedura di inizializzazione.
  La domanda A1 era *dove si perde* la posizione — la risposta resta: **non si
  perde per una scrittura, si legge incoerentemente**; ora la scrittura è atomica.
- **L'E-di-due invariato**: se manca Emi il gate resta chiuso (corretto).
- Movimenti, memoria, autonomia H24, Pianificatore, prompt, OWUI: **intatti**.
- `room_chat_label` con il suo fallback `"soggiorno"`: **non toccato** (irraggiungibile oggi, segnalato ma fuori scope).
- Nessun file eliminato, 27 sorgenti come prima.

## 5. Stato

Correzione applicata e verificata staticamente. Resta aperto, se lo volete
riprendere, il punto 2 della correzione minima proposta — rendere esplicito
anche l'altro caso — che **è già stato fatto** con il motivo nominato, e
l'eventuale P5 (messaggio di blocco azionabile), rimandato.
