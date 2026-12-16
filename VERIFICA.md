# VERIFICA — Rapporti tecnici degli episodi autonomi in chat: diagnosi

**Data:** 16-12-2026 · **Solo analisi statica: nessun file modificato.**
**Esito T1–T7:** tutti e sette **SUPERATI** (registrato).
**Osservazione separata:** al ricongiungimento Isola non saluta spontaneamente →
**funzionalità distinta da A1, A1 non è fallita.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Il componente che invia i rapporti

**`Controllore._salva_resoconto()`** — `isola_controllore.py:1002`. È lì che il
testo che hai visto prende forma, parola per parola:

```
ID episodio: …
Origine: iniziativa autonoma di Isola          ← il campo requester
Richiesta di Emi: …
Obiettivo: …
Passi pianificati (N): 1) muovi -> camera; …
Passi completati (N): …
Passi non eseguiti (N): …
Esito verificato dal motore: COMPLETATO — …
```

Viene salvato con `memoria.aggiungi(label="Isola", origine="azione")` e poi
`memoria.rigenera_proiezione()`.

## 2. Il flusso completo, passo per passo

```
1. _avanza_azioni() → complete_current_step() → _complete_episode()
2. _salva_resoconto(episodio)            isola_controllore:1002
      └─ SQLite: label="Isola", origine="azione"      ← ruolo "isola"
3. registro_azioni()                     isola_controllore:936
      └─ memoria.messaggi(origine="azione", limite=5, recenti=True)
      └─ "RESOCONTO ARCHIVIATO: " + testo[:900]
4. Conversazione.system_prompt()         isola_conversazione:268-285
      └─ fonte_azioni()  (collegato a isola_controllore:273)
      └─ base += "[Registro delle azioni: fonte verificata dal motore]\n" + registro
5. Emi scrive "ciao" → rispondi() → Gemma riceve il registro NEL SYSTEM PROMPT
6. Gemma riproduce il blocco → _chat() → _mostra_risposta() → fumetto in chat
```

**Il passo 6 è il punto in cui il rapporto diventa visibile**: nessuno lo
scrive direttamente in chat, **lo riscrive Isola**, perché le righe gli stanno
davanti come contesto.

### Perché lo riscrive così fedelmente

Perché le stesse righe sono **anche nella sua cronologia come sue parole**:

- `storia()` (`isola_conversazione:477`) legge `memoria.messaggi()` **senza
  filtro su `origine`** e tiene `ruolo in ("emi","isola")` → il resoconto, con
  `label="Isola"`, **entra come un turno di Isola**;
- la proiezione `isola_conversazione_ctk.txt` contiene la stessa riga con
  l'etichetta `Isola`;
- e nel system prompt compare di nuovo, fra virgolette, come `RESOCONTO ARCHIVIATO:`.

Tre ingressi, stesso testo: il modello non fa che continuare ciò che gli pare
suo. **Il rapporto tecnico è stato scritto con la voce di Isola.**

## 3. La separazione chat / TAB Azioni / Pensieri — esiste, ma ha un buco

C'è ed è documentata in `isola_controllore.py:920` (`_parla_in_chat`):

> *«le attivita' con requester="isola" (iniziativa autonoma H24 e reazioni ai
> rumori) restano completamente silenziose nella chat, ne' all'avvio, ne' ai
> singoli passi, ne' alla conclusione o all'annullamento. L'avanzamento resta
> visibile nel **TAB AZIONE**, che legge il motore, e il resoconto fedele finisce
> comunque in **SQLite**.»*

| destinazione | canale | stato |
|---|---|---|
| **Pannello Pensieri** | `Controllore.svuota_pensieri()` → callback `_cb_pensiero` | ✅ separato |
| **TAB Azione** | `FinestraQt` SEZ-07, legge `azioni.current_view()` | ✅ separato |
| **Chat (fumetti)** | `_mostra_risposta()` — solo `_voce_isola` e `_mostra_in_chat` | ✅ separato **per la visualizzazione** |
| **Chat (contesto)** | `system_prompt()` ← `registro_azioni()` ← resoconti `origine="azione"` | ❌ **qui passa tutto** |

**Il buco:** `_parla_in_chat` filtra l'*output*, non il *contesto*. Il resoconto
autonomo non viene mostrato — viene **messo nel prompt**, e da lì rientra.

### Il secondo canale (non è quello del tuo caso)

`CicloPonte._mostra` → `_mostra_in_chat` (`isola_customtkinter:1446`) porta in
chat solo `event.display` con il prefisso di `_ETICHETTE_EVENTO`
(*Azione rifiutata / Rifiuto / Errore / Non e' un'azione / Da valutare*).
I rapporti che hai visto **non hanno** quei prefissi né la struttura breve:
**non passano da qui**. Ma è un secondo punto in cui un evento autonomo può
apparire in chat (lo usa `_pianifica_rumore` con `intent="azione"`): da tenere
d'occhio.

## 4. Il Pianificatore, il Controllore, il Ponte — chi è

| componente | colpevole? |
|---|---|
| **Pianificatore** | **No.** Produce solo il piano (`plan_action`). Non scrive in chat. |
| **Ponte chat** | **No.** Legge la proiezione e inoltra; i suoi messaggi passano da `_valuta`, e i resoconti non sono righe `Utente`. |
| **Controllore** | **Sì, in parte**: scrive il resoconto con `label="Isola"` (`_salva_resoconto`) e lo espone nel prompt (`registro_azioni`). |
| **Conversazione** | **Sì, è il punto esatto**: `system_prompt()` inietta il registro nel system prompt (`isola_conversazione:268-285`). |

**Il problema riguarda `Conversazione.system_prompt()` + `Controllore.registro_azioni()`.**

## 5. Perché può dichiarare completate azioni fisiche non verificate

Tre livelli, e l'inganno è nel primo:

1. **Il motore verifica la *simulazione*, non il mondo.** `isola_azioni.py` dice
   testualmente: *«Le azioni NON verificano uno stato fisico reale: vengono
   raccontate. Il motore è GENERICO… niente caffè cablato»* e *«nessun
   inventario del mondo, nessuna persistenza di oggetti»*. `complete_current_step`
   avanza solo un timer; `_complete_episode` scrive `COMPLETATO`. **Nessuno
   controlla che la tazza di tè esista.**
2. **Il piano è testo del modello.** I `display` dei passi nascono da Gemma, e
   finiscono in `Passi completati (N): …` senza distinzione fra "il passo è
   scaduto" e "l'oggetto è stato preso".
3. **L'etichetta esagera.** `Esito verificato dal motore: COMPLETATO` dice
   *verificato*, mentre la verifica è procedurale. Coerente con il docstring di
   `registro_azioni` (*«Nessun testo generato dal modello viene promosso a prova
   di esecuzione»*) **solo se si legge come "nessun testo *inventato a valle*"**:
   ma il contenuto dei passi è comunque generato, e viene copiato integralmente.

Il registro è pensato per **impedire** a Isola di inventare esecuzioni; nel
formato attuale le fornisce invece un blocco pronto da rileggere.

## 6. Proposta minima di correzione — **non implementata**

**Priorità 1 — non far arrivare il rapporto nella voce di Isola.**
`registro_azioni()` (`isola_controllore:936`) restituisce i resoconti come
`RESOCONTO ARCHIVIATO: <testo completo fino a 900 char>`. Basterebbe ridurlo a
una riga **non citabile**: `RESOCONTO: id=… stato=COMPLETATO passi=4/5`.
Resta la regola anti-illusionismo (che è il senso del registro), sparisce il
materiale da copiare. **Un solo metodo, nessun nuovo componente.**

**Priorità 2 — una frase nel blocco di `system_prompt()`.**
Accanto a «Regola: dichiara un'azione come compiuta SOLO se…», aggiungere che il
registro è **contesto operativo e non va riportato in chat**. È codice interno
di `isola_conversazione.py`, **non** un prompt esterno in `prompts/` (non toccato).

**Da discutere, NON proposto come primo passo — cambia la memoria:**
scrivere il resoconto con un `label` diverso da `Isola` lo toglierebbe da
`storia()` e dalla proiezione, ma cambierebbe anche `latest_isola_message()`
(usato dall'audit di posizione) e il ruolo nella cronologia. Va valutato a parte.

**Non toccare:** `_parla_in_chat`, `_salva_resoconto` (il resoconto in SQLite è
corretto e utile), il Pianificatore, il Ponte, i prompt esterni, H24.

## 7. Vincoli rispettati

- ✅ Nessun file modificato · ✅ nessun motore cognitivo o sistema di memoria nuovo
- ✅ nessun componente OWUI ripristinato (il flusso è tutto PySide6/Qt)
- ✅ nessun prompt esterno toccato
- ✅ rapporti tecnici **non** confusi con i messaggi di Isola: sono separati nel
  paragrafo 3, ed è proprio la loro confusione la causa
- ✅ nessuna correzione applicata prima di aver individuato la causa

## 8. Da verificare sul PC (dopo il vostro via)

1. Confermare che i rapporti compaiono **insieme a un turno di chat** (dopo un
   messaggio di Emi) e non da soli: se compaiono **senza** nessun messaggio,
   il percorso è un altro e va riletto in `CicloPonte._mostra`.
2. Leggere il system prompt effettivo (`Conversazione.carica_prompt()` +
   `fonte_azioni()`) e contare quante volte il resoconto ci finisce.
3. Verificare se la risposta di Emi «ciao» conteneva già il rapporto: la riga in
   chat è la prova.
