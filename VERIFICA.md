# VERIFICA — H24 Fase 2, PASSO 5: contesto dell'assenza

**Data:** 16-12-2026 · **Passo 5 di 5 — COMPLETATO · Fase 2 chiusa**
**Test: 111/111** (47 passo 5 · 64 regressione passi 1/2/2b/3/4)
`tsc` ✅ · `build` ✅ · **Fermo qui: nessuna Fase 3 iniziata.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Il flusso, prima di toccare

```
FinestraQt → invia_in_thread → gate → _inoltra(testo)
  ★ ORA: cattura la FINESTRA dell'assenza
      _finestra_assenza = (_ultimo_messaggio_orologio, _ultimo_messaggio)
  → segnala_attivita_chat()          ← aggiorna orologio e monotonic
  → … gate, interrupt, episodio, pianificatore …
  → _chat(testo)
      → contesto_assenza(*_finestra_assenza)      [solo se nessun contesto_decisione]
      → conversazione.rispondi(testo, contesto_assenza=…)
          → system_prompt(contesto_assenza=…)     ← il blocco entra qui
          → GEMMA GENERA                          ← Isola decide se raccontare
```

**Punto architetturale scelto:** `Controllore.contesto_assenza()` (costruisce il
blocco) → `Conversazione.system_prompt()` (lo riceve). Nessun nuovo modulo, nessun
nuovo motore: si legge la memoria che c'è già.

## 2. Cosa è stato modificato

| file | versione | cosa |
|---|---|---|
| `isola_memoria.py` | `0.2.1 → 0.2.2` | parametro facoltativo **`da_ts`** → clausola `ts > ?` nella `WHERE` esistente. **Solo lettura.** |
| `isola_conversazione.py` | `0.4.9 → 0.5.0` | `rispondi(..., contesto_assenza="")` e `system_prompt(contesto_assenza="")`; il blocco entra dopo il registro delle azioni |
| `isola_controllore.py` | `0.6.2 → 0.7.0` | `_ultimo_messaggio_orologio` · `_finestra_assenza` · **nuova** `contesto_assenza()` · **nuove** `_voce_assenza()`, `_attivita_autonoma_in_corso()`, `_clip_testo()` · `_inoltra` cattura la finestra · `_chat` la passa |

**Non toccati:** motore azioni · sospensione/riprresa (passi 1–2b–3) · soglia
60 s · iniziative H24 · ricongiungimento · UI PySide6/Qt · prompt in `prompts/` ·
`webui.db` · `systemprompt_Isola.txt` · `isola_pensiero.pyw` · `storia()` (**R-D1**) ·
qualsiasi filtro `origine="azione"` sulla cronologia generale.

## 3. La finestra — orologio di parete vs monotonic

Il vincolo «non confondere `time.monotonic()` con i timestamp assoluti» è
gestito tenendo **due campi separati e con un uso ciascuno**:

- `_ultimo_messaggio` (monotonic) → serve solo a `ATTESA_RIPRESA_S`;
- `_ultimo_messaggio_orologio` (`%Y-%m-%d %H:%M:%S`) → è quello che va in
  `Memoria.messaggi(da_ts=…)`, perché **è lo stesso formato di `ts`** usato da
  `_registra_turno` e da `_salva_resoconto` → il confronto stringa è ordinabile.

La finestra viene catturata in `_inoltra` **prima** di `segnala_attivita_chat()`:
se si leggesse dopo, partirebbe da *questo* messaggio e non da quello precedente.

## 4. Il blocco — cosa contiene e cosa no

```
[Cosa hai fatto mentre Emi non scriveva — CONTESTO INTERNO, non un messaggio]
Intervallo: da <ultimo msg> a <adesso>.
Questo è ciò che il motore registra: avanzamento di un'attività narrativa,
NON un riscontro fisico. Non è un avvenimento accertato.
- «Preparare una tazza di te»: completata.
- «Tornare in soggiorno»: annullata, non portata a termine.
- «Esplorare la biblioteca»: ancora in corso.
Se è naturale puoi raccontargliene qualcosa con le tue parole, in prima persona e
brevemente — oppure no: non sei tenuto a raccontare tutto, né a raccontare qualcosa…
Non citare ID, stati tecnici, numeri di passo, log o rapporti, non inventare
dettagli che qui non compaiono e non ripetere questo testo così com'è.
```

Regole implementate:
- **Solo autonomo**: la riga `Origine:` deve dire *iniziativa autonoma*; le
  richieste di Emi e i `NON_AVVIATO` (che riguardano Emi) restano fuori.
- **Solo l'intervallo**: `origine="azione"` + `ts > da_ts` (max 40, con riga di
  troncamento onesta se ce n'erano di più).
- **Non si inventa**: se manca l'obiettivo, la voce **non viene prodotta**.
- **Completata / annullata / ancora in corso** distinte; un episodio terminato
  non viene duplicato (è già nel resoconto).
- **Non è un rapporto**: niente ID, niente `Passi`, niente numeri, niente stato
  tecnico — solo «obiettivo: esito».
- **Facoltativo**: il testo dice esplicitamente che può tacere.
- **Dal motore conversazionale**: il blocco va nel system prompt di
  `Conversazione`; il Pianificatore e il Controllore non scrivono in chat.

## 5. Test ✅ — 47 (passo 5)

**T1 `da_ts` su Memoria reale (6)** — senza `da_ts` → 4 righe (comportamento
precedente **invariato**) · con `da_ts` → solo quelle successive · con `origine`
combinato · struttura dei campi invariata · `ts` nel formato di 19 caratteri
**T2 estrazione voci (6)** — autonomo completato → `«…»: completata.` · annullato
→ **mai** «completata» · richiesta di Emi → **esclusa** · senza `Origine` →
**esclusa** · senza obiettivo → vuoto · **nessun ID / numero di passo / etichetta**
**T3 contesto (12)** — nessuna attività → vuoto · completata presente · passa
`da_ts` = finestra e `origine=azione` · dichiara «NON un riscontro fisico» ·
**non forza** («non sei tenuto… oppure no») · vieta ID/tecnica/ripetizione ·
completata e annullata distinte · nessun ID · **in corso → «ancora in corso»,
mai «completata»** · episodio di Emi in corso escluso · terminato contato una
sola volta · silenzio 10 s / 59 s → **vuoto** · 61 s → presente · finestra
assente → vuoto · 40 resoconti → riga di troncamento
**T4 integrazione (5)** — `_chat` passa il blocco a `rispondi` · generato da
`Conversazione` (pianificatore **non** chiamato) · con `contesto_decisione` il
blocco **non** entra · **la finestra catturata è quella precedente** · orologio
aggiornato dopo il turno
**T5 invarianze (10)** — versioni · **`storia()` intatta** · nessun filtro
`origine` nella cronologia generale · memoria: solo una clausola di lettura ·
nessuno schema toccato · motore/UI/prompt/`isola_pensiero` intatti · 60 s,
sospensione, `verifica_messaggio`, `emi_attivo`, H24 intatti · lock sempre 3 ·
`py_compile` 24 file

## 6. Regressione ✅ — 64 (passi 1, 2, 2b, 3, 4)

Passo 1 (13) · passi 2/2b (13) · passo 3 (14) · passo 4 (13) · race (7) ·
invarianze (4). **Totale 47 + 64 = 111/111.**

*Cinque fallimenti iniziali erano bug dei test, non del codice:* la memoria del
caso «nessuna attività» era piena invece che vuota; il conteggio delle voci di
troncamento era 41 invece di 40; l'attesa dell'episodio terminato non aveva il
suo resoconto; la finestra veniva letta dal campo di *output* invece che dai
campi di *input*; e una condizione di `storia()` aveva gli spazi diversi. Tutti
corretti e rieseguiti.

## 7. Limiti residui

1. **R-D1 resta in piedi (scelta vostra):** il resoconto **tecnico completo**
   continua a entrare in `storia()` come parole di Isola (etichetta `"Isola"`).
   Il nuovo blocco è un invio *aggiuntivo*, non lo sostituisce. Se un giorno
   volete togliere anche quello, è l'Opzione B che avevo scartato — tocca
   `judge_reply` e `_rivaluta_fase`.
2. **Soglia d'assenza = 60 s** (`ATTESA_RIPRESA_S`): assenze più brevi non
   producono contesto, per disegno. Anche questo è tarabile.
3. **`limite=40`**: oltre, una riga di troncamento onesta. Non fa un conteggio
   esatto (servirebbe una `COUNT`), quindi dice «altre attività».
4. **`da_ts` confronta stringhe**: corretto per il formato attuale
   (`%Y-%m-%d %H:%M:%S`, usato da tutti gli scrittori), ma una riga storica con
   un formato diverso escluderebbe silenziosamente. Nessuna di queste righe è
   stata verificata su `isola.db` reale.
5. **`_finestra_assenza` è uno stato per turno** sul Controllore: viene riscritta a
   ogni `_inoltra`. Verificato che **tutte** le chiamate a `_chat` stanno dentro
   `_inoltra` — se un giorno ne venisse aggiunta una fuori, userebbe l'ultima
   finestra.
6. **Da provare su PC:** la formulazione che Gemma produrrà davvero, e che non
   trasformi il blocco in un elenco meccanico nonostante l'istruzione.

## 8. File modificati in questo giro

`isola_memoria.py` (0.2.2) · `isola_conversazione.py` (0.5.0) ·
`isola_controllore.py` (0.7.0). **27 sorgenti, nessun altro file toccato.**

**Fase 2 esaurita (passi 1–5).** In attesa di istruzioni: non inizio la Fase 3
né alcuna altra modifica.
