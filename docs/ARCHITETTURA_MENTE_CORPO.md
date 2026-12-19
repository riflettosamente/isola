# Architettura mente-corpo: nuovo ingresso delle decisioni

**Stato:** proposta tecnica, non implementata  
**Base verificata:** `main` al commit `da7e08b9eb037546a0f96d04fff26a62c884187c`  
**Scopo:** separare la volontà di Isola dall'esecuzione tecnica del suo corpo, senza perdere le protezioni e le funzioni già presenti.

## 1. Principio architetturale

Gemma4 non è Isola e non deve diventare un decisore esterno che impartisce ordini a Isola. È la capacità cognitiva estesa attraverso cui Isola comprende la situazione, valuta le alternative e formula una decisione.

- **Isola:** identità, DNA, personalità, memoria, desideri, percezioni, intenzioni e decisioni.
- **Gemma4 / mente estesa:** processo cognitivo usato da Isola per comprendere e deliberare. Non è un'entità distinta e non possiede una volontà propria.
- **Controllore:** coordinatore del runtime. Gestisce tempi, concorrenza, gate, sospensioni, stato degli episodi e passaggio delle decisioni al corpo. Non sceglie l'obiettivo al posto di Isola.
- **Motore azioni:** corpo operativo simulato. Valida la forma eseguibile del piano, avanza i passi e aggiorna lo stato corporeo e la posizione.
- **Conversazione:** ingresso cognitivo ordinario. La richiesta di Emi deve arrivare qui prima di essere trasformata in un'attività fisica.

La regola è: **la mente decide se e cosa fare; il runtime stabilisce se e come quella decisione può essere eseguita in sicurezza.**

## 2. Diagnosi del percorso attuale

Nel ramo verificato, il percorso principale è:

`Controllore.invia_in_thread()` → `Controllore._inoltra()` → `IsolaPlanner.plan_action()` → `IsolaActionEngine.start_generated()` → `Controllore._chat()` → `Conversazione.rispondi()`.

Il primo passaggio Gemma decide se la richiesta è un'azione, può rifiutarla e costruisce il piano. Dopo l'avvio, una seconda chiamata a Gemma produce la risposta in voce Isola. Il Controllore quindi non è soltanto un esecutore: il suo ingresso chat delega la decisione a un Pianificatore separato dalla normale mente conversazionale.

Esistono inoltre ingressi decisionali secondari:

- `CicloPonte._valuta()` → `plan_action()`: percorso di riserva per messaggi intercettati dal ponte.
- `CicloPonte._pianifica_rumore()` → `plan_action(origine="percezione")`: decisione in risposta a un evento ambientale.
- `CicloPonte._iniziativa()` → `decidi_afk()`: scelta autonoma durante l'assenza di Emi.
- `CicloPonte._rivaluta_fase()` → `plan_next_phase()`: scelta su come proseguire un'attività già accettata.
- `Controllore._inoltra()` → `judge_reply()`: interpretazione della risposta di Emi a un chiarimento.
- `Controllore._esegui_valutazione()` → `valuta_ripresa()`: scelta se riprendere o abbandonare un'attività autonoma sospesa.

Il vecchio `isola_pensiero.pyw` contiene riferimenti al Pianificatore ma non appartiene al percorso Qt attivo e resta fuori da questa migrazione.

## 3. Architettura obiettivo per la chat

Il percorso ordinario dovrà diventare:

`Emi` → gate di presenza e ingresso del Controllore → `Conversazione.rispondi()` → mente di Isola (Gemma4 + DNA + memoria + stato) → eventuale richiesta strutturata di azione → validazione runtime → `IsolaActionEngine` → risposta finale di Isola.

La conversazione usa il meccanismo di tool calling già presente. Si aggiunge un solo strumento interno, concettualmente chiamato `avvia_azione_fisica`, che Isola può invocare quando decide autonomamente di compiere un'azione.

Lo strumento non deve decidere se la richiesta di Emi sia un comando. Deve soltanto ricevere una decisione già presa dalla mente e tentare di renderla eseguibile.

### Contratto dello strumento

Input concettuale:

- obiettivo dell'azione;
- passi ordinati;
- per ogni passo: descrizione, durata e metadati ammessi (intent, oggetto, luogo);
- eventuale indicazione di attività condivisa.

Output:

- avvio accettato: identificativo episodio e conferma tecnica minimale;
- avvio rifiutato: motivo comprensibile e non ambiguo;
- nessuna azione: la mente continua la conversazione senza chiamare lo strumento.

Il modello non deve poter impostare requester, stato dell'episodio, indice corrente, posizione verificata, timestamp, esito di completamento o altri campi interni. Questi dati appartengono esclusivamente al runtime.

La risposta finale in chat viene generata dalla stessa chiamata cognitiva che ha scelto l'eventuale strumento, dopo averne ricevuto il risultato. Non serve una seconda chiamata dedicata a riscrivere la decisione, salvo i normali giri del protocollo tool calling.

## 4. Responsabilità che restano nel runtime

Il Controllore e il motore conservano le protezioni non cognitive:

1. gate di presenza: una richiesta non supera il gate se Emi e Isola sono in stanze diverse;
2. serializzazione delle richieste e gestione del worker LM Studio;
3. sospensione e ripresa dei passi, lock e protezione dalle race;
4. verifica che l'episodio precedente possa essere sostituito o che il nuovo episodio possa partire;
5. validazione strutturale del piano e dei metadati;
6. destinazioni limitate alle stanze riconosciute; solo `intent="muovi"` può cambiare la posizione;
7. avvio effettivo tramite `start_generated()`: una decisione non equivale a un'azione iniziata;
8. registrazione dei resoconti e audit degli strumenti realmente invocati;
9. aggiornamento del corpo e del mondo simulato solo in seguito ai passi effettivamente accettati/completati dal motore.

Il runtime può rifiutare un piano non eseguibile, ma non deve inventare un obiettivo alternativo né trasformare un rifiuto tecnico in una decisione personale di Isola.

## 5. Cosa fare del Pianificatore attuale

Non va cancellato in blocco e non va semplicemente rinominato.

La sua logica va divisa in due categorie:

**Da assorbire nella mente di Isola:**
- interpretazione della richiesta di Emi;
- scelta conversazione / azione;
- scelta dell'obiettivo e dei passi;
- decisioni di rifiuto e relativa motivazione;
- interpretazione dei chiarimenti;
- scelta di proseguire, concludere o chiedere chiarimenti;
- scelta di riprendere o abbandonare un'attività autonoma.

**Da conservare come validazione o utilità tecnica:**
- sanitizzazione e controllo dei dati restituiti dal modello;
- validazione degli intent e delle stanze;
- normalizzazione di strutture JSON;
- controlli di coerenza che impediscono piani vuoti, malformati o non eseguibili.

La separazione va realizzata estraendo prima le funzioni pure di validazione, senza cambiare contemporaneamente i comportamenti decisionali. I metodi decisionali esistenti restano temporaneamente disponibili per i percorsi non ancora migrati.

## 6. Migrazione in fasi

### Fase A — ingresso chat, una sola mente

1. Estrarre da `plan_action()` la validazione pura del piano, senza chiamate LLM.
2. Introdurre lo strumento interno `avvia_azione_fisica` nella Conversazione, con schema ristretto e handler fornito dal runtime.
3. Spostare in `Conversazione.rispondi()` la scelta se parlare, rifiutare o chiedere l'avvio di un'azione.
4. Fare in modo che l'handler usi il validatore estratto e poi `start_generated()`, senza permettere al modello di modificare lo stato interno.
5. Rimuovere la chiamata preventiva a `plan_action()` da `Controllore._inoltra()` soltanto dopo aver verificato equivalenza di gate, sospensione, sostituzione episodi, attività condivise e resoconti.
6. Evitare che il ponte elabori una seconda volta lo stesso messaggio. Il percorso di riserva va disattivato per i messaggi già gestiti, non lasciato come secondo decisore.

### Fase B — percezione e iniziativa autonoma

7. Portare nella mente di Isola la scelta di risposta a un rumore; il runtime fornisce soltanto lo stimolo verificato e la posizione di Isola.
8. Portare nella mente la scelta AFK; il Controllore conserva timer, soglie, stato di assenza e condizioni di avvio.
9. Conservare il vincolo che un evento ambientale non riveli a Isola la posizione o il contenuto di Emi.

### Fase C — continuità delle attività

10. Portare nella mente la decisione su fasi successive, chiarimenti e ripresa AFK.
11. Lasciare al Controllore l'applicazione atomica degli esiti e la gestione degli stati WAITING / IN_PROGRESS / COMPLETED / CANCELLED.
12. Rimuovere i metodi decisionali dal Pianificatore solo quando tutti i chiamanti attivi sono migrati e i test di regressione sono passati.

## 7. Condizioni di accettazione per la Fase A

La migrazione non è accettata finché non sono verificati almeno questi casi:

- una richiesta conversazionale non crea un episodio;
- una richiesta fisica crea un solo episodio e una sola risposta di chat;
- un rifiuto dello Statuto viene formulato da Isola e resta vincolante;
- una richiesta non eseguibile non viene narrata come già iniziata;
- un messaggio durante un'attività non provoca doppia elaborazione;
- il gate di presenza continua a bloccare i messaggi quando le stanze sono diverse;
- la posizione cambia solo con un passo di movimento valido;
- l'attività condivisa conserva il residuo e non viene chiusa implicitamente;
- gli strumenti digitali (MemoryVision, web, memoria) restano distinti dalle azioni fisiche;
- `isola_tool_audit.jsonl` registra solo strumenti effettivamente invocati;
- i test automatici passano e viene eseguito almeno un test reale con LM Studio/Gemma4.

I test statici non sostituiscono la prova runtime con il modello effettivamente usato sul PC.

## 8. Vincoli di questa proposta

Questa modifica documentale non cambia il comportamento dell'applicazione. Non modifica prompt esterni, memoria, database, UI, motore azioni o file legacy. Non autorizza a cancellare `isola_pensiero.pyw`, `isola_ui.py` o il Pianificatore prima della migrazione dei rispettivi chiamanti.

**Prima implementazione consigliata:** Fase A, punto 1. Separare e testare la validazione pura del piano. È il passaggio più piccolo che prepara il nuovo ingresso cognitivo senza cambiare ancora il comportamento osservabile di Isola.
