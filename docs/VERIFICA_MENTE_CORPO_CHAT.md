# Verifica: decisioni nel turno conversazionale

## Modifica

### Decisione fisica, chiarimenti e fasi progressive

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

Quando una fase progressiva termina, il Controllore raccoglie i fatti
dell'episodio (obiettivo, richiesta originaria, passi completati, posizione
e contesto) e avvia un turno interno di Conversazione. Isola sceglie
`continua`, `chiarimento` o `completato` e invoca
`decidi_prossima_fase`. Il tool non chiama modelli e non decide: verifica
che l'episodio sia ancora quello in attesa e applica la transizione al
motore. La validazione rifiuta fasi prive di passi validi, fuori obiettivo,
ripetitive o oltre il limite. Per le attività silenziose il turno cognitivo
non pubblica una battuta e non aggiunge la risposta interna alla cronologia.

## Responsabilità

- **Isola / Gemma4:** interpreta il messaggio, decide se agire, compone
  l'obiettivo e i passi, e decide come proseguire un'attività progressiva.
- **Controllore:** applica gate e coordinamento, raccoglie fatti, controlla
  lo stato dell'episodio e applica la transizione scelta da Isola.
- **Motore azioni:** accetta o rifiuta l'episodio e ne aggiorna avanzamento,
  posizione e stato.
- **Conversazione:** registra la chiamata effettiva del tool e permette a
  Isola di formulare la risposta finale.

Il tool `avvia_azione_fisica` è abilitato soltanto nel turno chat avviato da Emi.
Il tool `decidi_prossima_fase` è abilitato soltanto nel turno interno avviato
dal Controllore per un episodio progressivo specifico. Le decisioni silenziose
non vengono mostrate né salvate come battute della cronologia.

## Percorsi non ancora migrati

Questa verifica copre il percorso ordinario della chat e la decisione sulle
fasi progressive. Restano da migrare in fasi successive:

- iniziativa autonoma H24 e percezioni ambientali nel CicloPonte;
- scelta di ripresa o abbandono delle attività AFK.

Questi percorsi continuano temporaneamente a usare il Pianificatore. Non
sono stati rimossi né alterati in questa fase. Il metodo legacy
`IsolaPlanner.plan_next_phase()` resta nel codice, ma non è più collegato
al percorso runtime delle fasi progressive.

## Limiti della verifica

Le modifiche sono state controllate staticamente su main. Non sono stati
eseguiti test automatici o prove con LM Studio/Gemma4 reale. La verifica
funzionale dei tool e del comportamento progressivo resta da fare
nell'ambiente locale di Isola.
