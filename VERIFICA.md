# VERIFICA — Checklist test manuale su PC Windows

**Data:** 16-12-2026 · **Solo verifica: nessuna modifica al codice.**
**Scope:** A1 (scrittura atomica + motivo esplicito) — nessun'altra correzione.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## Preparazione (una volta sola)

1. **Avvia da un terminale**, non con doppio clic:
   `python isola_customtkinter.pyw`
   Il logging è `basicConfig(level=INFO)` su **stderr** → con `pythonw` non vedi
   nulla. Da terminale hai le righe `orario | LIVELLO | logger | messaggio`.
2. Cartella da tenere aperta in un secondo finestra:
   `F:\OPEN WebUI\data\uploads\`
   - `isola_stato_corporeo.txt` — la verità
   - `isola_azione_stato.json` — la matrice (solo audit/UI)
   - `isola_posizione_log.jsonl` — l'audit, una riga **solo quando cambia qualcosa**
3. Logger da tenere d'occhio: `isola.azioni`, `isola_controllore`, `isola.shell`.

---

## T1 — Avvio con il file già popolato

| dove | cosa osservare |
|---|---|
| **file** | `isola_stato_corporeo.txt` **invariato byte per byte** dopo l'avvio (nessuna riscrittura) |
| **chat** | nessun saluto, nessun avviso: Isola tace finché non succede qualcosa |
| **log** | `isola.shell` con la riga di avvio e `[OK]` di `verifica(pezzi)`. **Nessuna** riga `ricongiungimento:` |
| **extra** | `isola_posizione_log.jsonl` non riceve righe nuove (la posizione non cambia) |

## T2 — Lettura corretta delle due posizioni

| dove | cosa osservare |
|---|---|
| **file** | due frasi distinte, entrambe con punto: `Isola si trova in X.` · `Emi si trova in Y.` |
| **chat** | scrivi un messaggio con le due stanze **uguali** → risposta normale (gate aperto). Con stanze **diverse** → «Non ti sento: sei in Y, io sono in X…» |
| **chat (errore)** | se manca una riga, l'avviso deve dire **quale**: «posizione non registrata per **Emi**» / «per **Isola**» / «per Isola e Emi» — **non** più «(Isola o Emi)» |
| **log** | nessuno: `isola_posizioni` non logga. Il gate si legge in chat |

## T3 — Clic di Emi su una stanza

| dove | cosa osservare |
|---|---|
| **file** | cambia **solo** la frase di Emi; quella di Isola **identica**; nessuna riga persa |
| **file** | `isola_azione_stato.json` → campo `emi_room` allineato (resto dei campi intatto) |
| **file** | **nessun** file `.isola_stato_corporeo.txt.tmp` lasciato in cartella |
| **chat** | subito dopo il clic, se le stanze diventano uguali il messaggio successivo passa |
| **log** | nessuno (lo slot Qt non logga) |

## T4 — Movimento di Isola

| dove | cosa osservare |
|---|---|
| **file** | cambia **solo** la frase di Isola, al **completamento** del passo (non all'inizio); Emi invariato |
| **file** | `isola_azione_stato.json` → `room` allineato; nessun `.tmp` residuo |
| **log** | `isola.azioni \| INFO \| Isola spostata in <stanza> (azione)` |
| **chat** | un'attività chiesta da Emi → battuta di chiusura; un'attività autonoma (rumore/H24) → **silenzio** in chat, ma se era un ricongiungimento → **una** frase spontanea con `isola_controllore \| INFO \| ricongiungimento: Isola in <stanza> con Emi` |

## T5 — Letture concorrenti durante i movimenti ← il test chiave

Procedura: stanze diverse, poi fai muovere Isola (o clicca ripetutamente) **10 volte**,
tenendo aperto il file in un editor che non salva (o rileggendolo da PowerShell).

| dove | cosa osservare |
|---|---|
| **file** | **mai** un file vuoto o a metà: la lettura vede sempre una delle due versioni complete |
| **chat** | **0 avvisi** «posizione non registrata…» durante i movimenti. Se ne vedi anche uno solo → il test fallisce |
| **log** | `isola_controllore` senza `Saluto di ricongiungimento fallito` e senza messaggi d'errore |
| **log (il verdetto)** | `isola_posizione_log.jsonl`: **nessuna** riga `{"esito": "INCOERENZA", "posizione_reale": "—"}` comparsa durante un movimento. Prima del fix questa riga compariva (letture strappate); ora deve **restare assente** |
| **conferma** | se vedi una riga `INCOERENZA` durante il movimento, **fotografala**: è la riprova che il problema non è risolto |

## T6 — Assenza di `.tmp` residui

| dove | cosa osservare |
|---|---|
| **file** | dopo 10 movimenti + 10 clic: `dir F:\OPEN WebUI\data\uploads\*.tmp*` → **vuoto** |
| **file** | anche dopo una chiusura anomala (Ctrl+C nel terminale) non deve restare nulla; se resta, va segnalato |
| **log** | nessun `Posizione non aggiornata` (sarebbe un `OSError` sulla scrittura) |
| **chat** | nessun effetto visibile |

## T7 — Gate di presenza e ricongiungimento, senza regressioni

| dove | cosa osservare |
|---|---|
| **chat** | stanze diverse → avviso e il messaggio **non** viene registrato; poi Emi torna nella stanza di Isola → il messaggio successivo passa |
| **chat** | movimento autonomo di Isola verso Emi → **una sola** frase spontanea, **una volta sola** (non due) |
| **chat** | se Isola è già con Emi da all'avvio → **nessun** saluto (nessuna transizione) |
| **chat** | un'azione chiesta da Emi che la porta via produce alla fine la sua battuta di chiusura come prima (nessun doppione col saluto) |
| **log** | `isola_controllore \| INFO \| ricongiungimento: Isola in … con Emi` **una volta per arrivo** |
| **log** | le attività autonome restano silenziose: `episodio di Isola completato (silente): …` |

---

## Esito atteso in una riga

**PASS** se: nessun `posizione_sconosciuta` transitorio in chat · nessun `.tmp` ·
il txt perde sempre una sola frase alla volta · `isola_posizione_log.jsonl` senza
`INCOERENZA/posizione_reale: —` durante i movimenti · un solo saluto per arrivo.

**FAIL** (segnalare con la riga di log o lo screenshot): anche un solo avviso
«posizione non registrata» durante un movimento, un `.tmp` residuo, o due saluti
per lo stesso arrivo.

## Fuori scope in questo giro

Nessuna altra correzione: `room_chat_label` col fallback `"soggiorno"`, P5
(messaggio di blocco), A1 vecchio (procedura di primo avvio) restano **aperti e
non toccati**. Si riprende solo dopo l'esito di questa checklist.
