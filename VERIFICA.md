# VERIFICA — Revisione architetturale TAB Azioni: analisi preliminare (nessuna modifica)

**Data:** 16-12-2026 · **SOLO ANALISI — nessun file sorgente modificato, nessun test eseguito per questa revisione.**
**In attesa del via per procedere alle modifiche** (come richiesto: non si inizia finché questa analisi non è presentata).

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Sistema progressivo attuale — flusso ricostruito dal codice

```
_inoltra()                                    [isola_controllore.py:3049]
  plan_action(..., fase_progressiva=True)     ← chiamata 1 a Gemma
  prepara_ritorno(..., aggiungi=False)        ← rientro RINVIATO a una "fase finale"
  start_staged(goal, requester="emi", posizione_emi, ritorno)
  append_phase(outcome)                       ← prima fase (controllo _phase_matches_goal)
      │
      ▼  passi eseguiti (begin/complete_current_step, durata reale)
PHASE_COMPLETED → _richiedi_decisione_progressiva()      [controllore]
      → controllore.rivalutatore = ciclo_ponte.richiedi_rivalutazione  [shell:1773]
      → thread: plan_next_phase()                         ← chiamata 2, 3, … a Gemma
      → coda _decisioni_progressive
      → _applica_decisioni_progressive()                  [controllore:1438,1529]
            ├─ continua  → append_phase()  (repeated_phase / phase_limit / goal_mismatch → cancel)
            ├─ completato → finish_after_phase → COMPLETATO
            └─ invalido  → retry (max 3) → "attività in sospeso"
      │
      ▼
TAB AZIONI: _aggiorna_azione() ramo progressivo  [finestra Qt:1754-1866]
  phase_number, phase_goal, completed_steps, contatore "x/y", "attesa di decisione"
```

**Conteggio dei richiami (tutto il repository):**

| simbolo | def | chiamate |
|---|---|---|
| `start_staged` | 1 | 7 |
| `append_phase` | 1 | 9 |
| `plan_next_phase` | 1 | 1 |
| `_richiedi_decisione_progressiva` | 1 | 3 |
| `_applica_decisioni_progressive` | 1 | 1 |
| `_phase_matches_goal` / `_phase_similarity` | 1 / 1 | 6 / 2 |
| `wait_staged_for_emi` / `resume_staged_decision` | 1 / 1 | 1 / 1 |
| stato/decisioni nel Controllore (`_decisione*`) | — | **38 occorrenze** |
| stati `IN_ATTESA_DI_DECISIONE` / `WAITING_EMI` / `decision_display` in `isola_azioni` | — | 17 |

---

## 1. Funzioni da SOSTITUIRE (sistema progressivo)

| funzione | file:riga | ruolo oggi | test che la citano |
|---|---|---|---|
| `start_staged()` | `isola_azioni.py:604` | episodio a fasi con `posizione_emi`, `ritorno`, `staged` | `test_afk`, `test_condivisa`, `test_pannelli`, `test_problemi` |
| `append_phase()` | `isola_azioni.py` | aggiunge la fase successiva + gate `_phase_matches_goal`/`_phase_similarity`/`phase_limit` | `test_afk`, `test_condivisa`, `test_pannelli`, `test_problemi` |
| `wait_staged_for_emi()`, `resume_staged_decision()` | `isola_azioni.py` | chiarimento progressivo (attesa di Emi) | nessuno |
| `plan_next_phase()` | `isola_pianificatore.py` | chiamata 2+ a Gemma per la fase seguente | `test_afk`, `test_h24` |
| `_richiedi_decisione_progressiva()` | `isola_controllore.py` | accoda la richiesta di rivalutazione | `test_h24` |
| `_applica_decisioni_progressive()` | `isola_controllore.py:1356` | applica la decisione (cancel su `goal_mismatch`) | `test_pannelli` |
| coda `_decisioni_progressive` + `_decisione_sospesa/_richiesta_id/_fallimenti/_ritenta` | `isola_controllore.py` | stato di attesa fra una fase e l'altra | (statici in `test_h24`, `test_problemi`) |
| ramo progressivo di `_inoltra()` | `isola_controllore.py:3085-3100` | `prepara_ritorno(aggiungi=False)` + `start_staged` + `append_phase` | `test_condivisa` (sez. 1) |
| ramo progressivo di `_aggiorna_azione()` | `isola_finestra_qt_modificato.py:1754-1880` | fasi, numerazione, contatori `x/y`, passaggi completati | `test_fumetti` (6a-6d), `test_pannelli` |
| stati/campi `staged`, `phase_number`, `phase_goal`, `completed_phases`, `finish_after_phase`, `decision_display`, `IN_ATTESA_DI_DECISIONE` | `isola_azioni.py` | ciclo di vita per fasi | — |
| branca «chiarimento progressivo» di `_inoltra()` (`judge_reply`) | `isola_controllore.py:~3020` | domanda di Emi nel mezzo di una fase | `test_afk`, `test_h24` (solo presenza) |

## 2. Funzioni da MANTENERE

| area | funzioni | motivo |
|---|---|---|
| **chat / ingresso unico** | `_inoltra()` (nel suo insieme), `_chat()`, `gate_presenza()`, `_voce_isola()`, `_parla_in_chat()` | flussi di Emi invariati |
| **motore azioni (nucleo)** | `start_generated()`, `begin_current_step()`, `complete_current_step()`, `advance()`, `_complete_episode()`, `_step_from_plan()`, `current_view()`, `_aggiorna_stanza()`, `_aggiorna_matrice()` | esecuzione reale con durate vere; è già «un passo alla volta» |
| **AFK** | `start_afk()` (0.11.0), `_iniziativa()`, `decidi_afk()` | **è già il modello a decisione singola**: va Riusato, non duplicato |
| **posizioni** | `leggi_presenza()`, `componi_stato()`, `scrivi_posizione()`, `percezione_sonora()`, `registra_spostamento_emi()`, `resolve_house_room()` | regole della casa intatte |
| **memoria** | `_salva_resoconto()`, `registro_azioni()`, `contesto_assenza()`, `ORIGINE_AFK` + `registra_decisione_afk()` | resoconti e decisioni AFK |
| **H24 / autonomia** | `richiedi_iniziativa()`, `_emi_attivo()`, `_sospendi_se_autonomo()`, `_avanza_azioni()`, sospensione/riprresa | invariati |
| **attività condivisa** | `leggi_attivita_condivisa()`, `chiudi_attivita_condivisa()`, `segna_passaggio_attivita()`, `dichiara_conclusione()`, `_salva_attivita_condivisa()` | il residuo si scrive **alla fine dell'episodio**: funziona anche con decisione singola |
| **rumore** | `_pianifica_rumore()` + rivalivazione dello stimolo | già autonomo, con doppio controllo |

## 3. Funzioni obsolete ELIMINABILI (dopo la migrazione e l'aggiornamento dei test)

`append_phase()` · `_phase_matches_goal()` · `_phase_similarity()` · `MAX_PROGRESSIVE_PHASES` · `_richiedi_decisione_progressiva()` · `_applica_decisioni_progressive()` · coda `_decisioni_progressive` + i 4 flag `_decisione_*` · `wait_staged_for_emi()` · `resume_staged_decision()` · `plan_next_phase()` · campi `staged/phase_number/phase_goal/completed_phases/finish_after_phase/decision_display` · stato `IN_ATTESA_DI_DECISIONE` · `start_staged()` (se sostituito dal nuovo avvio a decisione singola) · branca «chiarimento progressivo» + `judge_reply()` (se non serve ad altro).

**Impatto sui test (da aggiornare, non da cancellare):** `test_condivisa` (2d-2f, 4h), `test_problemi` (2a-2f), `test_afk` (4h, 4i), `test_h24` (`plan_next_phase`, `_richiedi_decisione_progressiva`, `IN_ATTESA_DI_DECISIONE`), `test_p6` (`plan_next_phase`), `test_pannelli` (molte asserzioni statiche sul ramo progressivo e su `_applica_decisioni_progressive`).

**Non eliminare:** `isola_azioni.py` e `isola_controllore.py` restano **necessari** (nucleo del motore, chat, memoria, H24): si rimuovono solo i metodi della tabella sopra.

## 4. Nuovo flusso proposto

```
richiesta di Emi / rumore / iniziativa AFK
  └─ UNA sola chiamata a Gemma:
        • Emi   → plan_action(fase_progressiva=FALSE)  [o equivalente a decisione unica]
        • rumore→ plan_action(origine="percezione ambientale")
        • AFK   → decidi_afk()                          [già fatto]
     Gemma restituisce: {azione, obiettivo, passi[…], frase?}  oppure {azione:false}
  └─ avvio: start_decisione(goal, descrizione/frase, condivisa, posizione_emi)
            (un solo passo corrente — come start_afk, generalizzato)
  └─ esecuzione: begin/complete_current_step (durata reale) → _complete_episode
  └─ NIENTE fase successiva, NIENTE rivalutazione, NIENTE coda decisioni
  └─ nuova richiesta di Emi: l'episodio corrente viene annullato o messo in
     sospeso (come già avviene per i messaggi durante un'azione) e la NUOVA
     decisione sostituisce quella precedente nel TAB
TAB AZIONI: una sola riga compiuta — attività attuale + frase di Gemma.
            Nessuna numerazione, nessun contatore, nessun passaggio in attesa.
```

## 5. Rischi individuati

**Movimento / posizione (§3 del richiesto)**
1. **`posizione_emi` letta una sola volta**: `isola_controllore.py:2982` la legge **prima** di `plan_action` (decine di secondi) e la usa a `:3086` (`prepara_ritorno`) e `:3091` (`start_staged`). Se Emi si muove durante l'elaborazione, il valore è **superato** → è la causa più probabile del **ritorno automatico a una stanza non più giusta**. *Correzione minima:* rileggere `leggi_presenza()` **dopo** `plan_action`, subito prima di decidere il rientro.
2. **`prepara_ritorno(aggiungi=False)`** (riga 661): in modalità progressiva restituisce la stanza di ritorno **senza inserirla** («ritorno rinviato a fase finale»). Con decisione singola **non esiste più una fase finale**: bisogna scegliere esplicitamente (inserire il rientro nel piano unico **oppure** non prevederlo) — altrimenti il ritorno non avverrebbe mai, oppure resterebbe un `ritorno` orfano nello stato.
3. **Un solo spostamento per richiesta**: oggi il rientro è un passo `muovi` aggiunto; con decisione singola il piano è composto da una volta sola → verificare che **non** parta un secondo movimento (rientro duplicato).
4. **Percezioni obsolete/duplicate**: `_pianifica_rumore` (shell:830) **già rivalida** lo stimolo dopo `plan_action` (`percezione_sonora()` deve ancora dare stimolo) e c'è la finestra `_rumore_ripresa_da`. Rischio residuo: **un solo stimolo per movimento** — va verificato che `ultimo_evento_ambientale()` non riemetta lo stesso evento a ogni tick.

**Percezione sonora / collegamento UI (§4 del richiesto) — VERIFICATO**
- `registra_spostamento_emi()` è chiamato **solo** da `isola_ui.py:1103-1105`, cioè dalla finestra **CustomTkinter RETIRATA**. La **finestra Qt non lo chiama**: scrive la posizione (`scrivi_posizione`, Qt:1443) ma **non registra l'evento di movimento** → `eventi_ambientali()` resta vuoto e `percezione_sonora()` cade sul fallback `p.emi` (stanza **attuale** di Emi) invece della **provenienza**. **Collegamento UI Qt → `registra_spostamento_emi` MANCANTE.**
- Conseguenza: con click di Emi, la provenienza del rumore non è disponibile e ogni movimento può essere percepito due volte (provenienza attuale + evento successivo).
- Classificazione richiesta: **movimento volontario di Emi** = click Qt → `scrivi_posizione` (+ `registra_spostamento_emi`, da aggiungere); **rumore ambientale reale** = `percezione_sonora()` solo se `stato == DIVERSE` e c'è un evento/stimolo valido; **iniziativa autonoma** = `start_generated/requester="isola"` (nessun rumore).

**AFK (§5)** — `start_afk()` + `decidi_afk()` **sono già il modello a decisione singola**: il rischio è solo di **non duplicarli** (riusare lo stesso percorso) e di non rompere la registrazione `ORIGINE_AFK`.

**Attività condivise (§5)** — `_salva_attivita_condivisa()` scrive il residuo **alla fine di ogni episodio** (sia `GENERATA` sia il ramo `fase_finale`): con decisione singola lo scrittorio va **spostato/unificato** su un unico punto di fine episodio, altrimenti il residuo smette di essere aggiornato e `contesto_assenza()`/`registro_azioni()` perdono l'avanzamento. Il `passaggio` e la chiusura esplicita restano invariati.

**Rischi minori:** perdita del gate `_phase_matches_goal` (più nessun controllo di pertinenza fra fasi — non serve più, ma va compensato dal fatto che la decisione è unica); `judge_reply`/chiarimento progressivo diventa orfano; 4 suite di test da aggiornare.

## 6. Test previsti (preparati, NON eseguiti)

| # | scenario | cosa verificherà |
|---|---|---|
| T1 | Emi e Isola in cucina, richiesta «andiamo in soggiorno» | **uno** spostamento, posizione aggiornata una volta, nessun ritorno automatico non richiesto, **una** risposta in chat |
| T2 | Emi cambia stanza **mentre Gemma sta elaborando** | la posizione di Emi riletta **dopo** `plan_action`: nessun rientro su stanza superata |
| T3 | movimento autonomo di Isola dopo un rumore | stimolo rivalidato, **nessun** movimento aggiuntivo da percezione duplicata, saluto spontaneo invariato |
| T4 | attività condivisa fra Emi e Isola | residuo riscritto a fine episodio con decisione singola, H24/`contesto_assenza` invariati |
| T5 | iniziativa autonoma AFK | `decidi_afk` + `start_afk` invariati, registrazione `ORIGINE_AFK` invariata |
| T6 | nuova attività che sostituisce quella precedente nel TAB | il TAB mostra **solo** la decisione corrente, senza numerazione/contatori/cronologia |

## 7. Cosa NON verrà toccato (vincoli confermati)

Nessun nuovo motore cognitivo, nessun livello di pianificazione, nessun prompt
della chat modificato, `isola_llm.py` e le priorità intatti, regole della casa e
aggiornamento reale della posizione conservati, H24/AFK/memoria/desideri/
intuizioni/conversazione preservati. `isola_azioni.py` e `isola_controllore.py`
**non** vengono eliminati: solo i metodi della sez. 1, e **dopo** l'aggiornamento
dei test che li citano.

---

## 8. Stato dell'implementazione

**Implementazione preparata sul ramo `fix/tab-azioni-decisione-unica`.**
Non è stata modificata `main`. Il flusso standard delle richieste di Emi
usa ora una sola decisione di `plan_action()` e avvia il piano completo con
`start_generated()`. I passi restano nel motore soltanto per l'esecuzione
fisica simulata; il TAB Azioni mostra la frase completa di Gemma e l'attività,
senza fasi, liste o contatori.

### File modificati

- `isola_pianificatore.py` — versione 0.14.0: campo `frase` nel piano,
  validazione con minimo di un passo e frase destinata al TAB Azioni.
- `isola_azioni.py` — versione 0.12.0: conserva `frase` nell'episodio;
  `cancel()` salva prima il residuo dell'attività condivisa.
- `isola_controllore.py` — versione 1.0.0: non avvia più episodi staged
  per le richieste normali; rilegge le posizioni dopo Gemma; una nuova
  richiesta operativa sostituisce l'episodio precedente sotto il lock
  di avanzamento. La posizione di Isola viene riletta dopo Gemma; nessun
  rientro automatico viene aggiunto al piano. I messaggi conversazionali
  lasciano proseguire l'attività.
- `isola_finestra_qt_modificato.py` — versione 1.0.0: TAB Azioni compatto,
  con una sola attività e la frase di Gemma; registra i cambi stanza di Emi.
- `isola_posizioni.py` — versione 0.5.0: un solo evento di movimento
  pendente; evento superato o consumato non viene riproposto; lo stimolo
  sonoro è localizzato nella stanza di arrivo.
- `isola_customtkinter.pyw` — versione 1.6.0: rivalida e consuma l'evento
  sonoro una sola volta; se esiste già un episodio attivo, il rumore non
  avvia un secondo movimento.

### Codice progressivo legacy

Le funzioni `start_staged()`, `append_phase()`, `plan_next_phase()`,
`_applica_decisioni_progressive()` e i relativi campi sono ancora presenti
per compatibilità con i vecchi episodi e con le suite statiche. Il nuovo
percorso standard non li invoca. La rimozione definitiva è rinviata a una
pulizia successiva, dopo aver aggiornato e verificato le suite che li
riferiscono. Gli episodi staged legacy in stato `IN_ATTESA_DI_DECISIONE`
non vengono più rivalutati automaticamente.

### Verifiche e limiti

- Verificata staticamente la presenza del nuovo avvio `start_generated()`
  e l'assenza di `start_staged()` nel ramo standard di `_inoltra()`.
- Verificata la rilettura della posizione dopo la chiamata a Gemma.
- Un episodio richiesto da Emi viene sospeso durante la classificazione di
  un nuovo messaggio; se Gemma riconosce conversazione, viene ripreso con
  compensazione del tempo. Se riconosce una nuova azione, viene sostituito.
- Verificato il collegamento Qt → `registra_spostamento_emi()`.
- Verificato il consumo dell'evento sonoro dopo decisione, stimolo scaduto
  o presenza di un episodio già attivo.
- Verificato che il residuo condiviso venga aggiornato prima di passare
  il contesto della nuova decisione a Gemma e conservato anche alla
  cancellazione dell'episodio precedente.
- Il Pianificatore imposta `imprevisto: null`: nessun episodio operativo
  apre un secondo ciclo di decisione o resta sospeso in attesa di una fase.
- Quando una nuova richiesta sostituisce un'iniziativa AFK, il Controllore
  azzera il latch di sospensione precedente: la nuova azione di Emi può
  iniziare subito e non eredita il blocco dell'attività autonoma.
- L'ID dell'episodio viene marcato come già risposto prima della chiamata
  chat, così il tick non può anticipare una seconda battuta mentre Gemma
  sta ancora formulando la risposta.
- Nessun workflow GitHub Actions è configurato per questo commit.
- **Non eseguiti** `py_compile`, test automatici locali o prove con LM Studio.
  I numeri delle suite precedenti (612 verifiche verdi e 833/13 in
  `test_pannelli`) non sono attribuibili a questa implementazione.

### Prove PC ancora necessarie

| # | scenario | risultato atteso |
|---|---|---|
| T1 | Emi e Isola in cucina, richiesta «andiamo in soggiorno» | un solo episodio, nessun ritorno automatico |
| T2 | Emi cambia stanza mentre Gemma elabora | nessun uso della posizione precedente |
| T3 | click stanza durante un'attività già avviata | evento consumato, nessun secondo movimento |
| T4 | Emi si sposta senza chiedere un'azione | un solo stimolo verso la stanza di arrivo, se Isola è altrove |
| T5 | attività condivisa interrotta da una nuova richiesta | residuo precedente conservato |
| T6 | messaggio conversazionale durante un'attività | chat normale, attività invariata |
| T7 | nuova richiesta operativa durante un'attività | episodio precedente annullato e sostituito |
| T8 | iniziativa AFK | decisione AFK, memoria e silenzio in chat invariati |

**Stato:** implementazione sul ramo dedicato, in attesa di revisione e prove
automatiche/runtime. Nessuna dichiarazione di test superati per questa fase.
