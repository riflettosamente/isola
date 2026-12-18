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
  lo stato dell'episodio e applica la transizione scelta da Isola, inclusa
  la ripresa o l'abbandono di un'attività autonoma sospesa.
- **Motore azioni:** accetta o rifiuta l'episodio e ne aggiorna avanzamento,
  posizione e stato.
- **Conversazione:** registra la chiamata effettiva del tool e permette a
  Isola di formulare la risposta finale.

Il tool `avvia_azione_fisica` è abilitato soltanto nel turno chat avviato da Emi.
Il tool `decidi_prossima_fase` è abilitato soltanto nel turno interno avviato
dal Controllore per un episodio progressivo specifico. Le decisioni silenziose
non vengono mostrate né salvate come battute della cronologia.

### Iniziativa autonoma H24 e percezioni ambientali

Il Controllore conserva le soglie temporali, il controllo di presenza,
l'esclusione delle attività concorrenti e la prenotazione del worker.
Quando scatta la finestra H24, passa a Conversazione il contesto fattuale
(ora e fascia, posizione verificata di Isola, cronologia recente, eventuale
attività condivisa e contesto cognitivo). Il ritmo giornaliero orientativo
(risveglio 7-10, colazione e igiene, spuntino verso le 11, pranzo verso le
13, tempo libero, cena 18-18:30, riposo 22-01) è un riferimento temporale:
non introduce ancora una simulazione dei bisogni fisiologici. Isola decide
se iniziare qualcosa o non fare nulla tramite `decidi_iniziativa_autonoma`.
Il tool applica
`start_afk()` e registra la decisione soltanto dopo aver ricevuto la scelta.

Per il rumore, il CicloPonte rileva lo stimolo derivato da un movimento reale
e lo consegna a Isola senza chiamare `plan_action()`. Isola decide se
ignorarlo o indagarlo tramite `decidi_reazione_percezione`. Prima di avviare
il movimento, il Controllore verifica che sia ancora lo stesso evento
ambientale, che la percezione sia ancora valida e che il piano contenga
un movimento verso la provenienza del suono. L'episodio resta autonomo
(`requester="isola"`) e non produce messaggi in chat.

Entrambi i turni sono interni: usano il DNA e le capacità di Conversazione,
ma non salvano la risposta generata come battuta e consentono soltanto il
tool previsto per quella decisione.

### Ripresa delle attività autonome sospese

Quando Emi torna a scrivere, il Controllore sospende subito l'avanzamento
dell'episodio autonomo e conserva i progressi. Dopo il silenzio previsto,
raccoglie obiettivo, passi completati e residui, stato di attesa, posizione,
eventuale attività condivisa e conversazione recente. Questi sono fatti,
non un verdetto.

La decisione avviene in un turno interno silenzioso di
`Conversazione.rispondi()`. Isola sceglie `riprendi` oppure `abbandona`
tramite `decidi_ripresa_attivita`. Il tool è abilitato soltanto nel thread
della valutazione e una sola volta. Il Controllore verifica che sia ancora
lo stesso episodio autonomo e applica la scelta:
- `riprendi`: riattiva il corpo dal passo residuo e compensa il tempo
  trascorso in sospensione; se nel frattempo Emi ha scritto, resta sospeso;
- `abbandona`: annulla l'episodio nel motore, senza marcarlo come completato.

Se il turno cognitivo fallisce o non produce una decisione utilizzabile,
resta il fallback prudente precedente: riprendere, ma soltanto dopo il
controllo atomico che verifica che Emi non abbia scritto nel frattempo.
La risposta interna non viene salvata come battuta e non appare in chat.
`IsolaPlanner.valuta_ripresa()` resta temporaneamente nel codice legacy,
ma non è più chiamato dal percorso runtime.

## Percorsi non ancora migrati

Restano da migrare:

- percorso di riserva del CicloPonte per messaggi non intercettati dal
  Controllore, che continua temporaneamente a usare `IsolaPlanner`.

I metodi legacy `IsolaPlanner.plan_next_phase()` e
`IsolaPlanner.valuta_ripresa()` restano nel codice, ma non sono più
collegati ai rispettivi percorsi runtime. La decisione `decidi_afk()`
non è più usata dal percorso H24; `plan_action()` resta soltanto nel
percorso di riserva del Ponte.

## Limiti della verifica

Le modifiche sono state controllate staticamente su main. Non sono stati
eseguiti test automatici o prove con LM Studio/Gemma4 reale. La verifica
funzionale dei tool e del comportamento progressivo resta da fare
nell'ambiente locale di Isola.
