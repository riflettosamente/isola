# Verifica: decisioni nel turno conversazionale

## Modifica

### Decisione fisica e chiarimenti progressivi

Il percorso ordinario dei messaggi di Emi non chiama più
`IsolaPlanner.plan_action()` prima della chat.

Il turno di `Conversazione.rispondi()` riceve DNA, cronologia e strumenti.
Quando Isola decide che serve un'azione fisica, Gemma può invocare
`avvia_azione_fisica`. Il tool non interpreta la richiesta e non chiama
modelli: normalizza il piano con `isola_validazione_piano.validate_plan()`,
gestisce in modo atomico l'eventuale sostituzione dell'episodio e consegna
il piano a `IsolaActionEngine.start_generated()`.

La risposta conversazionale viene formulata dopo il risultato del tool,
nello stesso turno di Isola. L'esecuzione effettiva continua a essere
registrata da `Conversazione.esegui_strumento()` nell'audit strumenti.

Quando un'attività progressiva è in attesa di un chiarimento, il Controllore
passa a Conversazione la domanda originaria e l'obiettivo. Isola valuta la
risposta nel proprio turno e, se necessario, invoca
`gestisci_chiarimento_attivita` con esito `risolto` o `annulla`.
Il runtime controlla che l'episodio sia davvero in attesa e applica la
transizione al motore. Se il messaggio non risponde alla domanda, Isola non
chiama il tool e l'attività resta in attesa. Il percorso chat non chiama più
`IsolaPlanner.judge_reply()`.

## Responsabilità

- **Isola / Gemma4:** interpreta il messaggio, decide se agire e compone
  l'obiettivo e i passi.
- **Controllore:** applica gate e coordinamento, valida i dati, protegge
  lo stato dell'episodio e inoltra la decisione al motore.
- **Motore azioni:** accetta o rifiuta l'episodio e ne aggiorna avanzamento,
  posizione e stato.
- **Conversazione:** registra la chiamata effettiva del tool e permette a
  Isola di formulare la risposta finale.

Il tool è abilitato soltanto nel turno chat avviato da Emi. Non è disponibile
nelle voci autonome di Isola o in altri turni interni, evitando che una
risposta di servizio avvii un'azione usando una richiesta precedente.

## Percorsi non ancora migrati

Questa modifica riguarda esclusivamente il percorso ordinario della chat.
Restano da migrare in fasi successive:

- iniziativa autonoma H24 e percezioni ambientali nel CicloPonte;
- decisioni progressive e rivalutazioni delle fasi;
- decisioni progressive sulle fasi già avviate;
- scelta di ripresa o abbandono delle attività AFK.

Questi percorsi continuano temporaneamente a usare il Pianificatore. Non
sono stati rimossi né alterati in questa fase.

## Limiti della verifica

La modifica è stata controllata staticamente sul branch. Non sono stati
eseguiti test automatici o prove con LM Studio/Gemma4 reale. La verifica
funzionale del tool, dell'audit e del movimento fisico resta da fare
nell'ambiente locale di Isola.
