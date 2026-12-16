# VERIFICA — H24 Fase 2, PASSO 1: `valuta_ripresa()` nel Pianificatore

**Data:** 16-12-2026 · **Passo 1 di 5 — COMPLETATO**
**Test: 29/29** · Nessun altro file toccato · UI Qt, prompt esterni, Fase 1 e Fase 3 intatti.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. File modificato

**`isola_pianificatore.py`** — versione `0.11.3-decision-only → 0.11.4-ripresa`
(con blocco di changelog nel banner, come da convenzione).

| aggiunta | dove |
|---|---|
| `RIPRESA_SYSTEM_PROMPT` | dopo `JUDGE_SYSTEM_PROMPT` |
| `sanitize_ripresa(raw)` | dopo `sanitize_judgement` |
| `IsolaPlanner.valuta_ripresa(...)` | dopo `judge_reply` |

**Non toccato:** `plan_action`, `judge_reply`, `plan_next_phase`,
`PLAN_SYSTEM_PROMPT`, `JUDGE_SYSTEM_PROMPT`, `_ask_json`, `_request_lock`.
(Nota: `PLANNER_VERSION = "v0.11.1-progressivo"` resta invariato — è la C-7,
fuori scope.)

## 2. Cosa fa

```python
valuta_ripresa(*, obiettivo, passi_fatti, passi_mancanti, conversazione="")
  → {"esito": "riprendi" | "abbandona", "motivo": "<una riga per Isola>"}
  → None  quando la decisione non è utilizzabile
```

- **Una sola chiamata**, con lo stesso `_ask_json` di `plan_action`/`judge_reply`,
  lo stesso `_request_lock` (un turno planner alla volta) e la stessa coda a
  priorità: la chat (priorità 0) la annulla → torna `None` → `riprendi`.
  **Nessun nuovo motore cognitivo, nessun nuovo sistema decisionale.**
- Budget `(300, 600)`, `temperature=0.2` — risposta minuscola, quasi deterministica.
- **Non decide se l'attività è completata**: lo sa il motore. Decide solo se vale
  la pena riprenderla.
- `motivo` è **per Isola, non per la chat**: il prompt vieta dialoghi, ID, numeri
  di passo e termini tecnici.
- **`None` = il chiamante assume `riprendi`**: un errore di valutazione non deve
  mai distruggere un lavoro realmente in corso (era R-P1).
- Le eccezioni **non escono mai** da qui (`try/except` + `LOGGER.exception` →
  `None`): altrimenti la morte del thread potrebbe lasciare `_ripresa_in_corso`
  acceso per sempre.

Il prompt è deliberatamente prudente su `abbandona` («solo se non ha più senso,
o se la situazione è cambiata a tal punto che portarla a termine sarebbe
sbagliato o fuorviante»).

## 3. Test eseguiti ✅ — 29/29

**1.1 `sanitize_ripresa` (6)** — `RIPRENDI` normalizzato · `abbandona` valido ·
esito sconosciuto → `None` · non-dict → `None` · `motivo` tagliato a 300 ·
motivo assente → stringa vuota

**1.2 prompt e meccanica (9)** — ritorna l'esito · usa `RIPRESA_SYSTEM_PROMPT`
(≠ `JUDGE`, ≠ `PLAN`) · obiettivo e passi nel prompt · conteggi
`Passi già completati (2)` / `Passi ancora da eseguire (2)` · contesto
conversazione presente · budget `(300,600)` e `temperature 0.2` ·
**gira con `_request_lock` preso**

**1.3 nessuna decisione utilizzabile (3)** — risposta senza JSON → `None` ·
esito non previsto → `None` · eccezione → `None`

**1.4 onestà del prompt (4)** — vieta ID e dialoghi · non decide la
completazione («lo sa il motore») · JSON con i due soli esiti ·
**nessuna etichetta tecnica** nel prompt (`RESOCONTO`, `id=` assenti)

**1.5 non sostituisce gli altri (4)** — `judge_reply`, `plan_action`,
`plan_next_phase` intatti · `JUDGE_SYSTEM_PROMPT` invariato

**1.6 (3)** — `py_compile` sui **24 file** · banner `0.11.4-ripresa` ·
nessuna altra funzione toccata

**Progetto:** `tsc --noEmit` ✅ · `npm run build` ✅ (1.724 kB)

## 4. Effetti collaterali controllati

- Nessun altro modulo importato o modificato (il Pianificatore è già autonomo).
- Nessun prompt esterno toccato: `RIPRESA_SYSTEM_PROMPT` è una costante in
  codice, stesso schema di `PLAN_SYSTEM_PROMPT` e `JUDGE_SYSTEM_PROMPT`.
- Nessuna modifica a memoria, resoconti, TAB Azioni, UI Qt.
- Nessun comportamento esistente alterato: i tre metodi precedenti hanno le
  stesse firme e le stesse chiamate.

## 5. Criticità / note per i passi successivi

1. **`valuta_ripresa` non è ancora chiamato da nessuno.** Finché il passo 3 non
   è fatto, è codice inattivo: nessun effetto sul runtime.
2. **Il `motivo` va da qualche parte?** Al passo 3 andrà in `LOGGER.info` (mai in
   chat) — se preferite vederlo nel TAB Azioni, ditemelo: sarebbe una modifica
   alla UI, quindi fuori dai vincoli attuali.
3. **Soglia di budget**: `(300,600)` è una stima. Se in prova il modello arriva
   a troncare, si alza — da tarare sul PC con LM Studio, come `ATTESA_RIPRESA_S`.
4. **`PLANNER_VERSION`** resta `v0.11.1-progressivo` (C-7): lo allineo se me lo
   chiedete, altrimenti resta fuori scope.

## 6. Prossimo passo

**Passo 2 — `isola_controllore.py`: sospensione immediata e conservazione dei progressi**
(`_sospeso` con `requester == "isola"` **solo**, hold in `_avanza_azioni` dopo
`IN_ATTESA_DI_DECISIONE`, compensazione di `_azione_scadenza`).

In attesa del vostro via per procedere — o ditemi «continua» e vado al passo 2.
