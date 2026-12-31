# VERIFICA — Stato aggiornato (31-12-2026)

**Snapshot sorgenti:** Passaggio 235, compattazione del Diario di Ricerca.
**Ultimo passaggio codice:** Passaggio 235.

## Passaggio 235 — leggibilità del Diario di Ricerca (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.9.1**: nel solo TAB Diario di Ricerca, l’interlinea dei pensieri passa da 1.55 a 1.3, lo spazio tra riflessioni da 17 a 8 px e la separazione tra motivazione, domande e utilizzo da una riga vuota a un singolo a capo. Timestamp, ordine cronologico, aggiornamento progressivo, conservazione dello scroll e TAB Esplorazione restano invariati.
- Modifica esclusivamente presentazionale; nessun cambiamento a dati, strumenti, ricerca o archivio.
- Verifiche statiche testuali e refetch GitHub `main`. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/PySide6.


## Passaggio 234 — migrazione dipendenza DuckDuckGo a ddgs (31-12-2026)

- `isola_strumento_visione_web.py` **0.3.9**: la dipendenza dichiarata passa da `duckduckgo_search` a `ddgs`. `_get_ddgs_engine()` continua a preferire `from ddgs import DDGS`; il vecchio import resta soltanto come fallback temporaneo per installazioni non ancora migrate. Le chiamate esistenti `DDGS().text()` e `DDGS().images()` e i parametri usati da Isola non cambiano.
- Compatibilità verificata sulle API documentate dal progetto `ddgs`: Python >=3.10 (incluso 3.14), metodi `text()` e `images()`, parametri `region`, `safesearch` e `max_results`. Non sono state eseguite ricerche live né installazioni sul PC dell’utente.
- Per eliminare il warning nell’ambiente Windows corrente, dove risulta installato `duckduckgo_search` 8.1.1 e `ddgs` non era presente all’ultima verifica, occorre installare `ddgs` nello stesso interprete Python usato da Isola. Il fallback verrà usato soltanto se il nuovo pacchetto non è disponibile.
- Nessuna modifica ai flussi di ricerca, ai risultati, alla ricerca inversa o alla gestione delle immagini.


**Snapshot sorgenti:** Passaggio 233, cancellazione esplicita dei racconti dal GdP.
**Ultimo passaggio codice:** Passaggio 233.

## Passaggio 233 — cancellazione esplicita dei racconti dal GdP (31-12-2026)

- isola_finestra_qt_modificato.py **1.9.0**: aggiunge il pulsante Cancella accanto a Nuovo racconto e Aggiorna. Agisce soltanto sul progetto selezionato, richiede conferma esplicita mostrando titolo, fase e ID, avverte che l’eliminazione è definitiva e disabilita l’azione quando non c’è una selezione. La UI impedisce l’operazione quando AFK risulta abilitato.
- isola_giardino.py **1.49.0**: aggiunge elimina_racconto(id), sincronizzato con il lock dell’archivio. Risolve il progetto tramite ID e consente la rimozione soltanto di una cartella progetto direttamente contenuta in In lavorazione o Archivio, verificando che i metadati riportino lo stesso ID. Elimina la sola cartella del progetto selezionato, inclusi manoscritto, diario, scaletta, note e versioni.
- Nessun progetto esistente è stato cancellato durante questa modifica. Nessuna cancellazione automatica, deduplicazione o modifica dei collegamenti agli altri materiali.


**Snapshot sorgenti:** Passaggio 232, continuità autoriale dei racconti nel ciclo AFK.
**Ultimo passaggio codice:** Passaggio 232.

## Passaggio 232 — continuità autoriale dei racconti nel ciclo AFK (31-12-2026)

- `isola_pianificatore.py` **0.19.13**: aggiunge l'intento `prosegui_racconto` e il campo strutturato `giardino_racconto_id`. Il planner deve indicare l'ID esatto di un progetto presente nel contesto; `sanitize_afk()` verifica il formato e rifiuta una scelta di prosecuzione priva di ID. Gli altri intenti non trasportano un ID residuo. Il contesto del Giardino ricevuto dal planner passa da 1.000 a 8.000 caratteri.
- `isola_giardino.py` **1.48.0**: `contesto_iniziativa_afk()` espone tutti i racconti attivi, con ID, titolo, fase, eventuale revisione pendente e punto di ripresa sintetico. I progetti in REVISIONE/SCRITTURA/VALIDAZIONE vengono elencati prima dei BOZZETTO, senza imporre una priorità decisionale. `consulta_materiale_testuale(racconto_id=...)` restringe la lettura al progetto scelto; se l'ID non corrisponde a un racconto attivo, non ripiega su un altro materiale casuale. La consultazione libera conserva la selezione casuale precedente.
- `isola_customtkinter.pyw` **1.8.90**: propaga l'ID dalla decisione AFK al worker e all'Archivio. Quando prepara un nuovo progetto, aggiunge al dossier il riepilogo dei racconti aperti.
- `isola_cognitive_engine.py` **0.9.77**: la proposta di un nuovo racconto riceve il contesto dei progetti aperti e lo considera senza bloccare nuove opere su temi vicini; la distinzione narrativa resta una decisione creativa di Isola.
- Nessuna modifica ai manoscritti, alle versioni esistenti, alle note di Emi, alle regole di scrittura o alla consultazione libera. Nessuna deduplicazione automatica dei titoli o dei temi.

Verifiche statiche testuali e refetch GitHub `main` dei quattro sorgenti e dei due documenti. Non eseguiti `py_compile`, `ast.parse`, test automatici, test AFK reale, UI o runtime Windows/LM Studio/Gemma4.

## Passaggio 231 — riduzione delle ripetizioni nel prompt conversazionale (31-12-2026)

- `isola_conversazione.py` **0.5.74**: `_contesto_autobiografico()` esclude le battute già presenti nella finestra di `storia()`, identificandole tramite timestamp, ruolo e testo. Restano disponibili le battute precedenti alla finestra e gli eventi interni di azione/decisione AFK. Il recupero autobiografico viene costruito dopo la finestra chat, senza modificare SQLite.
- Il payload chat imposta `repeat_penalty=1.0`, valore neutro documentato da LM Studio, per non applicare una penalità implicita alle parole riutilizzate. La documentazione LM Studio descrive il parametro come opzionale e specifica che 1 equivale a nessuna penalità.
- Le istruzioni autobiografiche e il prompt del recupero mnemonico sono stati compattati, conservando la distinzione tra record verificati, fonti non consultate, conversazioni storiche e registrazioni interne. Le regole specifiche su stato corporeo, posizione, presenza, azioni e visione restano separate.
- I messaggi assistant che precedono una tool call ora hanno `content: None`; le tool call e i relativi ID restano invariati. La cronologia conserva `ts` internamente per il confronto, ma lo rimuove dai dizionari inviati in `messages`.
- Nessuna modifica a `isola_llm.py`, streaming SSE, UI Qt, SQLite, ponte chat o strumenti.

File e versioni: `isola_conversazione.py` **0.5.74**. Commit sorgente: `024cf38f2863df8c9e6da1d2e2693bfd97ba7d96`.

Verifiche statiche testuali sul sorgente e refetch GitHub `main`. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove di compatibilità tool-call con LM Studio, UI o runtime Windows/Gemma4.

## Passaggio 230 — storico persistente della Ricerca Web (31-12-2026)

- `isola_ricercatore.py` **0.1.8**: aggiunge `storico(limite=15)`, lettura in sola lettura dell'archivio JSONL. Ricostruisce esclusivamente record `record_type == "ricerca_web_event"` con `session_id` e `RICERCA_AVVIATA`; raggruppa gli eventi in ordine, riallinea `utilizzo_previsto` a `utilizzo`, ricostruisce pensieri, ricerche, fonti, pagine, valutazioni e osservazioni. Le sessioni senza `RICERCA_CONCLUSA` risultano `INTERROTTA`. Non modifica `self._sessione` né riscrive il file. La lettura viene riutilizzata finché firma di modifica e dimensione del JSONL restano invariati, evitando scansioni integrali a ogni refresh UI.
- `isola_finestra_qt_modificato.py` **1.8.99**: aggiunge un selettore compatto `Attuale` + ultime 15 sessioni. All'avvio seleziona la ricerca attiva, se presente, altrimenti l'ultima sessione salvata. La selezione storica resta ferma quando inizia una nuova ricerca live; la sessione attiva resta disponibile sotto `Attuale`. Le sessioni interrotte sono etichettate e non vengono riprese.
- Il menu esclude l'ID della sessione live dal gruppo storico, evitando una seconda voce che la classificherebbe prematuramente come interrotta. Le sessioni prive di evento iniziale non vengono mostrate.
- Nessuna modifica a Shell, Conversazione, Controllore, strumenti di Gemma4, prompt o ciclo cognitivo.

File e versioni: `isola_ricercatore.py` **0.1.8**; `isola_finestra_qt_modificato.py` **1.8.99**.

Verifiche statiche testuali e refetch GitHub `main`. Non eseguiti `py_compile`, `ast.parse`, test automatici, test su JSONL runtime locale, UI o runtime Windows/PySide6/LM Studio.

# VERIFICA — Stato aggiornato (31-12-2026)

**Snapshot sorgenti:** Passaggio 229, Esplorazione ricompattata per pagina.
**Ultimo passaggio codice:** Passaggio 229.

### Correzione successiva al Passaggio 227

- `isola_finestra_qt_modificato.py` **1.8.96**: corretti gli attributi `href` dei collegamenti a pagine e immagini in Esplorazione, usando apici singoli negli attributi HTML per evitare escape non validi nelle f-string Python.
- Refetch GitHub `main` completato; controllo statico delle righe di collegamento. Non eseguito `py_compile` su Windows.

## Passaggio 229 — Esplorazione ricompattata per pagina (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.98**: l'intestazione di ogni pagina mostra numero, dominio e valutazione con colore sobrio; il titolo diventa il collegamento cliccabile, senza URL lungo a vista. Motivo è più discreto; Informazione valida ha gerarchia primaria e fondo `#161b21`. Immagini e osservazioni con URL corrispondente sono renderizzate dentro il blocco della pagina, prima del separatore. Le osservazioni senza corrispondenza restano visibili in un piccolo gruppo di fallback, senza essere perse. Separatore `#2a323c`, margini inferiori 24 px, padding inferiore 20 px e padding laterale della colonna 14/18 px.
- Modifica limitata al rendering QTextBrowser; nessun cambiamento a dati, strumenti o ciclo di ricerca.
- Verifica statica del blocco UI e refetch GitHub `main`.
- Non eseguiti `py_compile`, test automatici, UI o runtime Windows/PySide6.

## Passaggio 228 — Fonti e riferimenti ordinati per valore (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.97**: Fonti e riferimenti è suddiviso in tre sezioni mostrate solo se non vuote: Consultate, Trovate non aperte, Immagini. Per le pagine, `pagine[]` prevale su `risultati[]` e determina lo stato effettivo, inclusi i fallimenti `NON_CONSULTATA` mostrati come «Non consultabile». I risultati non associati a una pagina visitata restano «Non aperta». Le immagini usano caption, in alternativa alt, con troncamento e stato Osservata/Non osservata. Ogni voce ha titolo e una sola riga di metadati con dominio e stato; separatori sottili `#2a323c`, senza card annidate.
- Il riconoscimento delle pagine già visitate considera URL finale e URL richiesto, evitando che un risultato già aperto ricompaia tra i link non aperti.
- Verifica statica del blocco UI e refetch GitHub `main`.
- Non eseguiti `py_compile`, test automatici, UI o runtime Windows/PySide6.

## Passaggio 227 — Diario vivo e valutazione delle pagine visitate (31-12-2026)

- `isola_ricercatore.py` **0.1.7**: ogni pagina registra il motivo espresso da Isola al momento della lettura; un evento `PAGINA_VALUTATA` associa alla pagina l'esito e l'informazione che Isola ritiene valida. Una pagina `NON_CONSULTATA` viene forzata a `NON_CONSULTABILE` e non può ricevere informazioni valide. Il riepilogo espone questi campi senza ricostruire lo storico.
- `isola_customtkinter.pyw` **1.8.89**: il tool di lettura riceve il motivo della visita; il nuovo tool `valuta_pagina_ricerca_web` registra la valutazione esplicita. Il tool è disponibile anche nel percorso Ricerca Web AFK e il prompt chiede a Isola di valutare la pagina prima di proseguire.
- `isola_conversazione.py` **0.5.73**: la valutazione pagina è inclusa nell'elenco degli strumenti ammessi per la ricerca autonoma. Nessun secondo modello, motore o archivio.
- `isola_finestra_qt_modificato.py` **1.8.95**: il DIARIO è reso come flusso testuale continuo con timestamp discreti e scroll conservato; ESPLORAZIONE mostra la cronologia delle pagine con motivo, stato, valutazione e informazione valida, senza confondere snippet o testo grezzo con conoscenza selezionata da Isola.
- Le pagine storiche prive di motivo o valutazione restano esplicitamente non documentate; nessuna inferenza retroattiva.

**Verifiche statiche:** refetch GitHub `main` dei quattro sorgenti e dei due documenti; controllati i nuovi campi, la persistenza append-only, il vincolo sulle pagine non consultate, il tool e il filtro AFK, la firma Qt e i due rendering.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/PySide6/LM Studio/Gemma4. La corretta scelta semantica dei motivi e delle informazioni resta da osservare durante una ricerca reale.

**Snapshot sorgenti:** Passaggio 226, correzione della provenienza dei Pensieri di Isola.
**Ultimo passaggio codice:** Passaggio 226.

## Passaggio 226 — provenienza coerente e conservazione della coda Pensieri (31-12-2026)

- `isola_cognitive_engine.py` **0.9.76**:
  - Una richiesta Web live senza snippet non viene più sovrascritta da una vecchia ricerca recuperata casualmente. La memoria Web storica entra nel prompt soltanto quando non esiste una richiesta live.
  - Il prompt dell'interprete chiarisce quando `corpo=si` è appropriato: deve riguardare semanticamente il corpo di Isola, non basta che lo stato corporeo compaia come sfondo nel contesto. Richiede un riferimento concreto e vieta deduzioni non espresse.
  - Se l'interprete semantico non restituisce un risultato, `corpo` diventa `warn` (salvo annullamento), non `off`: indisponibilità tecnica e assenza di riferimento corporeo restano distinte.
- `isola_controllore.py` **1.8.45**: un pensiero generato e salvato viene accodato se i Pensieri sono ancora abilitati, anche se Giardino o Ricerca Web sono nel frattempo operativi. `svuota_pensieri()` continua a impedire la visualizzazione e il consumo durante tali attività; i pensieri tornano disponibili dopo l'uscita. La disattivazione manuale continua a impedire l'accodamento e a svuotare la coda.
- `isola_customtkinter.pyw` **1.8.88**: un esito `RACCONTO_AVVIATO` privo di testo consultato non viene inviato alla coda dei materiali da riflettere. Il log distingue questo caso dalla coda realmente piena; i materiali testuali consultati continuano a essere consegnati come prima.
- `isola_finestra_qt_modificato.py` **1.8.94**: commento del pannello PROVENIENZA aggiornato da nove a dieci indicatori.
- Restano invariati focus, probabilità di recupero delle azioni e della memoria Web storica, struttura dei dieci indicatori e significato degli altri tag. Nessun nuovo archivio o sistema parallelo.

**Commit sorgenti:** Motore Cognitivo `7e73787cb9baa98702fe8760a2db8dc346c075cb`; Controllore `07581598bde257cc56c510ae1850a0632a11790d`; Shell `89fa230a69140d3d762754e2a57e76a5e7e00a6f`; UI Qt `8b1a51deb4b614e98953044f0a177ba265ed2712`.

**Verifiche statiche:** refetch finale dei quattro sorgenti da GitHub `main`; controllati i gate Web live/storico, i tre esiti del riconoscimento corporeo, la distinzione tra progetto avviato e materiale consultato, l'accodamento condizionato ai Pensieri abilitati e il blocco del drenaggio durante Giardino/Ricerca Web. Nessuna modifica alle probabilità o al focus.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove runtime con LM Studio/Gemma4, UI Qt o test di concorrenza su Windows. La classificazione semantica del corpo e la resa effettiva dei badge richiedono runtime per essere confermate.


**Snapshot sorgenti:** Passaggio 225, ricongiungimento spontaneo con silenzio facoltativo.
**Ultimo passaggio codice:** Passaggio 225.

## Passaggio 225 — ricongiungimento spontaneo senza battuta obbligatoria (31-12-2026)

- `isola_controllore.py` **1.8.44**: il trigger del ricongiungimento resta invariato, ma passa a Gemma4 soltanto il fatto che Isola ha raggiunto Emi nella stessa stanza. Non prescrive saluto, tono, lunghezza o contenuto.
- `isola_conversazione.py` **0.5.72**: introduce l'origine dedicata `ricongiungimento`. Isola può formulare una battuta con parole proprie oppure restare in silenzio tramite un marcatore interno riconosciuto come esito valido. Il marcatore non viene mostrato in chat e i token intermedi non vengono trasmessi alla UI. Il turno resta isolato dalla cronologia e non salva una battuta vuota.
- La scelta di non parlare non viene trasformata in una frase standard, non produce un messaggio in chat e non viene trattata come errore. Il rilevamento della presenza, la distinzione tra movimento di Isola e ingresso di Emi, e le protezioni contro doppie risposte restano invariati.
- Nessuna modifica a AFK, Pianificatore, memoria autobiografica, strumenti, UI o prompt generale.
- Verifiche: controlli statici testuali sui rami di generazione, sul marcatore e sul percorso silenzioso; refetch GitHub finale. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.

**Snapshot sorgenti:** Passaggio 224, ciclo conversazionale per Ricerca Web AFK.
**Ultimo passaggio codice:** Passaggio 224.

## Passaggio 224 — Ricerca Web AFK ragionata e sequenziale (31-12-2026)

- `isola_conversazione.py` **0.5.71**: aggiunge il percorso `ricerca_web_afk`, isolato dalla cronologia e dalla persistenza della chat. Espone soltanto i sette strumenti Web, usa la priorità cognitiva, limita ogni risposta del modello a una sola operazione e verifica l'annullamento prima/dopo gli strumenti. Il ciclo conserva fino a 12 passaggi per consentire ricerca, lettura, valutazione e conclusione.
- `isola_customtkinter.pyw` **1.8.87**: sostituisce la ricerca AFK automatica basata sul primo link con il ciclo di `Conversazione`. La sessione viene aperta dal tool scelto da Isola; il wrapper chiude eventuali sessioni rimaste in corso e non avvia un secondo contesto esclusivo.
- `isola_ricercatore.py` **0.1.6**: una pagina che segnala l'assenza sia di testo leggibile sia di immagini individuabili resta `NON_CONSULTATA`.
- La ricerca della sessione restituisce un solo risultato candidato per volta; una pagina già consultata non viene letta nuovamente. Le istruzioni chiedono di distinguere risposta trovata, parziale, non trovata e pagina non consultabile, e di registrare riflessioni autentiche nel diario. Durante AFK, anche dopo il tool di conclusione, i Pensieri restano sospesi fino al termine della risposta finale di Conversazione; il wrapper rilascia il contesto soltanto dopo il completamento dell'intero turno.
- Non sono stati modificati il Pianificatore AFK, la frequenza delle decisioni, la scelta autonoma delle attività, la UI Qt o la preferenza manuale dei Pensieri. AFK OFF non viene usato come cancellazione dell'attività avviata; il controllo di interruzione resta legato al ritorno di Emi.
- Verifiche statiche testuali e refetch GitHub da branch dedicato. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.


**Snapshot sorgenti:** Passaggio 223, aggiornamento del diario Ricerca Web su `main`.
**Ultimo passaggio codice:** Passaggio 223, presentazione cronologica dei pensieri nella pagina Ricerca Web.

## Passaggio 223 — diario cronologico dei pensieri nella Ricerca Web (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.93**: la colonna sinistra della pagina Ricerca Web presenta le riflessioni registrate da Isola come schede cronologiche in stile ardesia e ambra. Ogni scheda distingue motivazione, domande e possibile utilizzo e mostra data e ora locale ricavate dal timestamp registrato.
- Il rendering continua a usare esclusivamente `snapshot()["pensieri"]` del Ricercatore Web: nessun nuovo archivio, nessuna generazione o ricostruzione di ragionamenti da parte della UI e nessuna modifica al motore o al ciclo di ricerca.
- Il refresh mantiene la posizione di lettura se Emi sta consultando il diario; se era già in fondo, segue automaticamente le nuove riflessioni.
- Non sono stati modificati il pannello Esplorazione, le Fonti, gli strumenti, i prompt, la scelta autonoma o lo standby dei Pensieri ordinari.
- Commit UI: `3c72b117c6c56f1a3a1c30f6a81090d55fc60d70`.
- Verifiche statiche testuali e refetch GitHub finale documentati dopo l'aggiornamento. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/PySide6/LM Studio.



**Snapshot sorgenti:** Passaggio 222, sorgenti aggiornati su `main`.
**Ultimo passaggio codice:** Passaggio 222, correzioni di stato e chiusura della Ricerca Web.

## Passaggio 222 — correttezza degli esiti e chiusura della Ricerca Web (31-12-2026)

- `isola_ricercatore.py` **0.1.5**: una fonte passa a `CONSULTATA` soltanto quando la pagina ha stato `CONSULTATA`. I riferimenti immagine vengono estratti dal contenuto integrale prima del limite di 24.000 caratteri applicato al testo della pagina. Un contenuto vuoto o con esito di download/lettura negativo resta `NON_CONSULTATA`.
- `isola_customtkinter.pyw` **1.8.86**: `ctrl.esci_ricerca_web()` viene eseguito in `finally`, anche se `concludi()` fallisce o la sessione non è più attiva. Gli errori di conclusione e di rilascio del contesto vengono registrati con stack trace.
- `isola_finestra_qt_modificato.py` **1.8.92**: l'esplorazione distingue «Pagina letta» da «Pagina non consultata» e mostra lo stato registrato. La firma di refresh è strutturale e non serializza l'intero snapshot JSON a ogni aggiornamento.
- Nessuna modifica alla scelta autonoma della Ricerca Web, al prompt, alla frequenza AFK, agli strumenti di ricerca o alla gestione della Biblioteca.
- Commit sorgenti: Ricercatore `b1dc5e8e5c3cf17df5e215ea667495abe0b80cdc` e correzione regex `76a219d4bf3e8dcc9430097b5d8a94db3bb9a416`; Shell `f412d236aa8782e1531339ac90da1f99b005d3df`; Qt `4348b02fba78d28704aa4c27723789f408dd3837`.
- Verifiche statiche testuali e refetch finale documentati dopo l'aggiornamento. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove I/O fault-injection, UI o runtime Windows/LM Studio.

## Passaggio 221 — correzione esiti e contatori MemoryVision AFK (30-12-2026)

- isola_strumento_memoria_visiva.py **0.7.2**: il risultato espone nuove osservazioni pixel, note testuali consultate ed elementi pertinenti; distingue NESSUN_RISULTATO dagli errori. Le note sono contate dopo lettura riuscita, le osservazioni dopo analisi valida e salvataggio.
- isola_statistiche_afk.py **0.3.0**: migrazione dei dati cumulativi senza azzerare i contatori esistenti; aggiunge due totali separati e li aggiorna con una scrittura atomica.
- isola_controllore.py **1.8.43**: espone il metodo per aggiornare i due contatori dettagliati.
- isola_customtkinter.pyw **1.8.85**: MemoryVision viene registrato come avviato soltanto dopo disponibilità del tool, inventario riuscito e controllo di interruzione. I controlli preliminari falliti vengono registrati come non avviati con il motivo. Errori e assenza di risultati pertinenti non vengono contati come completamenti. Nessuna modifica al prompt o alla libertà decisionale di Isola; resta il limite di tre nuove analisi.
- isola_finestra_qt_modificato.py **1.8.91**: il rapporto AFK mostra i due contatori nel riepilogo TXT, CSV e pannello Qt.
- Commit sorgenti: 00f61493999a4662c728ce32ad5ba7f30cbed7b6; 359f59c688d8efaf9c027761760b2c4d97312880; a06c08ff17c0c4285b36832e5d0d562740a07dfd; 03ac9762281e8860eb737eac3fd5c10f720db265; d819ac9de9f21eeadf84cc95b3b7eb96edcb11bb.
- La correzione successiva allinea anche lo stato mostrato quando Emi torna durante la consultazione. Refetch finale dei sette file e 24 controlli statici testuali superati su 24; non eseguiti py_compile, ast.parse, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 220 — rapporto AFK nel TAB Statistiche (30-12-2026)

- `isola_controllore.py` **1.8.42**:
  - I nuovi record `decisione_afk` includono il campo `Categoria:` con il codice normalizzato della categoria, oppure `non specificata`.
  - Non cambia il conteggio delle decisioni, il flusso AFK o la struttura SQLite: il campo è aggiunto al testo già conservato.
- `isola_finestra_qt_modificato.py` **1.8.90**:
  - Aggiunto il TAB **Statistiche** nel Motore Cognitivo.
  - Il pulsante **Genera rapporto AFK** legge in sola lettura i record `decisione_afk`, i resoconti `azione` e `isola_statistiche_afk.jsonl`.
  - Il rapporto mostra per ciascuna delle undici categorie decisioni, avvii, mancate partenze, esiti terminali collegati tramite ID episodio, conteggio cumulativo e scarto diagnostico.
  - Le decisioni storiche prive del campo categoria vengono classificate con euristiche conservative e contrassegnate come inferite; quelle non riconoscibili restano separate.
  - Sono disponibili esportazioni TXT e CSV. La generazione avviene soltanto su richiesta; nessuna scrittura negli archivi sorgente.
  - La classificazione storica dà precedenza alla consultazione del GdP rispetto alle parole relative alle suggestioni; riconosce inoltre il riferimento legacy `check_visual_memories` come MemoryVision.
- Limiti: gli esiti sono collegabili con certezza soltanto quando il record decisione contiene un ID episodio presente anche nel resoconto. Alcuni percorsi digitali possono incrementare le statistiche senza un resoconto `azione` associabile; lo scarto non costituisce da solo prova di errore.
- Commit Controllore: `32b8436496195c49cb84ebb1040fad3cc8386389`.
- Commit UI iniziale: `a6e498fb5826f0e41ced20b28dc1667e775e888a`; affinamento classificazione: `73feaa28161c9b49890ff146621fe5abd08f8e18`.
- Refetch GitHub effettuato dopo i commit. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/PySide6.

## Passaggio 219 — contatori per categoria AFK nel TAB Azione (30-12-2026)

- `isola_controllore.py` **1.8.41**:
  - Sostituito il contatore generale con undici contatori indipendenti, uno per ciascuna categoria AFK.
  - Ogni decisione registrata mentre AFK è ON incrementa esclusivamente la categoria selezionata, senza dipendere dall'avvio o dal completamento dell'attività.
  - Sono comprese le categorie riposo e nessuna iniziativa.
  - I conteggi vengono azzerati al passaggio AFK OFF→ON e sono esposti da `stato_afk()` nel campo `decisioni_per_categoria`.
  - I conteggi sono in memoria del processo; nessun archivio o scrittura SQLite aggiuntiva. Una categoria assente o non valida viene segnalata nel log e non attribuita arbitrariamente.
- `isola_finestra_qt_modificato.py` **1.8.88**:
  - Il TAB Azione mostra per ognuna delle undici categorie il conteggio e una barra proporzionale alla categoria più frequente nella sessione.
  - L'ultima categoria scelta è evidenziata. I conteggi restano visibili anche dopo AFK OFF e vengono azzerati alla sessione successiva.
  - Rimosso il precedente contatore generale.
  - Dicitura intervallo decisionale allineata ai 60 secondi effettivi.
- Commit Controllore: `5e19b57128324352af346b61caa8afd3c734972f`.
- Commit UI finale: `20910a5b61a895d0b55ed800970ac9a9e3b0c9dc`.
- Verifiche statiche: refetch GitHub, presenza delle undici chiavi, incremento della sola categoria valida, guardia AFK ON, reset sessione, esposizione del dizionario, rimozione del contatore generale, rendering QProgressBar e proporzione delle barre.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, prove concorrenza, UI o runtime Windows/PySide6.

## Passaggio 218 — aggiornamento del TAB Memoria (30-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.84**:
  - Il TAB Memoria mostra una sezione dedicata alla memoria autobiografica recente, con conteggi distinti di conversazioni reali (Emi/Isola) ed eventi interni (azioni concluse e decisioni AFK) disponibili tra ieri e oggi.
  - I conteggi sono letti in sola lettura da `isola.db`. La cache è legata alla revisione SQLite e viene ricalcolata quando cambia il database.
  - La UI chiarisce che si tratta di record disponibili, non della selezione esatta inviata a ogni singolo prompt. Mostra inoltre il criterio di priorità ai record recenti, la ripartizione del budget quando sono presenti entrambi i gruppi e il limite autobiografico di 2.000 caratteri.
  - Nessuna modifica alla selezione dei ricordi, ai prompt, alla persistenza o al comportamento del Motore Cognitivo.
- Commit sorgente: `db1fc32a4667ec39f2042a1a7b57d4cd7fd3cc86`.
- Verifiche previste: refetch GitHub, controllo versione, presenza del conteggio per origine, finestra ieri/oggi, cache per revisione e dichiarazione esplicita che i conteggi non equivalgono al prompt effettivo.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/PySide6. La resa grafica resta da verificare nell'app locale.

## Passaggio 217 — Memoria recente e motivazioni nelle decisioni AFK (30-12-2026)

- `isola_conversazione.py` **0.5.70**:
  - La selezione entro il budget autobiografico scorre i record dal più recente al più vecchio, evitando che il limite di caratteri privilegi gli eventi iniziali della giornata.
  - L'ordine di visualizzazione della chat resta cronologico. Il parametro `recenti_prima=True` permette al solo contesto AFK di ricevere i record in ordine inverso.
- `isola_customtkinter.pyw` **1.8.84**:
  - Il CicloPonte richiede il contesto autobiografico AFK con `recenti_prima=True`.
  - Il contesto cognitivo AFK può contribuire fino a 420 caratteri e quello autobiografico fino a 500; il Pianificatore riceve il blocco combinato senza il precedente taglio a 300 caratteri della memoria autobiografica.
  - Lo storico delle decisioni precedenti include anche la motivazione registrata da Isola (massimo 180 caratteri), oltre a scelta, attività ed esito.
- `isola_pianificatore.py` **0.19.12**:
  - Il campo CONTESTO accetta fino a 1000 caratteri.
  - Il prompt invita a considerare le motivazioni precedenti per riconoscere interessi e temi, senza trasformarle in impegni o vincoli.
- Nessuna modifica alle regole di movimento, alle categorie AFK, alla libertà di scelta, ai dispatcher di Racconti/Ricerca Web o ai gate operativi.
- Commit sorgenti in sequenza: `227213e80008f9490621c19cf1ce87f06fda7195` (Conversazione), `703978fcec2949167525b942ee330b65c9f7042c` (Shell), `70c2712cc4518f39f68980d310430a68a41d7d5e` (Pianificatore).
- Snapshot sorgenti finale: `70c2712cc4518f39f68980d310430a68a41d7d5e`.

**Verifiche effettuate:** refetch dei tre sorgenti da GitHub `main`; controllo delle versioni e 9 asserzioni statiche sui percorsi di selezione recente, ordinamento AFK, callback, budget del contesto, recupero delle motivazioni e prompt: 9/9 superate. Verificato che `main` punta allo snapshot sorgenti indicato. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove su SQLite reale, LM Studio/Gemma4, UI o runtime Windows.

## Passaggio 215 — Correzione sintassi del Motore Cognitivo (30-12-2026)

- `isola_cognitive_engine.py` **0.9.73**: corretta la list comprehension di `write_interior_state()`, ripristinando la parentesi quadra di apertura mancante nella definizione di `open_traces`. Era la causa del `SyntaxError: unmatched ']'` durante l'import del modulo.
- La modifica non cambia la selezione delle tracce, il limite dei dubbi, la persistenza JSONL o il comportamento cognitivo: ripristina soltanto la sintassi prevista.
- Commit sorgente: `3c9171d2ce237526fb3e10aed597244c107a5969`.

**Verifiche effettuate:** refetch del sorgente da GitHub `main`; confronto del blocco corretto e controllo della versione. La correzione rimuove la parentesi non bilanciata segnalata alla riga 1269.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La compilazione completa del modulo deve ancora essere confermata nell'ambiente Python 3.14 locale.

## Passaggio 214 — Nuovo tab Dubbi e raccolta cognitiva limitata (30-12-2026)

- `isola_cognitive_engine.py` **0.9.72**: l'interprete semantico riconosce `ha_dubbio` e `dubbio` indipendentemente da intuizioni e desideri. Le nuove tracce sono salvate nello stesso `isola_intuizioni.jsonl` con `trace_type=DUBBIO`; i record legacy con categoria `DUBBIO` sono riconosciuti. I dubbi simili vengono consolidati. Il limite è di **25 dubbi aperti** ed è applicato anche all'avvio: eventuali record legacy in eccesso vengono ricondotti alla soglia. Quando arriva una nuova voce oltre soglia, viene archiviato il dubbio aperto con punteggio minore (a parità, il più vecchio), senza cancellarlo deliberatamente. Le voci archiviate restano soggette al limite generale preesistente di 50 record dell'archivio condiviso.
- Lo stato interiore e i materiali di contesto distinguono esplicitamente i dubbi, senza presentarli come intuizioni. La raccolta non trasforma automaticamente le domande in compiti o obblighi.
- `isola_finestra_qt_modificato.py` **1.8.83**: aggiunto il tab **Dubbi** tra Desideri e Memoria, con stati, archivio, deduplicazione visiva e conteggio `aperte/25`. I dubbi non vengono mostrati nel tab Intuizioni.
- `isola_controllore.py` **1.8.39**: le statistiche della memoria escludono i dubbi dal conteggio delle intuizioni; il riconoscimento dei desideri resta separato.

**Verifiche statiche effettuate:** refetch da GitHub `main`; controllo di versioni, campi semantici, indipendenza dei tre riconoscimenti, salvataggio/consolidamento DUBBIO, limite 25 e archiviazione della voce meno rilevante, compatibilità con categorie legacy, separazione delle tre raccolte nella UI e conteggio delle intuizioni nel Controllore.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows. Il comportamento effettivo di classificazione semantica dovrà essere verificato con Gemma4 nel runtime locale.

## Passaggio 213 — Intervallo delle iniziative AFK ridotto a 60 secondi (30-12-2026)

- `isola_controllore.py` **1.8.38**: `INIZIATIVA_INTERVALLO_S` passa da 240 a 60 secondi. Il Controllore può quindi sottoporre a Gemma4 una nuova valutazione autonoma ogni minuto, nel rispetto dei controlli già esistenti.
- Restano invariati i 30 secondi di attesa iniziale dopo AFK ON, la logica di scelta di Gemma4, la possibilità di confermare la decisione precedente e tutti i controlli su AFK, presenza di Emi, episodi attivi e Giardino. L'intervallo non è una durata obbligatoria dell'attività e non impone a Isola di cambiarla ogni minuto.
- Nessuna modifica a Pianificatore, Shell, motore operativo, statistiche o formato dei dati persistenti.

**Verifiche statiche effettuate:** refetch del sorgente e dei documenti da GitHub `main`; controllo della versione, della costante a 60 secondi, dell'uso della costante nel ciclo decisionale e della permanenza dell'attesa iniziale a 30 secondi.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows.

## Passaggio 212 — Maggiore libertà nelle decisioni autonome AFK (30-12-2026)

- `isola_pianificatore.py` **0.19.11**: il prompt considera presenza di Emi, stato corporeo, attività condivise e storico come informazioni contestuali, non priorità o obblighi. Isola può restare a osservare Emi, ascoltare, stare in silenzio, pensare, cambiare attività, riposare o non iniziare nulla. Lo schema non richiede più la scelta binaria `condivisa/tempo_libero`; la categoria statistica è una stringa facoltativa, non un vincolo. Il campo `decisione` restituito dal sanitizer resta soltanto un valore neutro di compatibilità con i consumer storici.
- `isola_customtkinter.pyw` **1.8.83**: rimosse le forzature che sostituivano la scelta di Gemma con la descrizione dello stato corporeo, trasformavano l'azione in `False` o impedivano una nuova attività solo perché risultava un'interazione corporea coerente. Ricerca Web e MemoryVision non sono più subordinate a quella condizione. Un mantenimento viene registrato come tale soltanto se Isola lo indica nella categoria e lo stato corporeo effettivo è attivo. Restano i controlli su AFK ON/OFF, ritorno di Emi, episodio già attivo e validità dell'azione.
- `isola_controllore.py` **1.8.37**: una scelta senza avvio operativo viene registrata come `scelta autonoma`, salvo che Isola abbia indicato esplicitamente riposo o nessuna iniziativa. Non viene più classificata automaticamente come riposo.
- `isola_finestra_qt_modificato.py` **1.8.82**: il pannello Azioni mostra la scelta autonoma, il riposo, la nessuna iniziativa o il mantenimento condiviso in base allo stato effettivamente registrato, senza ricavare una falsa dicotomia dal campo legacy.
- Nessuna modifica alle regole AFK ON/OFF, al Giardino delle Possibilità, ai gate di sicurezza del motore operativo o alla gestione dell'interruzione quando Emi torna.

Commit sorgenti: Pianificatore `3868ddc9e126fedcfb5cd306954dc492537603c7` e successivi aggiornamenti dello stesso file; Shell `83229188f05e88b38f25afef9b90a33a823e4bdd`; Controllore `2c1beb3f1e0c082919be8eed3afb53569ae56f82`; Qt `b0960590a532326fa3a1bead1139653f8e4ea178`; ultimo aggiornamento Pianificatore `b1b3a3884f6482b3d6e7c313a20be580b2b82093`.

Verifiche statiche testuali su schema, sanitizer, prompt, consumer, rimozione dei gate corporei e presentazione UI. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows. La libertà della scelta e la coerenza del comportamento richiedono ancora una verifica nel runtime locale.

## Passaggio 211 — Sincronizzazione completa della matrice delle posizioni (30-12-2026)

- `isola_posizioni.py` **0.11.0**: aggiunge `sincronizza_matrice_da_stato_corporeo()`. La funzione mantiene `_STATO_LOCK` durante la lettura dello stato corporeo e la modifica della matrice, ricava entrambe le posizioni da `isola_stato_corporeo.txt`, le valida rispetto a `HOUSE_ROOM_NAMES` e aggiorna insieme `room` ed `emi_room` tramite `modifica_matrice()`. Le posizioni mancanti/non riconosciute, gli errori di lettura o la matrice non aggiornabile producono un esito negativo e un log esplicito; non vengono cancellati campi né inventate stanze.
- `isola_azioni.py` **0.12.13**: dopo ogni movimento riuscito richiama la sincronizzazione completa. Non aggiorna più la sola stanza di Isola lasciando potenzialmente obsoleto `emi_room`; un fallimento viene registrato senza annullare il movimento corporeo già scritto.
- `isola_finestra_qt_modificato.py` **1.8.81**: il cambio posizione dalla UI usa lo stesso helper, sostituendo l'allineamento locale dei due campi. Un fallimento viene registrato senza bloccare la UI.
- La sincronizzazione legge lo stato corporeo corrente mentre mantiene il relativo lock anche durante la scrittura della matrice: un movimento concorrente non può pubblicare nella matrice uno snapshot corporeo superato. Restano invariati il formato JSON, le altre chiavi della matrice, la logica dei movimenti, le statistiche e le regole della chat.

**Verifiche statiche effettuate:** refetch dei cinque file aggiornati; controllo delle versioni e dei riferimenti; verifica che entrambi i percorsi chiamino il medesimo helper, che il lock corporeo copra lettura e scrittura matrice, che i due campi siano assegnati nella stessa transazione e che i casi mancanti/non validi terminino senza scrittura.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, test di concorrenza/fault-injection, UI o runtime Windows/LM Studio.

==============================================================

## Passaggio 210 — Stanza finale delle attività generiche AFK (30-12-2026)

- `isola_statistiche_afk.py` **0.2.0**: aggiunge `attivita_generica_per_stanza`, con un contatore per ciascuna delle otto stanze. Il caricamento migra automaticamente i file esistenti, inizializzando a zero il nuovo gruppo e conservando i contatori precedenti. `incrementa_attivita_generica()` aggiorna totale e stanza in un'unica transazione e scrittura atomica; se la stanza non è valida, incrementa soltanto il totale.
- `isola_controllore.py` **1.8.36**: al completamento verificato di un episodio AFK generico di Isola legge la stanza finale tramite `leggi_presenza()` dal file corporeo autorevole. Registra totale e stanza con un'unica chiamata. Se la posizione è assente/illeggibile o il valore non è tra le otto stanze, il totale viene comunque conservato senza attribuzione spaziale. La deduplicazione del resoconto resta invariata.
- La statistica rappresenta la stanza finale al completamento, non le stanze attraversate durante l'attività. Non viene introdotta una cronologia e non cambiano le categorie o il ciclo AFK.

**Verifiche statiche effettuate:** refetch GitHub dei sorgenti e controllo delle versioni, migrazione del JSON esistente, aggiornamento atomico del totale e del contatore spaziale, uso della presenza corporea autorevole e fallback senza stanza.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove di migrazione su un file reale, concorrenza, UI o runtime Windows/LM Studio.

==============================================================

## Passaggio 209 — Luogo AFK dalla presenza corrente e pannello Azioni ampliato (30-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.80**: nel TAB Azioni, il luogo esplicito salvato nella decisione AFK mantiene la precedenza. Se è vuoto, la UI legge `leggi_presenza()` dal file corporeo autorevole e mostra la stanza corrente di Isola; se la lettura non è disponibile, conserva il fallback «non specificato». Nessuna scrittura o modifica al dato AFK persistente.
- Il pannello destro passa da 300–370 px a 360–450 px. La chat mantiene la propria larghezza minima già esistente; il layout centrale redistribuisce lo spazio residuo.
- Nessuna modifica al Controllore, al Pianificatore, al motore AFK, alla posizione persistente, al refresh o agli altri TAB.

**Verifiche statiche effettuate:** refetch GitHub del sorgente e controllo dei blocchi modificati, precedenza del luogo esplicito, fallback tramite `leggi_presenza()`, valori min/max del pannello e aggiornamento della versione.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prova grafica Qt o runtime Windows/LM Studio. La resa effettiva delle nuove proporzioni va confermata nell'app locale.

Snapshot sorgente: commit `355e79858bc0622c1c837b008828c922a187ffd9`.

==============================================================

## Passaggio 208 — Matrice condivisa con scritture serializzate (30-12-2026)

- `isola_posizioni.py` **0.10.0**: introduce `modifica_matrice()`, transazione condivisa con `threading.RLock`. La lettura, la modifica e la sostituzione avvengono sotto lo stesso lock. Il temporaneo è univoco nella cartella di destinazione; la scrittura esegue `flush()`, `os.fsync()` e `os.replace()`. Il file assente viene trattato come matrice nuova; errori di lettura, JSON non valido o struttura diversa da un oggetto JSON interrompono la transazione senza sovrascrivere il file. I temporanei residui vengono eliminati.
- `isola_azioni.py` **0.12.12**: chiusura dell'attività condivisa, marcatura del passaggio, aggiornamento di `room`/`emi_room` e salvataggio del residuo modificano i dati letti dentro la transazione, conservando i campi aggiornati da altri writer. `_scrivi_matrice()` resta come wrapper di compatibilità e passa anch'esso dal lock condiviso. `ACTION_ENGINE_VERSION` e intestazione allineati a 0.12.12.
- `isola_finestra_qt_modificato.py` **1.8.79**: l'allineamento della matrice dopo uno spostamento usa lo stesso helper; rimossa la scrittura temporanea locale con nome fisso.
- I sei percorsi applicativi di modifica della matrice convergono sul medesimo lock: metadati corporei, chiusura, passaggio, aggiornamento stanza nel motore azioni, residuo condiviso e allineamento della posizione dalla UI. Anche il wrapper di compatibilità usa l'helper. La protezione è a livello di processo, coerente con il runtime Isola; non è un lock inter-processo.
- I lettori possono ancora restituire un valore vuoto in caso di errore per compatibilità, ma nessun percorso di scrittura usa più quel risultato come base per sovrascrivere la matrice.

**Verifiche statiche effettuate:** refetch GitHub dei tre sorgenti; controlli strutturali su lock comune, temporaneo univoco, flush/fsync/replace, gestione fail-safe di JSON corrotto, migrazione dei sei percorsi applicativi e rimozione del temporaneo locale Qt. Verificato che i riferimenti di scrittura interni passino da `modifica_matrice()`.

**Non eseguiti:** `py_compile`, `ast.parse`, stress test multi-thread, prove di crash durante `os.replace`, test UI o runtime Windows/LM Studio. Il repository non ha restituito workflow GitHub Actions o status CI associati al commit verificato. La serializzazione è implementata ma non ancora sottoposta a stress test nel runtime.

Snapshot sorgenti: commit `6f46b5053abd053ff873f1c94cf388e1ac59a90a`.

==============================================================

## Passaggio 207 — Coerenza della posizione e diagnostica (30-12-2026)

- `isola_customtkinter.pyw` **1.8.82**: `_audit_posizione()` confronta entrambe le posizioni del file corporeo con `room` e `emi_room` della matrice. Distingue file/matrice assenti, illeggibili, JSON non valido, campi mancanti e stanze non valide. Il confronto delle etichette è case-insensitive. La firma di deduplicazione include entrambe le posizioni, i valori della matrice e la firma SHA-1 dell'ultimo messaggio di Isola. Il risultato lessicale ricavato dalla chat è registrato soltanto come segnale euristico e non determina l'incoerenza fisica.
- `isola_azioni.py` **0.12.11**: il residuo di un'attività condivisa ricava la stanza dalla posizione di Isola letta con `leggi_presenza()`, cioè dalla fonte autorevole. Se la posizione non è disponibile o valida, il campo resta vuoto; la matrice non viene usata come fallback.
- `isola_finestra_qt_modificato.py` **1.8.78**: `componi_stato()` conserva la frase «Attività corporea interrotta per cambio stanza» insieme allo stato inattivo quando Emi o Isola cambiano stanza. Gli errori durante l'allineamento della matrice dopo uno spostamento vengono registrati con `LOGGER.exception`, senza bloccare la scrittura autorevole o la UI.
- Nessuna modifica alla fonte autorevole, alla chat, al Motore Cognitivo, ai flussi AFK/GdP/Ricerca Web o alla frequenza di refresh. La protezione concorrente della matrice resta nel Passaggio successivo.

**Verifiche statiche effettuate:** refetch GitHub dei tre sorgenti; cinque controlli testuali strutturali su diagnostica Isola/Emi, segnale chat euristico, lettura della stanza dal file corporeo, conservazione della frase interrotta e logging degli errori. Le sostituzioni sono state applicate solo dopo aver verificato l'unicità dei blocchi sorgente attesi.

**Non eseguiti:** `py_compile`, `ast.parse`, test unitari/automatici, test multi-thread, UI Qt o runtime Windows/LM Studio. La correttezza operativa deve ancora essere verificata nel runtime locale.

Snapshot sorgenti: commit `362133f4c98a6a97482cb323ca4fe31fe178309a`.

==============================================================

## Passaggio 206 — Categorie, statistiche e attività digitali AFK (30-12-2026)

- `isola_statistiche_afk.py` **0.1.0**: nuovo archivio cumulativo `isola_statistiche_afk.jsonl`. Mantiene una sola riga JSON aggiornata atomicamente, con tempo AFK totale in secondi, contatori delle undici categorie e ingressi nelle otto stanze. Non conserva nomi di attività né cronologia.
- `isola_controllore.py` **1.8.35**: il timer espone i 30 secondi iniziali e il countdown del successivo intervallo di 240 secondi. Il tempo AFK viene accumulato con scritture periodiche a intervalli di almeno 60 secondi e flush alla disattivazione. Gli errori del file statistiche non bloccano l'interruttore o il ciclo AFK.
- `isola_pianificatore.py` **0.19.10**: schema e sanitizzazione espongono la categoria esplicita: attività generica, riposo, mantenimento condiviso, cinque intenti del Giardino, Ricerca Web, MemoryVision e nessuna iniziativa. Le attività domestiche generiche restano aperte e non dipendono da un elenco di esempi. Ricerca Web e MemoryVision hanno tipi di attività distinti.
- `isola_azioni.py` **0.12.10**: registra un ingresso stanza soltanto dopo l'aggiornamento riuscito della posizione, durante un episodio AFK di Isola e quando la stanza precedente è nota e diversa dalla destinazione. Le posizioni ignote non generano cambi presunti.
- `isola_customtkinter.pyw` **1.8.81**: il ciclo AFK instrada Ricerca Web e MemoryVision ai motori già esistenti. Ricerca Web raggiunge prima la Biblioteca tramite il motore delle azioni, apre la sessione esistente, registra la ricerca e legge la prima pagina risultante quando disponibile. MemoryVision controlla l'inventario e usa `check_visual_memories` con il VLM locale. Il ritorno di Emi impedisce nuove registrazioni e scritture successive; l'analisi VLM già in corso non viene interrotta a livello di richiesta, ma il suo risultato non viene salvato se Emi è tornato.
- `isola_strumento_memoria_visiva.py` **0.7.1**: `check_visual_memories` accetta un controllo di annullamento e non salva la nota dell'immagine corrente quando il ritorno di Emi viene rilevato dopo l'analisi.
- `isola_finestra_qt_modificato.py` **1.8.77**: il TAB Azioni mostra countdown, attività scelta, luogo, categoria e catalogo delle undici categorie. I contatori e il tempo cumulativo restano esclusivamente nel JSONL.

**Verifiche statiche effettuate tramite refetch GitHub:** presenza dei contratti di categoria nello schema e nel sanitizer; instradamento dei due tipi digitali; arrivo in Biblioteca prima dell'apertura Web; uso degli oggetti Ricercatore Web e Visione Web già esistenti; passaggio del controllo di annullamento a MemoryVision; aggiornamento atomico del JSONL; flush temporale e timer; conteggio stanza dopo aggiornamento riuscito; presenza delle undici categorie nella UI; versioni e collegamenti tra moduli.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove di concorrenza, UI Qt, LM Studio/Gemma4 o runtime Windows. La corretta esecuzione dei percorsi Web e MemoryVision deve ancora essere confermata nel runtime locale.

==============================================================


## Passaggio 204 — Separazione dei report AFK dalla chat (29-12-2026)

- isola_controllore.py **1.8.34**: rimossi la coda dei report AFK, la generazione automatica delle voci report_afk, il loro invio al tick successivo e l'inserimento forzato nel primo turno di chat. Eliminati anche i report automatici di riposo e delle attività condivise mantenute o concluse durante AFK. Conservato un aggiornamento minimo dello stato AFK per il TAB AZIONE.
- isola_customtkinter.pyw **1.8.80**: rimossi i richiami di pubblicazione post-Giardino, riposo AFK e conclusione dell'attività condivisa. La registrazione delle decisioni AFK e dei risultati operativi resta invariata.
- isola_conversazione.py **0.5.69**: rifiuta in ingresso l'eventuale origine report_afk prima di leggere memoria, generare testo o salvare messaggi. La protezione impedisce anche l'uso accidentale del vecchio percorso.
- Le decisioni continuano a essere salvate con origine decisione_afk; gli episodi terminali continuano a produrre un resoconto verificabile con origine azione. Questi record restano consultabili dal contesto dell'assenza, ma non vengono trasformati automaticamente in messaggi.
- La normale chat e le eventuali comunicazioni spontanee non classificate come report AFK restano indipendenti. Nessuna modifica a Pensieri, GdP, strumenti corporei, stato AFK o ciclo delle Azioni.
- Snapshot sorgenti: commit `f891a1564f548a93ab53262c6692aeb32f3fc067`.
- Refetch GitHub e controlli statici mirati sui produttori di report, sul dispatcher, sul percorso di consegna nella chat, sul Giardino, sul riposo e sulle attività condivise. Non eseguiti py_compile, ast.parse, test automatici, UI o runtime Windows/LM Studio.

==============================================================

## Passaggio 203 — Continuità tra narrazione e azioni fisiche (29-12-2026)

- `isola_conversazione.py` **0.5.68**: aggiunta una direttiva condizionata al system prompt delle sole chat ordinarie con handoff abilitato e strumento disponibile. Quando Isola sceglie davvero un'azione fisica concreta e immediata, deve invocare `richiedi_azione` prima di narrarla come avvenuta. Restano escluse azioni ipotetiche, future, immaginate, mentali, dialogiche, i piccoli gesti espressivi e le azioni compiute da Emi.
- `isola_controllore.py` **1.8.33**: i rami Pianificatore assente e valutazione fallita comunicano esplicitamente che nessuna azione è stata avviata. Dopo l'avvio, Gemma deve distinguere `IN_CORSO` da `COMPLETATO` usando il registro aggiornato; la posizione cambia soltanto al completamento del passo `muovi`.
- `isola_pianificatore.py` e `isola_customtkinter.pyw` non modificati: le istruzioni del Planner e lo schema già descrivono origine, immediatezza e intenzione concreta.
- Nessun filtro sul testo, riconoscitore narrativo o nuova validazione Python. AFK, Giardino delle Possibilità, report AFK, avatar e Ricerca Web restano fuori dalla modifica.
- Controlli statici mirati: guardia della direttiva, parametri già presenti nello schema dello strumento, esclusione dei turni senza handoff, contesti di mancato avvio, stati operativi e aggiornamento della posizione. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 202 — Inventario persistente di MemoryVision (29-12-2026)

- `isola_strumento_memoria_visiva.py` **0.7.0**: aggiunto `controlla_nuove_immagini()`. Calcola SHA-256 e dimensione dei file immagine, confronta l'inventario corrente con l'ultimo snapshot valido e rileva aggiunte, rimozioni e modifiche/sostituzioni anche quando il nome resta uguale.
- `memoryvision.jsonl`: registro append-only nella cartella uploads. Ogni controllo aggiunge timestamp, esito, variazioni e inventario completo. Il primo controllo crea una base storica senza classificare come nuove le immagini già presenti e comunica a Isola i nomi dei file disponibili; le righe precedenti non vengono riscritte.
- Il controllo non apre né analizza i pixel e non modifica immagini o note. Le immagini nuove o modificate restano disponibili per una successiva scelta autonoma di Isola.
- `isola_customtkinter.pyw` **1.8.79**: esegue il controllo all'avvio, passa il riepilogo al primo turno ordinario con Emi e registra lo strumento `controlla_nuove_immagini_memoryvision`.
- `isola_conversazione.py` **0.5.67**: riconosce deterministicamente le richieste esplicite di controllo in linguaggio naturale, forza lo strumento dedicato ed evita il recupero mnemonico generico parallelo; Gemma riceve il risultato e formula la risposta. Non viene eseguita alcuna osservazione automatica dei pixel.
- Restano invariati `identify_image`, `check_visual_memories`, il formato delle note .txt e il comportamento delle altre consultazioni visive.
- Refetch GitHub e controlli statici testuali mirati su versioni, registro, SHA-256, confronto, append-only, primo avvio, consegna del riepilogo e instradamento. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 201 — Ricerca Web in Biblioteca (29-12-2026)

- `isola_ricercatore.py` **0.1.4**: nuovo coordinatore leggero con sessione attiva, riflessioni aggiornabili, riepilogo per ripresa, risultati di ricerca, pagine lette, immagini individuate e osservazioni. I nuovi eventi vengono aggiunti al JSONL in append; i campi legacy restano presenti nei nuovi record. Le vecchie righe non vengono riscritte.
- `isola_customtkinter.pyw` **1.8.78**: registrati i tool `inizia_ricerca_web`, `stato_ricerca_web`, `aggiorna_pensieri_ricerca_web`, `cerca_in_ricerca_web`, `leggi_pagina_in_ricerca_web`, `osserva_immagine_in_ricerca_web`, `concludi_ricerca_web`. L'avvio controlla `leggi_presenza()` e richiede la stanza fisica Biblioteca. Le osservazioni passano da `_vw.identify_image()`; non sono descrizioni dedotte da ALT o didascalie.
- `isola_controllore.py` **1.8.32**: aggiunto il contesto `_contesto_ricerca_web`. L'ingresso sospende i Pensieri senza modificare `_pensieri_richiesti`; il tick, la generazione e lo svuotamento coda rispettano lo standby. All'uscita dalla ricerca o dalla Biblioteca, i Pensieri riprendono soltanto se la preferenza manuale è ON. Le iniziative AFK restano indipendenti.
- `isola_finestra_qt_modificato.py` **1.8.76**: sostituito il segnaposto della pagina Web con tre pannelli: PENSIERI DI ISOLA, ESPLORAZIONE, FONTI E RIFERIMENTI. Il pannello Pensieri mostra le riflessioni dichiarate da Gemma; Esplorazione mostra query, risultati, contenuti letti e osservazioni visive; Fonti espone link esterni cliccabili, compresi quelli delle immagini. Il tab Pensieri segnala e mostra lo standby automatico.
- `isola_strumento_visione_web.py` **0.3.8**: riutilizzata la raccolta dei riferimenti HTML alle immagini introdotta nel Passaggio 200.
- `isola_web_searches.jsonl`: refetch SHA invariato rispetto allo snapshot storico `a73a413f2325ccf3d45a2c3173689bcb2d12e415`; i 100 record precedenti non sono stati modificati.
- Consistenza del coordinatore: append dell'evento prima della transizione in memoria per avvio, pensieri, ricerca, pagina, osservazione e conclusione; se la prima scrittura fallisce l'avvio ripristina lo stato inattivo.
- Refetch GitHub dei sei sorgenti/documenti pertinenti e 18 controlli statici testuali mirati: **18/18 superati**. Confronto da Passaggio 199: nessun commit divergente da `main`; il file JSONL storico compare come file già aggiunto nel confronto dal Passaggio 199, ma non è stato modificato nel Passaggio 201.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La compilazione e il comportamento effettivo restano da verificare nell'ambiente locale.

## Passaggio 200 — individuazione delle immagini nelle pagine web (29-12-2026)

- `isola_strumento_visione_web.py` **0.3.8**: aggiunto `_html_extract_images()`, che individua fino a 20 immagini nell'area principale della pagina tramite `src`, `data-src`, `data-original`, `srcset`, ALT e didascalia `figure/figcaption`. Risolve gli URL relativi rispetto alla destinazione finale e deduplica i riferimenti.
- `read_web_page()` aggiunge una sezione esplicita «IMMAGINI INDIVIDUATE NELLA PAGINA (non ancora osservate)». Non scarica né analizza automaticamente i candidati. Isola può scegliere un URL e passarlo a `identify_image()`; il download mantiene i controlli URL pubblici, redirect, MIME e dimensione già presenti.
- Compatibilità: la funzione continua a restituire testo; le pagine prive di testo ma con immagini individuabili restituiscono comunque i candidati. Non sono stati modificati gli strumenti MemoryVision né il comportamento delle altre funzioni web.
- Refetch GitHub del sorgente aggiornato e controlli statici testuali su versione, estrazione, deduplicazione, URL relativi, distinzione individuata/osservata e riuso di `identify_image()`: 8/8 superati.
- Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio. Il pannello Qt, il coordinatore di ricerca, la registrazione strutturata degli eventi e lo standby dei Pensieri durante la sessione non sono ancora implementati e restano nel seguito del lavoro.

## Passaggio 199 — dettagli del ritratto nei blob della chat (29-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.72**: sotto ogni ritratto di Isola vengono mostrati il nome effettivo del file e i termini che il resolver ha realmente riconosciuto nel nome. Nome e tag usano lo stesso verde chiaro `QT_VERDE`; il nome usa un carattere monospace distinto e i tag come piccole etichette individuali con testo e bordo verde.
- La diagnostica distingue i fallback: quando viene usata l'immagine base o non c'è una corrispondenza sufficiente, l'interfaccia mostra `fallback` e non inventa tag riconosciuti.
- Le informazioni vengono aggiornate anche quando il ritratto viene deciso dopo l'inizio dello streaming. La selezione, i punteggi, le soglie, la rotazione delle varianti e i nomi file usati dal resolver restano invariati. Nessuna modifica a Gemma4, prompt o archivio immagini.
- Verifiche statiche testuali e refetch GitHub dopo il commit; non eseguiti test Python, UI o runtime Windows/LM Studio. La resa grafica resta da confermare nell'app locale.

## Passaggio 198 — piani multi-passo e resoconti AFK generici (29-12-2026)

- `isola_pianificatore.py` **0.19.9**: lo schema AFK accetta una lista di passi strutturati. Il prompt chiede a Isola di descrivere la sequenza per le attività generiche, usando un solo passo quando basta; per il Giardino e per il riposo la lista resta vuota. I passi vengono normalizzati con `sanitize_step()` e il limite già esistente di 24.
- `isola_azioni.py` **0.12.9**: `start_afk()` accetta la lista e costruisce l'episodio di tipo AFK con più passi. Se il campo manca o non contiene passi utilizzabili, resta il fallback storico a un singolo passo. La destinazione legacy viene inserita come movimento soltanto se il piano non contiene già quel movimento.
- `isola_customtkinter.pyw` **1.8.76**: passa i passi al motore esclusivamente per le attività generiche. Il Giardino continua a usare il worker dedicato.
- `isola_controllore.py` **1.8.27**: il ciclo di avanzamento, sospensione e ripresa resta invariato. Il resoconto AFK generico riceve l'elenco dei passi registrati come completati e di quelli rimasti non eseguiti; non può presentare questi ultimi come fatti.
- Nessuna modifica a Pensieri, AFK ON/OFF, timer, coda report, worker Giardino, attività corporee, schema SQLite o persistenza degli episodi.

Verifiche statiche: 19 controlli mirati superati su schema, sanitizzazione, passaggio dei dati, tipo episodio AFK, fallback legacy, movimento non duplicato, distinzione Giardino/generiche, report dei passi completati e residui, ciclo invariato, versioni e documentazione. Refetch finale dei sei file sul branch `main`; confronto con il commit precedente: soltanto i quattro sorgenti e i due documenti previsti. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 197 — ritratto specifico nei resoconti AFK (28-12-2026)

- `isola_conversazione.py` **0.5.66**: i turni `solo_isola=True` con `origine="report_afk"` possono usare `seleziona_ritratto` nella stessa generazione del resoconto.
- Nei report AFK il payload espone esclusivamente lo schema di `seleziona_ritratto`; tutti gli altri strumenti restano esclusi. Gli altri turni isolati continuano a non avere strumenti.
- L'istruzione del ritratto usa la tool call anche nei report AFK. La Conversazione intercetta la chiamata come metadato terminale, non esegue l'handler e inoltra il marker `ISOLA_AVATAR_TOOL` al parser Qt già esistente.
- Non sono modificati il testo del resoconto, la memoria, la coda report, il ciclo AFK o il resolver locale delle immagini.

Verifiche statiche: refetch del sorgente e controlli mirati su versione, selezione esclusiva dello strumento nei report AFK, disabilitazione degli strumenti negli altri turni isolati, instradamento del marker e mantenimento invariato dell'intercettazione della tool call. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 196 — continuità e avanzamento delle attività AFK (28-12-2026)

## Passaggio 196 — continuità e avanzamento delle attività AFK (28-12-2026)

- `isola_customtkinter.pyw` **1.8.75**: il nuovo helper `_attivita_afk_recenti()` legge da SQLite le ultime decisioni `decisione_afk` e i resoconti `azione` filtrati per iniziativa autonoma di Isola, associandoli tramite ID episodio. Recupera inoltre le ultime sei operazioni del Registro Attività del Giardino. Le query SQLite sono limitate; nessuna lettura completa dello storico viene aggiunta.
- `isola_pianificatore.py` **0.19.8**: `decidi_afk()` riceve lo storico separato dalle battute della Chat. Il prompt distingue decisione, avvio ed esito effettivo; invita a considerare i lavori già completati o interrotti, scegliere un passo successivo concreto e non ripetere automaticamente la stessa attività/relazione. La ripetizione resta possibile quando Isola la sceglie consapevolmente o è necessaria: lo storico è contesto, non blacklist o ordine.
- Le operazioni del Giardino vengono incluse per rendere visibili letture, scritture, revisioni e altri avanzamenti recenti anche quando il materiale resta attivo nell'archivio.
- Non modificati: timer e intervallo AFK, attesa iniziale di 30 secondi, motore Azioni, struttura a un passo delle iniziative generiche, coda e generazione dei report, Pensieri, GdP worker e dati persistenti. AFK ON/OFF resta un controllo interno del runtime e non viene esposto a Isola.
- Nessun nuovo archivio o schema SQLite: riutilizzati `Memoria.messaggi()` e `ArchivioGiardino.elenca_attivita_isola()`.
- Verifiche statiche e refetch finale: da completare. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.
- Commit sorgenti: shell `913750995e5753a36593dc4b3f9eb0da3a2da271`; Pianificatore `ca5e72c9b7c5f0d17fa73bc4c8e8975f69a64076`.


## Passaggio 195 — autonomia degli strumenti MemoryVision nella Chat (28-12-2026)

- `isola_customtkinter.pyw` **1.8.74**: le descrizioni di `check_visual_memories`, `list_memory_images`, `count_memory_images`, `identify_image`, `visual_search` e `search_and_save_image` chiariscono che Isola può consultarli, osservare direttamente i pixel e cercare/conservare immagini anche per curiosità propria, senza una richiesta preventiva di Emi. Gli schemi, i parametri e gli handler non cambiano.
- `03_owui_prompt_strumenti_e_percezione.txt` **1.3.0**: allineate le istruzioni alla possibilità di iniziativa visiva autonoma; distinte le note testuali dall'osservazione diretta dei pixel; chiarito che soltanto `visual_search(mode="memoria")` conserva permanentemente i risultati web e che le immagini locali vengono soltanto osservate. La firma di `save_visual_note` ora include `impressione`.
- Nessuna modifica al ciclo di tool calling, al Motore Cognitivo, ai Pensieri, alle intuizioni o ai dati MemoryVision. Il collegamento tra curiosità nate nei Pensieri e Chat resta esplicitamente fuori da questo passaggio.
- Il prompt modificato è quello presente nella root del repository. Il runtime carica i `.txt` da `uploads/prompts/`: la presenza e l'allineamento di una copia locale attiva non sono verificabili da GitHub e restano da controllare sul PC.
- Verifiche statiche: 17/17 controlli mirati superati; refetch finale dei quattro file e conferma del branch `main`. Il confronto con il Passaggio 194 mostra soltanto i due sorgenti e i due documenti aggiornati. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.
- Commit sorgenti: shell `b74429279549165e77077f53dcbbb70e9f5a4566`; prompt `619dba8dbe381d1c53e0ea73f9a7e6140992726e` (include la rifinitura del prompt).


## Passaggio 194 — libertà di sviluppo del pensiero e dei desideri (28-12-2026)

- `isola_cognitive_engine.py` **0.9.71**: `_DIRECTIVE_CONTRACT` non impone più di evitare temi già esplorati, cambiare argomento, formulare un solo nucleo o fermarsi dopo la prima intuizione. Isola può riprendere, approfondire, intrecciare, ripetere, divagare e sviluppare un pensiero secondo la propria direzione e ampiezza.
- `isola_controllore.py` **1.8.26**: rimossa dalla sintesi ausiliaria dei desideri la regola di massimo 30 parole; `SINTESI_MAX_TOKEN` passa da 80 a 256 per ridurre i troncamenti. La sintesi resta un indice compatto e non sostituisce il pensiero originale, che non viene riscritto.
- Nessuna modifica ai prompt DNA, ai contenuti originali dei pensieri, alle tracce storiche, alle intuizioni, ai vincoli di consenso o alla separazione fra pensiero e azione.
- Verifiche statiche: 12/12 superate; refetch finale dei quattro file e conferma di `main`. Il confronto con il Passaggio 193 mostra soltanto quattro file modificati: Motore Cognitivo, Controllore e i due documenti. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

- Snapshot codice: commit `49f8019475143eca3fb9ef2310f90146c4307521`; blob Motore Cognitivo `9b89c857cd2a7acccde3d3f26bcf7d8de68c0e23`.

## Passaggio 193 — libertà del pensiero autonomo (28-12-2026)

- `isola_cognitive_engine.py` **0.9.70**: eliminata la modalità flash forzata ogni tre pensieri. Isola usa la modalità normale quando non sta lavorando su una traccia interiore aperta e quella profonda quando la traccia è presente. Rimossi il prompt flash che imponeva una sola frase sensoriale, l'esclusione di analisi/collegamenti/direzione futura e il budget fisso di 120 token.
- Eliminato il freno che scartava un pensiero se troppo simile a uno degli ultimi venti. Ripetizioni e ritorni su un tema vengono conservati come pensieri distinti; resta la retention storica già configurata a 100 record.
- Se Gemma riconosce esplicitamente `has_desire=true` ma non fornisce la sintesi, il motore usa il pensiero originale come traccia del desiderio, senza parafrasi o contenuto inventato.
- Il prompt ordinario invita Isola a seguire liberamente ciò che sente, desidera, ricorda, immagina, teme o la incuriosisce, senza imporre argomento, forma, lunghezza o direzione.
- Nessun filtro tematico o lista di contenuti vietati aggiunta. Restano invariati i controlli di annullamento, la separazione fra pensiero e azione, lo stato corporeo e i limiti operativi.
- Controlli statici: 11/11 superati; refetch GitHub dei file coinvolti e conferma del branch `main`. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

- Snapshot codice: commit `3ac17d56b9bb4c62045bcacc8051be4f470715dc`; blob Motore Cognitivo da verificare dopo refetch.

## Passaggio 192 — continuità libera dei desideri (28-12-2026)

- `isola_cognitive_engine.py` **0.9.69**: il recupero delle tracce interiori considera sia `INTUIZIONE` sia `DESIDERIO`, mantenendo cooldown, stato ARCHIVED/EXPLORED e selezione già esistenti. I desideri disponibili possono quindi tornare nel contesto dei pensieri autonomi.
- La persistenza dei desideri non applica più il filtro di significatività progettato per le intuizioni: anche un desiderio breve e diretto può essere conservato se Gemma lo riconosce e produce un testo non vuoto.
- Rimossi dal validatore e dal prompt del desiderio i vincoli artificiali di 18–30 parole. La formulazione resta in prima persona e fedele al pensiero, senza lunghezza minima o massima imposta dal codice.
- Nessuna modifica al testo originale dei pensieri, alle intuizioni, ai desideri storici, alle azioni fisiche o ai controlli di coerenza operativa.
- Verifiche statiche: da completare con refetch GitHub dei tre file e controlli mirati. Non eseguiti `py_compile`, test automatici o runtime Windows/LM Studio.

- Snapshot codice: commit `5105fdaecc146807cd0317fa6356ccb65e7b21cf`; blob Motore Cognitivo `ed116cd8daf6e49d59d1cd1ae1a4b97da572958b`.

## Passaggio 190 — note aperte, lettura esterna e risposte troncate (27-12-2026)

- `isola_cognitive_engine.py` **0.9.67**: `_note_emi_aperte_per_rilettura()` richiede sia `decisione == "discuti_con_emi"` sia `stato == "DISCUTI_CON_EMI"`. Le note con confronto già completato non vengono più riproposte come aperte; le note accolte o sospese restano escluse.
- `valuta_manoscritto_racconto()`: la prima lettura riceve soltanto il titolo, il manoscritto integrale e le osservazioni aperte. Non riceve ID, progressivi, titoli o estratti della scaletta. Se propone una revisione mirata, Gemma deve citare un passaggio esatto di almeno 30 caratteri; Python lo associa a un solo blocco verificato usando gli offset e l'impronta già registrati. Se la citazione non è esatta o non identifica un solo blocco, la revisione ripiega su quella integrale.
- `valuta_manoscritto_racconto()`, `valuta_revisione_manoscritto()` e `valuta_validazione_finale_racconto()`: riconoscono esplicitamente `finish_reason == "length"` e ripetono la richiesta una sola volta, esclusivamente in quel caso. I budget di risposta passano rispettivamente da 600 a 1000, da 700 a 1100 e da 1200 a 1800 token nel tentativo aggiuntivo. Se anche il secondo tentativo è troncato, l'operazione viene sospesa senza applicare o certificare una risposta parziale. Un JSON non valido senza segnale di troncamento non genera retry.
- Il trasporto `isola_llm.py` **0.2.2** già restituisce `finish_reason` nelle risposte non-streaming; non è stato modificato.
- Nessuna modifica a `isola_giardino.py`, ai manoscritti, ai dati persistenti, al gate di validazione o ai flussi AFK.
- Controlli statici dopo refetch: verifica dei due campi della nota, esclusione dei titoli e degli estratti della scaletta, conservazione degli ID/progressivi, posizionamento dei riferimenti dopo il manoscritto, retry limitato alle tre valutazioni, rispetto del cancel check a ogni tentativo, versioni e documentazione.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento reale di Gemma4 e l'effettiva frequenza di `finish_reason=length` restano da osservare nei log.
- Snapshot codice: commit `32681c02cb4b708d0717a4ed92c6101c3af585e4`; blob `isola_cognitive_engine.py` `30aab8a184351cf704b88ee73a26dfa835ed288b`.

## Passaggio 189 — lettura esterna e strumenti narrativi del GdP (27-12-2026)

- `isola_cognitive_engine.py` **0.9.65**: l'ideazione distingue tema e vicenda, personaggio e allegoria, orientamento concreto del lettore e forma narrativa scelta. La concretezza non viene equiparata al realismo e non sono imposti dialoghi o una struttura classica.
- `scrivi_passaggio_racconto()`: il prompt invita a scegliere liberamente sequenze narrative, descrittive, dialogiche, riflessive o miste; ogni passaggio dovrebbe aggiungere un evento, un'informazione, una scelta, una conseguenza o un cambiamento, evitando la ripetizione metaforica.
- Aggiunto `_note_emi_aperte_per_rilettura()`: espone soltanto le note con decisione `discuti_con_emi`, senza trasformarle in istruzioni. Le note accolte restano distinte e continuano a essere filtrate per la scrittura.
- `valuta_manoscritto_racconto()`: rimuove dossier di ideazione e diario dalla lettura critica; il manoscritto viene valutato dal punto di vista di una lettrice esterna. Le osservazioni aperte di Emi sono presentate solo dopo la lettura indipendente e restano non vincolanti.
- `valuta_revisione_manoscritto()`: il confronto fra versioni non riceve più ideazione e diario e include una verifica di comprensibilità per il lettore esterno, oltre alla risoluzione della critica originaria.
- `rifletti_sul_lavoro_racconto()`: riceve le osservazioni aperte di Emi come spunti facoltativi; resta invariato il vincolo che impone la revisione quando la rilettura ha rilevato criticità e il divieto di revisione dopo una valutazione locale valida.
- `valuta_validazione_finale_racconto()`: valuta il manoscritto integrale senza innesco, ideazione o diario; considera le osservazioni aperte solo dopo la lettura autonoma. Restano invariati schema JSON, sei controlli obbligatori, impronta SHA-256 e gate di completamento in `isola_giardino.py`.
- Nessuna modifica ai manoscritti, ai dati del GdP, alla persistenza, ai prompt di autonomia o ai flussi AFK.
- Snapshot codice: commit `b65063d0b13cb233b3d0181d6b3e7b5995a61410`; blob `isola_cognitive_engine.py` `e91d44597c526eb3337a7146e6be5cb9f0288a0e`.
- Refetch finale GitHub e 22 controlli statici testuali su prompt, contesti, helper delle note, vincoli autoriali, versioni, documentazione e file non modificati: 22/22 superati. Non eseguiti `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 188 — matching dei ritratti per caratteristiche distinte (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.70**: il resolver confronta ogni caratteristica del nome file una sola volta, usando la migliore corrispondenza esatta o morfologica. Più parole della descrizione che riconducono alla stessa radice non aumentano artificialmente punteggio o conteggio.
- Le immagini con più caratteristiche richiedono almeno due radici distinte riconosciute. Nel marker/tool, un'immagine mono-termine può essere selezionata con un solo riscontro; il fallback sulla risposta completa richiede sempre almeno due caratteristiche distinte.
- I dettagli rari non confermati non eliminano più automaticamente un candidato: applicano una penalità limitata al punteggio. La copertura è calcolata rispetto alle caratteristiche del candidato, non alle parole non corrispondenti della descrizione.
- La diagnostica distingue i riscontri grezzi, i candidati che hanno avuto riscontri e quelli esclusi perché non raggiungono il numero minimo di caratteristiche. Il punteggio registra separatamente corrispondenze, penalità e risultato netto.
- Corrette anche la regex numerica nei nomi file, la condizione residua di matching e il ritorno duplicato.
- Trasporto tool/marker, parser, prompt, matching esatto/morfologico, archivio immagini, cache e rotazione delle varianti restano invariati.
- Refetch finale GitHub: 16 controlli statici su 16 superati. Verificati versione e blob Qt, soglie per marker/tool e fallback, conteggio per radice, penalità morbida, copertura, diagnostica, regex numerica, rimozione della vecchia esclusione e assenza di modifiche a Conversazione e Shell.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.
- Snapshot codice: commit `86e78892fce30343e077bd30f85f7227fa55146b`; blob Qt `0a5e02010655b61a51aa59c99681e55c60999273`.

## Passaggio 187 — riconciliazione dei racconti completati con le attività condivise (27-12-2026)

- `isola_customtkinter.pyw` **1.8.73**: prima della decisione AFK, confronta l'obiettivo del residuo condiviso con i racconti effettivamente presenti nel Giardino, inclusi quelli archiviati. La riconciliazione richiede un titolo di almeno tre parole, corrispondenza esatta e contigua dopo la normalizzazione e un contesto esplicito di scrittura narrativa.
- Il residuo viene segnato come interrotto soltanto se il racconto corrispondente è `COMPLETATO` e non esiste un progetto omonimo ancora attivo. Il passaggio viene conservato nello storico tramite `segna_passaggio_attivita()`: non viene cancellata la chiave persistente, non viene modificato il racconto e non viene dichiarata una conclusione dell'attività condivisa priva di riscontro.
- Se il titolo non coincide in modo preciso, il Giardino non è disponibile o esiste un progetto omonimo ancora attivo, il residuo resta invariato. Il Pianificatore riceve il residuo aggiornato come contesto storico e può valutare il normale tempo libero, compresa l'iniziativa `crea_racconto`.
- Nessuna modifica al prompt del Pianificatore, al Motore Azioni o all'Archivio del Giardino; nessun nuovo worker, archivio o passaggio LLM.
- Verifiche statiche tramite refetch GitHub: versione, normalizzazione del titolo, requisito di corrispondenza contigua, filtro `COMPLETATO`, esclusione dei progetti omonimi attivi, uso di `segna_passaggio_attivita()` e passaggio del residuo riconciliato a `decidi_afk()`.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI o runtime Windows/LM Studio.
- Snapshot codice: commit `511ae007f6f371c4f5f84d3870c20f35c98f6c44`; blob `isola_customtkinter.pyw` `2796497c1c45e91025f0db4a2ee200da6c2e8ad0`.

## Passaggio 186 — semplificazione dell'istruzione per il tool ritratto (27-12-2026)

- `isola_conversazione.py` **0.5.65**: riduce l'istruzione avatar nel system prompt a una richiesta breve, allineata al probe indipendente che ha prodotto testo e tool call nella stessa generazione.
- `isola_customtkinter.pyw` **1.8.72**: semplifica la descrizione di `seleziona_ritratto` usando la stessa formulazione essenziale del probe. Schema JSON, parametro obbligatorio, handler no-op, insieme degli strumenti esposti, payload HTTP e ciclo di intercettazione restano invariati.
- Motivazione: il probe riuscito usava un'istruzione breve e un solo tool; il runtime aveva istruzioni più articolate e molti strumenti esposti contemporaneamente. Questo passaggio riduce soltanto la differenza testuale. Non dimostra né risolve necessariamente la competizione tra strumenti.
- Nessuna seconda generazione LLM, nessun `tool_choice` forzato, nessuna modifica al matching delle immagini o al parser.
- Verifiche statiche: versioni, testo delle due istruzioni, conservazione dello schema e del payload, intercettazione tool e inoltro Qt.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, Qt/UI o runtime Windows/LM Studio. Il comportamento reale resta da verificare nei log dopo il riavvio di Isola.
- Snapshot codice: commit `2ecac410509fe2971aa777e1c6f8fa375ac7347a`.

## Passaggio 185 — selezione del ritratto tramite tool terminale nella stessa generazione (27-12-2026)

- `isola_conversazione.py` **0.5.64**: introduce il nome riservato `seleziona_ritratto`. Quando la risposta LLM contiene questa tool call, Conversazione decodifica `descrizione` e la conserva come metadato del turno. Dopo l'eventuale ciclo di altri strumenti, la inoltra al parser avatar tramite un marker interno distinto (`ISOLA_AVATAR_TOOL`), senza inserirla nel testo visibile. La tool call viene rimossa dall'elenco delle richieste ordinarie: non viene eseguito un handler, non viene restituito un risultato tool a Gemma e la selezione non provoca una seconda generazione.
- La risposta testuale prodotta nella stessa generazione continua nel normale percorso di finalizzazione e persistenza. La descrizione del ritratto non viene inserita nel testo della risposta o in SQLite. Il vecchio marker testuale resta supportato come compatibilità e per i turni standalone `solo_isola`, che non espongono strumenti.
- `isola_customtkinter.pyw` **1.8.71**: registra `seleziona_ritratto` con il solo parametro obbligatorio `descrizione`; lo strumento viene esposto insieme agli strumenti chat già presenti. L'handler è un no-op di sicurezza perché il percorso normale lo intercetta prima dell'esecuzione.
- `isola_finestra_qt_modificato.py` **1.8.69**: il parser riconosce separatamente il metadato interno della tool call e il marker testuale legacy, mantiene il riconoscimento quando il prefisso è spezzato fra token e registra `origine_selezione=tool` nei log. La rimozione del marker interno è prevista anche nel fallback.
- Il prompt avatar, quando lo strumento è registrato, chiede a Gemma di comporre prima la risposta e accompagnarla con una sola chiamata strutturata nella stessa generazione. Il rinforzo testuale aggiunto al messaggio utente nel Passaggio 184 viene rimosso; il testo originale e la cronologia restano invariati.
- Refetch statico: verificati schema e parametro obbligatorio, registrazione prima della costruzione del payload, intercettazione prima dell'handoff e del ciclo generico, rimozione della tool call dal ciclo ordinario, inoltro descrizione al parser, conservazione del testo e persistenza separati, fallback marker legacy per `solo_isola`.
- Limite importante: il modello deve emettere una risposta testuale e la tool call nella stessa risposta assistant. Se produce solo la tool call senza contenuto, non viene avviata una seconda generazione per recuperare il testo; la risposta resta quindi non disponibile e il caso va osservato nei test. Non è stato eseguito un test reale con Gemma4/LM Studio.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, Qt/UI o runtime Windows/LM Studio.
- Snapshot codice: commit `db5ba608e24847c99af5beaf80e5306b3657683e`.
- Blob: `isola_conversazione.py` `3cd0b903b4ed16ba9e94c60ead44a7ed91f54254`; `isola_customtkinter.pyw` `df87fe2b2277422aee106302d64a8d1c270b4486`; `isola_finestra_qt_modificato.py` `00b8d67021e991a6f278d68c590c21e4f5b128e8`.

## Passaggio 184 — rinforzo del marker avatar nel messaggio utente (27-12-2026)

- `isola_conversazione.py` **0.5.63**: per i normali turni di chat, aggiunge al contenuto dell'ultimo messaggio utente già presente nella cronologia inviata a Gemma una breve istruzione tecnica che richiede un solo marker `[[ISOLA_AVATAR:...]]` come ultimo elemento della risposta, con 3-6 parole-chiave visive concrete.
- L'istruzione viene aggiunta soltanto alla copia del messaggio nel payload LLM. Il testo originale di Emi già salvato in SQLite non viene modificato; la cronologia persistente resta pulita. La guardia richiede che l'ultimo messaggio sia dell'utente e che il suo contenuto corrisponda esattamente al testo corrente.
- Restano invariati istruzione nel system prompt, prompt identitario, parser Qt, matching, fallback, archivio immagini, parametri generativi e numero di chiamate LLM. I turni standalone `solo_isola` non ricevono l'aggiunta al messaggio utente.
- Verifiche statiche testuali tramite refetch GitHub: versione 0.5.63, guardia sul ruolo e sul testo corrente, aggiunta limitata al payload, conservazione del testo originale, nessuna modifica al percorso standalone.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. È necessario riavviare completamente Isola e verificare nei log che `marker_ricevuto=True`.
- Snapshot codice: commit `c5e784edaa80a1392081b6fd0753e6b3a28fde04`. Blob `isola_conversazione.py` `c16da5e67a6dad4164f6d021ae236a9006df5c19`.

## Passaggio 183 — matching lessicale conservativo dei ritratti (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.68**: rimossi i confronti per prefisso e la similarità ortografica `SequenceMatcher`. Il resolver riconosce soltanto token esatti o forme che condividono la radice prodotta dallo stemming italiano già presente.
- Un candidato viene inoltre escluso se contiene un termine molto distintivo (peso di rarità almeno 5) che non è stato riconosciuto nella descrizione. Questo impedisce che un'immagine con un dettaglio specifico, come gli occhiali, venga scelta soltanto perché condivide altri tratti generici con la risposta.
- Non sono introdotti sinonimi, dizionari semantici, chiamate LLM o nuovi passaggi. Restano invariati ranking, pesi di rarità, soglia generale, rotazione delle varianti, marker e fallback su `base.jpg`. Se nessun candidato supera i controlli, viene usato il fallback.
- Verifiche statiche tramite refetch GitHub: versione 1.8.68, rimozione dell'import e dell'uso di `difflib`, assenza dei rami per prefisso/fuzzy, conservazione dei confronti esatto/morfologico, esclusione dei dettagli distintivi non riconosciuti, ranking e fallback. Prova mirata dello stemming: `occhi/occhiali` non corrispondono; `serena/sereno`, `assonnata/assonnato`, `mani/mano` e `mangiando/mangiare` condividono la radice prevista.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La resa va verificata con nuove risposte reali e relativi log.
- Snapshot codice: commit `ac35d6d12edebf3f25e748573cb8dbdc716e2d62`. Blob Qt `584ec2cfb8277b12d3817afc04869e13abd4f26f`.

## Passaggio 182 — istruzione del ritratto dopo l'assemblaggio completo del system prompt (27-12-2026)

- `isola_conversazione.py` **0.5.62**: `system_prompt()` restituisce il prompt senza aggiungere l'istruzione avatar. `rispondi()` la aggiunge dopo memoria autobiografica, posizione, contesto operativo e resoconto AFK, immediatamente prima di creare il messaggio system inviato a Gemma.
- L'istruzione del ritratto è quindi l'ultima istruzione del system message effettivamente assemblato. Non sono cambiati testo dell'istruzione, prompt di identità, memoria, contesti, strumenti, parametri generativi, marker, matching, fallback o numero di chiamate LLM.
- Verifiche statiche testuali tramite refetch GitHub: controllati rimozione dell'istruzione dal ritorno di `system_prompt()`, aggiunta unica dopo tutti i blocchi contestuali e prima della creazione del messaggio system, versione e aggiornamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve riavviare completamente Isola e verificare nei log se il marker viene ora ricevuto.
- Snapshot codice: commit `98f1bf0559885ea784caed3550b5dc1729d60ab1`. Blob `isola_conversazione.py` `0da57e812f4c4ef37e5377b8ae50489dc4fcc68f`.

## Passaggio 181 — diagnostica della presenza e dell'esito del marker avatar (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.66**: il parser registra in memoria di turno se il marker è stato effettivamente ricevuto, la sua lunghezza e il numero di parole, e il nome del file selezionato dal marker. Non registra il testo della descrizione.
- Alla finalizzazione viene scritto un riepilogo distinto: marker ricevuto o assente, selezione originaria del marker, eventuale fallback, motivo (`marker_assente`, `marker_senza_candidato_specifico` oppure `non_richiesto`), risultato del fallback e ritratto finale. I log non contengono il testo della risposta o la descrizione privata.
- Nessuna modifica a prompt, generazione, matching, ranking, immagini, layout, persistenza o numero di chiamate LLM. La diagnostica permette di distinguere l'omissione del marker da un marker presente che non trova un candidato specifico.
- Verifiche statiche testuali tramite refetch GitHub: controllati inizializzazione e reset dello stato per turno, acquisizione del marker, conteggi, distinzione delle cause di fallback, riepilogo finale e assenza di testo privato nei log.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve riavviare completamente Isola per caricare il nuovo modulo e acquisire log reali.
- Snapshot codice: commit `7b0198ec4517245a1e9f052aae9186ded9be0bce`. Blob Qt `e0a914de4180c350a139b82895bb4eb21135256a`.

## Passaggio 180 — diagnostica token e fine generazione della chat (27-12-2026)

- `isola_conversazione.py` **0.5.61**: la richiesta chat streaming include `stream_options.include_usage=true`, chiedendo a LM Studio i conteggi effettivi dei token.
- `isola_llm.py` **0.2.2**: il parser acquisisce `usage` anche dal chunk SSE finale con `choices=[]`, conserva `finish_reason` e restituisce entrambi nel risultato. Il log della chat registra durata, `finish_reason`, `prompt_tokens`, `completion_tokens` e `total_tokens`. Se il server non restituisce usage, i conteggi sono indicati come non disponibili, senza stime locali.
- Ogni generazione streaming di un turno viene registrata separatamente: anche i passaggi intermedi con tool call sono distinguibili dalla risposta testuale finale. `finish_reason=length` permette di riconoscere il raggiungimento del limite; `stop` indica una conclusione normale.
- Non sono stati modificati `MAX_TOKENS` (1024), temperatura, prompt, testo generato, ciclo degli strumenti o comportamento della UI. La diagnostica non registra contenuti della conversazione.
- Verifiche statiche testuali tramite refetch GitHub: controllati versioni, opzione `include_usage`, acquisizione del chunk finale senza choices, conservazione di `finish_reason`, propagazione di `usage`, campi del log e assenza di modifiche ai parametri generativi.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La presenza dei conteggi va confermata sul PC: se la build locale non li restituisce, il log mostrerà `non_disponibile`.
- Snapshot codice: commit `069d5014677a387ad9f94964498d2492b6f5c4db`. Blob `isola_conversazione.py` `ebdffd4528019030a7ee0b45b856a588aec0f105`; `isola_llm.py` `5acf32fb1383027cdcc0ccd769c9d83f02a33f88`.

## Passaggio 179 — diagnostica della selezione dei ritratti (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.65**: il resolver riceve un'origine esplicita per distinguere `marker` da `fallback_risposta`. I log riportano origine, caratteri e parole dell'input, numero di termini utili e riconosciuti, parole canoniche effettivamente abbinate nei nomi dell'archivio, immagine scelta, conteggi, punteggio e copertura pesata.
- Nei casi senza termini, senza corrispondenze o con riscontro insufficiente, il log espone l'esito e il fallback applicato. Non viene registrato il testo della risposta né la descrizione originale di Gemma. Le parole riportate sono esclusivamente termini dei nomi dei file immagine effettivamente riconosciuti.
- Il log precedente chiamava `corrispondenze` il conteggio corretto, ma usava la variabile locale `copertura`; ora il nome resta confinato al conteggio e la copertura è etichettata esplicitamente `copertura_pesata`.
- La diagnostica non modifica il prompt, il marker, il matching, il ranking, la visualizzazione o il numero di chiamate LLM.
- Verifiche statiche testuali tramite refetch GitHub: controllati origine nei due punti di chiamata, conteggi input, termini riconosciuti dal candidato effettivamente scelto, logging dei fallback, assenza del testo privato nei messaggi diagnostici e coerenza delle tuple dopo l'aggiunta dei termini riconosciuti.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve una prova locale per acquisire log distinti di marker e fallback.
- Snapshot codice: commit `a5db5ef181337abbe316ce9b5e5f4815d373b95c`. Blob Qt `c0c4c11d09d560325aad14ae6015c1e532731254`.


**Branch:** `main`
**Snapshot codice aggiornato:** `46945f3511e3065446211a848fd1ee319967ba8d` (Passaggio 178).
**Ultimo passaggio codice:** Passaggio 178, ritratto definitivo senza flash del fallback.

## Passaggio 178 — ritratto definitivo senza flash del fallback (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.64**: durante lo streaming il testo continua a comparire al primo batch, ma la colonna del volto viene riservata con una QLabel vuota finché Gemma non ha prodotto il marker. Non viene più mostrato provvisoriamente `base.jpg`.
- Quando arriva il marker, il ritratto selezionato viene caricato nello spazio già riservato. Se il marker manca o il fallback dal testo completo non trova una variante specifica, la finalizzazione carica comunque il ritratto selezionato o `base.jpg` nello slot ancora vuoto.
- Il layout mantiene fin dall'inizio la stessa dimensione della colonna avatar. Non cambia lo streaming del testo, il matching, il prompt, il marker, il numero di chiamate LLM o la persistenza della conversazione.
- Verifiche statiche testuali tramite refetch GitHub: controllati versione, riserva dello slot senza pixmap iniziale, aggiornamento al marker, completamento del fallback a fine risposta, conservazione del layout e assenza di modifiche al flusso testuale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La resa va confermata nell'app locale, verificando sia il marker presente sia il fallback quando manca.
- Snapshot codice: commit `46945f3511e3065446211a848fd1ee319967ba8d`. Blob Qt `9fa971c9ec11a5bf539935b3c9e249094dd5be02`.

## Passaggio 177 — matching distintivo e rotazione stabile dei ritratti (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.63**: il resolver calcola la frequenza di ogni termine nell'archivio locale e assegna maggior peso alle caratteristiche rare e discriminanti. Il punteggio somma i termini riconosciuti, considerando anche la qualità del riscontro; conserva copertura, corrispondenze forti ed esatte per ordinare i candidati.
- Un singolo riscontro fuzzy debole non basta: viene richiesto almeno un riscontro forte (esatto o morfologico) oppure due caratteristiche riconosciute, oltre alla soglia minima del punteggio. Il fallback `base.jpg` resta disponibile quando non emergono riscontri sufficienti.
- La rotazione delle varianti a pari merito non usa più la descrizione testuale di Gemma come chiave. Usa i termini condivisi dai nomi delle immagini in parità, oppure la firma stabile dei nomi file quando non esistono termini comuni. Varianti come `assonnato1.jpg`–`assonnato16.jpg` condividono così una chiave indipendente dalla formulazione del marker.
- Restano invariati il prompt libero di Gemma, il numero di chiamate LLM, il marker, il fallback dal testo completo della risposta, la compatibilità dei nomi file legacy, le estensioni JPG/JPEG/PNG e la visualizzazione Qt.
- Verifiche statiche testuali tramite refetch GitHub: controllati pesi basati sulla frequenza effettiva dei nomi file, accumulo multi-caratteristica, copertura, soglia per i riscontri deboli, firma stabile delle parità, rotazione delle varianti, fallback e compatibilità dei percorsi.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La selezione va confermata con Gemma4 e l'archivio immagini effettivo.
- Snapshot codice: commit `3d3610b9e5bcd2600f8d362eff0c72f1bd702ad4`. Blob Qt `af490a80e67937d6772b7064438da74e8cd9b928`.

## Passaggio 176 — normalizzazione del testo di riserva per il ritratto (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.62**: prima di passare al resolver il testo completo della risposta quando il marker manca o conduce a `base.jpg`, il testo viene appiattito con `" ".join(testo_ritratto.replace("]]", " ").split())`. Il fallback non viene più respinto dalla guardia del resolver a causa di newline, carriage return o delimitatori residui.
- La modifica è limitata al testo di riserva in `_su_chat()`; non altera il testo mostrato o salvato nella conversazione, il marker primario, il matching dei nomi né la validazione del ramo legacy dei nomi file.
- Controlli statici testuali tramite refetch GitHub: verificati punto d'inserimento dopo la rimozione del marker, normalizzazione di newline/spazi e `]]`, chiamata al resolver sul testo normalizzato, versione 1.8.62 e allineamento dei documenti. Non eseguiti `py_compile`, `ast.parse`, test automatici, Qt/UI o runtime Windows/LM Studio.
- Snapshot codice: commit `927bc2cd231e25098cbb63dcce53bf7456d41804`. Blob Qt `8188c768430016f5b0fb60628f00fe48067d23ee`.
- Verifica funzionale suggerita: ripetere una risposta multi-paragrafo senza marker utile e controllare che il fallback selezioni un ritratto specifico invece di fermarsi a `base.jpg`.



## Passaggio 175 — descrizione compatta e matching più robusto dei ritratti (27-12-2026)

- `isola_conversazione.py` **0.5.60**: Gemma4 completa prima la risposta e poi produce 3-6 parole-chiave visive concrete, separate da spazi, preferendo forme base al singolare. Non riceve nomi file, inventari o vocabolari prefissati; resta una sola chiamata LLM. La pulizia del marker tecnico accetta descrizioni fino a 240 caratteri.
- `isola_finestra_qt_modificato.py` **1.8.61**: il resolver non rifiuta più descrizioni soltanto perché superano 128 caratteri o contengono slash. I controlli di sicurezza sul percorso restano applicati al ramo legacy che accetta un nome file diretto. Lo stemming riconosce anche `-emente` e le desinenze vocaliche singole con radice residua di almeno tre caratteri; il confronto usa inoltre un prefisso comune soltanto se lungo almeno cinque caratteri e pari ad almeno metà della parola più lunga, con peso inferiore alle corrispondenze esatte e morfologiche.
- La selezione di riserva introdotta nel Passaggio 174, basata sul testo completo della risposta quando il marker manca o conduce a `base.jpg`, resta invariata.
- Controlli statici testuali tramite refetch GitHub: verificati prompt 3-6 parole, pulizia marker a 240 caratteri, rimozione dei rifiuti impropri su slash/lunghezza, mantenimento della validazione del nome file legacy, suffisso `-emente`, radici vocaliche, prefisso comune limitato e conservazione del fallback dalla risposta completa. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve una prova locale con Gemma4 e l'archivio immagini.
- Snapshot codice: commit `549693684f8978543eb5b4c2030b93f34c93a561`. `isola_conversazione.py` **0.5.60**, blob `c6dad2c5b1b2d6edf733b2efdedeb8b07b528727`; `isola_finestra_qt_modificato.py` **1.8.61**, blob `7cbab5c35a21686a09e1e97c6afadcfd7d6f8854`.



## Passaggio 174 — selezione di riserva del ritratto dalla risposta completa (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.60**: il marker descrittivo di Gemma4 resta la prima scelta. Se manca oppure conduce al fallback `base.jpg`, Qt confronta anche il testo effettivo della risposta con i nomi delle immagini locali, senza richiedere un'altra chiamata LLM o mostrare inventari a Gemma.
- Se il blob è già stato creato durante lo streaming, il ritratto scelto dal testo completo aggiorna anche l'immagine già visibile. Il marker tecnico viene escluso dal testo usato per il fallback.
- Verifiche statiche tramite refetch GitHub: controllati versione, fallback in assenza di marker, fallback quando il marker risolve su base, uso del testo completo, rimozione del marker dal testo analizzato e aggiornamento del ritratto già renderizzato. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve una prova locale con Gemma4 e l'archivio immagini.
- Snapshot codice: commit `2faa38d9a6cebe9f7f8ebb775fb507dc8554dc3c`. `isola_finestra_qt_modificato.py` **1.8.60**, blob `156f911b5e3700793adfed0776cfa818a7b8ee25`; `isola_conversazione.py` **0.5.59**, invariato, blob `0cfb22fbf8d04814e9b31efba89a37d428cea7ff`.

## Passaggio 173 — matching locale dei ritratti (27-12-2026)

- `isola_conversazione.py` **0.5.59**: la descrizione finale richiesta a Gemma4 deve riportare dettagli visivi concreti effettivamente sostenuti dalla risposta e dal contesto, includendo quando pertinenti espressione, capelli/viso, accessori, oggetti, gesto, azione e postura. Non vengono comunicati nomi file, inventari o vocabolari prefissati; nessuna seconda chiamata LLM.
- `isola_finestra_qt_modificato.py` **1.8.59**: il resolver locale confronta tutti i termini utili della descrizione con i termini dei nomi immagine, normalizzando accenti, numeri di variante e flessioni italiane comuni. Le corrispondenze esatte e le radici morfologiche hanno priorità rispetto alla sola somiglianza ortografica; la scelta considera copertura e numero di corrispondenze, non soltanto il primo termine. Restano supportati JPG/JPEG/PNG, la cartella locale `uploads/volto`, i marker legacy con nome file completo e il fallback base.
- Il parser del marker riconosce anche la grafia non uniforme del prefisso senza esporre il marker nel blob. Il log tecnico registra soltanto nome file scelto, conteggi e fallback, senza riportare la descrizione testuale.
- Verifiche statiche tramite refetch GitHub: controllati prompt concreto, assenza di inventario, algoritmo di tokenizzazione/radici, confronto esatto/morfologico/fuzzy, ranking multi-termine, fallback, compatibilità marker e log senza testo descrittivo. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La prova end-to-end con l'archivio locale resta necessaria.
- Snapshot codice: commit `a049b647c180ab00fdbf0247c75b32045afb823a`. Conversazione **0.5.59**, blob `0cfb22fbf8d04814e9b31efba89a37d428cea7ff`; Qt **1.8.59**, blob `d662f06e122ceb13db88c0a65af532f26f4e250d`.

## Passaggio 172 — scelta del ritratto dopo la risposta completa (26-12-2026)

- `isola_conversazione.py` **0.5.58**: il prompt stabilisce che Gemma4 deve prima completare integralmente il testo destinato al blob e soltanto dopo rileggerlo, interpretarne tono e contenuto e ricavare liberamente i tratti visivi/non verbali più rappresentativi. Gli esempi (sorriso, dolcezza, occhi, sguardo, espressione, gesti e postura) sono esplicitamente indicativi, non categorie obbligatorie.
- Il marker `[[ISOLA_AVATAR:...]]` è richiesto come ultimo contenuto, dopo la risposta completa. Gemma non riceve inventari, nomi di file o vocabolari prefissati; non viene aggiunta una seconda chiamata LLM.
- La pulizia finale rimuove il marker e gli spazi terminali prima della persistenza, evitando residui nel testo della conversazione. Il parser Qt già riconosce marker emessi dopo il testo e aggiorna il ritratto del fumetto durante lo streaming; `isola_finestra_qt_modificato.py` resta **1.8.58**, invariato.
- Controlli statici tramite refetch GitHub: verificati versione e prompt aggiornati, sequenza risposta-prima/marker-dopo, esempi non vincolanti, assenza di inventario nel prompt, rimozione marker prima della memoria, `rstrip()` finale, compatibilità del parser Qt con marker dopo il testo e assenza di seconda chiamata LLM. **12/12 controlli** superati.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La conferma definitiva richiede una prova locale con Gemma4 e l'archivio reale delle immagini.
- Snapshot codice: commit `592b147bb6ff2394ece258c64cda89d6c88a183f`. Blob Conversazione `8474eba1506b184e5db54ed133e568122a042769`; Qt invariato `649bcce6af789fea4fb5f07acf8031c10dab77e0`.

## Passaggio 171 — descrizione libera e ricerca locale dei ritratti (26-12-2026)

- `isola_conversazione.py` **0.5.57**: il prompt non scansiona la cartella e non comunica a Gemma nomi, inventari o categorie di immagini. Chiede a Gemma di interpretare la risposta e il contesto, quindi produrre una breve descrizione visiva naturale, anche composta da più parole, nel marker tecnico. Il gesto, l'azione o la posa più caratterizzante viene indicata per prima.
- `isola_finestra_qt_modificato.py` **1.8.58**: il resolver riceve la descrizione libera e cerca esclusivamente nei file JPG, JPEG e PNG presenti direttamente in `uploads/volto`. Normalizza accenti e parole, ignora i numeri di variante e confronta i termini con una similarità ortografica approssimata e attribuisce più peso al primo termine, che descrive il gesto o l'azione principale. Non contiene un vocabolario di emozioni o una tabella di sinonimi.
- Il candidato con il punteggio lessicale migliore viene mostrato; le varianti a pari punteggio ruotano in ordine stabile. Se non emerge una corrispondenza sufficientemente forte, viene usato `base.jpg` (con fallback già previsto per JPEG/PNG). I marcatori legacy con nome file completo restano compatibili. Il marker continua a essere rimosso prima del salvataggio in memoria.
- La corrispondenza locale è lessicale e approssimata, non un modello semantico autonomo: tollera flessioni e grafie vicine, ma non conosce sinonimi. Gemma interpreta il contesto e formula la descrizione; Python la confronta con i nomi reali senza mostrarli a Gemma. Nessuna seconda chiamata LLM o nuovo worker.
- Controlli statici dopo refetch GitHub: **24/24 controlli superati**. Verificati assenza di inventario nel prompt, descrizione libera, limiti del marker, rimozione prima della memoria, ricerca confinata alla cartella, estensioni, normalizzazione Unicode, confronto approssimato, esclusione dei numeri, soglia minima, rotazione delle varianti, compatibilità legacy e fallback. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 e archivio reale.
- Snapshot codice: commit `6b6a3063fa2cee254a6a325a7a153cd972f4342c`. Blob Conversazione `f97fd8733b6e6f318ce4926b1916ac8a6c3718f5` (0.5.57); Qt `649bcce6af789fea4fb5f07acf8031c10dab77e0` (1.8.58).

## Passaggio 170 — scelta semantica diretta tra i ritratti disponibili (26-12-2026)

- `isola_conversazione.py` **0.5.55**: a ogni turno `_istruzione_ritratto()` legge l'inventario corrente dei file immagine presenti direttamente in `uploads/volto`, supportando JPG, JPEG e PNG. L'elenco viene inserito nel prompt come dati JSON aggiornati, non come vocabolario fisso o database. I nomi non validi per il marker vengono esclusi.
- Gemma4 riceve i nomi reali e sceglie direttamente il file semanticamente più coerente con la risposta completa, la richiesta di Emi e il contesto. Le istruzioni danno priorità a gesti, azioni e pose concrete quando presenti, senza trascurare espressioni, emozioni e aspetto fisico contestuale. Deve restituire il nome esatto con estensione.
- Il marker continua a essere rimosso prima del salvataggio in memoria. Il runtime Qt **1.8.56** resta invariato: verifica il nome e carica il file locale selezionato. Se non c'è un'immagine specifica coerente, Gemma sceglie il file `base` disponibile. Nessun dizionario, database, tabella di sinonimi, nuovo worker o seconda chiamata LLM.
- Audit statico mirato dopo refetch GitHub: **19/19 controlli superati**. Verificati scansione locale, formati, inventario dinamico, nomi sicuri, priorità semantica del gesto, selezione del nome esatto, fallback e compatibilità del resolver Qt. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 e immagini reali.
- Snapshot codice: commit `758c1e08d0230468cfe4f5878602eef749baa067`. Blob Conversazione `19f0afead2e19d3a2bc281966c714dc7fec0ee42`; Qt `3461eb5fa238fa039f8cb3d8e3c31ead6b4bc6a5` (1.8.56, invariato).

## Passaggio 169 — scelta libera del concetto visivo (26-12-2026)

- `isola_conversazione.py` **0.5.54**: il prompt non presenta più un vocabolario di etichette o un elenco di emozioni. Chiede a Gemma di interpretare liberamente il messaggio e scegliere il concetto visivo più preciso, includendo gesti concreti, espressioni, pose e anche gesti insoliti. Il marcatore contiene una parola italiana libera e specifica, non un nome file né una voce scelta da un insieme predefinito. Esempi di gesti nel prompt chiariscono che la scelta non è limitata alle emozioni.
- Il runtime Qt **1.8.56** resta invariato: cerca localmente la parola scelta tra i nomi delle immagini JPG/JPEG/PNG, confrontando la radice e ignorando le cifre finali. Per esempio, il concetto `pernacchia` trova `pernacchia.jpg`; se non esiste una corrispondenza, viene usato `base.jpg` (poi gli eventuali fallback JPEG/PNG).
- Nessun elenco di file nel prompt e nessun secondo passaggio LLM. La scelta resta aperta, ma la corrispondenza automatica richiede che la parola descrittiva scelta da Gemma coincida con la radice significativa del nome del file.
- Verifiche statiche testuali dopo refetch GitHub: **14 controlli su 14 superati**. Controllati versione, assenza di vocabolari chiusi, istruzione per gesti specifici, formato del marcatore, separatori del prompt e coerenza con il resolver Qt invariato. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
- Commit codice: `cfd6c6fb8f851e1f278eeaa8f4037c7a8ed2e52e`. Blob `isola_conversazione.py`: `73cf64d82552bdd3b44c53414e25ec60e04739f8`. `isola_finestra_qt_modificato.py` resta **1.8.56**, invariato.

## Passaggio 168 — scelta semantica e risoluzione locale dei ritratti (26-12-2026)

- `isola_conversazione.py` **0.5.53**: `_istruzione_ritratto()` non scansiona più la cartella e non inserisce elenchi nel system prompt. Chiede a Gemma una breve etichetta semantica italiana, senza estensione o numeri, nel marcatore `[[ISOLA_AVATAR:etichetta]]`. La pulizia della risposta rimuove tutte le occorrenze del marcatore, non soltanto la prima.
- `isola_finestra_qt_modificato.py` **1.8.56**: `_percorso_avatar_locale()` risolve l'etichetta scansionando localmente `uploads/volto`, accettando `.jpg`, `.jpeg` e `.png`. Confronta l'etichetta con la radice alfabetica del nome, ignorando le cifre finali. Una sola corrispondenza viene usata direttamente; più varianti vengono ruotate in ordine stabile, evitando la stessa variante consecutiva per la medesima etichetta. Se non c'è corrispondenza, preferisce `base.jpg`, poi `base.jpeg` e `base.png`.
- I marcatori legacy contenenti un nome file completo restano compatibili, ma il nuovo prompt non comunica a Gemma nomi o inventario delle immagini. Non viene introdotta una seconda chiamata LLM.
- La coda delle risposte animate conserva insieme testo e ritratto selezionato, così il reset dello stato del turno non altera le risposte in attesa. Lo stato viene riportato a `base.jpg` dopo la creazione del blob, sia nel percorso streaming sia nei percorsi animato e non animato. Layout, posizione a sinistra e dimensione 200 × 200 px non sono stati modificati.
- Verifiche statiche testuali dopo refetch GitHub: **19 controlli su 19 superati**. Controllati prompt senza scansione/elenco, formato del marcatore semantico, pulizia globale, risoluzione confinata alla cartella, supporto dei tre formati, corrispondenza delle radici con cifre finali, rotazione delle varianti, fallback, compatibilità legacy, conservazione del ritratto nella coda e reset per turno. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 locale e immagini reali.
- Commit codice: `25e5921b13eca595955361bfb051f0bb51f5ff4c`. Blob: `isola_conversazione.py` `1d1ba97abbedae60a0f7c2cd631d90e821832a18`; `isola_finestra_qt_modificato.py` `3461eb5fa238fa039f8cb3d8e3c31ead6b4bc6a5`.


## Passaggio 167 — iniziative fisiche di Isola durante la chat (26-12-2026)

- `isola_customtkinter.pyw` **1.8.70**: la descrizione di `richiedi_azione` distingue le richieste/conclusioni dichiarate da Emi dalle iniziative fisiche concrete e immediate scelte da Isola durante la conversazione. La tool call dichiara `origine="isola"`, `immediata=true` e una `descrizione` dell'intenzione; non esegue azioni.
- `isola_conversazione.py` **0.5.52**: l'handoff conserva gli argomenti della tool call nel risultato restituito al Controllore, oltre all'indicatore di validità JSON. Nessun handler operativo viene eseguito dalla Conversazione.
- `isola_pianificatore.py` **0.19.7**: aggiunge l'origine `iniziativa_chat`, distinta sia dalla richiesta di Emi sia dall'iniziativa libera AFK. Il Pianificatore valuta fattibilità, posizione, presenza e Statuto dell'intenzione già scelta da Isola; non inventa un'attività alternativa. Se l'intenzione non è concreta o fattibile, restituisce nessuna azione.
- `isola_controllore.py` **1.8.25**: instrada al Pianificatore la descrizione dell'intenzione di Isola con origine `iniziativa_chat`. Richiede una descrizione non vuota e `immediata=true`; dati incompleti non avviano movimenti. Se il piano viene accettato, il motore registra l'episodio con `requester="isola"`; la chat finale continua a rispondere al messaggio originale di Emi. Le iniziative di Isola non possono concludere automaticamente un'attività condivisa di Emi. Se il Planner non avvia il gesto, la risposta finale non deve dichiararlo compiuto.
- Il motore delle azioni e la persistenza della posizione non sono stati modificati: `_aggiorna_stanza()` ignora i passi diversi da `intent="muovi"` e aggiorna la stanza soltanto al completamento del passo strutturato. Il log dell'handoff riporta ora `origine=Emi` oppure `origine=iniziativa_chat` per facilitare la prova runtime.
- Verifiche statiche testuali dopo refetch GitHub: **19 controlli su 19 superati**. Controllati versioni e blob, provenienza della tool call, inoltro degli argomenti, validazione dell'immediatezza, ramo `iniziativa_chat`, origine passata al Planner, requester Isola, esclusione della chiusura automatica dell'attività condivisa, blocco delle dichiarazioni di movimento non avviato e permanenza della regola del motore che aggiorna la stanza soltanto per `intent="muovi"`. Non eseguiti `py_compile`, `ast.parse`, test automatici, audit Gemini, test UI/Qt o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 locale.
- Commit codice: `bd59a3ecbb3319a6729a58a3e407bc0daa81aa64`. Blob: `isola_customtkinter.pyw` `f7a094b723c1724d267a2695c1bc19b4171efa9e`; `isola_conversazione.py` `2777ffaeebc033e3866a52b9fd6e28d14aeb51d4`; `isola_pianificatore.py` `24ea3513a47675d7506375f0481b8356435b5c41`; `isola_controllore.py` `a10e1f81745b2d4c0773f71bcd18b99de3cf5238`.

## Passaggio 166 — riconoscimento tollerante del marcatore (26-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.55**: il parser non decide più immediatamente `base.jpg` quando il primo token non è il marcatore. Cerca `[[ISOLA_AVATAR:...]]` anche dopo un frammento iniziale di testo e conserva la coda fra token per riconoscere il marcatore spezzato. Quando lo trova, lo rimuove dal flusso visibile e aggiorna il ritratto del fumetto anche se è già stato creato.
- `isola_conversazione.py` **0.5.51**: l'istruzione di selezione del ritratto viene aggiunta in fondo al system prompt, dopo i contesti corporei e di presenza. La pulizia rimuove il marcatore anche se Gemma lo colloca dopo un breve testo iniziale.
- Nessuna seconda chiamata LLM; `base.jpg` resta il fallback per nomi non validi o non disponibili.
- Controlli statici testuali dopo refetch: ricerca del marcatore anche dopo testo iniziale, gestione del marcatore spezzato fra token, aggiornamento del ritratto già mostrato, rimozione del marcatore dal testo finale e posizione dell'istruzione in fondo al system prompt. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
**Ultimo aggiornamento prompt:** commit `a1ca0d91544401e4b4569f8bdfced207f9754436`.

## Identità visiva di Isola (26-12-2026)

- Volto canonico scelto: `volto/ab38f8fc-1a00-48c3-bd29-e6c17420ee02.png`.
- L'archivio operativo delle immagini è locale: `F:\\OPEN WebUI\\data\\uploads\\volto\\`. Il ritratto di fallback è `base.jpg`, JPG quadrato da 200 × 200 px. Gli asset locali non vengono caricati nel repository.
- Il runtime legge le immagini dalla cartella `volto` sotto `uploads_dir`; Gemma seleziona a ogni turno fra i file disponibili.

## Passaggio 165 — selezione aperta dei ritratti dal nome file (26-12-2026)

- `isola_conversazione.py` **0.5.50**: a ogni turno elenca tutti i file regolari con estensione `.jpg` presenti direttamente in `uploads/volto`, ordinando `base.jpg` per primo quando disponibile. Non legge descrizioni, sidecar o metadati. Il prompt chiarisce che il nome del file esprime il gesto, l'espressione o l'emozione dell'immagine e chiede a Gemma di scegliere autonomamente in base al contesto della chat. La scelta resta nel marcatore iniziale della stessa risposta; non viene aggiunta una seconda chiamata LLM.
- `isola_finestra_qt_modificato.py` **1.8.54**: il parser accetta qualsiasi nome con estensione `.jpg` soltanto se il file esiste direttamente nella cartella locale `volto`. La verifica rifiuta percorsi e nomi esterni alla cartella. L'immagine selezionata viene mostrata nel blob; un nome assente o non valido ricade su `base.jpg`. Se manca anche il fallback, la chat continua senza ritratto.
- Nuove immagini come `felice1.jpg`, `triste1.jpg` o `pernacchia.jpg` diventano selezionabili aggiungendole alla cartella, senza modifiche al codice, descrizioni aggiuntive o convenzioni sui nomi.
- Il marcatore continua a essere rimosso prima del salvataggio nella memoria e non viene mostrato nella chat.
- Controlli statici testuali dopo refetch: elenco di tutti i `.jpg`, assenza di lettura di file descrittivi, istruzione semantica basata sul nome, validazione del file locale nel parser, fallback e conservazione della stessa generazione. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
- Commit codice: `f2b65af7979b5ae43253b874586d4ee75961e4ab`. Blob conversazione: `3f4cc296b81d3727bdf92a840b86bee73f3e8396`. Blob Qt: `fe2e7a1dc3b7c5869b42af677e436e91c483be64`.

## Passaggio 164 — selezione del ritratto nella stessa risposta (26-12-2026)

- `isola_conversazione.py` **0.5.49**: all'inizio del system prompt elenca i file locali che corrispondono a `base.jpg` e `baseN.jpg`. Se presente, legge anche la descrizione dal file `.txt` omonimo, limitata a 500 caratteri. Gemma riceve l'elenco aggiornato a ogni turno e deve emettere come primo contenuto `[[ISOLA_AVATAR:nomefile.jpg]]`, prima del testo della risposta. Il marcatore viene rimosso dal contenuto prima del salvataggio nella memoria.
- `isola_finestra_qt_modificato.py` **1.8.53**: intercetta il marcatore durante lo streaming, lo nasconde e usa il file selezionato nel ritratto del blob. Accetta solo nomi nel formato `base[numero].jpg`; se il file selezionato non esiste, usa `base.jpg`. I pixmap sono memorizzati in cache. Il reset di uno stream scartato azzera anche lo stato del selettore.
- Non viene effettuata una seconda chiamata a Gemma. Il fallback resta `base.jpg`; se anche questo manca, il messaggio viene mostrato senza ritratto. Per consentire una scelta semantica affidabile, ogni immagine aggiuntiva dovrebbe avere un file descrittivo omonimo, per esempio `base1.jpg` con `base1.txt`; senza descrizione Gemma conosce il nome ma non il contenuto visivo del file.
- Controlli statici dopo refetch: elenco dinamico limitato ai file ammessi, descrizioni opzionali, marcatore emesso nel prompt, parsing del marcatore nello stream, validazione del nome e fallback, rimozione del marcatore prima della memoria, cache immagini e reset. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
- Commit codice: `c27b08af02eec7b082e45ed393192dd918da8e94`. Blob conversazione: `bf88971781cc1f4acc5ced1cb1ff207c20f7aab2`. Blob Qt: `37e3ad27bee527131aa6109845dbc647c2e96c47`.

## Passaggio 163 — ritratto base nei blob della chat (26-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.52**: ogni messaggio di Isola mostra a sinistra `uploads/volto/Base.png`, in un riquadro di 200 × 200 px. I messaggi di Emi restano senza immagine.
- Il caricamento usa `self.ctrl.cognizione.uploads_dir`, quindi il percorso effettivo è `F:\\OPEN WebUI\\data\\uploads\\volto\\Base.png` nell'installazione dell'utente. Il pixmap viene mantenuto in cache; se il file non è disponibile, la chat continua senza avatar.
- L'immagine viene aggiunta sia al fumetto creato a risposta completa sia al fumetto creato durante lo streaming. La larghezza massima del testo tiene conto dello spazio occupato dal ritratto. Il reset dello streaming elimina anche il widget immagine associato.
- L'asset iniziale resta locale e non viene aggiunto al repository. Il nome `Base.png` era quello previsto nell'implementazione iniziale; è stato corretto in `base.jpg` nel Passaggio 164.
- Verifiche statiche testuali dopo refetch: versione 1.8.52, percorso locale, dimensione 200 px, inserimento nei due percorsi chat, larghezza del fumetto e pulizia del widget in caso di reset. Tutti i controlli mirati presenti.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La resa grafica e il caricamento effettivo di `Base.png` richiedono prova nell'installazione locale.
- Commit codice: `ba975370344bb5e90b1578fd49109e51db6f48ad`. Blob Qt: `6386a189c4818ebec74500a24fba8d01dbf7ae30`.

## Passaggio 162 — riconciliazione di posizioni, stato corporeo e attività condivise (26-12-2026)

- `isola_posizioni.py` **0.9.1**: le attività corporee nuove registrano nella matrice persistente `attivita_corporea` la stanza d'origine e il timestamp UTC. La riga testuale preesistente resta compatibile. La conclusione esplicita rimuove i metadati; un movimento che lascia la stanza d'origine marca l'attività come interrotta, senza dichiararla conclusa. Per le attività legacy prive di metadati viene usata la stanza immediatamente precedente al movimento.
- `isola_azioni.py` **0.12.8**: i passi `muovi` accettano `con_emi`; la posizione di Emi e `emi_room` vengono aggiornate soltanto quando il flag è esattamente `true`. Ogni residuo condiviso conserva la stanza in cui è stato registrato. Un movimento che lascia quella stanza lo marca come interrotto; un nuovo piano accettato per un'attività diversa applica la stessa distinzione. Il residuo resta nella matrice con stato, motivo e timestamp, ma non viene trattato come attività aperta. I vecchi residui con `passaggio` e senza stato vengono letti come interrotti.
- `isola_conversazione.py` **0.5.48**: `storia()` conserva il timestamp SQLite originale delle battute. Se Gemma produce nello stesso turno `richiedi_azione` e `aggiorna_interazione_corporea(stato="termina")`, la sola conclusione corporea esplicita viene eseguita prima dell'handoff; le altre tool call restano escluse.
- `isola_customtkinter.pyw` **1.8.69**: il contesto AFK riceve timestamp delle battute, stanza e timestamp dello stato corporeo, stato e ultimo passaggio dell'attività condivisa. I residui interrotti sono etichettati come contesto storico e non come attività da continuare. Una discordanza spaziale rilevata dopo la risposta AFK viene segnalata come interruzione, non come conclusione.
- `isola_controllore.py` **1.8.23**: una nuova attivazione AFK azzera la decisione autonoma precedente, già consegnata al report; la conclusione esplicita di un'attività condivisa viene valutata anche se esiste un episodio operativo distinto. Un residuo interrotto non riceve istruzioni di prosecuzione e non può essere concluso come se fosse ancora attivo.
- `isola_pianificatore.py` **0.19.6**: aggiunto `con_emi` allo schema e alle regole dei passi di movimento. Gli inviti espliciti al plurale, come «andiamo in camera», indicano uno spostamento condiviso; le richieste individuali non aggiornano la posizione di Emi. Lo stato corporeo ha priorità solo se coerente con stanza d'origine e battute successive. La conclusione esplicita resta distinta dall'interruzione per nuova attività.
- AFK OFF continua a bloccare soltanto nuove iniziative: non chiude automaticamente attività corporee o condivise. Una pausa non interrompe un'attività; un nuovo obiettivo accettato può marcarla come interrotta/superata.
- Verifiche svolte: refetch GitHub di tutti i sorgenti modificati e 12 controlli testuali mirati su metadati, timestamp, `con_emi`, aggiornamento di `emi_room`, residui legacy, handoff, reset AFK e conclusione durante episodio aperto. Tutti gli 11 controlli sono risultati presenti.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI/Qt o runtime Windows/LM Studio. Non è stato eseguito un nuovo audit Gemini post-implementazione. La verifica end-to-end sul PC resta necessaria.
- Snapshot codice: commit `7e9852442a1890f37ba46e99c9ca237246c07f1f`.

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_posizioni.py` | 0.9.1 | `842d6e3363ef9dc9e0614359826a3e14954fc8fa` |
| `isola_azioni.py` | 0.12.8 | `385e17ae0bb0cbe5cb933faa381977f53284e191` |
| `isola_conversazione.py` | 0.5.48 | `ccd5944d12313f72fd8fb37b18964fed12a46c80` |
| `isola_customtkinter.pyw` | 1.8.69 | `dcee0ce8003d33d06aff0144a1df860435eb954f` |
| `isola_controllore.py` | 1.8.23 | `d33fdeac8faee697721e789ac5c2dea17024835b` |
| `isola_pianificatore.py` | 0.19.6 | `2b861955df3d24a95e4678a481211c2157c1699f` |

## Passaggio 161 — invalidazione esplicita dei collegamenti della scaletta (26-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.51**: in `_html_scaletta_giardino()`, i blocchi di sezione vengono considerati validi soltanto se `blocchi_sezione_invalidati` non è esattamente `True`, oltre ai controlli già presenti su impronta del manoscritto, struttura e hash dei singoli segmenti.
- Se il flag è `True`, i vecchi collegamenti non vengono riutilizzati anche quando le impronte coincidono; la UI mostra l'avviso di invalidazione e non espone link verso ancore obsolete.
- I valori `False`, `None` e la chiave assente mantengono il comportamento precedente.
- Verifica statica: controllo della condizione modificata, del ramo che svuota `_blocchi_scaletta_giardino`, dell'avviso e della generazione dei collegamenti. La proposta è stata sottoposta a verifica statica Gemini con esito PASS prima dell'implementazione.
- Non eseguiti test automatici, `py_compile`, `ast.parse`, test Qt/UI o runtime Windows. Il test mirato consigliato deve confrontare un blocco valido con flag `False`, poi lo stesso identico blocco con flag `True`, e infine `None)/chiave assente.
- Commit codice: `4b4adecdf79e4002fd99025eaf5bc10a84d458fe`. Blob Qt: `ce52388381eed4f03e2cf58c7987db85e0a0b6b5`.

## Prompt dedicato al Giardino delle Possibilità (25-12-2026)

- Aggiunto `prompts/07_prompt_giardino_delle_possibilita.txt`, versione 1.0.0, blob SHA `a285ef6d472bb8997f439fa99282144a83652c75`.
- Il prompt descrive in modo stabile l'identità del GdP, le quattro aree Sensazioni, Immagini, Suggestioni e Manoscritti/Racconti, il processo autoriale, il ruolo facoltativo delle Note di Emi e la distinzione tra funzioni disponibili e contenuti effettivamente presenti negli archivi.
- Il percorso `prompts/` corrisponde a `DEFAULT_UPLOADS / "prompts"` in `isola_conversazione.py` 0.5.45. Il loader legge tutti i file .txt in ordine alfabetico e rileva automaticamente aggiunte, rimozioni e modifiche tramite la firma della cartella.
- Il prompt è stato caricato e verificato su GitHub. Non è ancora attivo nell'installazione locale: deve essere copiato dall'utente nella cartella `prompts` accanto ai file runtime.
- Nessuna modifica al codice applicativo. Non eseguiti test runtime, UI o LM Studio per questo aggiornamento documentale.

## Passaggio 160 — conversazione diretta e porta operativa tramite tool (26-12-2026)

- `isola_conversazione.py` 0.5.46: aggiunge l'intercettazione dedicata di `richiedi_azione` e distingue nell'audit lo stato `HANDOFF` dall'esecuzione di un handler. La tool call viene riconosciuta prima dell'esecuzione degli handler e restituita al Controllore come handoff; non esegue azioni e non richiama il Pianificatore dall'handler. Argomenti malformati non vengono considerati un piano: il messaggio originale viene comunque rivalutato dal Pianificatore, che resta il decisore operativo.
- `isola_conversazione.py` 0.5.46: il passaggio conclusivo può riutilizzare il messaggio di Emi già salvato e lo stesso snapshot autobiografico, evitando duplicazioni nella memoria e nel contesto. Il tool `richiedi_azione` viene escluso dal payload del passaggio conclusivo, così non si crea un ciclo di handoff.
- `isola_controllore.py` 1.8.21: `_inoltra()` esegue prima `_chat()`. Se Gemma produce una risposta normale, il turno termina senza prenotare o interrogare il Pianificatore. Solo l'handoff apre il percorso operativo esistente. Il riconoscimento deterministico dell'annullamento resta prima della generazione; AFK, gate di presenza, Ponte e percezioni restano invariati.
- `isola_controllore.py` 1.8.21: il percorso operativo riutilizza il Pianificatore, la prenotazione, la gestione degli episodi, il motore azioni e la formulazione finale di Isola. Le risposte successive riutilizzano il messaggio già registrato e disabilitano un secondo handoff nello stesso turno.
- `isola_customtkinter.pyw` 1.8.65: registra `richiedi_azione` soltanto quando il Pianificatore è disponibile. La funzione handler è priva di effetti operativi; nel percorso normale la chiamata viene intercettata da Conversazione e consegnata al Controllore. La descrizione comprende anche la dichiarazione esplicita di conclusione dell'attività condivisa attualmente aperta, preservando la possibilità di chiuderla senza sottoporre ogni messaggio al Pianificatore.
- Non sono stati modificati prompt, Pianificatore, Motore Azioni, schema SQLite, AFK, iniziative autonome o percezioni ambientali.
- Comportamento prudenziale: se Gemma non genera la tool call, il messaggio resta conversazione e non parte alcuna azione; l'eccezione è una dichiarazione esplicita di conclusione dell'attività condivisa aperta, che usa la stessa porta. Se la genera per errore, il Pianificatore rivaluta il testo originale e può restituire `azione=false`. Quando la tool call è accompagnata da altre tool call, queste ultime non vengono eseguite in quel turno.
- Snapshot codice: commit `b7b8e1c6b0b18ba0e72aba667d35ba4560697600`. Blob: Conversazione `c8049fee0cf15e3b90a351ab68366d0ea5a7675c`; Controllore `abd99301bf13bb81de674f2c8091c3fdb59d23de`; Shell `f5b46e71301c2b52d2b2729ca04557969db330be`.
- Verifiche svolte: refetch GitHub, controllo delle versioni e degli anchor di modifica, verifica testuale del percorso diretto, dell'handoff, del riuso del messaggio e del filtro del tool nel passaggio conclusivo. Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI o runtime Windows/LM Studio. Il comportamento reale di Gemma4 nella tool call resta da provare sul PC.

## Passaggio 159 — avvio autonomo di nuovi racconti nel Giardino (26-12-2026)

- `isola_pianificatore.py` 0.19.2: aggiunto l'intento esplicito `crea_racconto` al prompt AFK, allo schema JSON e a `sanitize_afk()`. L'intento distingue l'avvio di un nuovo progetto dalla creazione di una suggestione e dalla consultazione di materiali esistenti. Allineata `PLANNER_VERSION` a `v0.19.2`.
- `isola_cognitive_engine.py` 0.9.64: `elabora_suggestione_narrativa()` conserva il comportamento precedente e supporta una modalità narrativa distinta; `elabora_proposta_racconto()` riutilizza lo stesso percorso di chiamata LLM, parsing e controllo delle fonti. Per un nuovo racconto è richiesta almeno una fonte dichiarata e verificata nell'elenco del dossier.
- `isola_giardino.py` 1.47.0: aggiunto `crea_racconto_da_proposta()`, che crea un progetto INNESCO senza una suggestione preesistente. Verifica campi e fonti, registra origine, tema, fonti ed episode_id nei metadati, scrive innesco e diario e rimuove la cartella creata se una scrittura successiva fallisce. L'episode_id rende idempotente il nuovo avvio. Il riepilogo AFK mostra fino a tre titoli di racconti COMPLETATO come memoria fattuale, senza renderli lavorabili.
- `isola_customtkinter.pyw` 1.8.62: aggiunto il ramo AFK `crea_racconto`. Prepara il dossier in sola lettura, richiede una proposta con fonti verificate, crea e registra il progetto attraverso il gate atomico del Giardino e prosegue immediatamente nel ramo RACCONTO già esistente. Nella stessa sessione viene quindi eseguita l'ideazione INNESCO → BOZZETTO, senza scrivere capitoli. Aggiornati anche `materiale_corrente` e `titolo_corrente` per mantenere corretta la diagnostica in caso di errore, compreso il ramo di sviluppo delle suggestioni.
- `isola_azioni.py` 0.12.5: allineata `ACTION_ENGINE_VERSION` a `v0.12.5`.
- Nessuna modifica a Controllore, schema del database o prompt 07. Gli intenti preesistenti restano separati.
- Snapshot codice: commit `1ccd262022d403975ab090350102f397f8b9ed8a`.
- Blob aggiornati: Pianificatore `f55d1ae4d599d9770674fe0e111d6f965c953a14`; Motore Cognitivo `48f1b9dbfc5c32d229e19477410e4974a101934f`; Giardino `5f6a6496126ed7fcb8b107cc0b1872a69082ec74`; Shell `3b7fb00ed0417cc78bab0de3488e2bd14061b472`; Azioni `1da16378b42601faa3f60db8ee294dba77079be5`.
- Verifiche svolte: refetch dei sorgenti da `main`, controllo delle versioni, delle firme dei metodi, dell'intento nel prompt/schema/sanitizzatore e della continuità del ramo verso l'ideazione. Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test di idempotenza, UI o runtime Windows/LM Studio. I dieci scenari indicati nell'audit Gemini restano da eseguire.
- Da verificare nell'installazione locale: fase e collocazione effettive di *La Geometria del Contatto*. Il nuovo riepilogo segnala i racconti marcati COMPLETATO, ma il dato locale non è stato letto o modificato.

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_conversazione.py` | 0.5.46 | `c8049fee0cf15e3b90a351ab68366d0ea5a7675c` |
| `isola_pianificatore.py` | 0.19.2 | `f55d1ae4d599d9770674fe0e111d6f965c953a14` |
| `isola_llm.py` | 0.2.1 | `828c36dc351349be13c7da73963e28d7ac3a5dd0` |
| `isola_cognitive_engine.py` | 0.9.64 | `48f1b9dbfc5c32d229e19477410e4974a101934f` |
| `isola_finestra_qt_modificato.py` | 1.8.50 | `90ab58223b71eefb9b42d4f74bdf818772635ae6` |
| `isola_giardino.py` | 1.47.0 | `5f6a6496126ed7fcb8b107cc0b1872a69082ec74` |
| `isola_controllore.py` | 1.8.21 | `abd99301bf13bb81de674f2c8091c3fdb59d23de` |
| `isola_customtkinter.pyw` | 1.8.65 | `f5b46e71301c2b52d2b2729ca04557969db330be` |
| `isola_memoria.py` | 0.3.8 | `d677d57031eacafef237445cfa52f2520d1a7e32` |
| `isola_strumento_memoria_cognitiva.py` | 0.3.10 | `96626c9f82ee694f03d7f287da91af4caaedced0` |
| `isola_strumento_memoria_visiva.py` | 0.6.8 | `475d10a8ea716bd88a0b1a29328b7ca8a9a3ce9a` |
| `isola_azioni.py` | 0.12.5 | `1da16378b42601faa3f60db8ee294dba77079be5` |
| `isola_strumento_visione_web.py` | 0.3.7 | `e5582b82a6d9b884af4b797b3026487045cca1df` |

## Passaggio 158 — robustezza delle cache RAM e riallineamento documentale (24-12-2026)

- `isola_conversazione.py` 0.5.44: `carica_prompt_da()` rileva gli errori `OSError` sui singoli file .txt. Se anche un file non è leggibile, il prompt parziale non viene inserito nella cache e l'eventuale voce precedente viene rimossa, così una chiamata successiva può riprovare senza attendere una modifica della firma.
- `isola_memoria.py` 0.3.8: la connessione read-only a `webui.db` costruisce l'URI con `Path.as_uri()`, codificando correttamente caratteri riservati come `#`, `?` e `%`. `ricordi_webui()` intercetta anche `OSError` nella finestra tra verifica del file e apertura/stat.
- `isola_strumento_memoria_cognitiva.py` 0.3.10: dopo la seconda lettura di un diario modificato durante l'accesso, confronta nuovamente la firma. Se il file continua a cambiare, restituisce il testo letto senza memorizzarlo. Le righe restituite sono copie, sia in cache hit sia dopo una lettura, e non espongono la lista interna.
- `VERIFICA.md`: corretta la riga di `isola_controllore.py` alla versione 1.8.20 e al blob SHA effettivo del Passaggio 156. Le sezioni dei passaggi sono riordinate dal più recente al meno recente.
- `ANALISI_riutilizzo_cervello.txt` 4.46.0: aggiornato lo snapshot del codice e riordinate le sezioni, con i Passaggi 158 e 157 prima del Passaggio 156.
- Snapshot sorgenti: commit `6f09c846096fb59d8fb1da5540c5efd64b89fea7`. Blob: Conversazione `53388436fd8b95289491b2cbc052bc4bc2b603e0`; Memoria `d677d57031eacafef237445cfa52f2520d1a7e32`; Strumento memoria cognitiva `96626c9f82ee694f03d7f287da91af4caaedced0`.
- Verifiche svolte in questo passaggio: refetch GitHub e controlli statici testuali mirati sulle cinque correzioni e sull'allineamento documentale. Non eseguiti nuovi `py_compile`, `ast.parse`, test automatici, fault-injection, test di concorrenza, benchmark, UI o runtime Windows/LM Studio. I test dinamici citati sopra appartengono all'audit Gemini sul codice precedente al Passaggio 158.

## Passaggio 157 — cache RAM per archivi, diari Markdown e prompt (24-12-2026)

- `isola_memoria.py` 0.3.7: la connessione persistente di `isola.db` usa cache SQLite da 8 MiB, mmap fino a 16 MiB e memoria temporanea. Non viene caricata una seconda copia integrale del database in oggetti Python. La connessione è mantenuta nel normale ciclo di vita della memoria.
- `webui.db`: `ricordi_webui()` riutilizza una connessione condivisa e serializzata, aperta con `mode=ro` e `PRAGMA query_only=ON`. Anche qui cache SQLite da 8 MiB e mmap fino a 16 MiB. La connessione viene chiusa con `Memoria.chiudi()` e riaperta se il file viene sostituito (identità dispositivo/inode). Nessuna scrittura, importazione o modifica dello schema.
- `isola_conversazione.py` 0.5.43: il loader dei prompt mantiene una cache RAM condivisa tra chat e Motore Cognitivo. La firma rileva file .txt aggiunti, rimossi o modificati tramite nome, mtime_ns e dimensione; `forza=True` permette il reload esplicito. La cartella viene precaricata all'avvio.
- `isola_strumento_memoria_cognitiva.py` 0.3.9: i file `discussione/discussione_*.md` vengono precaricati all'avvio dopo l'impostazione del percorso effettivo. Lettura integrale e ricerca per parola chiave riutilizzano testo e righe in RAM; le modifiche esterne sono rilevate da mtime_ns/dimensione e gli append interni invalidano la voce interessata.
- `isola_customtkinter.pyw` 1.8.61: collega il precaricamento dei diari e dei prompt durante la costruzione dell'applicazione. Un errore nel precaricamento dei diari viene registrato senza impedire l'avvio della chat.
- Nessuna migrazione, nessun cambio di schema, nessuna duplicazione dei dati persistenti. Gli archivi originali restano su disco; la RAM è un livello volatile di accesso rapido.
- Snapshot sorgenti: commit `1634b5c306de07f6495c01b70f196b1e174479dc`.
- Audit Gemini sul commit `97cc44636d4ace2f76a63556c0a9b9394fdb5108`: PASS CON RISERVE. Superati `ast.parse`/`py_compile` su 15 moduli e i test dinamici e concorrenti descritti nell'audit. Le cinque riserve individuate sono state affrontate nel Passaggio 158.

## Passaggio 156 — deduplicazione della consegna dei report AFK (24-12-2026)

- `isola_controllore.py` 1.8.20: aggiunto il registro in memoria `_report_tempo_libero_consegnati`, protetto da `_mx_report`. La consegna riuscita tramite voce autonoma e quella incorporata in una risposta chat registrano l'ID prima di rimuoverlo dalla coda. `_pubblica_report_tempo_libero()` e il dispatcher escludono gli ID già consegnati, impedendo che un retry successivo ripubblichi lo stesso report.
- Il dispatcher restituisce l'ID effettivamente prenotato/avviato; il flag `_report_tempo_libero_avviato` viene impostato soltanto quando quell'ID coincide con l'episodio che ha richiesto la pubblicazione. Gli altri chiamanti continuano a usare il risultato come valore booleano (ID oppure `None`).
- `esci_giardino()` fotografa l'identità dell'episodio prima del rilascio del contesto, verifica che l'episodio corrente sia ancora lo stesso e non avvia il retry se il Controllore è in chiusura. Non vengono aggiunti worker, canali di consegna o persistenza su disco.
- Snapshot sorgente: `1cc04f64ed5358775c71514e422acd89a6fc02f0`. Blob Controllore: `5de21560ea98d4daaeb0a96a4aba8592da0666ba`.
- Verifiche statiche testuali e refetch GitHub da completare dopo l'aggiornamento documentale. Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI o runtime Windows/PySide6/LM Studio.

## Passaggio 155 — consegna del report AFK dopo l'uscita dal Giardino (24-12-2026)

- `isola_controllore.py` 1.8.19: `esci_giardino()` rilascia prima il contesto operativo e il lock; subito dopo recupera l'episodio corrente e ritenta la pubblicazione soltanto se si tratta dello stesso tipo di episodio AFK di Isola, classificato Giardino e già terminale (`COMPLETATO` o `ANNULLATO`).
- Il tentativo riutilizza `_pubblica_report_tempo_libero()` e la coda esistente: restano attivi il controllo del risultato narrativo persistito per le consultazioni interrotte, la deduplicazione per ID tra pendenti/in corso e il flag di report già avviato. Non viene introdotto un secondo canale di consegna.
- Il retry avviene fuori da `_mx_attivita_giardino`, così la pubblicazione non trattiene il lock del ciclo operativo. Gli errori vengono registrati senza impedire l'uscita dal Giardino.
- Snapshot sorgente: `2137871b3d5218ef1c85abb4470cfdb88b2a8c85`. Blob Controllore: `214bcf1fadc68292d0e9423969ea14964e88ce6e`.
- Refetch GitHub finale e controlli statici testuali mirati: da completare dopo l'aggiornamento documentale. Non eseguiti `py_compile`, `ast.parse`, test automatici, concorrenza, UI o runtime Windows/PySide6/LM Studio.

## Passaggio 154 — coerenza dei commit narrativi e delle transizioni AFK (24-12-2026)

- `isola_controllore.py` 1.8.18: un annullamento esplicito dalla chat marca la consultazione del Giardino come interrotta e aggiorna lo stato AFK; il report resta escluso se non esiste un risultato persistito. Se manoscritto o revisione sono già stati salvati, il report può invece riferire fedelmente il lavoro conservato. Gli esiti narrativi non disponibili e la scrittura non validata vengono riconosciuti come fallimenti.
- `isola_customtkinter.pyw` 1.8.60: salvataggio del manoscritto/revisione e registrazione dell'attività avvengono dentro un'unica operazione AFK autorizzata. Il risultato persistito viene annotato nell'episodio prima che un successivo annullamento possa intervenire; un errore secondario del registro non trasforma un salvataggio riuscito in un falso fallimento.
- `isola_giardino.py` 1.46.0: i blocchi storici richiedono progressivi interi positivi e univoci per coppia ID/progressivo; il nuovo progressivo è `max + 1`, non il conteggio dei blocchi superstiti. La revisione mirata rimuove spazi, tab e newline finali dal testo sostitutivo, mantenendo coerenti gli offset del blocco.
- `isola_finestra_qt_modificato.py` 1.8.50: i messaggi Qt di revisione in corso e proposta usano la descrizione effettiva inviata dal worker, distinguendo la revisione mirata da quella integrale.
- Nessun refactoring del ciclo GdP, nuovo worker o nuovo percorso LLM. La cancellazione della richiesta HTTP non-streaming in volo resta fuori da questo passaggio.
- Snapshot sorgenti: `323edbfe1ebbd8f455c4fe1d6a2165bbbf18bf56`. Blob: Controllore `5ef3a14298cf109949d442e47b9e90ae654496ff`; Shell `89c6b861e125239392bc040db267f50c0c139a0b`; Giardino `0f295354da60dfba568413569deb89b01e09f394`; Qt `90ab58223b71eefb9b42d4f74bdf818772635ae6`.
- Refetch GitHub finale e controlli statici testuali mirati documentati dopo la scrittura. Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test di concorrenza, UI o runtime Windows/PySide6/LM Studio.

## Passaggio 153 — deduplicazione e integrità dei riferimenti della revisione mirata (24-12-2026)

- `isola_giardino.py` 1.45.0: allineata l'intestazione del modulo alla costante VERSIONE. Durante l'aggiornamento della scaletta, i riferimenti vengono filtrati anche per ID/progressivo duplicato e sovrapposizione degli intervalli; il blocco appena revisionato ha precedenza e gli intervalli adiacenti restano validi.
- Se il riferimento revisionato non può essere conservato, la pulizia dello snapshot e della relativa nota è protetta e gli eventuali errori di pulizia vengono riportati senza mascherare il problema principale.
- `isola_cognitive_engine.py` 0.9.63: il revisore mirato verifica il progressivo come intero effettivo positivo anche nel proprio ingresso diretto, evitando che un booleano possa essere confuso con il progressivo 1.
- Non sono stati aggiunti moduli, worker, archivi o chiamate LLM. Restano invariati prompt, temperature, Note di Emi e revisione comparativa integrale.
- Commit sorgenti: Giardino `acba7f0ea4179de1ceb2d4dcd0f0a6225d2042d6`, Motore Cognitivo `3b857baeb1ddd4482ed6fcb2c31caf3e5d29b884`. Snapshot finale: `3b857baeb1ddd4482ed6fcb2c31caf3e5d29b884`.
- Blob finali: Giardino `08b7c96595598e13352f1c7d53dc4b0e41ec1a69`; Motore Cognitivo `f9eefb5f76230ae74d2cf172e8ff3bf395c6c444`.
- Refetch GitHub finale e 10 controlli statici testuali mirati superati (10/10): intestazione/costante versione, deduplicazione ID-progressivo, filtro sovrapposizioni, precedenza del target, conservazione degli intervalli adiacenti, pulizia protetta degli snapshot, validazione stretta del progressivo nel revisore.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test concorrenza, test UI o runtime Windows/PySide6/LM Studio.

## Passaggio 152 — integrità della revisione mirata dei manoscritti (24-12-2026)

- `isola_giardino.py` 1.44.0: la sostituzione mirata rimuove soltanto i newline LF finali restituiti dal modello, preservando il resto del testo e gli eventuali newline già presenti nel manoscritto. Prima di creare uno snapshot o scrivere, verifica che il manoscritto risultante non superi 20.000 caratteri.
- La revisione rilegge i blocchi della scaletta dai metadati correnti dentro il lock, ricontrolla unicità del target, progressivo con tipo stretto, offset e impronta prima di creare lo snapshot. Non applica una proposta basata su riferimenti diventati obsoleti.
- `isola_cognitive_engine.py` 0.9.62: se Isola ha scelto una revisione mirata ma il blocco non è presente, non è verificabile o non è univoco, conserva la valutazione critica e ripiega sulla revisione integrale. La valutazione non viene più persa per un target non utilizzabile.
- `isola_customtkinter.pyw` 1.8.59: il messaggio operativo distingue revisione mirata e integrale in base all'ambito autoriale registrato.
- Nessun cambiamento alle temperature, alle Note di Emi, al formato del manoscritto o al percorso di rilettura comparativa dell'intero testo.
- Commit sorgenti: `7dfe1d3afef61d13a0e01ac0ab05bbc624d22b73`, `adc2ca388d2b0e422d11246815f8862016854178`; shell `73f10f65953be9971496f772a2756079a96193d7`. Snapshot finale: `adc2ca388d2b0e422d11246815f8862016854178`.
- Blob finali: Giardino `32a942b5f36c45a22494e76982e7c0ce2656f4f4`; motore cognitivo `dcd54b4285f87f28fe3869ce2bc9a2e5cc787917`; shell `cee8152f6734b642fafedd67e1cd83a62eacfc5a`.
- Refetch GitHub finale e 13 controlli statici testuali mirati superati (13/13): versioni, limite manoscritto, normalizzazione newline, lettura blocchi dentro lock, target univoco e progressivo stretto, fallback integrale e messaggio UI.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test concorrenza, test UI o runtime Windows/PySide6/LM Studio. I test dinamici dell'audit Gemini riguardano lo snapshot precedente a questo passaggio.

## Passaggio 151 — stabilizzazione del ciclo di vita AFK del Giardino (24-12-2026)

- `isola_controllore.py` 1.8.17: quando il passo motorio di un episodio Giardino raggiunge COMPLETATO, il Controllore verifica nuovamente se il contesto creativo è ancora aperto. Se il worker è già uscito, riattiva i Pensieri soltanto se Emi li aveva lasciati ON; se il worker è ancora nel Giardino, li mantiene sospesi. Questo copre anche l'uscita anticipata del worker prima dei tre secondi del passo fisico.
- L'interruzione da parte di Emi ora distingue il passo motorio dalla consultazione cognitiva: se il passo è ancora attivo viene annullato come prima; se è già COMPLETATO ma il worker del Giardino è ancora in corso, viene marcata soltanto `consultazione_giardino_interrotta`, senza riscrivere lo stato motorio.
- Una consultazione interrotta aggiorna lo stato AFK a `interrotta` e non produce un report che la descriva come lavoro completato. `self.afk` viene inizializzato esplicitamente nel costruttore.
- `isola_customtkinter.pyw` 1.8.58: dopo `start_afk()` confermato, la decisione viene registrata prima di avviare il worker lungo del Giardino. Il lock del pianificatore viene rilasciato prima della consultazione, mentre il flag `_iniziativa_in_corso` impedisce una seconda iniziativa autonoma. Il `finally` non azzera una prenotazione del pianificatore acquisita nel frattempo da una richiesta di Emi.
- La percezione ambientale non avvia nuove azioni durante il Giardino; l'avvio di un movimento da rumore viene serializzato con `_mx_avanzamento`, con un nuovo controllo dello stato operativo prima di `start_generated()`.
- Nessun nuovo orchestratore, worker o archivio. Non cambiano le regole autoriali, le Note di Emi, le temperature o la configurazione LM Studio.
- Commit sorgenti: Controllore `1e074c35d48874bf4aa5dee0538c4bc19810f6dd`; shell e snapshot completo `6fa88fba4248c34616cf0bec5e8af032f7084d4e`. Blob: Controllore `b419d5e2129a3853c2ecb2823b84dee33fa432d5`; shell `6b081ef4a0fe87c12090a0a568f6ffec8ddde73d`.
- Refetch GitHub finale dei due sorgenti e 13 controlli statici testuali mirati superati (13/13): versioni, inizializzazione AFK, ripristino Pensieri, interruzione prima/dopo il completamento motorio, esclusione dei report interrotti, ordine registrazione/worker, rilascio del planner, protezione del proprietario successivo e blocco/serializzazione della percezione ambientale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test concorrenza, test UI o runtime Windows/PySide6/LM Studio. I test dinamici dell'audit Gemini si riferiscono al codice precedente al Passaggio 151.

## Passaggio 150 — inizializzazione delle cache del Giardino all'inizio del costruttore (24-12-2026)

- isola_finestra_qt_modificato.py versione 1.8.49: le cinque cache del Giardino vengono inizializzate immediatamente dopo super().__init__(), prima della registrazione dei callback e della costruzione dell'interfaccia. In questo modo ogni percorso di costruzione o refresh trova gli attributi già disponibili.
- I timer GUI restano avviati dopo self._costruisci(): non cambia la loro frequenza né il comportamento degli aggiornamenti periodici.
- La modifica rende più forte e meno dipendente dall'ordine dei passaggi intermedi la correzione del Passaggio 149; non aggiunge worker, servizi o logica al Giardino.
- Commit sorgente: 2e3843d03f391dddf6e49c98c4d00e69f8ee6f60. Blob Qt: 56aee86c703d6c08b1c5120747d7417ed31f9c7d.
- Verifiche statiche testuali da refetch: versione, presenza delle cinque inizializzazioni nel costruttore prima dei callback e di self._costruisci(), timer ancora dopo la costruzione. Non eseguiti py_compile, ast.parse, test UI o runtime Windows/Qt.

## Passaggio 149 — inizializzazione delle cache del Giardino prima della UI (24-12-2026)

- `isola_finestra_qt_modificato.py` versione 1.8.48: gli attributi `_firma_attivita_isola_giardino`, `_firma_note_emi_giardino`, `_firma_scaletta_giardino`, `_blocchi_scaletta_giardino` e `_manoscritto_giardino_testo` vengono inizializzati prima di `self._costruisci()`.
- La pagina del Giardino richiama `_aggiorna_giardino()` durante la costruzione; il primo aggiornamento delle attività può quindi leggere la firma della cronologia senza incontrare un attributo non ancora creato. Il timer delle attività mantiene posizione e comportamento precedenti.
- Correzione limitata all'ordine di inizializzazione: nessuna modifica al worker, all'archivio o al flusso autoriale.
- Commit sorgente: `f4e63cb0e659831186ce69f7d6ba5b10c97cb554`. Blob Qt: `78fa013efcc2f5dfe54895aa8769b30abb52d59c`.
- Verifiche testuali sul contenuto aggiornato: inizializzazione presente una sola volta e collocata prima di `self._costruisci()`; timer mantenuto dopo la costruzione. Non eseguiti `py_compile`, `ast.parse`, test UI o runtime Windows/Qt.

## Passaggio 148 — revisione mirata dei manoscritti (23-12-2026)

- `isola_cognitive_engine.py` 0.9.61: la rilettura critica di Isola sceglie esplicitamente tra revisione mirata e integrale. La scelta mirata può riferirsi soltanto a un blocco della scaletta il cui offset e SHA-256 corrispondono al manoscritto letto. Poiché una stessa parte narrativa può contenere più blocchi, la selezione usa anche il progressivo univoco. Gemma4 riceve il blocco selezionato e il contesto circostante, ma restituisce soltanto il testo sostitutivo, la motivazione e gli elementi preservati.
- `isola_giardino.py` 1.43.0: `applica_revisione_mirata_manoscritto()` ricontrolla manoscritto, valutazione, progressivo, offset e impronta del segmento. Sostituisce il solo intervallo con slice Python, mantenendo invariati prefisso e suffisso originali. Aggiorna il riferimento interessato, trasla gli offset successivi e conserva gli altri riferimenti solo se verificabili. Snapshot, manoscritto, diario e metadati sono gestiti con rollback compensativo.
- La registrazione della rilettura critica ora compensa insieme diario e metadati in caso di errore, preservando anche l'eventuale assenza iniziale del diario. Il confronto successivo è esplicitamente formulato per revisioni mirate e integrali, mantenendo la rilettura dell'intero manoscritto.
- `isola_customtkinter.pyw` 1.8.57: il worker sceglie l'applicatore mirato o integrale in base alla proposta autoriale. Il successivo confronto comparativo riutilizza il flusso esistente e rilegge l'intero manoscritto; non parte una seconda riscrittura automatica.
- Nessun nuovo modulo, archivio parallelo, modifica alle temperature o cambiamento alle regole delle Note di Emi.
- Commit snapshot sorgenti: `35cc2f1273d70f953ff37a878fc240ffaec15574`. Blob: cognitive engine `956c3c9c497f7ae01e5a321ee1ed3f92bb4ebe36`; Giardino `7bca6ee3f265a983564d1d02b1b9dde2561487e1`; shell `f4dcadf13cbbc8068b77828b71ffbe3fcdaf7da8`.
- Refetch GitHub finale dei cinque file interessati e 14 controlli statici testuali mirati superati (14/14): versioni, riferimenti SHA, scelta autoriale, progressivo univoco, verifica degli offset e degli hash, sostituzione per slice, conservazione/traslazione dei riferimenti, rollback, dispatch del worker, confronto integrale e allineamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test UI o runtime Windows/LM Studio.

## Passaggio 147 — pulizia degli artefatti incompleti e diagnostica degli snapshot (23-12-2026)

- `isola_giardino.py` 1.42.0: in `crea_versione_racconto()`, se la scrittura della nota associata allo snapshot fallisce, il metodo tenta di rimuovere sia la nota sia il file della versione appena creati. Un eventuale errore durante la pulizia viene registrato senza sostituire l'eccezione originale, che viene rilanciata.
- In `applica_revisione_manoscritto()`, gli errori di rimozione dello snapshot e della relativa nota vengono accumulati. Se falliscono entrambi i tentativi, il messaggio di `ErroreGiardino` riporta entrambi i nomi e i rispettivi errori; la prima eccezione resta la causa concatenata.
- Non cambiano il formato delle versioni, il percorso normale di creazione dello snapshot, il controllo di coerenza né le condizioni che autorizzano la revisione.
- Commit sorgente: `43320e3d98d83ce03ac21a8cbda60204d54365af`. Blob `isola_giardino.py`: `cdcb7f4fe8b31ceb5ef8535f62405e70f788cd50`.
- Refetch GitHub finale e 9 controlli testuali mirati superati: versione/intestazione, protezione della scrittura nota, pulizia della coppia, logging senza mascherare l'errore originale, accumulo e diagnostica di entrambi gli errori di pulizia.
- Non eseguiti `py_compile`, `ast.parse`, fault-injection, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 146 — pulizia degli snapshot e integrità dei collegamenti della scaletta (23-12-2026)

- `isola_giardino.py` 1.41.0: se lo snapshot creato prima di una revisione integrale manca, è illeggibile o non coincide con il manoscritto verificato, il metodo tenta di rimuovere sia il file snapshot sia la relativa nota prima di sollevare l'errore. Se la pulizia incontra un errore, lo segnala esplicitamente come pulizia incompleta senza proseguire con la revisione.
- In `applica_passaggio_racconto()`, i riferimenti di sezione precedenti vengono prima validati per tipo degli offset, intervallo, ID e SHA-256; fra quelli validi viene mantenuto il primo in ordine storico e vengono scartati gli intervalli duplicati o sovrapposti. Gli intervalli adiacenti restano validi.
- `isola_finestra_qt_modificato.py` 1.8.47: la firma della cache della scheda Scaletta include anche `blocchi_sezione_invalidati`, così un cambiamento del solo flag provoca il ridisegno del messaggio.
- Snapshot codice: commit `4511d1d9797b061f685e17f09f9db0692da1f4cb`. Blob Giardino `72d71af2c53c01536f0724d537f4e812296fe7f3`; blob Qt `95b9391f0cee6a25e254f5ede94b9a161861fd2b`.
- Verifiche effettuate: refetch GitHub finale dei quattro file e 16 controlli testuali mirati su pulizia di snapshot e nota anche in caso di file illeggibile, gestione degli errori di pulizia, validazione di offset/ID/SHA, scarto di duplicati e sovrapposizioni, conservazione degli intervalli adiacenti, firma della cache Qt, versioni e allineamento dei documenti: **16/16 superati**. Il confronto Git tra snapshot sorgenti e HEAD conferma che i commit successivi hanno modificato soltanto i due documenti.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, fault-injection dedicata ai nuovi percorsi, test UI Qt o runtime Windows/LM Studio.

## Passaggio 139 — consolidamento della persistenza del Giardino (23-12-2026)

- `isola_giardino.py` 1.38.0: le istanze di `ArchivioGiardino` con la stessa radice risolta condividono un unico `threading.RLock` di modulo. Il lock protegge letture e scritture dei metodi dell'archivio; gli alias interni per attività, suggestioni e immagini puntano allo stesso lock. Le chiamate annidate restano possibili grazie alla rientranza. Radici diverse mantengono lock distinti. La garanzia è intra-processo, non inter-processo.
- `_cartella_racconto()` ignora e registra con warning i singoli metadati illeggibili e continua la ricerca; anche un errore di accesso a una cartella base viene registrato senza interrompere l'altra scansione.
- `salva_racconto()` è protetto dal lock condiviso, legge metadati e manoscritto prima della scrittura e ripristina il testo precedente se l'aggiornamento dei metadati fallisce. Accetta l'argomento opzionale `impronta_attesa` (SHA-256) per rifiutare una proposta basata su una versione superata; `leggi_racconto()` espone `impronta_manoscritto` per consentire al chiamante di passare il valore letto. I chiamanti precedenti restano compatibili, ma ottengono il controllo ottimistico solo se passano l'impronta.
- La docstring del registro chiarisce che `attivita_isola.jsonl` è una coda limitata alle ultime 500 operazioni, non uno storico append-only completo. Nessuna rotazione mensile introdotta.
- Non è stato introdotto un helper transazionale generico: i rollback specifici già presenti restano distinti.
- Commit sorgente corretto: `0b083f375a7882993d3190ecfe6217cc7b3f6e8d`. Blob `isola_giardino.py`: `2f16eec7a1fd7463807af1cc2359fcecf0043f0d`.
- Verifiche statiche GitHub: refetch del sorgente, controllo della versione, presenza del lock condiviso e dei decoratori sui metodi, gestione dei metadati corrotti, rollback, impronta opzionale e docstring del registro.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, test concorrenti reali, test di fault-injection, filesystem Windows o runtime dell'applicazione.
- Controllo aggiuntivo: il primo audit del decoratore aveva rilevato un'applicazione ricorsiva alla funzione interna; corretta nel commit `0b083f375a7882993d3190ecfe6217cc7b3f6e8d`. Il refetch successivo conferma che `_sincronizzato()` non decora la propria funzione interna `esegui()`. In particolare, il controllo ottimistico va collegato dai futuri chiamanti che dispongono dell'impronta letta.

## Passaggio 125 — filtri della sezione Suggestioni a pulsante (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.33, blob `21dfecf94ee27e227e8ca7f72a5f9f0d8f8cc2a9`: nella barra della sezione Suggestioni, i filtri Tutte, In coltivazione, In disparte e Concluse sono ora pulsanti cliccabili affiancati all'etichetta MOSTRA. Il pulsante selezionato è evidenziato in ambra; gli altri usano la palette ardesia.
- La selezione continua a usare gli stessi quattro valori e la stessa logica di filtraggio già esistente. Non cambia la lettura, l'ordinamento o la persistenza delle suggestioni; non viene modificato alcun dato dell'archivio.
- Commit sorgente: `0d9a43b169be109b1cb09e0a144b23999c1fd676`.

**Controlli effettuati:** refetch GitHub del sorgente e dei documenti; verifica testuale di versione, quattro pulsanti, selezione esclusiva, filtro iniziale TUTTE e collegamento al metodo di aggiornamento. Refetch finale e controlli di allineamento documentale completati.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/PySide6.

## Passaggio 124 — registrazione della creazione di suggestioni (23-12-2026)

- `isola_giardino.py` 1.36.1, blob `d252e825119781f7cbfe88575debda420b2b7b59`: aggiunta `CREAZIONE_SUGGESTIONE` all'insieme delle operazioni ammesse da `registra_attivita_isola()`. Il worker AFK può quindi registrare nel registro Attività la suggestione appena salvata, senza più generare il `ValueError` osservato nel log.
- Non cambia il salvataggio della suggestione, il flusso di creazione, l'instradamento del Pianificatore o la gestione dell'episodio AFK.

**Controlli effettuati:** refetch GitHub del sorgente; verificati versione 1.36.1 e presenza di `CREAZIONE_SUGGESTIONE` nell'insieme ammesso. Refetch finale dei documenti e controlli di allineamento da completare.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test del registro su filesystem reale, test UI o runtime Windows/LM Studio.

## Passaggio 123 — intento strutturato del Giardino AFK (23-12-2026)

- Snapshot sorgenti: commit `809bc94cb2d55fbd41e6ed8cf2fd653b8646454f`.
- `isola_pianificatore.py` 0.18.8, blob `72b8647301044a38a6c96e55704069f08b76bba8`: la risposta AFK include il campo `giardino_intento`, con valori `crea_suggestione` e `consulta`. Il prompt distingue la formulazione di una nuova idea da lettura, esplorazione, valutazione e rielaborazione dei materiali esistenti. La normalizzazione usa `consulta` come fallback e forza tale valore per attività non classificate come Giardino.
- `isola_customtkinter.pyw` 1.8.48, blob `a3a5b9bdf39a825f54eb9964e246e94b7323fb9d`: il worker riceve il campo e instrada la creazione soltanto quando `giardino_intento == "crea_suggestione"`. Rimosso il riconoscimento basato sulla presenza di parole nella frase o nell'attività. Il percorso `consulta`, compresa la valutazione e la rielaborazione già esistenti, resta invariato.
- Nessuna nuova chiamata LLM, nessun worker aggiuntivo e nessuna modifica al motore delle azioni, al Controllore, all'Archivio o al Motore Cognitivo.

**Controlli effettuati:** refetch GitHub dei due sorgenti aggiornati; controllo di intestazioni/versioni, schema JSON e campi obbligatori, prompt, normalizzazione, passaggio del campo al worker e rimozione dell'euristica testuale. Refetch finale dei documenti e confronto dei blob da completare dopo l'aggiornamento documentale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test LM Studio, test filesystem, test UI o runtime Windows.

## Passaggio 122 — creazione autonoma di nuove suggestioni nel Giardino AFK (23-12-2026)

- `isola_customtkinter.pyw` 1.8.47, blob `8a14e2fd9409d7b282ba5b9fbee2a1d1a61ba178`: il worker distingue una scelta AFK esplicitamente orientata a creare una nuova suggestione dalla normale consultazione di materiali esistenti. Usa attività e frase registrate nel TAB AZIONE per riconoscere l'intento; raccoglie quindi un dossier, elabora la proposta e la salva tramite `salva_proposta_narrativa()`. La scrittura, il registro Attività e lo snapshot del risultato sono protetti dal gate atomico del Controllore. Se dossier, proposta o servizi necessari mancano, pubblica uno stato di non disponibilità e non registra una creazione.
- `isola_cognitive_engine.py` 0.9.50, blob `466d28257f5063dffc7ed33b4abeac4be2dedaa6`: `prepara_materiali_narrativi()` supporta il fallback ampio per includere pensieri e intuizioni recenti anche quando il tema non trova corrispondenze letterali. I documenti Markdown restano selezionati per pertinenza effettiva. `elabora_suggestione_narrativa()` riceve `afk_giardino=True` e usa il gate narrativo AFK, obbligatoriamente accompagnato da `cancel_check`, senza applicare la soglia generale dei Pensieri.
- `isola_controllore.py` 1.8.13, blob `d9d4182c033a79f0f7615ddbf667d66895f0c717`: il report distingue una nuova suggestione creata e salvata dalla lettura di un materiale esistente. Se la creazione o la consultazione non è riuscita, non descrive il lavoro nel Giardino come completato e riporta il motivo registrato.
- `isola_finestra_qt_modificato.py` 1.8.32, blob `d9dcaad13cc4da6ba668a75bdcfcd301719634cc`: il pannello Attività mostra preparazione, salvataggio e indisponibilità della creazione della nuova suggestione.
- La creazione avviene soltanto quando la decisione di Isola indica esplicitamente una nuova suggestione; la consultazione ordinaria dei materiali esistenti resta invariata. Non viene avviato automaticamente un racconto.
- Snapshot codice: commit `afb23449d03ba512e8697d4371eff4a1c2af2e7d`.
- Refetch GitHub finale dei quattro sorgenti e dei due documenti: completato; 18/18 controlli testuali mirati superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 121 — gate temporale del Giardino AFK e diagnostica narrativa (23-12-2026)

- `isola_cognitive_engine.py` 0.9.49, blob `9a901cb4cb39f0f52d2aed27854fd2bad0a0afd2`: aggiunto un gate dedicato alle tre operazioni che costituiscono l'avvio narrativo AFK (valutazione della suggestione, ideazione del progetto e scrittura del passaggio). Il parametro `afk_giardino=True` consente di non applicare la soglia generale dei Pensieri, ma è accettato soltanto insieme a un `cancel_check` callable. Il controllo di annullamento viene eseguito prima e dopo la chiamata LLM e durante i retry della valutazione. Le normali chiamate cognitive mantengono il controllo `is_locked_by_webui()` e la soglia di 90 secondi resta invariata.
- Il Motore Cognitivo registra cause distinguibili per annullamento, blocco temporale, risposta LLM assente e dati narrativi incompleti. I log di ideazione riportano i campi obbligatori mancanti; quelli del passaggio riportano presenza e lunghezza del testo e dei campi accessori.
- `isola_customtkinter.pyw` 1.8.46, blob `2deeaa1ee733e074cbaa67c630210509bcda57df`: il worker AFK passa esplicitamente `afk_giardino=True` alla valutazione, all'ideazione e a entrambe le chiamate di scrittura. Se una fase non restituisce un risultato e l'episodio non è stato annullato, pubblica uno stato di non disponibilità nel pannello Attività e scrive un warning. Il ritorno di Emi continua a interrompere l'episodio tramite `annullata`; non viene allentato il gate atomico delle scritture archivistiche.
- Non sono stati modificati `SOGLIA_PENSIERO_S=90.0`, `ATTESA_RIPRESA_S=60.0`, l'attesa AFK di 30 secondi, il cooldown di 240 secondi, lo schema `strict=True` o i budget token. Schema e recupero delle risposte incomplete restano il passaggio successivo.
- Snapshot codice: commit `28063de4f850d8b6a350d9039e2c07e383e4c8b0`.
- Refetch GitHub finale e controlli testuali mirati da completare dopo l'aggiornamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 120 — margine del contesto AFK e testo narrativo multilinea (23-12-2026)

- `isola_conversazione.py` 0.5.42, blob `e32a5457a1f650571e57ffa84c99b79d6aae2f39`: il contesto operativo dei turni `solo_isola=True` con `origine=report_afk` passa da 6000 a 9000 caratteri. Il limite generico di 1600 resta invariato per ogni altro turno.
- `isola_controllore.py` 1.8.12, blob `4679edd41c5343d64c143ebf7279b8f7b0d88119`: `lavoro_narrativo` usa `_clip_testo_multilinea()` con il limite già previsto di 2000 caratteri, conservando i ritorni a capo come avviene per l'estratto del materiale consultato.
- Non cambiano i contenuti sorgente, la sequenza del report, i limiti degli altri campi o il comportamento AFK.
- Snapshot codice: commit `4d8eb863248e4e6b216089b1a6ff6f1c72c6b869`.
- Refetch GitHub finale dei quattro file modificati e controlli testuali mirati da completare dopo l'aggiornamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 119 — annullamento pulito e report narrativo completo (23-12-2026)

- `isola_customtkinter.pyw` 1.8.45, blob `ad84387d7a4dcb119a60c18bc61e67bc2e540f0a`: prima di creare il racconto da una suggestione, il worker ricontrolla l'annullamento. Se Emi rientra tra il controllo e l'operazione protetta, il RuntimeError viene riconosciuto come interruzione dell'episodio e non registrato come errore di avvio. Il risultato AFK viene aggiornato, sotto il gate del Controllore, dopo la creazione del progetto, il salvataggio dell'ideazione e il salvataggio del primo passaggio. Gli avanzamenti sono aggiunti solo dopo le rispettive operazioni riuscite.
- `isola_controllore.py` 1.8.11, blob `1138d9c020b4f902eae26bd19a51559b7eb1a702`: il report finale mantiene separati decisione del TAB AZIONE, materiale effettivamente letto e lavoro narrativo svolto dopo la lettura. Il prompt può riferire soltanto gli avanzamenti presenti nel risultato AFK: progetto creato, ideazione salvata e/o primo passaggio scritto.
- `isola_finestra_qt_modificato.py` 1.8.31, blob `b93addd4f20d5929653fb29a600e34f40a9fb27c`: aggiunti stati dedicati per `PRIMO_PASSAGGIO_SCRITTO` e `PRIMO_PASSAGGIO_NON_DISPONIBILE`, con fase, motivazione e punto di ripresa quando disponibili.
- `isola_cognitive_engine.py` 0.9.48, blob `39fe883ddf4f16fd611646799999b094a0d18b14`: rimossi dal prompt i quattro riferimenti al limite di 220 caratteri per intuizioni e desideri. Restano invariati i criteri di 18–30 parole e i controlli dei validatori del Passaggio 117.
- Non sono stati modificati `SINTESI_MAX_TOKEN=80` né lo schema JSON strict della valutazione delle suggestioni. Compatibilità con LM Studio/Gemma4 e comportamento delle seconde sintesi restano verifiche runtime da eseguire localmente.
- Snapshot codice: commit `36a31627784a2163d084f3261dd0ef0100c77091`.
- Refetch GitHub finale dei quattro sorgenti e dei due documenti; 17 controlli testuali mirati su 17 superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 118 — percorso AFK del Giardino e avvio narrativo nella stessa consultazione (23-12-2026)

- `isola_giardino.py` 1.36.0: aggiunto `contesto_iniziativa_afk()`, che fornisce al Pianificatore conteggi e titoli di suggestioni sviluppabili e racconti attivi, escludendo archivi e stati terminali. `consulta_materiale_testuale()` non pesca più dagli archivi; esclude suggestioni SVILUPPATE/IN_DISPARTE/CONCLUSE, racconti completati o in pausa e revisioni senza intervento pendente. Le sensazioni restano consultabili come ripiego solo quando non esistono materiali narrativi attivi. Le revisioni pendenti non monopolizzano più la prima posizione del sorteggio.
- `isola_pianificatore.py` 0.18.7: `decidi_afk()` riceve il riepilogo del Giardino in un campo separato dal contesto cognitivo. Il prompt chiarisce che lo Studio è una destinazione fisica e che un'attività di ideazione/scrittura svolta lì resta classificata come Giardino.
- `isola_customtkinter.pyw` 1.8.44: la shell passa il riepilogo dell'Archivio alla decisione AFK. Quando Isola sceglie SVILUPPA, il worker prosegue direttamente nel ramo del racconto creato, senza attendere una nuova estrazione casuale.
- `isola_customtkinter.pyw` 1.8.44: per i racconti in INNESCO/IDEAZIONE, dopo il salvataggio del dossier ideativo prepara e propone il primo passaggio nella stessa consultazione. Il manoscritto viene salvato tramite `applica_passaggio_racconto()`, che ricontrolla fase, identità e testo originale e conserva la versione precedente. Se l'ideazione o la scrittura non riescono, il progetto resta nella fase persistita e il pannello pubblica uno stato esplicito.
- `isola_cognitive_engine.py` 0.9.47: `valuta_suggestione_narrativa()` usa JSON Schema, temperatura 0.35 e budget 1000/1600 token. Ripete la richiesta soltanto quando `finish_reason` segnala troncamento; le risposte non valide per altre cause non generano retry ciechi. Il prompt non richiede più una spinta eccezionale per scegliere SVILUPPA, ma lascia la decisione a Isola.
- Limite noto: il primo passaggio viene salvato nella stessa consultazione, ma la rilettura critica e la riflessione autoriale completa restano un intervento successivo. Non vengono saltati i controlli di integrità dell'Archivio sul dossier e sul manoscritto.
- Snapshot codice: commit `c4893c41fcd0c646f4969dab14841aa01bdf8a30`.
- Blob verificati: Giardino `f44cae7ae2d285e275a787b62b23f8395a925c6b`; Pianificatore `fceafa9c5ef9e0dde9b88b87ec24c4a9fc67a893`; Motore Cognitivo `3a26579217e6ef8c9dbd0b64fa37bbb9357ba0f8`; Shell `2cf253f7e89a1ab53f444f42531b1ec7bad27585`.
- Refetch GitHub finale dei quattro sorgenti e dei due documenti; 19 controlli testuali mirati su 19 superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 117 — micro-tracce senza tetto rigido e stato dei retry desiderio (23-12-2026)

- `isola_cognitive_engine.py` 0.9.46: rimosso il limite rigido di 220 caratteri da `_is_micro_intuition()` e `_is_micro_desire()`. Restano il requisito di 18–30 parole, il controllo di significatività e il rifiuto delle frasi palesemente sospese. Nessuna riscrittura o migrazione dei record storici.
- `isola_controllore.py` 1.8.10: i tentativi della seconda sintesi sono associati all'impronta SHA-256 del testo sorgente. Un testo modificato riparte da zero, mentre i tentativi esauriti per il testo corrente non vengono accodati nuovamente a ogni refresh. Aggiunto `sintesi_fallita()` per esporre lo stato terminale alla UI. Il budget resta `SINTESI_MAX_TOKEN = 80`; non è stato aumentato senza evidenza di troncamenti frequenti.
- `isola_finestra_qt_modificato.py` 1.8.30: il tab Desideri distingue le sintesi ancora in elaborazione da quelle non riuscite dopo i tentativi disponibili. Il desiderio sorgente resta nell'archivio e non viene sostituito o cancellato dal fallimento della sintesi.
- Snapshot codice: commit `a5041607f5cf42eda707d1628081c80f3064b0e2`.
- Blob verificati: cognitive engine `b1ff29950f173a798eadb7fca4d3148ada070455`; controllore `12e1d7d713e4c08087c8d8c579d1a819373b7978`; UI Qt `6dd4a9003178730fe18e6233d6fddf54e77719cf`.
- Refetch GitHub e 9 controlli testuali mirati su 9 superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Va verificata localmente la resa di intuizioni/desideri oltre 220 caratteri e la visualizzazione del fallimento dopo tre sintesi troncate o non riuscite.

## Passaggio 116 — resilienza del report Giardino e fedeltà dell'estratto (23-12-2026)

- `isola_controllore.py` 1.8.9: il report Giardino non richiede più obbligatoriamente lo snapshot `report_afk_decisione`. Se la registrazione della decisione non è riuscita, usa i dati effettivi ancora presenti nell'episodio (obiettivo, frase, primo passo descrittivo del piano ed esito) come fallback; se mancano anche obiettivo e passi, registra un warning esplicito; non inventa una consultazione e include il materiale soltanto se `risultato_giardino.completata` è vero.
- Aggiunto `_clip_testo_multilinea()`, dedicato agli estratti: normalizza gli spazi all'interno di ciascuna riga ma conserva i ritorni a capo. Il clipping compatto generale resta invariato.
- Il prompt del report chiede esplicitamente di menzionare tipo, titolo e contenuto del materiale effettivamente letto, mantenendoli distinti dalla decisione iniziale.
- `isola_customtkinter.pyw` 1.8.43: il retry non dipende più dal successo di `registra_decisione_afk()`. Prima di pubblicare confronta l'ID dell'evento con quello dell'episodio ancora corrente; se non coincidono, non pubblica e registra un warning.
- I limiti delle intuizioni/desideri e il budget di 80 token della seconda sintesi restano invariati.
- Refetch GitHub e controlli statici testuali da completare dopo il commit documentale.
- Non eseguiti `py_compile`, test automatici, test GUI, test concorrenti o runtime Windows/LM Studio.

## Passaggio 115 — report Giardino completo, snapshot sincronizzato e frase AFK obbligatoria (23-12-2026)

- `isola_controllore.py` 1.8.8: la decisione AFK e il relativo snapshot vengono letti/scritti sotto `_mx_avanzamento`, condiviso con il tick Qt. Il report include nuovamente tipo, titolo ed estratto del materiale realmente letto, ma soltanto quando `risultato_giardino.completata` è vero. La consultazione è esplicitamente distinta dalla decisione del TAB AZIONE.
- Per gli episodi `attivita_tipo=giardino`, il report non viene accodato mentre il contesto Giardino è ancora aperto o prima che lo snapshot della decisione sia disponibile. Questo evita che la conclusione del passo Qt anticipi la fine del worker di consultazione.
- `isola_customtkinter.pyw` 1.8.42: dopo la conclusione della consultazione e la registrazione dello snapshot, riprova la consegna del report se l'episodio è già terminale. Se l'episodio termina più tardi, resta valido il normale percorso di pubblicazione.
- Il report di riposo non presume più che Emi sia presente o che Isola abbia scelto di restare con lui: riferisce la scelta effettiva di non avviare un'attività e riassume frase e motivazione registrate.
- `isola_pianificatore.py` 0.18.6: `frase`, già dichiarata tra le proprietà di `AFK_RESPONSE_SCHEMA`, è ora inclusa in `required`, insieme agli altri campi obbligatori.
- I limiti 18–30 parole / 220 caratteri di intuizioni e desideri e il budget di 80 token della seconda sintesi non sono stati modificati: restano scelte precedenti, fuori dal perimetro di questo passaggio.
- Snapshot sorgente Passaggio 115: commit `2fd030c7f824105e6a6a993a86f8fe43e9584b2e`; blob Controllore `0428798b3dede1a5205e405251faf01414d8a861`; blob Shell `5da20be0f2b318249e6cf104bb241475f249b3d6`; blob Pianificatore `cf05328c1961eb22737452749cc34d08fd5e55d6`.
- Refetch GitHub e controlli testuali mirati da completare dopo l'aggiornamento documentale. Nessun test Python, automatico, UI o runtime Windows/LM Studio eseguito.

## Passaggio 114 — report AFK come sintesi del TAB AZIONE (23-12-2026)

- `isola_controllore.py` 1.8.7: al momento della registrazione della decisione AFK, congela nell'episodio lo snapshot di decisione, attività, frase, motivazione e stato di avvio già mostrati nel TAB AZIONE. Il report usa questi dati come fonte primaria, evitando di ricostruire la scelta dai soli metadati dell'episodio o da una decisione AFK successiva.
- Il report in chat è una sintesi colloquiale in prima persona della scelta registrata. Aggiunge soltanto l'esito effettivo dell'episodio; non inserisce durata, orari o dettagli separati della consultazione del Giardino, né inventa motivazioni o sensazioni. Gli episodi storici senza snapshot mantengono un fallback sui metadati precedenti.
- La motivazione del report di riposo autonomo non viene più tagliata a 400 caratteri: il limite è allineato a 1200, come per la frase.
- `isola_conversazione.py` 0.5.41: per `solo_isola=True` e `origine=report_afk`, il contesto operativo ha un tetto dedicato di 6000 caratteri invece del limite generico di 1600. Gli altri turni non cambiano.
- Commit sorgente: `0a30a66de27ee81343dcb427182972733b9290d7`; blob Controllore `e6b85535dd52e0838e27bc46348c5658629f3238`; blob Conversazione `ae4a24dcb0bfc13085db015eb6937db0b0b3f39e`.
- Refetch GitHub e controlli testuali mirati da completare dopo l'aggiornamento documentale. Non eseguiti test Python, automatici, UI o runtime Windows/LM Studio.

## Passaggio 113 — allineamento intestazione del motore azioni (23-12-2026)

- `isola_azioni.py` 0.12.5: corrette le due dichiarazioni iniziali di versione, prima rimaste a 0.12.4 nonostante il codice contenesse già la modifica 0.12.5 per il tipo strutturato delle attività AFK.
- Nessuna modifica alla logica di `start_afk()`: la firma continua ad accettare `attivita_tipo` e l'episodio conserva `"giardino"` oppure `"generica"`.
- Commit sorgente: `e405bbee9a2eda63e94654aa867c48bc65832eb9`; blob aggiornato: `9926383f71e55dae65811d801a03a3fbfe04b64b`.
- Verificata la coerenza con `isola_customtkinter.pyw` 1.8.41, che passa `attivita_tipo`, e con `isola_controllore.py` 1.8.6, che inoltra la callback senza modificarne gli argomenti.
- Refetch GitHub del sorgente e dei documenti. Nessun test Python, automatico, UI o runtime Windows/LM Studio eseguito.

## Passaggio 112 — attività AFK obbligatoria nello schema strutturato (23-12-2026)

- `isola_pianificatore.py` 0.18.5, blob `7a534ede24c38b074f56d225542a285b6b31b017`: aggiunto `attivita` ai campi obbligatori di `AFK_RESPONSE_SCHEMA`. Il prompt già richiedeva il campo, ma lo schema strutturato lo lasciava facoltativo: Gemma poteva quindi restituire `azione=true` senza un'attività eseguibile.
- Il normalizzatore conserva la protezione esistente: se l'attività è vuota, l'avvio viene ancora bloccato e registrato come causa tecnica. Non viene inventata un'attività a partire dalla motivazione.
- Nessuna modifica al ciclo dei Pensieri: il codice già sospende i Pensieri quando l'episodio Giardino è operativo. Il mancato avvio impediva di raggiungere quella condizione.
- Snapshot del codice aggiornato: commit `00b4d73b6f62f81f61d377b16160ba908d94aada`.
- Refetch GitHub da eseguire dopo l'aggiornamento documentale. Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 111 — intuizioni più articolate e comprensibili (23-12-2026)

- `isola_cognitive_engine.py` 0.9.45, blob `3e8b1428da70979866155973ff6d3e4d75a9d58d`: il validatore `_is_micro_intuition()` ammette ora sintesi di 18-30 parole e massimo 220 caratteri.
- Lo schema JSON e le istruzioni dell'interprete chiedono una frase completa che chiarisca che cosa Isola ha colto, quale collegamento o relazione ha riconosciuto e quale significato assume per la comprensione, quando questi elementi emergono dal pensiero.
- Il prompt chiede di conservare dettagli e sfumature riconoscibili, senza riassumere l'intero pensiero, aggiungere spiegazioni non presenti o allungare artificialmente la frase.
- I DESIDERI restano invariati a 18-30 parole e massimo 220 caratteri. Lo stato interiore era già dimensionato a 220 caratteri nel Passaggio 110.
- Nessuna modifica alla UI, al ciclo di selezione o archiviazione, ai record storici, al numero di chiamate LLM o ai worker. Le intuizioni già salvate non vengono riscritte.
- Snapshot sorgente: commit `3785e916e44427cb4e4e0e1eba92f0cf1d525a5f`.
- Refetch GitHub finale dei tre file: blob verificati. Controlli testuali mirati: 9/9 superati.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La qualità delle nuove formulazioni va osservata nei prossimi cicli con Gemma4 locale.

## Passaggio 110 — desideri più articolati e meno telegrafici (23-12-2026)

- `isola_cognitive_engine.py` 0.9.44, blob `7e9534fe1b78ac3cb95a8f2d7451790a9d10dcab`: il validatore `_is_micro_desire()` ammette ora 18-30 parole e massimo 220 caratteri.
- Lo schema JSON e le istruzioni dell'interprete chiedono una frase completa in prima persona: deve chiarire che cosa Isola desidera e sviluppare il significato, il legame o il motivo soltanto quando emerge dal pensiero originale. Devono restare i particolari riconoscibili, senza aggiungere motivazioni o allungare artificialmente la frase.
- Il testo nello stato interiore non viene più tagliato a 140 caratteri: il limite è portato a 220, coerente con la nuova lunghezza massima.
- Le INTUIZIONI restano invariate a 7-14 parole e massimo 120 caratteri. Non vengono riscritte le tracce DESIDERIO già presenti; il nuovo formato si applica ai desideri generati dai cicli successivi.
- Nessuna nuova chiamata LLM, nessun worker e nessuna modifica alla UI.
- Snapshot sorgente: commit `3f71e5eada5656c4930525c22b2565e3c3d16af7`.
- Refetch GitHub finale dei tre file e 14 controlli testuali mirati su 14 superati; confermati prompt, limiti, stato interiore e allineamento documentale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La qualità delle nuove formulazioni va verificata osservando i prossimi desideri prodotti da Gemma4 locale.

## Passaggio 108 — sintesi dei desideri più chiare (23-12-2026)

- `isola_cognitive_engine.py` 0.9.43: la sintesi dei DESIDERI passa da 4-9 parole e 80 caratteri a 10-18 parole e 140 caratteri.
- Il prompt richiede una frase in prima persona che renda comprensibile cosa Isola desidera e, soltanto quando il pensiero lo esprime, perché. Vieta di aggiungere motivazioni o intenzioni non presenti nel pensiero e scoraggia slogan e frammenti telegrafici.
- Il validatore `_is_micro_desire()` applica i nuovi limiti. Il validatore delle INTUIZIONI resta invariato a 7-14 parole e 120 caratteri.
- Il tab Desideri continua a mostrare direttamente il testo persistito. Non vengono riscritte le tracce storiche e non sono aggiunti passaggi LLM o worker.
- Snapshot sorgente: commit `730ae0eaf86ef6a55a3df7f47b9644d2f990042f`; blob engine `713ee4ba20d9878254890b9e93d064717803e7a6`.
- Verificato tramite refetch GitHub e controlli testuali mirati. Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio. La qualità delle nuove formulazioni deve essere osservata con Gemma4 locale.

## Passaggio 107 — sintesi delle intuizioni più chiare (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.42, blob `316462201c35cbaa101f702cff553bf03d01647c`.
- Snapshot del codice: `cebf6f469e2b20adb43c2c6bbe99688b0fe611c1`.

**Comportamento:**
- La sola sintesi delle INTUIZIONI passa da 4-9 parole / 80 caratteri a 7-14 parole / 120 caratteri.
- Il prompt chiede una frase breve ma comprensibile, che espliciti che cosa Isola ha colto e il collegamento o significato riconosciuto, senza riassumere tutto il pensiero.
- Vengono scoraggiati slogan, etichette astratte e frammenti telegrafici.
- La validazione e la generazione dei DESIDERI restano invariate: 4-9 parole / 80 caratteri.
- Le intuizioni storiche già archiviate non vengono riscritte; la nuova formulazione vale per le nuove tracce e per quelle successivamente rigenerate dal normale ciclo cognitivo.

**Controlli effettuati:** refetch GitHub e controlli testuali mirati su versione, prompt e validatore; verificata la separazione dei limiti delle intuizioni da quelli dei desideri.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 106 — report colloquiale della scelta autonoma di riposo AFK (23-12-2026)

**Codice aggiornato:**
- `isola_customtkinter.pyw` 1.8.41, blob `c1ac61d377777377349b2ca85f4289310aff9da6`.
- `isola_controllore.py` 1.8.6, blob `acb70198c37ef4738b6422656bd1496211d1f036`.
- Snapshot del codice: `9d458c3ea41853b6e4819e0f532010e9651b8e59`.

**Comportamento:**
- Quando la decisione AFK è `tempo_libero`, Isola restituisce esplicitamente `azione=false`, la decisione è stata registrata correttamente, non esiste una causa tecnica, non è stato tentato un avvio e non è già attiva un'attività corporea, la scelta viene trattata come riposo autonomo.
- Il Controllore riutilizza la coda e la voce dei report AFK già esistenti. Il contesto del report contiene la frase e la motivazione già registrate e mostrate nel TAB AZIONE; non viene effettuata una seconda valutazione della decisione.
- Isola comunica in chat, in prima persona e con tono colloquiale, che per ora preferisce restare con Emi. Il messaggio non deve introdurre motivazioni, sensazioni o dettagli assenti dalla decisione originale.
- Se Emi sta scrivendo o la voce è occupata, il report resta nella coda esistente e viene ripreso dal normale dispatcher.
- Le attività condivise già in corso, gli avvii rifiutati, le risposte malformate e i blocchi tecnici/operativi non vengono classificati come riposo autonomo e non generano questo report.
- La scheda AFK può mostrare gli stati `report in attesa` e `report consegnato`, usando la stessa sincronizzazione già impiegata dagli altri resoconti.

**Controlli effettuati:** refetch GitHub finale dei due sorgenti e dei documenti; 12/12 controlli testuali mirati superati su gate, propagazione della decisione registrata, riuso della coda AFK, deduplicazione, aggiornamento dello stato, versioni, blob e snapshot.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento della voce e la qualità colloquiale del messaggio devono essere provati con Gemma4 locale.

## Passaggio 105 — separazione semantica di desideri e intuizioni (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.41, blob `614e154354cad2f5526e0338188947b44ff94311`.
- `isola_controllore.py` 1.8.5, blob `4dea20d23edbbb0d899d7b18a5909d1811071770`.
- `isola_finestra_qt_modificato.py` 1.8.28, blob `165fa0b667197ea261e5224ec7ee58b9218c67eb`.
- Snapshot del codice: `eebc64f3cee945d71780cfe343fcc87a22771c15`.

**Comportamento:**
- L'interprete semantico restituisce due booleani indipendenti: `ha_intuizione` e `ha_desiderio`. Entrambi possono essere veri nello stesso pensiero.
- Ogni dimensione ha una propria sintesi breve in prima persona (4-9 parole, massimo 80 caratteri); una sintesi non valida annulla soltanto la relativa traccia.
- Il Motore Cognitivo salva record distinti nello stesso JSONL storico, con `trace_type=INTUIZIONE` oppure `trace_type=DESIDERIO`. Il consolidamento confronta soltanto record dello stesso tipo.
- `category_free` non decide più da solo il tipo dei record nuovi. Il tipo esplicito prevale; i record storici senza `trace_type` mantengono il riconoscimento legacy basato su `category`/`category_free`.
- Il TAB Intuizioni e il TAB Desideri, il Controllore e le statistiche distinguono i due tipi. Il recupero della traccia interna usata come intuizione seleziona soltanto record INTUIZIONE; stato interiore e materiali narrativi mantengono entrambi con etichette corrette.
- Nessuna seconda chiamata LLM, nessun worker aggiuntivo e nessuna migrazione automatica dei record storici ambigui.

**Controlli effettuati:** refetch GitHub dei tre sorgenti e dei documenti; controlli testuali mirati su prompt, parsing, validazione, doppio salvataggio, separazione del consolidamento, compatibilità legacy, filtri UI/Controllore e versioni/blob.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test su JSONL reale, UI o runtime Windows/LM Studio. I record storici ambigui non vengono riclassificati automaticamente perché le sole etichette legacy non consentono di stabilire con certezza se fossero desideri o intuizioni.

## Passaggio 104 — correzione SyntaxError nel prompt di validazione racconto (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.40, blob `978de3e51e682c34614c56b11f620454f383646e`.
- Commit sorgente: `c1509393d56c46c98bd3d5d627fc08356a502f3f`.

**Correzione:**
- Chiusa correttamente la stringa Python che completa lo schema JSON del prompt in `valida_racconto`. La riga terminava con una virgoletta doppia senza la virgoletta singola di chiusura, causando `SyntaxError: unterminated string literal` durante l'importazione del modulo.
- Il testo del prompt, lo schema JSON richiesto e il comportamento della validazione restano invariati; la modifica è soltanto sintattica.

**Controlli effettuati:** refetch GitHub del sorgente prima della modifica; sostituzione mirata della riga; refetch successivo del sorgente e verifica della versione 0.9.40 e della chiusura della stringa. Documentazione riallineata al commit sorgente.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Dopo l'aggiornamento, l'avvio locale deve confermare che l'importazione prosegue oltre questo punto.

## Passaggio 103 — retention completa degli archivi JSONL evento (23-12-2026)

**Codice aggiornato:**
- `isola_giardino.py` 1.35.0, blob `d77168218e117b48b440715185074d3c4bc10219`.
- `isola_customtkinter.pyw` 1.8.40, blob `9940551d3129ed5cef6cec93bba3320c015e62b8`.
- `isola_conversazione.py` 0.5.40, blob `296d250013f6cfc7ae4d2d8cd43936a982214517`.
- Snapshot codice: `1938a77acd2cdec2634c60c5e05c7a70caaa888e`.

**Correzioni:**
- `attivita_isola.jsonl`: massimo 500 righe. La scrittura conserva la coda precedente e aggiunge il nuovo evento con sostituzione atomica; la lettura della coda procede a ritroso in blocchi, senza caricare l'intero storico in memoria. Il lock è condiviso fra le istanze di `ArchivioGiardino` nello stesso processo.
- `isola_posizione_log.jsonl` e `isola_rifiuti.jsonl`: massimo 500 righe ciascuno. L'helper legge soltanto la coda necessaria, poi sostituisce atomicamente il file; non usa più `read_text()` sull'intero archivio a ogni evento.
- `isola_tool_audit.jsonl`: resta attivo il limite di 5 MiB. Dopo ogni registrazione vengono mantenuti al massimo i cinque archivi ruotati più recenti; gli archivi più vecchi vengono eliminati sotto lo stesso lock che protegge la rotazione.
- Rimangono invariati i limiti già presenti: `isola_thoughts.jsonl` 100 record, `isola_intuizioni.jsonl` 50 e `isola_web_searches.jsonl` 100. `isola_actions.jsonl` e `isola_world_events.jsonl` restano legacy/non scritti.
- Le retention si applicano al successivo evento scritto: non viene eseguita una pulizia distruttiva immediata all'avvio.

**Controlli effettuati:** refetch GitHub dei tre sorgenti; controlli testuali mirati su versioni, limiti, lock, lettura della sola coda, rimozione della vecchia riscrittura integrale, rotazione e regex dei nomi archivio. Documentazione aggiornata con blob e snapshot correnti.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti su filesystem, prova di rotazione con archivi reali, UI o runtime Windows/LM Studio.

## Passaggio 102 — retention degli archivi evento (23-12-2026)

**Codice aggiornato:**
- `isola_customtkinter.pyw` 1.8.39, blob `cf6c0a5401d142c5ba97e678506526113451ef81`.
- Commit sorgente: `d94cd2d63751c2cdeb3bbaa76cd386a12775a1f0`.

**Correzioni:**
- Introdotto il limite condiviso `LIMITE_RIGHE_ARCHIVI_EVENTI = 500`.
- `isola_posizione_log.jsonl` conserva al massimo le ultime 500 righe. La retention viene applicata quando cambia la firma dell'audit, non a ogni tick.
- `isola_rifiuti.jsonl` usa lo stesso percorso di scrittura limitata e conserva al massimo le ultime 500 righe.
- Il read-modify-write dei due archivi è serializzato da un lock del CicloPonte; la sostituzione avviene tramite file temporaneo.
- Le righe storiche sono conservate come testo, senza reinterpretare o riscrivere i record JSON preesistenti. Gli errori di I/O vengono registrati e non devono causare la sostituzione volontaria dello storico con un archivio vuoto.

**Controlli effettuati:** refetch GitHub dei sorgenti prima della modifica; sostituzioni vincolate a occorrenze univoche; pubblicazione del sorgente e aggiornamento della tabella versioni/blob.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti, test su archivi JSONL reali, UI o runtime Windows/LM Studio. La retention effettiva va verificata sul runtime dopo l'aggiornamento.

## Passaggio 101 — selezione delle micro-intuizioni (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.39, blob `fa01c9cd6cdf68615e1c10d44c499c1ec105306a`.
- Commit sorgente finale: `7bb8e2b5b3169ebba14ef3314e330bdab21e7b9c`.

**Correzioni:**
- L'interprete semantico deve restituire `ha_intuizione` come booleano. `false` è un esito valido per pensieri descrittivi, sensoriali, cronachistici o privi di un collegamento/dubbio significativo; in quel caso spinta e sintesi non vengono salvate.
- Una nuova scheda richiede `ha_intuizione is True` e una micro-sintesi valida: 4-9 parole, massimo 80 caratteri. Le frasi fuori limite vengono rifiutate, non tagliate.
- Il prompt chiede un lampo autonomo (domanda, dubbio, ipotesi o collegamento non ovvio), non un riassunto del pensiero.
- All'avvio `_migrate_legacy_intuitions()` archivia in stato `ARCHIVED` le vecchie schede attive oltre 80 caratteri o 9 parole. Conserva integralmente `intuition_desire`, assegna `archived_at` e `archive_reason=legacy_long_intuition`; non elimina né riscrive il testo. La migrazione è idempotente: le schede già archiviate non vengono modificate.
- La UI Qt non è stata modificata: le vecchie voci restano consultabili nel gruppo Archiviate, normalmente chiuso. Il motore già esclude i record ARCHIVED dalla selezione delle intuizioni attive.

**Controlli effettuati:** refetch del sorgente prima e dopo le modifiche; verifica mirata di versione, schema booleano, gate di archiviazione, limiti 4-9 parole/80 caratteri, assenza del troncamento e migrazione conservativa. Le espressioni regolari per il conteggio parole sono state ricontrollate dopo la prima pubblicazione. Il prompt produce ora uno schema JSON valido anche con i campi opzionali: separatori e virgole sono condizionati ai contesti Giardino, Racconto e Traccia, senza virgola finale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test di migrazione su un archivio reale, test UI o runtime Windows/LM Studio. La qualità della selezione semantica deve essere osservata con Gemma4 locale; la migrazione va verificata sul JSONL effettivo prima di considerarla confermata sul runtime.

## Passaggio 100 — robustezza JSON, budget token e archivi (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.38, blob `18a4b5480a780b946ee42ed5e7733a7fcedb26c5`.
- Commit sorgente finale: `8c72724415262d7716f57de04b5524abc6ec0791`.

**Correzioni:**
- Aumentati i budget di generazione: rielaborazione suggestione 600 → 2000 token; scrittura passaggio 600 → 2200; revisione integrale 5000 → 8000.
- La validazione finale dichiara uno schema JSON esplicito, accetta anche `controlli` come oggetto equivalente, normalizza gli accenti prima del controllo delle sei voci.
- Validazione finale: il manoscritto resta integrale; oltre 40000 caratteri la richiesta si ferma con diagnostica, senza certificare un estratto. Dossier, diario e note hanno limiti espliciti.
- Confronto delle revisioni: le due versioni sono mantenute integrali, ma se superano il budget prudenziale complessivo la richiesta viene sospesa invece di inviare contenuti parziali.
- I tre metodi di aggiornamento intuizioni acquisiscono `LOCK_INTUIZIONI` anche quando ricevono `records=None`; la memoria interna legge sotto lo stesso lock e ignora anche `archived_at`.
- Il log web usa un lock dedicato e lettura strict: un errore I/O non viene trasformato in archivio vuoto da sovrascrivere.
- Corretti confronto ID troncato nella coda Giardino, fallback della categoria vuota, race sullo stat dei documenti, doppio `@staticmethod` e formattazione dei blocchi opzionali del prompt semantico.
- La dipendenza di `IsolaCognitiveEngine` dai metodi di `Cognizione` è intenzionale: il runtime istanzia la sottoclasse `Cognizione`; non è stata introdotta una seconda implementazione autonoma.

**Controlli effettuati:** refetch del sorgente prima della modifica; sostituzioni vincolate a occorrenze univoche o al metodo interessato; controlli testuali interni su versione, budget, lock, schema e helper. Da completare il refetch finale di tutti i file e i controlli statici Python.

**Correzione dopo il primo refetch:** il JSON base dell'interprete non chiude più l'oggetto prima dei campi opzionali Giardino/Racconto/Traccia; la chiusura viene richiesta una sola volta alla fine del prompt. Blob finale del sorgente: `7428efc3ebd5f8aeb00b42c73a82905c9aa907cc`.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti reali, test filesystem, GUI o runtime Windows/LM Studio. I nuovi budget e la resa JSON devono essere verificati con Gemma4 locale.

## Passaggio 96 — sintesi stabile delle intuizioni

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.36, blob `2074a3b427628707bf1aa73cb25129446a51469a`.
- `isola_finestra_qt_modificato.py` 1.8.26, blob `5733595537243922d804034474ea864e71853f82`.
- Snapshot sorgenti: `ae17757755677327ab7062357b8ea973c25d7103`.

**Correzioni:**
- Il prompt dell'interprete richiede una sola frase breve in prima persona, fedele al nucleo dell'intuizione e con limite di 180 caratteri.
- La sintesi viene normalizzata e limitata nel Motore Cognitivo su confine di parola, con ellissi quando serve. Anche il fallback dal pensiero grezzo rispetta lo stesso limite.
- Il consolidamento aggiorna rinforzi, tema ed emozione senza sovrascrivere una formulazione già presente nella scheda; la formulazione viene inizializzata soltanto se mancante.
- Il TAB Intuizioni mostra direttamente `intuition_desire`: rimossi la seconda sintesi Qt, il taglio basato sulla punteggiatura e la cache dedicata.

**Controlli effettuati:** refetch GitHub dei due sorgenti e verifica mirata di versioni, prompt, limite, preservazione del testo consolidato, rimozione del sintetizzatore Qt e aggiornamento della tabella documentale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento effettivo della formulazione in prima persona va verificato con il modello locale.



## Passaggio 87 — note di Emi, lock del confronto e stati UI

**Codice aggiornato:**
- `isola_giardino.py` 1.24.0, blob `c589cad25043bace464a63696dde9e60cd6f27dc`.
- `isola_finestra_qt_modificato.py` 1.8.22, blob `19ea643a8473ae26a190259d40dd61182994a098`.
- Snapshot sorgenti codice: `221b370619f07a53311e66c034e401a6e0a367b9`.

**Correzioni e controlli statici:**
- `VALUTAZIONE_NOTA_EMI` è ammessa dal registro delle attività. Il percorso AFK può quindi registrare l'esito della valutazione dopo il salvataggio dei metadati senza sollevare il precedente `ValueError`.
- `concludi_confronto_note_emi()` protegge con `_lock_suggestioni` l'intera sequenza di lettura, aggiornamento delle note, diario, metadati e rollback in caso di errore.
- La UI Qt distingue attesa del confronto, valutazione in corso, valutazione salvata e valutazione non disponibile. Espone decisione e motivazione quando presenti.
- Riallineata anche la costante `VERSIONE` di `isola_giardino.py` alla versione documentata.

**Controlli statici:** 14/14 asserzioni mirate positive dopo refetch finale: versioni e blob, ammissione dell'operazione, lock esteso all'intero metodo, rollback incluso nella sezione critica, quattro stati UI e allineamento documentale.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti reali, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 86 — gate atomico tra il ritorno di Emi e le operazioni del Giardino

**Codice aggiornato:**
- `isola_controllore.py` 1.8.3, blob `a369a1e9de0a9a8ff74a95d05bd8141544e6a21f`.
- `isola_giardino.py` 1.23.0, blob `79ebd1127a524263e736169bcd208167a0fd7771`.
- `isola_customtkinter.pyw` 1.8.32, blob `01f75ba2c68d54d2ced7a58b0616e64283366db8`.
- Snapshot sorgenti: `536e39c49ff95ad091d3e943f921018f66ff35bc`.

**Correzioni e controlli statici:**
- `segnala_attivita_chat()` e le scritture AFK condividono `_mx_commit_giardino`. L'ordine di acquisizione è deterministico e il lock copre soltanto la singola funzione di persistenza, non letture o generazioni.
- Il gate verifica ID, requester, tipo attività, presenza nel Giardino e stato chat. COMPLETATO resta ammesso per l'episodio fisico; ANNULLATO e ID sostituiti vengono rifiutati.
- Le 25 invocazioni di mutazione/registro nel worker AFK sono passate attraverso l'API del Controllore. La registrazione della lettura in `consulta_materiale_testuale()` usa `write_guard`.
- La pubblicazione del risultato e la consegna al Motore Cognitivo sono protette dallo stesso gate: non vengono accodate dopo l'acquisizione del messaggio di Emi.
- La scrittura già autorizzata termina prima che il messaggio venga acquisito; le successive non iniziano. Il worker rilascia comunque il contesto nel `finally`, così i Pensieri riprendono soltanto dopo l'uscita effettiva.

**Controlli statici:** 25/25 asserzioni mirate positive dopo refetch finale: versioni e blob, lock condiviso, ordine di acquisizione, validazione episodio, trattamento di COMPLETATO/ANNULLATO, copertura delle mutazioni, registro lettura, consegna cognitiva, lock assente durante generazione e rilascio nel finally.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti reali, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 84 — separazione della consultazione AFK dal passo fisico

**Codice aggiornato:**
- `isola_customtkinter.pyw` 1.8.31, blob `e538a8a444683eb09845986a63bd168d27b4d930`.
- `isola_finestra_qt_modificato.py` 1.8.21, blob `b3335a4790fabbf9e98013d593822d921611a4b9`.
- `isola_controllore.py` resta 1.8.2: riuso delle API `entra_giardino()`, `esci_giardino()` e del gate `giardino_operativo`.
- Snapshot sorgenti: `956fb8065a1582951b10a4e345ea04823e6af7c6`.

**Correzioni e controlli statici:**
- La consultazione AFK dichiara la presenza operativa nel Giardino all'avvio e la rilascia nel `finally`, anche su ritorno anticipato o eccezione.
- Lo stato COMPLETATO dell'episodio fisico non viene più scambiato per annullamento del worker documentale. ID diverso o stato ANNULLATO interrompono ancora il worker.
- Pubblicazione degli stati consentita sullo stesso episodio anche dopo il completamento fisico, senza scrivere su un episodio sostituito.
- Il gate dei Pensieri resta attivo attraverso la presenza esplicita quando il timer Qt termina prima del worker; se il worker termina prima, resta attivo l'episodio AFK non terminale.
- La UI mantiene la scheda della consultazione visibile dopo il completamento fisico e la rimuove quando termina anche il contesto operativo.
- Nessuna modifica a durata, piano o logica del motore Azioni.

**Controlli statici:** 14/14 asserzioni mirate positive dopo refetch finale: versioni, ingresso/uscita dal contesto nel finally, semantica degli stati COMPLETATO/ANNULLATO, identità episodio, interruzione al ritorno di Emi, pubblicazione degli stati dopo il completamento fisico, gate Pensieri, visibilità UI e allineamento documentale.


**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 83 — interruzione coerente delle consultazioni AFK del Giardino

**Codice aggiornato:**
- `isola_controllore.py` 1.8.2, blob `4f04d1e1464bc60c58e52b6cd8135c3f4103ddff`.
- `isola_customtkinter.pyw` 1.8.30, blob `63fc2ce11ae5d4683292c135f7bf66fc42193ba7`.
- `isola_finestra_qt_modificato.py` 1.8.20, blob `cf0816f33ed9a71477dad400b54113c38a28bafd`.
- Snapshot sorgenti: `afcb05402cceb16c8f4729e7d2e43dfd0f16441a`.

**Correzioni e controlli statici:**
- L'annullamento controlla sotto il lock di avanzamento che episodio, richiedente e tipo siano quelli attesi; gli episodi terminali o sostituiti restano intatti.
- Il ritorno di Emi durante il lavoro AFK Giardino chiude l'episodio con stato ANNULLATO, azzera la sospensione e salva il resoconto fuori dal lock.
- AFK OFF non annulla un'iniziativa già avviata; blocca soltanto quelle future.
- L'assenza di materiale leggibile e gli errori hanno stati UI distinti; il messaggio di errore conserva tipo e titolo reali del materiale.
- Il controllo statico finale comprende versioni, presenza del metodo di annullamento, guardie ID/tipo/stato, uso del lock, reset dei latch, persistenza del resoconto, semantica AFK OFF, stato senza materiale, classificazione corretta degli errori, visualizzazione Qt e coerenza dei documenti.

**Controlli statici:** 16/16 asserzioni mirate positive dopo refetch finale dei tre sorgenti: versioni, guardie dell'episodio, lock, annullamento, reset della sospensione, persistenza del resoconto, semantica AFK OFF, stati consultazione e visualizzazione Qt. Refetch dei documenti e blob coerenti con lo snapshot codice.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 82 — arresto sicuro del contesto Giardino

- `isola_controllore.py` 1.8.1 sincronizza `entra_giardino()` con il lock dell'attività: una nuova presenza non può essere aperta dopo l'inizio della chiusura.
- `imposta_pensieri_abilitati(True)` non riabilita il flusso quando `_chiuso` è impostato; un secondo controllo copre la race tra verifica e riattivazione.
- `chiudi()` conserva il contesto Giardino se uno o più worker risultano ancora vivi e restituisce False, mantenendo i Pensieri disabilitati. Solo dopo la conferma che tutti i worker registrati sono terminati azzera attività e presenza Giardino sotto lo stesso lock.
- La pulizia è idempotente: chiamate successive a `chiudi()` trovano il contesto già rilasciato. Non modifica file narrativi, manoscritti o diario.
- Il contratto resta valido per i worker futuri solo se questi vengono registrati nel Controllore tramite il sistema condiviso di avvio worker. Non è stato introdotto in questo passaggio un worker narrativo autonomo.

**Controlli statici:** 9/9 verifiche finali positive dopo refetch di codice e documenti: versione, lock ingresso, doppio controllo di riattivazione Pensieri, conservazione del contesto con worker vivi, pulizia solo dopo arresto completo, aggiornamento di entrambe le documentazioni e dichiarazione esplicita dei test non eseguiti.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 81 — allineamento versione e audit del ciclo Giardino

**Codice aggiornato:**
- `isola_giardino.py` 1.22.0: la costante pubblica `VERSIONE` è ora allineata all'intestazione del modulo. Nessuna modifica alla logica dell'archivio.
- Snapshot sorgenti: `469384f642a706b39c683d077187fd067bfd3931`.

**Audit statico del ciclo autoriale e della presenza nel Giardino:**
- `aggiorna_fase_racconto()` accetta soltanto le fasi dichiarate; impedisce transizioni dirette mentre il racconto è in PAUSA e richiede una motivazione per riaprire un racconto COMPLETATO.
- `metti_racconto_in_pausa()` rifiuta racconti già in pausa o completati e conserva fase precedente e punto di ripresa. `riprendi_racconto()` opera solo da PAUSA, ripristina una fase valida e registra la ripresa nel diario.
- Le API di applicazione di ideazione, passaggi, riflessioni, valutazioni e revisioni verificano contesto in sola lettura, identità del racconto e contenuto atteso; le operazioni di modifica controllate usano il lock dell'archivio e, dove previsto, impronte SHA-256 e snapshot.
- Il Controllore mantiene la presenza logica nel Giardino durante IN_CORSO e IN_PAUSA. `concludi_attivita_giardino()` marca l'attività come COMPLETATA e rilascia il contesto; `esci_giardino()` rilascia anche lo stato osservabile.
- Il ciclo Pensieri consulta il gate `_nel_giardino_operativo()`: durante il Giardino interrompe la generazione e `svuota_pensieri()` non consuma la coda già pronta. All'uscita i pensieri accodati tornano disponibili.
- Il contratto del Controllore per un worker narrativo autonomo è presente; il worker narrativo autonomo separato non è ancora implementato. Non va confuso con il ciclo AFK di consultazione già esistente.

**Controlli statici:** verificati dopo refetch dei sorgenti e dei documenti: versione dichiarata/costante, guardie di fase, persistenza della pausa/ripresa, controlli di identità e impronte, lock, rilascio del contesto, gate dei Pensieri e riferimenti documentali.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio. La qualità delle generazioni e la corretta esperienza visiva restano da collaudare sul PC.

## Passaggio 80 — correzioni bloccanti e coerenza del ciclo autoriale

**Codice aggiornato su `main`:**
- `isola_giardino.py` 1.22.0, blob `eedb9b11f7dbf297216c99d0b344a5783064e3a8`.
- `isola_cognitive_engine.py` 0.9.31, blob `a3191018e1acf13422c8b442bf60f2b34a821125`.
- `isola_finestra_qt_modificato.py` 1.8.19, blob `401b45726fa6a5bb0c1db8a71205f94e698d63e6`.
- Snapshot sorgenti: `d5d7d8800ce80275980f43d737746802c692c5fc`.

**Correzioni:** accesso sicuro alla riflessione precedente; dossier di ideazione incluso nel prompt di scrittura; lock condiviso sulle due API che modificano il registro delle note; creazione di `innesco.md` per i racconti creati manualmente; suggerimento di pausa Qt letto dai metadati realmente persistiti.

**Nota sul flusso delle note:** la semplice ricezione di una nota non sblocca la scrittura. Il Passaggio 79 è già presente su `main`: AFK valuta la nota e applica una delle tre decisioni autoriali prima di ideazione/scrittura.

**Audit storico Passaggio 78:** verificato sul commit `98b128a511a9f5bf5c7af1a08006eeddae1e2a7a`. Blob corretto di `isola_cognitive_engine.py`: `e36619192799363ba20931bf098b8c930ff3f216`. Blob di `isola_giardino.py` confermato: `25a72cf2fde9ba7a6f3ac37a7bc4fec22cd87649`.

**Controlli statici:** 14/14 verifiche mirate positive dopo refetch finale: versioni e blob, guardia sul dizionario della riflessione, rimozione dell'accesso errato `.get()` su stringa, dossier di ideazione nel prompt, lock delle due API, creazione di `innesco.md`, chiave Qt coerente con i metadati, snapshot e audit storico del Passaggio 78.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 79 — integrazione AFK e Qt delle note di Emi

**Codice:**
- `isola_giardino.py` 1.21.0, blob `2c3fed80ca7f14069914a97aa4d4572fab36f684`.
- `isola_cognitive_engine.py` 0.9.30, blob `f4983c42cf1107bcbc4a52382a0ba8a1439a6c68`.
- `isola_customtkinter.pyw` 1.8.29, blob `b2b742605045f8947426b348950b63d969eeba49`.
- `isola_finestra_qt_modificato.py` 1.8.18, blob `8f6d4a4b75d1e5ad17dc36cb1be218b7c76c0084`.
- Snapshot sorgenti: `e158c80f2cde3ac348bceeff27eb9105e87a1eb2`.

**Controlli statici:** 19/19 verifiche mirate positive dopo refetch: versioni e hash, transizioni per le tre decisioni, valutazione AFK prima della scrittura, una nota per episodio, stop in caso di valutazione assente, blocco per confronto aperto, filtro delle note accolte nel prompt di scrittura, visualizzazione Qt di stato e motivazione, conferma esplicita del confronto.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 78 — registro e valutazione autoriale delle note di Emi

**Codice:**
- `isola_giardino.py` 1.20.0, blob `25a72cf2fde9ba7a6f3ac37a7bc4fec22cd87649`.
- `isola_cognitive_engine.py` 0.9.29, blob `e36619192799363ba20931bf098b8c930ff3f216`.
- Snapshot sorgenti: `98b128a511a9f5bf5c7af1a08006eeddae1e2a7a`.

**Controlli statici:** 13/13 asserzioni mirate positive dopo refetch: versioni, ID nota, stato pendente, assenza di accoglimento automatico, filtro pendenti, decisioni ammesse, idempotenza, motivazione, impronta SHA-256 e proposta cognitiva non applicata.

**Nota di sequenza:** il collegamento al ciclo AFK e la visualizzazione Qt sono stati completati nel Passaggio 79. Le note preesistenti non vengono retroattivamente ricostruite nel registro.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 77 — controlli Qt di pausa e ripresa del racconto

**Codice aggiornato su `main`:**
- `isola_finestra_qt_modificato.py` 1.8.17, blob `d189fba63099807d6ba8fc754c611ebcf25b16a4`.
- Snapshot sorgenti: `86965e536afe135abd0bd4acc47db599ec1fad25`.

- Il TAB Giardino mostra lo stato persistito e i pulsanti per mettere in pausa o riprendere il racconto. Le abilitazioni rispettano le fasi: pausa esclusa per PAUSA e COMPLETATO; ripresa ammessa solo in PAUSA.
- La pausa richiede un punto di ripresa e usa l'API dell'archivio. La ripresa ripristina la fase e comunica il punto salvato.
- La ripresa non lancia direttamente scrittura, LLM o worker. Il manoscritto resta in sola lettura; note e diario continuano a essere gestiti dalle API esistenti.
- La lettura del manoscritto e l'invio delle note di Emi erano già presenti e restano invariati.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio.

## Passaggio 76 — normalizzazione apostrofo nelle destinazioni AFK

**Codice aggiornato su `main`:**
- `isola_pianificatore.py` 0.18.2, blob `c44bbe7ddeb581b49b55d0649f5085b21aecf73f`.
- Snapshot sorgenti: `f58793efe76ec059a9518c0a9d4da80312a4f472`.

- Corretto il nome stanza nel prompt AFK: `giardino d'inverno`, con apostrofo ASCII canonico.
- `sanitize_afk()` normalizza `’` e `‘` in `'` prima del confronto con `AFK_ALLOWED_ROOMS`. La whitelist resta invariata.
- La correzione interessa il solo campo strutturato `luogo`; non altera la frase o gli altri campi della decisione.

**Controlli statici:** verificati versione e costante `PLANNER_VERSION`, grafia canonica del prompt, ordine della normalizzazione prima della whitelist e assenza della variante tipografica nella destinazione del prompt.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio. Non è stato eseguito un test runtime con una risposta AFK reale.

## Passaggio 75 — ciclo autoriale continuativo

**Codice aggiornato su `main`:**
- `isola_cognitive_engine.py` 0.9.28, blob `f8c801aec7a98efa288a87ef95814057e1d00c28`: riflessione autoriale dopo la rilettura e scelta vincolata del prossimo intervento.
- `isola_giardino.py` 1.19.0, blob `4d602cc183420e1d69d2c7f1528723403ad650b6`: verifica SHA-256 e salvataggio della riflessione nel diario e nei metadati; una nota di Emi sblocca la scelta di approfondimento e la ripresa azzera la pausa autoriale.
- `isola_customtkinter.pyw` 1.8.28, blob `880b7f8fce9bde9cbf2241704b0844d80179389b`: collegamento al ciclo AFK dopo la rilettura critica; applica e rispetta la pausa scelta e attende il contributo di Emi quando richiesto.
- `isola_finestra_qt_modificato.py` 1.8.16, blob `dda22274183aafd5ab790d42c5ceed0ca372c0a9`: stati visibili della riflessione, pausa autoriale, attesa di Emi e prossimo intervento.
- Snapshot sorgenti: `3d2651b6bc991e3d21dd9e327ee898c36e832105`.

**Controlli statici:** 38/38 asserzioni mirate positive dopo refetch dei quattro sorgenti e dei documenti: versioni, contratto della riflessione, vincoli sulla prossima azione, impronta, persistenza, applicazione della pausa, attesa e sblocco dopo una nota di Emi, integrazione AFK e stati Qt.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio.

## Passaggio 74 — ideazione del progetto narrativo

**Codice aggiornato su `main`:**
- `isola_cognitive_engine.py` 0.9.27: proposta strutturata di ideazione, non salvata dal motore.
- `isola_giardino.py` 1.18.0: validazione di fase e impronta dell'innesco, salvataggio del dossier e transizione a BOZZETTO.
- `isola_customtkinter.pyw` 1.8.27: integrazione nel ciclo AFK per progetti INNESCO/IDEAZIONE.
- `isola_finestra_qt_modificato.py` 1.8.15: stati visibili di ideazione.
- Snapshot del codice: `6d90875545910a7dee5043358754d247e0650b6b`. Blob SHA riportati nella tabella iniziale.

**Controlli statici:** 30/30 asserzioni mirate positive dopo refetch dei quattro sorgenti e dei documenti: versioni, fasi ammesse, dossier, impronte, idempotenza, rollback, ciclo AFK, registro e stati Qt.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio. Il comportamento effettivo del modello e il salvataggio su disco vanno provati sul PC.

## Correzioni di audit del Passaggio 73 — dossier e registro

**Codice aggiornato su `main`:**
- `isola_giardino.py` 1.17.0, blob `42b2cd67028c63742a1bb9d1960f5f4d0fbdcba4`.
- `isola_cognitive_engine.py` 0.9.26, blob `f0a691df68fb366993bfa4ca3c75e5ead70202c3`.
- `isola_finestra_qt_modificato.py` 1.8.14, blob `7b62c5b250f17369337d493e7a526d7656eb6628`.
- `isola_pianificatore.py` 0.18.1, blob `878254f9d37af981c5b4667f5e909535019bef93`.
- Snapshot del codice: `39908cefd3c5ae421540ff227bd15d52769a64b8`.

**Correzioni applicate:** whitelist `REVISIONE_RACCONTO`; lettura e propagazione del dossier `innesco.md`; newline effettivi nel prompt `story_context`; intestazione della revisione verificata per uguaglianza esatta; provenienza `giardino` ammessa in Qt; apostrofo normalizzato nel prompt del pianificatore.

**Timer:** il polling Qt resta a 150 ms in assenza di un valore alternativo esplicitamente definito. Il ritardo di 350 ms del worker è separato e invariato.

**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.

## Passaggio 73 — dalla suggestione al progetto narrativo

**Codice su `main`:**
- `isola_cognitive_engine.py` 0.9.25, blob `5768c757961f8e8537517442e0a216de9430fb23`.
- `isola_giardino.py` 1.16.0, blob `7e8d9a62965c67ee8c0dea32cf5cacded30ffca2`.
- `isola_customtkinter.pyw` 1.8.26, blob `5501061f714ab6c83f93e2a7ffe1ce2cdd87fc22`.
- `isola_finestra_qt_modificato.py` 1.8.13, blob `80b84eb720fb4c12cd9806d66fbb27b3fa7a8a1b`.
- Snapshot del codice: `bfe283da7b0cdaa89b2f07ca63018f62da04c091`.

**Controlli statici:** 17/17 asserzioni mirate positive dopo refetch: contratto cognitivo della decisione `sviluppa`, validazione nell'archivio, verifica della suggestione non modificata, idempotenza del collegamento, creazione del progetto `INNESCO`, file `innesco.md`, collegamento tra identificativi, registro dell'operazione, ciclo AFK e stati Qt.

**Comportamento:** la decisione `sviluppa` è distinta da `mantieni`, `rielabora` e `metti_in_disparte`. Quando Isola la sceglie, viene creato un progetto separato, ancora privo di capitoli. La suggestione di origine resta conservata e passa allo stato `SVILUPPATA`. Nessun nuovo motore, worker o canale LLM.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 72 — rilettura comparativa della revisione autoriale

**Codice su `main`:**
- `isola_cognitive_engine.py` 0.9.24, blob `0d4111f633d3bac16e1d9cf7cc2cb20a1a198b13`.
- `isola_giardino.py` 1.15.0, blob `7737330b3921e276f8053f11f19a3f670c188c93`.
- `isola_customtkinter.pyw` 1.8.25, blob `8a399a4ba4f9df97ad41b68d50e9039c4f976c87`.
- `isola_finestra_qt_modificato.py` 1.8.12, blob `87dfa60a9f970acf2329b9b493900066e9b775a8`.
- Commit codice: `eb22a29a6f63fec49a5c64790cb2d5b5e991ba04`.

**Controlli statici:** 15/15 verifiche mirate positive dopo refetch: metodo cognitivo, schema decisionale, lettura snapshot, controlli SHA-256 su testo/versione/critica, persistenza idempotente dell'esito, consumo del flag pendente, priorità nel Giardino, integrazione AFK, registrazione attività, stati Qt e versioni.

**Comportamento:** l'esito `valida` conferma che la revisione ha affrontato le criticità, ma non chiude il racconto. L'esito `richiede_ulteriore_revisione` registra i problemi rimasti e consuma il flag automatico: nessuna nuova riscrittura parte da sola. Entrambi restano in fase REVISIONE in attesa del distinto passaggio di validazione o di una decisione successiva.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 71 — revisione autoriale del manoscritto

**Codice integrato su `main` tramite PR #12:**
- `isola_cognitive_engine.py` 0.9.23, blob `9a8ff27db194ec402c635ee27326d300e9ab28c2`.
- `isola_giardino.py` 1.14.0, blob `f7dc303ca77521401b113e211d4be84fd0dc3a53`.
- `isola_customtkinter.pyw` 1.8.24, blob `55ae6c0161c0bb9b5874653a3da91f394771d535`.
- `isola_finestra_qt_modificato.py` 1.8.11, blob `8860c515d5388f9aa070eb935020b8976ae4c38f`.
- Snapshot del codice: `c72db5c3eabe2a598f6debe70e5032f79cf802fc`.

**Controlli statici sul branch:** 15/15 asserzioni di coerenza positive dopo refetch dei sei file.\n\n**Verifiche da completare nell'ambiente locale:**
- Verificare che il motore produca una proposta integrale non salvata solo per una critica `richiede_revisione`.
- Verificare che l'archivio rifiuti proposte con ID, titolo, testo o valutazione cambiati.
- Verificare che la versione precedente venga conservata prima della sostituzione e che la fase resti `REVISIONE`.
- Verificare che AFK interrotto o ritorno di Emi impediscano il salvataggio.
- Verificare la visualizzazione degli stati nel pannello Attività Qt.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio. Il branch è dedicato e non modifica `main`.

## Passaggio 67 — rielaborazione autoriale versionata delle suggestioni

**Codice:**
- \`isola_giardino.py\` 1.10.0, blob \`60870018907cb8d21c4f18934f3ddd66a7184c54\`.
- \`isola_cognitive_engine.py\` 0.9.19, blob \`a0a1eb7c3094828f24fd47da3a23cddb804ea10d\`.
- \`isola_customtkinter.pyw\` 1.8.20, blob \`884d854fb852e555d7e8e4588104d064693342fc\`.
- \`isola_finestra_qt_modificato.py\` 1.8.7, blob \`b6e165c13674e58a211c8fbe2c6dc3f1ce5dc14b\`.
- Commit codice conclusivo: \`a8a5670773e46772545ae240979bd6827d66949b\`.

**Controlli statici:**
- La nuova API crea uno snapshot Markdown della suggestione prima di sostituirne il contenuto.
- Il salvataggio richiede una decisione \`rielabora\` già applicata, una proposta esplicita non salvata, ID e titolo corrispondenti.
- Il contenuto corrente viene confrontato con quello letto dal dossier; una modifica concorrente rende obsoleta la proposta e la rifiuta.
- La nuova versione deve essere diversa, sufficientemente completa e accompagnata da una motivazione e dall'aspetto ripensato.
- Il nuovo contenuto viene salvato con stato \`RIELABORATA\`; il diario conserva motivazione e nucleo mantenuto.
- Il ciclo AFK controlla nuovamente cancellazione, stato chat e episodio prima del salvataggio.
- Il pannello mostra le fasi di rielaborazione e il numero della versione precedente conservata.
- Il modello usa l'interprete già esistente; nessun worker o canale HTTP parallelo.

**Limiti:** non eseguiti \`py_compile\`, test automatici, test filesystem, GUI o runtime Windows/LM Studio. Va verificata nell'ambiente locale la qualità della revisione generata e la creazione effettiva dei file di versione.

## Passaggio 66 — valutazione autonoma delle suggestioni nel ciclo AFK

**Codice:**
- `isola_giardino.py` 1.9.1, blob `3b9c81c86a3c05ff569036ccf4cfa60b2bf8f731`.
- `isola_customtkinter.pyw` 1.8.19, blob `20b021e7761255c564998bf5645cf0e3f119c689`.
- `isola_finestra_qt_modificato.py` 1.8.6, blob `c0177b1db4aedd33018232249f3f333d143b153f`.
- Commit codice: `81f7d0ef5913e10b25da5a66e518a0586cbdfdc4`.

**Controlli statici:**
- Il dossier letto da `leggi_suggestione()` dichiara `sola_lettura=True`.
- Il CicloPonte rilegge la suggestione completa e usa il valutatore già presente nel Motore Cognitivo.
- L'esito viene applicato attraverso l'API del Passaggio 65; il testo originale non viene riscritto.
- La valutazione e l'applicazione vengono registrate nel registro persistente.
- Il pannello mostra rilettura, valutazione, motivazione, decisione e applicazione.
- Chat attiva, AFK disattivato o episodio terminato impediscono di proseguire con le fasi successive.
- La valutazione riguarda solo una suggestione effettivamente selezionata; racconti e sensazioni conservano il percorso precedente.

**Limiti:** non sono stati eseguiti test runtime, `py_compile`, test automatici, test filesystem o verifiche GUI su Windows. L'effettiva chiamata al modello e il comportamento durante AFK richiedono una prova nell'ambiente locale.

## Passaggio 65 — applicazione delle valutazioni delle suggestioni

**Codice:**
- `isola_giardino.py` 1.9.0.

**Controlli statici:**
- OK versione 1.9.0.
- OK hash SHA-256.
- OK lock reentrante.
- OK stato valutazione validato.
- OK ID e titolo confrontati.
- OK contenuto obsoleto rifiutato.
- OK decisioni validate.
- OK API pausa riutilizzata.
- OK diario decisionale.
- OK idempotenza.
- OK manoscritto non riscritto.
- OK prossimo passaggio nel diario.
- `mantieni` aggiunge una nota di diario e conserva lo stato.
- `rielabora` registra il lavoro futuro senza riscrivere il contenuto.
- `metti_in_disparte` riutilizza l'API esistente e conserva lo stato precedente.
- ID, titolo e contenuto vengono confrontati con il contesto letto; una valutazione obsoleta viene rifiutata.
- La stessa valutazione non viene annotata due volte quando l'impronta risulta già applicata.

**Limiti:** l'aggiornamento del diario e dei metadati avviene su file distinti, non in una transazione multi-file. Il metodo non è ancora collegato a worker, Pianificatore, AFK o UI.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 64 — rilettura e valutazione delle suggestioni

**Codice:**
- `isola_cognitive_engine.py` 0.9.18, blob `7b9d03da639c93c8bc24b3234dc27ccdf02c5a2f`.
- Commit: `adf4e21d4b972332af1ae8516a210d8f7f6f0036`.

**Controlli statici:**
- Il metodo richiede un contesto completo e marcato in sola lettura.
- La valutazione usa l'interprete già esistente e i materiali della suggestione, compreso il diario.
- Sono ammesse soltanto le decisioni `mantieni`, `rielabora`, `metti_in_disparte`; la rielaborazione richiede un aspetto specifico.
- Il risultato è esplicitamente non applicato: nessuna scrittura o modifica dell'archivio.
- Nessun collegamento a worker, pianificatore, AFK o UI.

**Limiti:** non sono stati eseguiti test runtime, `py_compile`, test automatici o verifiche GUI su Windows.

## Passaggio 63 — persistenza delle proposte narrative

**Codice:**
- `isola_giardino.py` 1.8.0, blob `51346dfbebd776c84ec02d6e2b5ca109eb2b8c98`.
- Commit: `5817037e82b086276c1f66946847630b58a1efdc`.

**Controlli statici:**
- La nuova API accetta soltanto proposte non salvate e verifica i quattro campi narrativi obbligatori.
- I riferimenti alle fonti utilizzate sono limitati alle fonti disponibili dichiarate nella proposta.
- La persistenza usa la struttura già esistente delle suggestioni, senza creare un racconto.
- La prima annotazione è aggiunta al diario evolutivo; stato iniziale `NUOVA`.
- Nessun collegamento a worker, pianificatore, AFK o UI. Nessuna generazione autonoma.

**Limiti:** le scritture su metadati e diario non costituiscono una transazione unica. Non sono stati eseguiti test runtime, `py_compile`, test automatici o verifiche GUI su Windows.

## Passaggio 59 — stato osservabile del lavoro narrativo nel Giardino

**Codice:**
- `isola_controllore.py` 1.8.0, blob `507eae0b7669a119d135ff4d88610463b01538fe`.
- `isola_finestra_qt_modificato.py` 1.8.4, blob `961d180dcfdf64dcd045aff884c06f444e3c2c10`.
- Commit Controllore: `d09e3d078cd4fc591781048d57931c91016f8b80`.
- Commit UI: `97aaeade36e52d42e12b3baf056dc22a828f93b4`.

- Il Controllore espone un'API thread-safe per pubblicare l'operazione narrativa effettiva, il racconto, la fase e lo stato `IN_CORSO`/`IN_PAUSA`.
- La pausa mantiene attivo il contesto operativo del Giardino; il completamento rilascia il contesto, mentre `esci_giardino()` elimina anche lo stato pubblicato.
- Il pannello Attività di Isola visualizza il lavoro narrativo e distingue una pausa da un'attività in corso. Le iniziative AFK e la cronologia delle consultazioni restano invariate.
- Limite: le API sono un contratto di stato e non sono ancora invocate da un worker narrativo. Nessuna generazione o scrittura autonoma è stata attivata.

**Controlli statici:** da completare con refetch finale di sorgenti e documentazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 60 — API autoriali e descrizione del racconto

**Codice:**
- `isola_giardino.py` 1.7.0, blob `17d7ec3ed57e0145749bb61a7bd89a9fa2710841`.
- `isola_finestra_qt_modificato.py` 1.8.5, blob `a971245ba62c159474025b201bf27d4c142e63c2`.
- Commit archivio e coerenza frontespizio: `c72cdb12ae825a888ae5a6821d93635dffd8a6ad`.
- Commit UI: `35be241adc2b7360cc6ce88e9540f974d771e675`.

- `aggiorna_metadati_racconto()` aggiorna titolo e descrizione mantenendo invariato l'identificativo e il percorso del racconto.
- `annota_diario_racconto()` aggiunge annotazioni datate e categorizzate senza toccare il manoscritto.
- La UI mostra la descrizione autoriale nella scheda del racconto.
- Limite: sono API di persistenza, non un worker narrativo. Nessuna generazione autonoma è stata attivata.

**Controlli statici:** da completare con refetch finale di sorgenti e documentazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 61 — dossier autoriale dalle fonti interiori

**Codice:**
- `isola_cognitive_engine.py` 0.9.16, blob `b6f942090584261a19a3cf91cb77def559659087`.
- Commit del codice con escape corretti: `8f314a58f8e045174bb93f5c6f43036992709131`.

- `prepara_materiali_narrativi()` prepara un dossier pertinente a un tema usando pensieri, intuizioni/desideri non archiviati e documenti Markdown della cartella `discussione`.
- La selezione è deterministica e in sola lettura. Non usa il ciclo di generazione, non chiama LM Studio, non cambia focus/RNG, non consuma tracce e non modifica archivi.
- I materiali mantengono provenienza, identificativi, categorie e date. È previsto un limite di voci e caratteri.
- Limite: il dossier non è ancora collegato a un ciclo di ideazione/scrittura. La ricerca nei testi è lessicale e può non trovare sinonimi o temi impliciti.

**Controlli statici:** da completare con refetch finale di sorgente e documentazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 62 — elaborazione di una proposta narrativa

**Codice:**
- `isola_cognitive_engine.py` 0.9.17, blob `34cef5099c498d71d50e0929d45e1914a5b5a4a0`.
- Commit: `61b9b69fc91d7ef5d08bd741e8ee0826821ab23a`.

- `elabora_suggestione_narrativa(dossier, cancel_check=None)` riceve il dossier in sola lettura e chiede all'interprete esistente di formulare titolo, idea, motivazione e direzione possibile.
- La richiesta passa da `self.llm.interprete()`, quindi dal worker unico e dalla priorità esistente. Nessun worker o canale HTTP parallelo.
- Il prompt attribuisce la proposta al percorso creativo di Isola e tratta il modello come servizio linguistico. Non chiede di redigere il racconto.
- Il risultato richiede i quattro campi, filtra le fonti dichiarate rispetto all'elenco disponibile e restituisce lo stato `PROPOSTA_NON_SALVATA`.
- Non crea file e non modifica suggestioni o manoscritti. Non è collegato a worker/UI e non genera attività autonome.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 51 — stato «In programma» nel pannello operativo del Giardino

**Codice:**
- `isola_customtkinter.pyw` 1.8.16, blob `4fe27ad60738c59cb357498151b6fc473bfb40c3`.
- `isola_finestra_qt_modificato.py` 1.8.2, blob `9d78144d63c124e300fc300c05ba7b237bceae3f`.
- Commit shell: `614207287356527911ac2dcdbc4f4a50523d1701`.
- Commit UI: `cf49d1d3fe3637310da59993c355f2dd00aa6835`.

- Il worker pubblica lo stato condiviso `IN_PROGRAMMA` soltanto dopo una decisione AFK strutturata valida che richiede l'avvio di un'attività Giardino.
- La UI Qt controlla ogni 150 ms e mostra attività e descrizione. Il worker attende 350 ms prima di `start_afk()` per rendere osservabile la fase pianificata senza bloccare la GUI.
- Dopo l'avvio confermato, il pannello usa l'episodio effettivo; in caso di rifiuto mostra il motivo. AFK OFF o ritorno di Emi durante l'attesa annullano lo stato e impediscono l'avvio.
- Nessun collegamento ai Desideri e nessuna inferenza dal solo testo narrativo.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.

## Passaggio 50 — pannello operativo del Giardino nel TAB Racconti

**Codice:**
- `isola_finestra_qt_modificato.py` 1.8.1, blob `4f140ab26dc66584784926f6c48473f5452d34ee`.
- Commit UI: `913229e96895b6b069d44329a0a7f67a23680bd4`.

- Il pannello «Attività di Isola» aggiunge una scheda superiore nello stile grafico delle card del Motore Cognitivo.
- La scheda mostra l'attività soltanto se `ctrl.azioni.episode` è un episodio AFK, di tipo Giardino e con stato `IN_CORSO`; mostra obiettivo e passo corrente da `current_view()`.
- Un QTimer aggiorna la vista ogni 1,5 secondi sul thread GUI. La lista sottostante conserva la cronologia delle operazioni concluse lette dall'archivio.
- Nessun collegamento ai Desideri e nessuna nuova infrastruttura di persistenza.
- Limite: non viene ancora mostrata la fase «in programma» prima dell'avvio confermato dell'episodio. La consultazione testuale esistente resta sincrona nel worker del CicloPonte.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.

## Passaggio 49 — consultazione reale del Giardino durante AFK

Codice:
- isola_pianificatore.py 0.18.0, blob 36e868005c1247e55675558d39bc5f193fe6cedb.
- isola_azioni.py 0.12.5, blob 97cec7ba9b707ff4048fcf7a4136ff0c8a9edbac.
- isola_giardino.py 1.4.0, blob 8a33f71357d28fef1fd76edbeed3890760fa6f45.
- isola_customtkinter.pyw 1.8.15, blob 70bbdde58faa3f456d63493fe9456837f2576d8c.
- isola_controllore.py 1.6.8, blob 06e30584d51d38b02f584d01a14f61453be0e9e8.
- Commit codice più recente: 8918a84eb72aa10e879d1f4040a6b6dabd756e43.

- Il Pianificatore distingue in modo strutturato l'esplorazione del Giardino dalle altre attività AFK.
- Dopo l'avvio confermato dell'episodio, CicloPonte consulta un elemento testuale reale fra racconti, suggestioni e sensazioni. La lettura usa le API dell'ArchivioGiardino e salta i documenti vuoti o non leggibili.
- Il registro Giardino/attivita_isola.jsonl viene aggiornato soltanto dopo una lettura completata e non annullata. Il record è associato all'ID dell'episodio.
- Se Emi torna a scrivere o AFK viene disattivato prima della registrazione, la consultazione viene annullata.
- Il resoconto AFK contiene tipo, titolo ed estratto effettivamente letto; il tab «Attività di Isola» mostra la registrazione persistente.
- La selezione del singolo elemento è casuale in questa prima fase. Non è ancora una scelta semantica autonoma del documento.
- Non sono ancora implementate l'osservazione delle immagini, la riflessione cognitiva dedicata sul materiale o la produzione/revisione dei racconti.

Controlli statici: 19/19 verifiche mirate positive su sei moduli dopo refetch finale.

Non eseguiti: py_compile, test automatici, test su archivio reale, test GUI o prova runtime Windows/LM Studio.

## Passaggio 48 — registro delle attività effettive nel Giardino

**Codice:**
- `isola_giardino.py` 1.3.0.
- `isola_finestra_qt_modificato.py` 1.8.0.

- Aggiunto `Giardino/attivita_isola.jsonl`, registro persistente append-only.
- `registra_attivita_isola()` accetta solo tipi di operazione e materiali ammessi; la semantica richiede chiamata dopo il completamento reale.
- `elenca_attivita_isola()` restituisce le ultime voci in ordine cronologico inverso.
- Nuovo tab «Attività di Isola» con dettaglio del materiale, timestamp, esito e dettagli.
- Il registro non è ancora collegato al ciclo AFK: nessuna attività verrà mostrata finché il successivo servizio non eseguirà davvero le consultazioni e registrerà i risultati.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, prova runtime Windows o verifica di scrittura su archivio reale.

## Passaggio 47 — metadati e archiviazione delle immagini

**Codice:**
- `isola_giardino.py` 1.2.0, blob `26fa3d2823249464cc9b92a0580ccce98b23e8cc`.
- `isola_finestra_qt_modificato.py` 1.7.0, blob `1a568dd5f9a809188c2e8840d5ba8580c4228b6f`.
- Commit UI: `0a371c35a85ad2be99f005926ae7600129c96ed1`.

- Scheda immagine modificabile: titolo, descrizione, fonti e collegamenti testuali.
- Salvataggio esplicito dei metadati, senza ricodifica o modifica del file originale.
- Archiviazione dalla UI con conferma; cartella e originale vengono conservati sotto `immagini_archivio`.
- I collegamenti sono annotazioni testuali, non relazioni verificate.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, prova di salvataggio/archiviazione o runtime Windows.

## Passaggio 46 — raccolta di immagini originali nel Giardino

**Codice:**
- `isola_giardino.py` 1.1.0, blob `caa925d64a4ae43e7c75864b7858aff0d85e6aa8`.
- `isola_finestra_qt_modificato.py` 1.6.0, blob `854004d2c2813089db53030a6d8f2967c163ddf0`.
- Commit UI: `2b5261b01945a8f1476d73bd987d4950eaf79d74`.

- Cartelle persistenti: `Racconti/Giardino/immagini` e `Racconti/Giardino/immagini_archivio`.
- Importazione con copia dell'originale e metadati; formati ammessi: JPG/JPEG, PNG, WebP, GIF, BMP, TIFF.
- API backend: `importa_immagine()`, `elenca_immagini()`, `leggi_immagine()`, `archivia_immagine()`.
- Nuovo tab interno Immagini con importazione, elenco, anteprima e descrizione. Il refresh generale lo aggiorna.
- Nessuna elaborazione o interpretazione automatica delle immagini.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, prova di importazione file o runtime Windows.

## Passaggio 45 — API pubbliche per i racconti del Giardino

**Codice:**
- `isola_giardino.py` 1.0.0, blob `5c20071566f54005859fe9a769fc1059564e86a3`.
- `isola_finestra_qt_modificato.py` 1.5.5, blob `1c8afd7799ecd5107f3868889bc03a58e3ecc263`.
- Commit UI: `253d225e1febfae501c7d8388196e23f9162c571`.

- La UI usa `elenca_racconti()` per popolare la lista e `leggi_racconto()` per visualizzare i quattro documenti.
- `aggiungi_nota_emi()` centralizza l'append atomico delle note e aggiorna il timestamp del racconto.
- Rimossi dalla UI l'accesso diretto ai file del racconto e l'uso del metodo privato `_cartella_racconto()`.
- La selezione del racconto e la distinzione tra manoscritto, diario e note restano invariate.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime.


## Passaggio 44 — identità grafica del Giardino

**Codice:** `isola_finestra_qt_modificato.py` 1.5.4, blob
`5aad6a6b5ebb236239c8399de97427a8ec6cb853`.
**Commit codice:** `9de5632b2de54ff5431ece2fedb169f487ab9abf`.

- La pagina principale del Giardino usa il fondo ardesia `QT_BG`; le pagine interne Suggestioni e Registro delle Sensazioni usano la superficie `QT_PANEL`.
- I tre contenitori hanno objectName dedicati e regole QSS esplicite: non dipendono più dal colore di default dei widget Qt.
- L'intestazione RACCONTI adotta il titolo ambra `titolo_card`, come le intestazioni del Motore Cognitivo.
- I controlli standard continuano a usare il QSS condiviso: editor, liste, filtri, pulsanti, schede, selezioni e scrollbar mantengono palette e stati coerenti.
- Nessuna modifica a layout, azioni, dati o comportamento funzionale del Giardino.

**Controlli statici:** 8/8 asserzioni mirate positive dopo refetch.

**Non eseguiti:** `py_compile`, test GUI, prova visiva su Windows o test runtime.

---

## Passaggio 43 — ciclo di lavoro dei racconti nel Giardino

**Codice:** `isola_giardino.py` 0.9.0, blob
`08fabb7869aafdf8b6731e126051e5f79034a543`.
**Commit codice:** `6649d7d855bac03e56777a3f6988397a8224f26`.

- Fasi disponibili: INNESCO, IDEAZIONE, BOZZETTO, SCRITTURA, REVISIONE, VALIDAZIONE e COMPLETATO. I nuovi racconti partono da INNESCO.
- `aggiorna_fase_racconto()` registra fase e motivazione nel Diario di lavoro e aggiorna i metadati. Il percorso non è rigidamente lineare; la riapertura di COMPLETATO richiede una motivazione.
- `metti_racconto_in_pausa()` conserva fase precedente e punto di ripresa obbligatorio. `riprendi_racconto()` ripristina la fase e restituisce il punto salvato.
- Le API sono esplicite e non collegate a worker, LLM, timer o automazione. Nessuna scrittura di manoscritti viene avviata.
- Diario e metadati sono scritti atomicamente singolarmente, non come transazione multi-file.
- Il TAB Posizione legge il file corporeo. La posizione cambia al completamento del passo di movimento, non quando Isola sceglie o annuncia la destinazione: durante il movimento la stanza di partenza resta corretta.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

---

## Passaggio 28 — priorità tracce attive e cambio tab non forzato

**Codice:** `isola_finestra_qt_modificato.py` 1.4.4, blob
`95743f658b1dc47b0ff5e02bacbea8363f3f717d`.

- La deduplicazione delle intuizioni ordina prima i record non ARCHIVED/EXPLORED e poi quelli archiviati/esplorati; all'interno di ciascun gruppo usa timestamp decrescente. I record attivi non vengono nascosti da duplicati inattivi più recenti.
- `_cambia_tab()` chiama `_aggiorna_pannelli(forza=False)`, così le firme evitano ricostruzioni già non necessarie anche per Azioni e Casa.

**Controlli statici:** da completare con refetch finale di codice e documenti.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.

---

## Passaggio 27 — ottimizzazione tab Qt Intuizioni e Desideri

**Codice:** `isola_finestra_qt_modificato.py` 1.4.3, blob
`752b62b1b6761c4f6012fbfcf6fb836d27c9f0b2`; `isola_controllore.py`
1.6.7, blob `7e41eca91dc6b5dc15911641da107ac9b3a5eaaf`.

- I tab Intuizioni, Desideri e Memoria vengono aggiornati solo quando selezionati; al cambio tab si riallineano subito.
- La UI controlla la firma `mtime_ns/size` di `isola_intuizioni.jsonl`; a firma invariata riusa lo snapshot e non ripete la lettura JSONL/il lock. La cache Desideri considera anche la firma del file delle sintesi.
- Una singola lista di intuizioni viene passata al tab attivo. `statistiche_memoria(intuizioni=...)` riutilizza lo stesso snapshot per conteggi e desideri.
- Se `intuizioni()` restituisce `None`, la UI conserva la vista precedente e non tratta l'errore come archivio vuoto.
- La cache delle sintesi UI è indicizzata da ID e SHA-256 del testo normalizzato, con limite di 512 voci.
- I record sono ordinati per `updated_at`/timestamp decrescente. Le tracce DESIDERIO sono escluse dal tab Intuizioni e mostrate nel tab Desideri.
- AVAILABLE, RESTING, EXPLORED e ARCHIVED hanno gruppi distinti. EXPLORED e ARCHIVED sono espandibili; il limite di 12 schede è per gruppo e le eccedenze sono indicate.
- Desideri mostra le prime quattro voci con espansione completa; le fonti normalizzate duplicate non vengono accodate più volte al sintetizzatore.
- Le schede Intuizioni e Desideri consentono la selezione e copia del testo.

**Controlli statici:** 23/23 asserzioni mirate positive dopo refetch finale di codice e documenti. Verificati guardia su None, firme e aggiornamento lazy, snapshot condiviso, cache ID+hash, gruppi/stati, limiti, espansione, deduplica, ordinamento, selezionabilità e allineamento blob/versioni.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test con fixture JSONL/cache o prova runtime Windows/LM Studio.

---

## Passaggio 10 — stati e scritture sincronizzati nell'archivio intuizioni

**Codice:** commit finale `cdda6709d3b3412fa5a86c1853987723d6565bd8`

- `isola_memoria.py` v0.3.2: introdotto `LOCK_INTUIZIONI`, RLock condiviso nello stesso processo.
- `isola_cognitive_engine.py` v0.9.4: `_finalize_thought_traces()` protegge l'intera transazione di aggiornamento dell'archivio.
- `isola_strumento_memoria_cognitiva.py` v0.3.6: lettura, modifica e sostituzione atomica sono protette dallo stesso lock.
- Il tool usa `AVAILABLE`/`RESTING` come stati aperti e `ARCHIVED` come stato chiuso. `UNEXPLORED` resta accettato come alias storico; `EXPLORED` è escluso dai filtri di lettura/selezione. La protezione dal ri-consolidamento è stata completata nel passaggio successivo: ARCHIVED, EXPLORED e archived_at vengono esclusi prima del matching.
- Nessuna migrazione o cancellazione dei record esistenti. La cache del motore rileva le sostituzioni esterne tramite `mtime_ns` e dimensione del file.
- Il lock è valido tra thread dello stesso processo, non tra processi Python distinti.

**Controlli statici:** import e lock condiviso, delimitazione delle sezioni critiche, transizione ad ARCHIVED, alias legacy, filtri di selezione e riferimenti di versione/blob: tutti verificati sul contenuto GitHub.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test di integrazione o prova runtime Windows/LM Studio.

---

## Passaggio 9 — pulizia residui del motore cognitivo

**Codice:** `isola_cognitive_engine.py` v0.9.3  
**Commit codice:** `c792a23571cecc1d7d60679d44aa0b1e537fc1be`  
**Blob:** `1d32505700055700d4505d1720e340dd96a1ef70`

Modifiche:
- Rimosse le costanti `DNA_PROMPT_FOLDER` e `DNA_PROMPT_PREFIXES`, dichiarate ma mai consultate.
- Rimossi `pubblica_stato_finestra()`, `_senza_focus_da()` e i campi focus. La UI Qt attuale non pubblica il focus e nessuno dei 14 sorgenti li richiamava.
- Semplificato `is_locked_by_webui()`: il gate effettivo resta chat attiva oppure inattività inferiore a `SOGLIA_PENSIERO_S`.
- Mantenuto `self.memoria`, usato da `contesto_iniziativa_autonoma()` per leggere attività e conversazioni. Mantenuti anche `requests` e la sottoclasse `Cognizione`.

**Controlli statici:** scansione dei 14 sorgenti; assenza di riferimenti alla vecchia API focus; assenza delle costanti DNA; verifica dei callsite della memoria; confronto della condizione del gate.

**Commento collegato:** `isola_conversazione.py` v0.5.37, commit `45654fd56eb48b327028cad27b483e80422c0e2b`, blob `15f2e20f2d65b5ca57f457afe8857ab08931a3a5`. Rimosso il riferimento documentale alla costante DNA eliminata.

**Non ancora verificato:** `py_compile`, test automatici, test unitari del gate, confronto runtime o prova H24.

---

## Passaggio 8 — lettura a ritroso della memoria cognitiva

**Codice:** `isola_strumento_memoria_cognitiva.py` v0.3.5  
**Commit codice finale:** `33e1a87cf67f3a0088696bdec6d55343b172b50f`  
**Blob:** `189fefa0b25f1748a151081698bc57931dcf6364`

Modifiche:
- Nuovo iteratore `_iter_jsonl_da_fondo()`: legge a blocchi binari dalla fine, decodifica le righe e restituisce soltanto record JSON dict validi. Le righe vuote/malformate e i record non-dict sono ignorati.
- `leggi_ultimi_pensieri()` interrompe la scansione dopo il numero richiesto, poi restituisce i record in ordine cronologico.
- `leggi_ultime_intuizioni()` scansiona dal fondo fino a trovare il limite di record UNEXPLORED/RESTING, oppure gli ultimi record di tutti gli stati se richiesto.
- `battito_finestra()` recupera soltanto l'ultimo record valido.
- `_giorni_disponibili()` usa un set per il controllo dei duplicati, conservando l'ordine originale.

`check_awakening()` mantiene il campionamento casuale sull'archivio completo: i file di pensieri e intuizioni sono già limitati dal motore, quindi non viene alterata la popolazione del campione.

**Controlli statici:** lettura binaria a blocchi; split su newline; decodifica UTF-8 tollerante; filtro dict; arresto anticipato per pensieri e intuizioni; ordine cronologico; ultimo record per heartbeat; set per giorni; distinzione dei messaggi di archivio vuoto.

**Non ancora verificato:** `py_compile`, test con JSONL campione/malformato, riga più lunga del blocco, confronto risultati con il lettore completo e runtime.

---

## Passaggio 7 — lettura presenza solo quando cambia il file

**Codice:** `isola_controllore.py` v1.4.8  
**Commit codice:** `a10fb4b806be8ff84d61e74f60e01d0263d5c66e`  
**Blob:** `dd1a421b016ec2e7e640a000810e74f03136a440`

Modifiche:
- `_saluta_ricongiungimento()` controlla la firma del file `isola_stato_corporeo.txt` con `stat()`.
- La lettura e il parsing tramite `leggi_presenza()` avvengono solo se cambiano `mtime_ns` o dimensione.
- File assente/illeggibile: una firma sentinella evita di ripetere la lettura ad ogni tick; la comparsa o modifica successiva del file riattiva il controllo.
- La logica del fronte di ricongiungimento e i gate chat/voce restano invariati.

Il dispatcher report AFK non è stato modificato: la callback avvia un nuovo worker dopo aver liberato quello precedente, quindi non c'è ricorsione sincrona sullo stesso stack.

**Controlli statici:** import della costante `FILE_STATO`; firma `(mtime_ns, size)`; skip su firma invariata; sentinella per file assente/illeggibile; documentazione allineata al commit.

**Non ancora verificato:** `py_compile`, test su filesystem Windows, test runtime del movimento e del saluto.

---

## Passaggio 6 — cache e sessione HTTP della Visione Web

**Codice:** `isola_strumento_visione_web.py` v0.3.7  
**Commit codice:** `503a6881f4cdff06eb5671fb5a51419a2687df79`  
**Blob:** `e5582b82a6d9b884af4b797b3026487045cca1df`

Modifiche:
- La chiave della cache testuale include query normalizzata, profondità e `MAX_RESULTS`: una ricerca con profondità 1 non può soddisfare una successiva richiesta con profondità 5.
- Cache `OrderedDict` LRU con massimo 128 voci e TTL di 120 secondi; lock dedicato per lettura, scadenza, promozione LRU e inserimento.
- Le sette chiamate HTTP dirette sono state migrate a una `requests.Session` persistente. L'helper `_risposta_http()` protegge la sessione con lock e chiude ogni Response in `finally`, anche su ritorni anticipati e streaming.
- `Tools.chiudi()` chiude la sessione in modo idempotente.
- La shell espone l'istanza nel dizionario `pezzi`; Qt la chiude dopo la conferma della terminazione dei worker della Conversazione. Se la Conversazione non conferma la chiusura, la sessione non viene chiusa.

**Wiring di chiusura:**
- Shell `isola_customtkinter.pyw` v1.8.12, commit `ea2debebcff3c2722b1207fd58d0e3e8820fac93`, blob `0c685f902dee558237d8769b619d0c94ef0637e0`.
- Qt `isola_finestra_qt_modificato.py` v1.3.9, commit `fb8d5b472807ad7d91ba293c42df1afcb2c63d75`, blob `67ebfa7f7e606a7285a9398ea5b66de6ca98df48`.

**Controlli statici:** chiave cache con profondità e limite risultati; TTL e LRU; lock cache; sette callsite migrati; nessuna chiamata `requests.get/post/request` diretta residua; chiusura delle risposte; chiusura sessione collegata allo shutdown dopo i worker.

**Non ancora verificato:** `py_compile`, test HTTP con mock, test concorrenti, redirect, streaming, riuso effettivo delle connessioni e prova runtime Windows/LM Studio.

---

## Passaggio 4 — gestione degli errori e modularizzazione

**Codice:** `isola_conversazione.py` v0.5.28  
**Commit codice:** `eba56cdd5d785e77922bea0cd580972606734344`  
**Blob:** `6f8d6fd7b441a526e97890130cfc2115e0fd1a57`

Modifiche applicate:

- Il log dello stato corporeo registra percorso, disponibilità e lunghezza, non il contenuto del file.
- Gli handler asincroni vengono eseguiti tramite un helper dedicato. Se il chiamante ha già un event loop attivo, l'awaitable viene eseguito in un thread separato con un proprio loop, evitando `asyncio.run()` sul loop attivo.
- Estratti helper per validare gli argomenti JSON delle tool call, decodificare oggetti JSON e riconoscere gli errori degli strumenti visivi.
- Il reset dello stream UI non viene chiamato per la tool call MemoryVision sintetica, che non ha prodotto uno stream provvisorio.
- Se il turno termina senza alcuna analisi visiva riuscita e senza altri strumenti utili, `finish_reason` riporta `visual_error` invece del generico `tool_calls`.

**Comportamento preservato:** schema degli strumenti, contenuto dei risultati, audit, notifiche UI, limite dei giri, risposta finale e persistenza. La scomposizione di `rispondi()` è stata avviata estraendo responsabilità circoscritte; non è stata effettuata una riscrittura integrale del ciclo conversazionale.

**Controlli statici:** helper presenti e richiamati, assenza del log del contenuto corporeo, reset condizionato, gestione esplicita dell'esito visivo, aggiornamento versione e documentazione.

**Non ancora verificato:** compilazione Python, test automatici, esecuzione di handler asincroni dentro un event loop reale, callback UI, test di errore visivo e prova runtime completa. L'esecuzione asincrona in thread presuppone che l'awaitable restituito dall'handler possa essere eseguito su un loop dedicato; Future già associati a un altro loop potrebbero non essere trasferibili.

---

## Passaggio 3 — ordine del prompt e scansione MemoryVision

**Codice:** `isola_conversazione.py` v0.5.27  
**Commit codice:** `b5446daa75dec2d5bd60172e2d82f94643e0a201`  
**Blob:** `c377ae0cd5f7b52eebdb396d22104332454cf7df`

Modifiche applicate:

- Le regole autobiografiche stabili vengono aggiunte prima del blocco autobiografico variabile, così il prefisso stabile del system prompt resta uguale tra turni quando gli altri contesti non cambiano.
- Nelle richieste mnemoniche, le istruzioni di recupero vengono inserite subito dopo il system principale e prima della cronologia, non in mezzo alla sequenza dopo i messaggi precedenti.
- L'elenco dei file immagine MemoryVision viene letto una volta per turno e riutilizzato per il riconoscimento del nome citato, i follow-up e la validazione del target restituito dallo strumento.
- Il conteggio dei nomi base usa `Counter`, eliminando la scansione annidata dell'elenco immagini.

**Comportamento preservato:** corrispondenza univoca per nome completo o basename, estensioni supportate, follow-up sull'ultima immagine osservata, audit, esecuzione dello strumento e vincoli sulle fonti visive. Nessun byte immagine viene mantenuto in memoria oltre il normale ciclo del turno.

**Controlli statici:** versione e blob, regole stabili prima dell'autobiografia variabile, istruzione mnemonica prima della cronologia e dei tool-call, snapshot MemoryVision condiviso da tutti i callsite e conteggio lineare degli stem.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale con cartelle MemoryVision reali, misurazione dei tempi e prova runtime con LM Studio. Il beneficio sulla cache KV dipende dal server/modello e non è misurato; il riordino conserva i contenuti ma cambia la posizione dei messaggi di sistema.

---

## Passaggio 2 — budget complessivo del recupero memoria

**Codice:** `isola_conversazione.py` v0.5.26  
**Commit codice:** `2f3d062904a9008a7648d0191f89aee2838436bc`  
**Blob:** `70c8b0ff77d77355b761da0ed3f9abce0041577a`

Modifiche applicate:

- Introdotto `MAX_CARATTERI_RICERCA_MEMORIA = 12000`, tetto condiviso da tutti i risultati preliminari: `ricordi`, ricerca nei diari, lettura dei Markdown e fallback `ricordi_webui`.
- Ogni risultato viene limitato al budget residuo prima di essere inserito nei messaggi inviati a Gemma. Il risultato abbreviato include un'indicazione esplicita del limite.
- Le ricerche successive e le letture integrali dei diari si fermano quando il budget è esaurito.
- `list_memories` viene consultato soltanto quando non sono disponibili parole chiave specifiche, evitando l'elenco ampio e ridondante durante le ricerche tematiche.
- Le istruzioni a Gemma chiariscono che il recupero può essere parziale e che una fonte non interrogata non va considerata vuota.

**Comportamento preservato:** query separate per parola, ordine delle fonti, ricerca in entrambi gli archivi, fallback WebUI, audit e notifiche UI. Nessun dato viene eliminato o modificato negli archivi persistenti.

**Verifiche statiche:** controllo del limite condiviso, troncamento con avviso, arresto delle ricerche al budget, applicazione anche al fallback WebUI e aggiornamento delle istruzioni di contesto.

**Non ancora verificato:** compilazione Python, test automatici, misurazione dei token effettivi sul modello e prova runtime con archivi reali. Il limite è espresso in caratteri, non in token; il consumo effettivo dipende dalla tokenizzazione. Gli handler possono comunque leggere internamente il risultato completo prima che venga ridotto per il contesto.

---

## Passaggio 5 — letture JSONL senza copie profonde inutili

**Codice:** `isola_cognitive_engine.py` v0.7.8  
**Commit codice:** `70448b6685fc3b7e51997f6a448f3b7102eb139a`  
**Blob:** `27172e23f63c31a9692538c69fe1dba8b26c2551`

Dopo aver verificato i callsite, i percorsi che leggono i JSONL senza modificarne i record ora passano `copy_records=False`:

- contesto delle azioni recenti e delle ricerche web;
- generazione dello stato interiore;
- selezione dei temi;
- recupero di pensieri e intuizioni per il contesto interno;
- statistiche delle categorie;
- controllo anti-duplicazione degli ultimi pensieri;
- contesto delle iniziative H24 (già introdotto nel passaggio 4).

I percorsi che modificano i record mantengono il valore predefinito `copy_records=True`: aggiornamento delle tracce, salvataggio dei pensieri, consolidamento delle intuizioni e registrazione delle ricerche web. Non vengono quindi esposti alla mutazione accidentale della cache.

**Comportamento preservato:** dati, ordinamento, selezione casuale, cooldown, score, criteri anti-duplicazione, scritture e invalidazione della cache.

**Controlli statici:** callsite di sola lettura distinti da quelli mutanti; parametro predefinito ancora difensivo; nessun percorso mutante passato a `copy_records=False`.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale con archivi reali, misurazione del tempo e della memoria risparmiati e prova runtime su Windows.

---

## Passaggio 4 — lettura mirata del contesto delle iniziative H24

**Codice:** `isola_cognitive_engine.py` v0.7.7  
**Commit codice:** `616aa4098328fc939358ca3459512a0f9f69cfd9`  
**Blob:** `d212424d6fa05860ca7aad1f7d1adfbad1afbaf8`

Modifiche applicate:

- `_read_jsonl()` accetta ora il parametro opzionale `copy_records`, predefinito `True`: tutti i chiamanti esistenti conservano la copia difensiva. Con `False`, il chiamante riceve la lista in cache e deve trattarla rigorosamente in sola lettura.
- `contesto_iniziativa_autonoma()` usa questa modalità soltanto per le quattro fonti JSONL che consulta senza modificarle: intuizioni, pensieri, azioni e ricerche web.
- Le intuizioni vengono percorse dal record più recente verso il passato e la scansione si ferma dopo aver trovato le ultime tre ancora aperte.
- I temi vengono letti a ritroso e si conservano soltanto gli ultimi tre temi non vuoti.
- Azioni e ricerche web usano direttamente la lista in cache, senza duplicare l'intero archivio.

**Comportamento preservato:** criterio di apertura delle intuizioni (`status != ARCHIVED` e assenza di `archived_at`), ordine cronologico dei tre record selezionati, priorità delle fonti, selezione casuale indipendente, limite di caratteri, formato del contesto e fonti SQLite/Markdown/MemoryVision.

**Controlli statici:** verificare che la copia difensiva resti predefinita, che solo il contesto H24 richieda la lista condivisa in sola lettura, che intuizioni e temi siano selezionati a ritroso con arresto anticipato e che non vi siano mutazioni o scritture negli archivi.

**Non ancora verificato:** compilazione Python, test automatici, confronto byte-per-byte del contesto prodotto prima/dopo e prova runtime su Windows. La prima lettura dopo cache assente deve comunque caricare e decodificare il JSONL; il risparmio riguarda soprattutto le copie e le scansioni ripetute nelle iniziative successive.

---

## Passaggio 3 — scomposizione del ciclo di generazione dei pensieri

**Codice:** `isola_cognitive_engine.py` v0.7.6  
**Commit codice:** `2ba063e6d0b174a28b3db170a67838c178f69af3`  
**Blob:** `6721df995fe4ee44765031a9080e15f8f37f16bf`

`generate_thought_via_lm_studio()` è stata suddivisa in tre helper privati:

- `_prepare_thought_payload()`: raccolta di memoria, focus, conversazione, visione, web, percezioni, modalità e costruzione del payload.
- `_request_thought_completion()`: invio a LM Studio, budget per modalità e retry in caso di risposta troncata.
- `_finalize_thought_traces()`: aggiornamento delle tracce, scrittura accorpata di `isola_intuizioni.jsonl` e aggiornamento dello stato interiore.

Il metodo pubblico mantiene il coordinamento, la classificazione/interpretazione, il salvataggio del pensiero e i valori restituiti.

**Preservato intenzionalmente:** ordine delle fasi, payload e parametri del modello, budget token, temperatura, modalità flash/normale/profondo, anti-duplicazione, ordine degli aggiornamenti delle tracce, return anticipati, gestione Timeout/Offline e diagnostica. La diagnostica usa un piccolo dizionario condiviso con l'helper LLM, così un'eccezione durante lo streaming conserva fase e numero del tentativo.

**Controlli statici:** helper presenti e richiamati; preparazione payload separata; retry separato; finalizzazione separata; marcatori diagnostici aggiornati; nessuna modifica a prompt o parametri LLM.

**Non ancora verificato:** compilazione Python, test automatici, confronto del payload generato prima/dopo e prova runtime su Windows con LM Studio. Questa modifica è una riorganizzazione strutturale e deve essere collaudata localmente prima di considerare conclusa la fase.

---

## Passaggio 2 — salvataggio accorpato delle intuizioni

**Codice:** `isola_cognitive_engine.py` v0.7.5  
**Commit codice:** `14e7641b2fce3430e2401db99722f2234bedc33c`  
**Blob:** `2db0a46ceff31d1ae3b627c9b78e78bf61b577a5`

Modifiche applicate su `main`:

- Nel ciclo di un pensiero, `_mark_intuition_used()`, `_mark_trace_progress()` e `_save_or_consolidate_intuition()` possono operare sulla stessa lista di record già caricata.
- La finalizzazione del pensiero carica `isola_intuizioni.jsonl` una sola volta, applica gli aggiornamenti nell'ordine precedente e pubblica il file una sola volta se qualcosa è cambiato.
- Le chiamate autonome ai tre metodi mantengono il comportamento precedente: se non viene passata una lista condivisa, leggono e salvano autonomamente.
- `_save_thought()` calcola lo score del nuovo pensiero e ricalcola quello dei record storici soltanto se manca o è nullo; non ricalcola più tutti gli score a ogni inserimento.

**Comportamento preservato:** ordine degli aggiornamenti (uso, avanzamento/chiusura, consolidamento), criteri di similarità, cooldown, stati AVAILABLE/RESTING/ARCHIVED, limiti degli archivi, schema e contenuto dei record.

**Controlli statici:** verificare firme compatibili, un solo caricamento e una sola scrittura nel flusso di finalizzazione, parametri predefiniti compatibili per i chiamanti esistenti, e calcolo condizionale degli score storici.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale con archivi reali, conteggio effettivo delle operazioni I/O e prova runtime su Windows. L'obiettivo di una singola scrittura riguarda il percorso di finalizzazione del singolo pensiero, quando gli aggiornamenti hanno successo.

---

## Passaggio 1 — ottimizzazione I/O e regex del motore cognitivo

**Codice:** `isola_cognitive_engine.py` v0.7.4  
**Commit codice:** `0a4e7138fbeb7fb12e341b5920fe918d99d8d552`  
**Blob:** `bf61bd85afaf653f9da33154cfd0326070b2572e`

Modifiche applicate su `main`:

- `_read_jsonl()` usa una cache per percorso, `st_mtime_ns` e dimensione del file. I record restituiti vengono copiati profondamente, così le modifiche dei chiamanti non alterano la copia in cache.
- Se il file non esiste, la relativa voce viene rimossa dalla cache.
- `_atomic_write_jsonl()` invalida la cache del file dopo la sostituzione atomica.
- `write_interior_state()` ora pubblica sia il contenuto vuoto sia quello compilato attraverso un file temporaneo, `flush()`, `fsync()` e `os.replace()`; in caso di errore il temporaneo viene rimosso e il chiamante mantiene la gestione d'errore già esistente.
- Le regex di `_clean_discussion_line()` sono compilate a livello di modulo e riutilizzate.

**Ambito preservato:** nessuna modifica a prompt, modello, temperature, ciclo dei pensieri, selezione delle intuizioni, formati JSONL o logica cognitiva.

**Controlli statici:** verificare presenza della cache e della copia difensiva, invalidazione dopo scrittura, scrittura atomica dello stato interiore e assenza di `re.compile()` dentro `_clean_discussion_line()`.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale delle regex su campioni reali, comportamento concorrente su Windows e misurazione dei tempi/I/O. La cache si basa sulla coppia mtime_ns/dimensione: modifiche esterne che preservassero entrambi i valori non verrebbero rilevate.

---

## Correzione successiva — importazione degli schemi JSON

Dopo la prova locale è emerso un `NameError` all'importazione di
`isola_pianificatore.py`: gli enum booleani dello schema erano stati
scritti con i letterali JSON minuscoli `false` e `true`, non validi
come nomi nel codice Python.

Correzione su main:
- `isola_pianificatore.py` v0.17.2 usa `False` e `True` Python nei
  due enum condizionali di `PLAN_RESPONSE_SCHEMA`.
- Nessuna modifica alla struttura o alla semantica dello schema JSON.

Verifica statica: i due letterali sono stati sostituiti e il modulo è
stato versionato. La compilazione Python e il test di avvio devono ancora
essere eseguiti localmente.

## Passaggio 3 — timeout effettivo del Pianificatore

**Problema verificato:** `_ask_json_unlocked()` calcolava `attempt_timeout` e lo passava a `_chat()`. Nel percorso normale, però, `_chat()` chiamava `gestore.pianificatore(payload)` senza inoltrare quel valore. Il worker applicava quindi il proprio timeout HTTP globale.

**Correzione su main:**

- `isola_pianificatore.py` v0.17.1 passa `read_timeout` a `gestore.pianificatore(payload, timeout=read_timeout)`.
- `isola_llm.py` v0.1.7 aggiunge un timeout opzionale per singola richiesta; `Richiesta` lo conserva fino all'esecuzione.
- `IsolaLLM.pianificatore()` inoltra il valore a `esegui()`.
- `_post_json()` usa il timeout specifico come timeout di lettura HTTP; se non è fornito, continua a usare il timeout globale del worker.

**Ambito e limiti preservati:**

- La modifica si applica alle richieste non-streaming del Pianificatore.
- Chat, pensiero, interprete e GET `/models` mantengono i timeout preesistenti.
- Il connect timeout resta quello globale del worker (10 secondi nella configurazione predefinita).
- L'attesa del chiamante nella coda conserva la politica preesistente; il timeout HTTP per tentativo non è un limite assoluto comprensivo del tempo trascorso in coda.
- Priorità, cancellazione delle richieste cognitive, temperature, budget token, retry su `finish_reason="length"` e schemi JSON non sono stati modificati.

**Verifica:** tracciamento statico del valore dal Pianificatore alla richiesta HTTP e controllo del branch `main`. Non sono stati eseguiti `py_compile`, test automatici o prove runtime con LM Studio. Da provare su Windows.

---

## Storico degli audit precedenti

ferimento codice:** branch `main`, HEAD `6ee1c1bd9f5ee2acb062a849a1b7e7e4e52622e7`.
**Metodo:** revisione statica dei sorgenti correnti su GitHub. Nessun file Python è stato modificato; non sono stati eseguiti compilazione, test automatici o prove runtime.
**Scopo:** documentare perché Isola non recupera automaticamente gli eventi del giorno precedente e definire una soluzione che riutilizzi `isola.db`, senza creare un secondo archivio autobiografico.

## 1. Stato verificato dei moduli

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_memoria.py` | 0.2.6 | `00843b6e1ac8c3272e4ff6d0d0b38c86a6fc500a` |
| `isola_conversazione.py` | 0.5.18 | `fe21ec62594c21ba89725966883350300961f7c9` |
| `isola_controllore.py` | 1.3.7 | `6e88d10d373aadb61b03f2adb3c7474f0830621b` |
| `isola_customtkinter.pyw` | 1.8.3 | `9b2498d2ca22b3411666bc433d8463a5d17de506` |
| `isola_azioni.py` | 0.12.1 | `d42b5d4233c3e8d14dd6933ea29fd73acb5dbf1b` |
| `isola_cognizione.py` | 0.3.1 | `00416e98614aff06a4a34648eff81e2f67a12b74` |
| `isola_cognitive_engine.py` | 0.7.3 | `abfbca46811135e67d632d0f5447c0c8dec8a815` |
| `isola_pianificatore.py` | 0.15.5 | verificato su `main` |

La shell costruisce una sola istanza di `Memoria` e la passa sia a `Conversazione` sia a `Cognizione`. I due motori condividono quindi il database, ma non un contesto autobiografico già ricostruito e mantenuto tra sessioni.

## 2. Cosa conserva realmente isola.db

Lo schema SQLite contiene:

- `messaggi`: `id` autoincrementale, `origine`, `riga`, `ts`, `label`, `ruolo`, `testo`, `inserito_il`;
- `stato`: coppie chiave/valore;
- `importazione`: stato delle importazioni.

La tabella `stato` contiene attualmente chiavi tecniche per revisione e proiezione (`revisione`, `proiezione_revisione`, `proiezione_digest`, `proiezione_righe`). **Non contiene un cursore di sessione o l'ultimo evento autobiografico assimilato.** La struttura chiave/valore può ospitare in futuro un cursore senza una nuova tabella, ma tale chiave non esiste ancora.

Le righe SQLite distinguono già le principali categorie:
- conversazioni, con ruoli Emi/Isola;
- resoconti terminali delle azioni, `origine="azione"`;
- decisioni AFK, `origine="decisione_afk"`;
- altre origini eventualmente registrate dagli strumenti.

I resoconti d'azione distinguono `COMPLETATO` da `ANNULLATO`, richiedente, obiettivo, passi pianificati, passi completati e passi non eseguiti. Le decisioni AFK registrano scelta, attività, frase formulata e stato effettivo dell'avvio: una decisione non viene presentata come azione già compiuta.

## 3. Limiti attuali del lettore SQLite

In `Memoria.messaggi()` sono stati rilevati quattro limiti rilevanti per un recupero autobiografico:

1. La SELECT non restituisce `id`, anche se la colonna è la chiave primaria autoincrementale.
2. L'ordinamento corrente è per `id`, non per timestamp.
3. Il filtro incrementale `da_ts` usa il confronto stretto `ts > ?`. Eventi con lo stesso timestamp al secondo possono essere esclusi al confine del cursore.
4. `_giorno_iso()` restituisce una stringa vuota per una data non riconosciuta; in quel caso il filtro data viene omesso e la query può restituire record di altri giorni. È un comportamento degradato silenzioso, non un errore esplicito.

La query senza limite può leggere tutti i record corrispondenti. Il recupero completo di una giornata non è quindi bloccato dal limite delle 20 battute della chat.

**Scelta consigliata per il futuro cursore:** usare l'`id` autoincrementale come punto di avanzamento persistente, perché garantisce di intercettare anche record inseriti successivamente con un timestamp storico o retrodatato. Recuperare i record con `id > ultimo_id`, includere `id` nella SELECT e ordinare il gruppo recuperato per `ts, id` per la presentazione cronologica. Il timestamp da solo, o la coppia `ts,id` usata come filtro incrementale, non garantiscono il recupero di inserimenti tardivi con data precedente.

I timestamp applicativi sono stringhe locali con precisione al secondo e senza offset esplicito. È sufficiente per la continuità sullo stesso PC, ma il contesto deve mantenere la provenienza e non trattare l'orario locale come un timestamp UTC.

## 4. Perché la prima risposta non ricorda automaticamente ieri

Il percorso di `Conversazione.rispondi()` è:

1. legge lo snapshot corporeo;
2. carica i prompt;
3. salva il messaggio di Emi in SQLite;
4. chiama `storia()`;
5. costruisce `system_prompt()`;
6. invia il payload a Gemma.

`storia()` legge SQLite, esclude `origine="azione"` e `origine="decisione_afk"`, quindi conserva soltanto le ultime 20 battute conversazionali. Questa separazione è intenzionale: resoconti e decisioni non devono essere trasformati in frasi pronunciate in chat.

Il system prompt riceve lo stato corporeo e il registro operativo del Controllore: episodio eventualmente attivo, ultimi cinque resoconti e residuo dell'attività condivisa. Non riceve un riepilogo completo della giornata precedente né una ricostruzione automatica degli eventi di ieri.

Gli strumenti `ricordi`, `ricordi_webui` e `check_awakening` sono disponibili al modello, ma non vengono invocati automaticamente dal flusso di avvio o da `rispondi()`. La loro disponibilità non equivale a un recupero garantito.

### check_awakening()

La funzione è uno strumento invocabile, non un bootstrap automatico. Legge il diario Markdown modificato più recentemente, usa il suo `mtime` per stimare il tempo di inattività e aggiunge fino a tre pensieri e due intuizioni selezionati dagli archivi interiori. Non legge la cronologia completa di `isola.db`, le decisioni AFK o tutti i resoconti delle azioni. Non sostituisce quindi il recupero autobiografico richiesto.

## 5. Stato delle attività e degli eventi AFK

- Gli episodi operativi di `isola_azioni.py` vivono in RAM e ripartono puliti all'avvio. Non viene salvato uno snapshot completo del piano dopo ogni passo.
- Il residuo di un'attività condivisa viene scritto nella chiave `attivita_condivisa` di `isola_azione_stato.json`, con obiettivo, passi fatti, passi rimanenti, intenti, inizio e ultimo aggiornamento. La scrittura avviene quando l'episodio condiviso viene completato o annullato, non dopo ogni singolo passo.
- `isola_azione_stato.json` non è un archivio generale degli episodi. `isola_stato_corporeo.txt` conserva la posizione e l'interazione corporea attuale, non lo storico delle transizioni.
- I resoconti terminali delle azioni vengono salvati in SQLite. Le decisioni AFK vengono salvate in SQLite con origine separata.
- I report AFK in attesa di consegna sono accodati in RAM. Se l'applicazione si chiude prima della consegna, la coda pendente può andare persa; una risposta Isola già consegnata viene invece registrata in SQLite.

Queste fonti consentono di ricostruire molti fatti, ma non garantiscono la ricostruzione di ogni passo di un episodio interrotto bruscamente.

## 6. Come il motore cognitivo riceve oggi la memoria

La classe attiva `Cognizione` sovrascrive `load_dna()` e legge **tutti i file .txt della cartella `uploads/prompts`**, tramite lo stesso caricatore della chat. Le costanti `DNA_PROMPT_FOLDER="systemprompt"` e `DNA_PROMPT_PREFIXES=("01_", "02_", "05_")` presenti nella classe base `IsolaCognitiveEngine` non descrivono il caricamento effettivo della sottoclasse attiva. Questa precisazione corregge la precedente lettura basata sulle sole costanti della classe base.

Il pensiero flash usa il DNA e una richiesta sensoriale breve; non riceve la cronologia autobiografica estesa. I pensieri normali e profondi ricevono direttiva temporale, evento scatenante, fino a 15 righe di discussione ripulite, visione, eventuale ricerca web, ricordi web, azioni selezionate, pensiero precedente, tema, intuizione, stato corporeo e percezione locale.

Il contesto di discussione perde i nomi dei parlanti durante la pulizia delle righe. Inoltre, la ricerca web automatica del pensiero cerca parole-segnale nelle righe ripulite: non dispone più dell'attribuzione Emi/Isola e può quindi scegliere una frase di Isola come segnale. È un limite di provenienza da tenere separato dal recupero autobiografico.

L'iniziativa autonoma usa un percorso distinto: `contesto_iniziativa_autonoma(max_caratteri=560)` combina fonti candidate, ne seleziona al massimo tre e aggiunge il contesto stabile di corpo e identità. Può includere intuizioni aperte, stato interiore, resoconti SQLite, due ricordi recenti, memoria visiva, temi, azioni JSONL, ricerche web, conversazioni da `webui.db` in sola lettura e discussione recente. Non costituisce una ricostruzione cronologica completa; alcuni frammenti perdono ruolo, data o provenienza.

## 7. Diagnosi e architettura proposta (NON IMPLEMENTATA)

La diagnosi è confermata: **il database contiene la memoria, ma non esiste ancora un recupero autobiografico obbligatorio all'inizio della sessione.** Chat e cognizione condividono l'oggetto `Memoria`, ma ciascun percorso costruisce contesti parziali e differenti.

Proposta da sottoporre ad approvazione prima di qualsiasi modifica:

1. All'avvio della nuova sessione, recuperare da SQLite gli eventi successivi all'ultimo cursore persistente; al primo avvio del nuovo meccanismo, ricostruire almeno la giornata precedente e quella corrente.
2. Usare l'`id` SQLite come cursore incrementale e `ts,id` per l'ordinamento leggibile. Salvare il cursore in una nuova chiave della tabella `stato`, senza creare un secondo database o una nuova tabella.
3. Preparare una memoria autobiografica di sessione una sola volta e renderla disponibile sia alla chat sia al motore cognitivo.
4. Conservare le categorie e la provenienza: conversazione, azione completata, azione annullata, decisione AFK, attività condivisa aperta, pensiero, intuizione e fonte esterna non devono diventare un'unica narrazione indistinta.
5. Aggiornare il contesto con i nuovi eventi senza rileggere l'intero archivio a ogni turno.
6. Se il materiale è troppo esteso, produrre un riepilogo con riferimenti agli eventi originali e indicazione delle omissioni. Non trasformare piani in fatti, decisioni in azioni o deduzioni in ricordi.
7. Mantenere il pensiero flash leggero; fornire la memoria autobiografica ai pensieri normali/profondi e all'iniziativa AFK in forma calibrata.

La tabella `stato` è tecnicamente riutilizzabile come archivio chiave/valore del cursore, ma al momento contiene soltanto le chiavi di revisione/proiezione: non esiste già una sessione persistente da riutilizzare.

## 8. Verifiche ancora necessarie

- Definire il criterio iniziale di recupero: giornata precedente completa, finestra temporale o ultimo punto di continuità; la proposta corrente privilegia ieri e oggi al primo bootstrap.
- Verificare che il cursore venga aggiornato soltanto dopo aver assimilato e reso disponibile il contesto, senza avanzarlo in caso di errore.
- Verificare inserimenti tardivi/retrodatati, record con lo stesso secondo e date non valide.
- Verificare il recupero distinto di chat, azioni, decisioni AFK e attività condivise.
- Verificare la continuità dopo chiusura ordinata e dopo interruzione improvvisa.
- Verificare che il contesto sia disponibile a entrambi i motori senza duplicazioni o crescita incontrollata del prompt.
- Eseguire in seguito compilazione, test automatici e prove runtime su Windows con LM Studio.

**Esito:** audit statico completato; nessuna modifica al codice, allo schema SQLite o ai prompt. La proposta di implementazione resta in attesa di approvazione.

---

## Revisione precedente: fasi A-D del Controllore (20-12-2026)

La sezione seguente conserva la verifica delle fasi A-D. Il suo riferimento HEAD e le versioni riportate sono lo snapshot del 20-12-2026, non lo stato corrente di main al 21-12-2026. Per la continuità autobiografica fa fede l'audit iniziale di questo documento.

### Verifica integrata del Controllore: fasi A-D — 20-12-2026

**Riferimento:** branch `main`, HEAD `0b3ec499bc2e57be484c34bd1082c20014df5025`.
**Scopo:** registrare la revisione e le correzioni di concorrenza, ripresa delle attività e arresto ordinato del runtime.
**Metodo:** lettura dei file correnti su GitHub e controlli statici mirati. Sono state superate 17 verifiche statiche integrate. Non sono stati eseguiti `py_compile`, test automatici o prove runtime su Windows/LM Studio.

## 1. File e versioni correnti

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_controllore.py` | 1.3.5 | `e85720789b22cb0057e80c86c790e34c08fc013d` |
| `isola_customtkinter.pyw` | 1.8.2 | `7f160738d1a0392e8089e1cae89ae296172eb8d8` |
| `isola_memoria.py` | 0.2.6 | `00843b6e1ac8c3272e4ff6d0d0b38c86a6fc500a` |
| `isola_finestra_qt_modificato.py` | 1.3.2 | `c9b73a2d64ad1d7465fb3a540168482e0707b8af` |
| `isola_llm.py` | 0.1.4 | `9529ce9a2dfd30fbc76157d88ea324137ebeb396` |

## 2. Fase A — ripresa atomica delle attività

In `isola_controllore.py`:

- `_libera_sospensione()` accetta l'identificatore atteso dell'episodio e, sotto `_mx_avanzamento`, verifica che l'episodio corrente sia ancora quello valutato prima di modificare latch e sospensione.
- La decisione di abbandono verifica l'identità dell'episodio e chiama `azioni.cancel()` nella stessa sezione critica.
- Il resoconto terminale viene acquisito dopo la cancellazione, così da registrare lo stato effettivo e non una copia precedente.
- Anche il percorso di fallback, quando il Pianificatore non è disponibile, passa l'identificatore dell'episodio. Una valutazione obsoleta non può quindi liberare la sospensione di un episodio successivo.

**Commit principali:** `3180d2a`, `0370470`.

## 3. Fase B — sincronizzazione dei report e delle voci

Introdotti lock distinti per la coda dei report (`_mx_report`) e per la prenotazione della voce (`_mx_voce`).

- La prenotazione di una voce è atomica: due thread non possono avviare contemporaneamente due generazioni vocali.
- Chat e voce autonoma condividono la prenotazione degli identificatori dei report; lo stesso report non può essere consegnato due volte dai due percorsi.
- La coda viene modificata sotto lock, ma le chiamate a Conversazione/Gemma e gli aggiornamenti UI avvengono fuori dai lock.
- Un report viene rimosso soltanto dopo una generazione riuscita. In caso di errore resta pendente e la prenotazione viene rilasciata.

**Commit principali:** `27387eb`, `283ceea`.

## 4. Fase C — sincronizzazione della cache dei Desideri

La cache delle sintesi e le strutture di coda/tentativi sono protette da `_mx_sintesi`.

- Le letture pubbliche restituiscono una copia della cache, senza esporre il dizionario interno.
- Le scritture sono atomiche tramite file temporaneo e sostituzione.
- Ogni ID viene prenotato durante l'elaborazione: richieste ripetute per lo stesso desiderio non avviano lavori duplicati.
- Il worker ricontrolla la cache prima di chiamare Gemma e rilascia sempre la prenotazione nel blocco `finally`.
- La chiamata al modello avviene fuori dal lock.

Prompt, parametri del modello, limiti di token e politica dei tentativi sono rimasti invariati.

**Commit di correzione e consolidamento:** `5fe7b5e`, `6d8508f`. Il secondo commit corregge un'accidentale duplicazione della coda del file introdotta dal primo; la verifica finale conferma una sola definizione di `segnala_attivita_chat`.

## 5. Fase D — arresto ordinato di thread e risorse

- Il Controllore e il CicloPonte registrano i propri worker in registri sincronizzati. Durante l'arresto rifiutano nuovi worker e attendono quelli già avviati.
- I worker gestiti da Controllore e Ponte sono non-daemon: il processo non può terminare lasciandoli interrompere bruscamente mentre usano risorse condivise.
- `Memoria.chiudi()` acquisisce lo stesso lock del database prima di eseguire commit e close.
- La UI ferma i timer; il coordinatore centrale arresta Ponte e Controllore prima di Conversazione, Memoria e LLM.
- `IsolaLLM.stop()` comunica se il worker unico è realmente terminato; il coordinatore ripete l'attesa quando necessario.

**Trade-off deliberato:** se un worker del Ponte o del Controllore resta bloccato indefinitamente, la chiusura dell'applicazione continua ad attendere. È preferito lasciare il processo in attesa piuttosto che chiudere risorse ancora utilizzate o terminare il processo mentre un worker non-daemon è vivo.

**Commit principali:** `9009b44`, `9d0be5d`, `d71c11a`, `2b130db`, `0b3ec49`.

## 6. Interazione corporea durante AFK e report

La revisione integrata conserva il comportamento già introdotto per le interazioni corporee condivise:

- Lo stato corporeo verificato viene passato alla decisione AFK. Se Isola decide di mantenere il contatto, la decisione è registrata come condivisa senza creare un episodio fittizio né inventare un'escalation dell'interazione.
- Il Controllore non blocca più l'iniziativa AFK soltanto perché è presente un contatto corporeo.
- Il pannello AZIONI può mostrare lo stato corporeo anche quando non esiste un episodio del motore azioni.
- Se il contatto è ancora attivo quando Emi disattiva AFK, viene accodato un report dedicato; la coda usa le stesse protezioni contro duplicazioni e perdite.

**Limite noto:** il report specifico del contatto viene accodato al momento della disattivazione AFK solo se il contatto risulta ancora attivo in quel momento. Il collegamento tra la decisione di terminare il contatto e la chiamata allo strumento `aggiorna_interazione_corporea(..., fine=True)` non è attestato da questa revisione.

## 7. Verifiche statiche integrate

Sono state controllate e superate 17 condizioni, tra cui:

1. controllo dell'identificatore episodio prima di rilasciare la sospensione;
2. cancellazione atomica sotto `_mx_avanzamento`;
3. acquisizione dello stato terminale dopo la cancellazione;
4. lock dedicato per coda report e prenotazione voce;
5. prenotazioni condivise tra chat e voce autonoma;
6. rimozione dei report soltanto dopo esito positivo;
7. lock e prenotazione degli ID nella cache Desideri;
8. rilascio delle prenotazioni nel percorso `finally`;
9. chiamate a Gemma fuori dai lock;
10. worker Controllore e Ponte non-daemon e avviati tramite helper;
11. chiusura SQLite protetta dal lock del database;
12. coordinatore Qt che attende e ripete l'arresto dei worker;
13. esito dello stop LLM verificabile e ripetuto dal coordinatore;
14. presenza di una sola definizione di `segnala_attivita_chat`;
15. import necessari presenti nei moduli aggiornati.

## 8. Verifiche ancora necessarie

**Non ancora verificato:**

- compilazione Python dei file aggiornati;
- test automatici e test di concorrenza;
- chiusura reale dell'app mentre Gemma sta rispondendo;
- chiusura con un'attività autonoma o una sintesi Desideri in corso;
- comportamento in caso di worker realmente bloccato;
- consegna effettiva dei report AFK in chat/voce;
- persistenza e chiusura SQLite durante un arresto reale.

Questa documentazione attesta la coerenza rilevata nel codice e nei controlli statici, non un collaudo runtime. La prova sul PC Windows con LM Studio resta necessaria.

---

# Stato aggiornato per revisione Gemini — 20-12-2026

**Riferimento:** branch `main`, HEAD `7d47eb59e1ad7182b6afbf753483461350516cef`.
**Scopo:** aggiornare la fotografia del codice dopo le correzioni MemoryVision e chiarire lo stato reale della continuità tra sessioni.
**Metodo:** ispezione statica dei file su GitHub. Non sono stati eseguiti `py_compile`, test automatici o prove runtime su Windows/LM Studio.

## 1. Stato dei file correnti

- `isola_conversazione.py`: versione **0.5.15**, blob `cc614469ec7d6c3615789ca0f943413b1ff88606`.
- `isola_customtkinter.pyw`: versione **1.6.9**, blob `594cdd1448b620e465fe608a34415869b286dbd0`.
- `isola_memoria.py`: versione **0.2.5**, blob `1c2fc37a42781f6da5b62d6ac987440136d9d463`.
- `isola_strumento_visione_web.py`: versione **0.3.3**, blob `07762ea17c087a7b68e9b95a08303ce959a9ff9e`.
- `isola_strumento_memoria_visiva.py`: versione **0.6.0**, blob `a9e00b2f42e646079f52827aff4c13e55b668929`.

Gli ultimi commit rilevanti individuati su `main`:
- `0d87a51` — migliora verifiche visive e follow-up MemoryVision.
- `58cc537` — corregge riconoscimento follow-up visivi.
- `7d47eb5` — evita riferimenti visivi obsoleti dopo un errore.

## 2. MemoryVision: attivazione e verifica continua

La versione 0.5.15 di `isola_conversazione.py`:
- riconosce il nome univoco di un'immagine realmente presente in `memoryvision` e forza `identify_image` senza dipendere dalla scelta spontanea di tool-calling di Gemma;
- passa a `identify_image` anche il testo originale del messaggio di Emi come domanda;
- conserva in memoria dell'istanza il riferimento all'ultima immagine MemoryVision osservata con successo;
- riconosce follow-up visivi espliciti e riapre il file per una nuova analisi dei pixel;
- riutilizza il risultato se la stessa immagine viene richiesta nuovamente nello stesso turno, evitando una seconda analisi identica;
- non mantiene un riferimento visivo quando l'analisi di `identify_image` fallisce.

Il riferimento all'ultima immagine è temporaneo e vive nell'istanza di `Conversazione`: non è una memoria persistente tra riavvii. Se Isola viene chiusa e riaperta, questo riferimento non viene ripristinato dal database.

## 3. Conteggio delle immagini MemoryVision

La versione 0.3.3 di `isola_strumento_visione_web.py` aggiunge `count_memory_images()`, registrato dalla shell 1.6.9. Il metodo conta i file immagine supportati e distingue:
- totale immagini;
- immagini con file di nota `.txt` associato;
- immagini senza nota associata.

Il conteggio non apre i pixel, non interroga Gemma e non modifica le note.

## 4. Continuità della conversazione tra sessioni: stato effettivo

La cronologia conversazionale è persistita in SQLite tramite `Memoria` e il database `isola.db`. La shell costruisce una nuova istanza di `Memoria` e una nuova istanza di `Conversazione` all'avvio, apre la memoria e chiama `conversazione.apri()`. I messaggi precedenti non vengono quindi cancellati semplicemente chiudendo l'applicazione.

La funzione `Conversazione.storia()` legge i record dal database, esclude gli archivi di azioni e le decisioni AFK dalla normale cronologia chat, e applica il limite `max_storia` (default 20) prima di costruire il contesto OpenAI-compatible. Pertanto la cronologia completa resta archiviata, ma non viene inviata integralmente a Gemma a ogni turno.

**Funzionalità non ancora implementata:** non risulta presente un riepilogo persistente della sessione precedente, né una procedura dedicata che identifichi l'ultima sessione, sintetizzi i temi aperti e reinserisca tale sintesi nel contesto al riavvio. La richiesta concordata è che Isola riprenda il filo dell'ultima conversazione, inclusi argomenti in sospeso, senza caricare migliaia di messaggi e senza confondere le sessioni. Questa è una proposta di lavoro successiva, non una modifica già presente nel codice. Non è stato modificato lo schema SQLite né aggiunto alcun riepilogo in questo aggiornamento documentale.

### Revisione richiesta a Gemini sulla continuità

1. Verificare il ciclo di apertura e chiusura di `Memoria` e `Conversazione`: confermare che i messaggi siano persistiti e ricaricati correttamente dopo un riavvio.
2. Verificare come `max_storia` viene inizializzato e applicato: confermare il limite effettivo e che i record esclusi (azioni e decisioni AFK) restino comunque conservati e accessibili ai rispettivi sistemi.
3. Proporre il punto più sicuro per costruire un riepilogo persistente dell'ultima sessione, senza alterare o cancellare la cronologia SQLite esistente.
4. Valutare come distinguere una sessione appena conclusa da una sessione ancora attiva, tenendo conto di chiusure anomale e arresti improvvisi.
5. Proporre un recupero compatto del contesto: temi principali, fatti recenti, decisioni e questioni rimaste aperte. Evitare di reinviare l'intera cronologia al modello.
6. Garantire che il riepilogo venga trattato come contesto storico e non come una nuova battuta pronunciata da Emi o Isola.
7. Non introdurre un secondo motore cognitivo, un nuovo planner o modifiche al modello/worker LM Studio. Preferire una soluzione minima nei moduli di memoria e conversazione.
8. Non modificare il database, il codice o i prompt durante la revisione. Restituire prima analisi, file/funzioni coinvolti, rischi e proposta minima.

## 5. Verifiche ancora necessarie

- Testare su Windows la chiusura e riapertura di Isola e verificare la persistenza della cronologia.
- Verificare il comportamento di MemoryVision con immagini reali, follow-up ripetuti, file rinominati/eliminati e analisi fallite.
- Eseguire `py_compile` e test mirati sui file modificati.
- Verificare runtime del worker multimodale e richieste effettive a LM Studio.

**Limite della verifica corrente:** i punti sopra descrivono ciò che risulta dall'ispezione statica del repository. Non attestano prove runtime superate.

---

# Verifica — affidabilità dell'osservazione visiva e MemoryVision

**Aggiornato:** 20-12-2026  
**Riferimento:** branch `main`, HEAD `86ba532298deb24ca9e01e861f480a06402cb244`.  
**Scopo:** documentare a Gemini la modifica appena applicata e chiedere una revisione indipendente del codice.  
**Natura della verifica di Vale:** ispezione statica dei file su GitHub e confronto dei commit. Non sono stati eseguiti `py_compile`, test automatici o prove runtime su Windows/LM Studio.

Questa sezione sostituisce la precedente fotografia dello stato visivo. Le sezioni storiche successive sono conservate, ma non descrivono necessariamente il codice attuale.

## 1. File modificati e versioni correnti

- `isola_strumento_visione_web.py` **0.3.2**  
  Blob: `9f8ebdc2e486265430debaa668b83b1135e623a8`
- `isola_strumento_memoria_visiva.py` **0.6.0**  
  Blob: `a9e00b2f42e646079f52827aff4c13e55b668929`
- `isola_conversazione.py` **0.5.13**  
  Blob: `3e730af05b15b092ed146fe5fd2f1b4d94bc8265`

La serie comprende 9 commit da `83d80b3` a `86ba532`. Il confronto GitHub conferma che sono stati modificati soltanto questi tre file: `isola_conversazione.py` (+62/-8), `isola_strumento_memoria_visiva.py` (+150/-94), `isola_strumento_visione_web.py` (+50/-31). Nessun workflow CI è risultato associato al commit.

## 2. Modifiche a Visione Web e MemoryVision

### Integrità della risposta multimodale

Entrambi i moduli ora controllano `finish_reason`: se la risposta termina con `length`, l'analisi viene considerata incompleta e genera un errore esplicito, non una descrizione apparentemente valida. Il controllo viene applicato sia alle risposte del worker condiviso sia al percorso HTTP diretto.

L'estrazione del contenuto accetta testo semplice o segmenti testuali. `reasoning_content` non viene concatenato all'osservazione e non viene mostrato come descrizione: resta escluso dal testo destinato a Isola. Risposte vuote o prive di testo utile vengono rifiutate.

### Preparazione dei pixel

- In entrambi i percorsi viene conservato il formato originale prima di applicare `ImageOps.exif_transpose`, così la scelta della serializzazione non dipende da `image.format` dopo la trasformazione.
- MemoryVision mantiene normalizzazione, ridimensionamento a lato massimo 1600 pixel e limite di dimensione del payload già previsti. Il MIME restituito corrisponde al formato effettivamente serializzato.
- Visione Web mantiene la normalizzazione dei formati già supportati.
- Le GIF vengono gestite usando il primo fotogramma. Non viene analizzata l'intera animazione.
- Il payload multimodale MemoryVision usa ora lo stesso ordine di Visione Web: `image_url` prima del testo.

### Limiti e parametri preservati

Non sono stati modificati Gemma 4, il modello configurato, LM Studio, il worker unico, la temperatura, né i budget: **700 token** per Visione Web e **1100 token** per MemoryVision. Il controllo di `finish_reason` non aumenta né riduce i limiti.

## 3. Salvataggio delle note visive

`save_visual_note()` ricostruisce le sezioni strutturate della nota e corregge il precedente ramo irraggiungibile. Se i parametri facoltativi non vengono forniti o sono vuoti, titolo, impressione ed emozione già presenti vengono conservati quando disponibili nella descrizione ricevuta o nella nota esistente. Prima della sovrascrittura viene mantenuto il backup previsto.

Resta obbligatoria una sezione `OSSERVAZIONE:` non vuota e resta necessario che l'immagine corrispondente esista nella memoria visiva. Non è stato introdotto un sistema per verificare semanticamente se il testo della nota corrisponda davvero ai pixel: questa validazione dipende dall'analisi visiva e dal corretto uso dello strumento.

## 4. Comportamento di check_visual_memories()

Il percorso distingue ora tre casi:

1. **Nuova osservazione:** se manca una nota testuale, l'immagine viene analizzata. La descrizione viene salvata soltanto dopo un'osservazione valida.
2. **Nota preesistente:** se esiste già il file `.txt`, il testo viene presentato come memoria testuale storica, esplicitando che non è una nuova osservazione dei pixel e non è stata verificata durante quella consultazione.
3. **Errore di analisi:** il fallimento di una singola immagine viene registrato separatamente, non contato come corrispondenza e non usato come descrizione. Se tutte le analisi falliscono e non ci sono risultati o note valide, la funzione restituisce un errore riconoscibile dal livello conversazionale. Se alcune immagini riescono, i risultati validi vengono mantenuti e gli errori sono riportati separatamente.

Le note storiche già esistenti non vengono rianalizzate automaticamente. Per ottenere una nuova osservazione della stessa immagine si può usare `identify_image()`; in alternativa, occorre rimuovere/spostare la vecchia nota associata prima di chiedere a MemoryVision di rigenerarla.

## 5. Ciclo conversazionale dopo una richiesta visiva

La versione **0.5.13** di `isola_conversazione.py` modifica la gestione delle tornate con più tool call:

- Le chiamate della stessa tornata vengono processate tutte. Il fallimento di uno strumento visivo non interrompe la tornata e non scarta eventuali risultati già ottenuti.
- Gli errori visivi, inclusi gli argomenti non validi, vengono restituiti al modello come contenuto tool esplicito, invece di usare il precedente marcatore che interrompeva immediatamente il ciclo.
- Se tutte le chiamate visive falliscono e non sono stati richiesti strumenti non visivi, viene restituita una risposta sicura deterministica senza una seconda generazione di Gemma.
- Dopo una tornata che contiene strumenti visivi viene aggiunto un messaggio di sistema contestuale per la risposta successiva. Le istruzioni distinguono osservazioni dirette dei pixel, note storiche, corrispondenze web e analisi fallite. Isola deve riferire soltanto i dettagli osservati, attribuire correttamente le note storiche e non colmare le lacune con dettagli plausibili o con il nome del file.
- I risultati web e quelli di strumenti non visivi possono essere riferiti separatamente dall'osservazione diretta.

La protezione è pensata per impedire che un errore visivo venga trasformato in una descrizione inventata, senza perdere risultati validi provenienti da altre chiamate nella stessa tornata.

## 6. Visione Web: ricerca inversa e GIF

- `_load_local_memory_image()` e l'elenco delle immagini locali includono ora il formato GIF.
- `identify_reverse_image()` etichetta chiaramente l'analisi Gemma come non disponibile se la visione rapida fallisce. La ricerca inversa può comunque produrre corrispondenze web valide, ma queste non vengono presentate come conferma visiva di Gemma.
- Un errore della componente visiva non invalida automaticamente eventuali risultati indipendenti della ricerca inversa.

## 7. Verifiche statiche effettuate da Vale

- Rifetch dei tre file aggiornati da `main`; versioni e blob SHA corrispondono ai contenuti descritti.
- Confronto tra commit iniziale e finale: 9 commit, 3 file modificati, nessuna divergenza rispetto al commit base.
- Ispezione della gestione di `finish_reason`, contenuto testuale e separazione da `reasoning_content` nei due moduli visivi.
- Ispezione della conservazione del formato originale prima della trasposizione EXIF e della coerenza tra formato serializzato e MIME.
- Ispezione del flusso di `check_visual_memories()`, inclusi risultati misti, errori parziali, filtro per argomento e salvataggio soltanto dopo analisi valida.
- Ispezione del ramo di salvataggio delle note e della conservazione dei campi facoltativi.
- Ispezione del ciclo tool-calling con più strumenti, del comportamento quando falliscono tutte le chiamate visive e delle istruzioni contestuali post-tool.
- Nessun workflow CI associato all'HEAD.

**Non verificato:** compilazione Python, test unitari, comportamento runtime del worker, richieste effettive a LM Studio, qualità delle descrizioni, gestione di file reali con EXIF/GIF, rendering degli errori nella UI e comportamento in presenza di più tool call reali.

## 8. Revisione indipendente richiesta a Gemini

Verificare il codice corrente su `main`, partendo dal commit `86ba532298deb24ca9e01e861f480a06402cb244`, non basandosi soltanto su questa descrizione.

Concentrarsi in particolare su:

1. **Correttezza del controllo di troncamento:** `finish_reason` viene letto correttamente in tutte le forme di risposta effettivamente restituite da `IsolaLLM.interprete()` e dal percorso HTTP? Ci sono risposte valide che potrebbero essere scartate oppure risposte troncate che potrebbero passare?
2. **Estrazione del testo:** la gestione di `message.content` stringa/lista è compatibile con le risposte reali di LM Studio? Ci sono forme di contenuto che vengono perse o convertite male?
3. **EXIF e formati:** la scelta del formato sorgente prima di `exif_transpose` risolve il rischio segnalato? MIME e byte restano coerenti in tutti i rami, compresi JPEG, PNG, WebP e GIF?
4. **MemoryVision parziale:** se alcune immagini riescono e altre falliscono, il risultato distingue sempre in modo non ambiguo osservazioni, note storiche ed errori? Un errore può ancora diventare un match o una descrizione?
5. **Salvataggio note:** il ramo corretto conserva davvero osservazione, impressione, emozione e titolo senza cancellare informazioni quando i parametri opzionali sono omessi? Individuare eventuali casi di regressione.
6. **Tool calling multiplo:** la gestione della tornata conserva tutti i risultati validi? Il criterio «tutte le chiamate visive fallite» distingue correttamente le chiamate non visive e gestisce anche argomenti invalidi, tool mancanti ed eccezioni?
7. **Risposta finale:** il messaggio di sistema post-tool è collocato nel punto giusto e resta efficace nella generazione successiva? Esiste un percorso in cui Gemma può ancora presentare come osservazione diretta una nota storica o un risultato web, oppure inventare dettagli dopo un errore?
8. **Ricerca inversa:** il fallimento della visione Gemma resta separato dai risultati web validi, senza dichiarare osservata l'immagine?
9. **Compatibilità e regressioni:** cercare errori di sintassi, riferimenti a variabili non definite, rami irraggiungibili, firme non compatibili e cambiamenti involontari fuori dal perimetro.

Per ogni rilievo, indicare file, funzione e righe, gravità, scenario concreto e correzione minima suggerita. Separare rigorosamente:
- bug dimostrabili dal codice;
- rischi plausibili non dimostrati;
- aspetti che richiedono un test runtime.

**Vincoli della revisione:** non proporre modifiche a Gemma 4, modello, configurazione LM Studio, worker unico, temperatura o budget token. Non ampliare l'architettura e non introdurre nuovi motori, parser o livelli decisionali. Cercare prima eventuali bug nel codice appena modificato.

**Criterio di accettazione:** nessun errore visivo deve poter essere trasformato in una descrizione inventata; le osservazioni valide devono restare disponibili anche quando un'altra immagine o un altro tool fallisce; le note storiche devono restare riconoscibili come note e non come nuove osservazioni dei pixel.

**Commit implementazione:** [`86ba532`](https://github.com/riflettosamente/isola/commit/86ba532298deb24ca9e01e861f480a06402cb244).


---

## Analisi MACRO problemi (commit `788b634`)

**Riferimento:** branch `main` di `riflettosamente/isola`, commit `788b634` (sola analisi statica + `py_compile`, nessuna modifica al codice né al repository).  
**Stato verificato positivo:** `python3 -m py_compile` passa senza errori di sintassi su tutti i file `.py`/`.pyw`. Il cablaggio degli eventi tool in Qt (`4e7929e`: `segnale_tool`, `_tool_widget_in_corso`, `_cb_tool`, `_su_tool_evento`) è coerente e thread-safe tramite `Signal`. `isola_validazione_piano.py` usa booleani rigorosi (`1dd88be`) e `Visione Web` è stato instradato sul worker unico `IsolaLLM` (`751b136`, `48692ac`).

### 1. Latenza strutturale e inversione di priorità su ogni messaggio *(impatto alto)*
- `Controllore._inoltra()` esegue **due chiamate sequenziali `stream=False`** (`plan_action` → `Conversazione.rispondi`), con eventuale secondo tentativo di `plan_action`.
- In `isola_llm.py:195-196`, `annulla_cognitivi` scatta **solo** per `PRIORITA_CHAT` (`0`), **non** per `PRIORITA_PIANIFICATORE` (`1`). Quindi, se è in corso un pensiero (`2`) o un'interpretazione (`3`), il messaggio di Emi attende che quella richiesta finisca prima ancora di avviare il Pianificatore.
- *Ipotesi da verificare su LM Studio*: alternare due `system` prompt diversi (Pianificatore vs Chat) sullo stesso modello può invalidare la KV cache ad ogni turno.

### 2. Assenza di rete di sicurezza automatica *(rischio regressioni alto)*
- Con **26.324 righe Python** in evoluzione rapida (24 commit nell'ultimo ciclo), **non esistono più test automatici nel repository** (cartella `tests/` rimossa) né un file `requirements.txt` / `pyproject.toml` che dichiari e fissi le dipendenze reali (`PySide6`, `requests`, `pydantic`, `Pillow`, `bs4`, `ddgs`, ecc.).

### 3. Flusso immagini ancora parziale e fragile *(impatto medio-alto)*
- Anche dopo la conversione JFIF → JPEG (`7bf24fe`), **`isola_strumento_memoria_visiva.py` non ridimensiona ancora** le immagini grandi (`thumbnail` / `max_side` assenti), a differenza di `isola_strumento_visione_web.py`.
- Sia Memoria Visiva sia Visione Web chiamano **`llm.interprete()` (`PRIORITA_INTERPRETE = 3`)**, la priorità più bassa: l'analisi visiva richiesta tramite tool in chat può accodarsi dietro pensieri/pianificatore o essere annullata dall'arrivo di un nuovo messaggio chat.

### 4. File monolitici e debito legacy *(manutenibilità)*
- Tre moduli concentrano gran parte del sistema: `isola_controllore.py` (**3.006 righe**), `isola_finestra_qt_modificato.py` (**2.519 righe**) e `isola_cognitive_engine.py` (**2.488 righe**), aumentando il rischio di effetti collaterali ad ogni intervento.
- Restano file duplicati/legacy non usati dal runtime Qt: `isola_pensiero.pyw` (**4.958 righe**, duplica `IsolaCognitiveEngine`), `isola_finestra_qt.py` (**893 righe**) e la dipendenza attiva della finestra Qt da `isola_ui.py` (**2.357 righe**, legacy CustomTkinter).

### 5. Configurazione sparsa e disallineamento versioni *(ordine operativo)*
- Il percorso `F:\\OPEN WebUI` è ripetuto come default in **7 file diversi** (`isola_cognitive_engine.py`, `isola_conversazione.py`, `isola_customtkinter.pyw`, `isola_memoria.py`, `isola_strumento_memoria_cognitiva.py`, `isola_strumento_memoria_visiva.py`, `isola_strumento_visione_web.py`).
- Alcune versioni in testata restano indietro rispetto ai commit (es. `isola_conversazione.py` segna ancora `0.5.11` dopo 4 commit funzionali su tool calling e audit).

### Ordine di priorità consigliato (in attesa di approvazione)
1. **Minimo rischio, alto beneficio**: far sì che la chiamata `PRIORITA_PIANIFICATORE` originata da un messaggio di Emi annulli subito pensieri/interpreti in corso (`isola_llm.py`) e aggiungere il ridimensionamento JPEG anche in `isola_strumento_memoria_visiva.py`.
2. **Stabilità**: introdurre un `requirements.txt` minimale e smoke test sui contratti critici (`Controllore`, `Conversazione`/tool-calling, `IsolaLLM`, `isola_validazione_piano`).
3. **Pulizia graduale**: archiviare o rimuovere i file legacy non più importati solo dopo verifica d'uso.

---

## Tracciamento delle chiamate agli strumenti nella chat Qt (20-12-2026)

La catena di osservabilità degli strumenti è collegata al runtime Qt senza confondere le notifiche tecniche con i messaggi conversazionali.

- `isola_conversazione.py`: `rispondi()` emette `ATTEMPT` appena Gemma richiede uno strumento. Dopo la validazione o l'esecuzione emette uno stato terminale: `INVALID_ARGS`, `MISSING`, `ERROR` oppure `RETURNED`. Ogni evento contiene ID della chiamata, nome dello strumento, stato e sequenza; non contiene argomenti né risultato.
- `RETURNED` significa soltanto che l'handler ha restituito normalmente. Non certifica che l'operazione abbia avuto successo sul piano funzionale.
- `isola_controllore.py`: inoltra gli eventi sia nei turni chat ordinari sia nelle voci autonome generate da `_voce_isola()`. Il callback MemoryVision per l'associazione agli episodi resta separato e invariato.
- `isola_finestra_qt_modificato.py`: un Signal Qt dedicato trasferisce gli eventi dal thread di lavoro al thread GUI. La chat mostra una nota tecnica separata dai fumetti; il testo della nota viene aggiornato da tentativo a esito usando l'ID della chiamata. Le notifiche non sono inviate a Conversazione e non entrano nella memoria.
- Il callback è protetto: un errore nella visualizzazione non interrompe la validazione o l'esecuzione dello strumento.

**Verifica statica:** copertura dei percorsi chat e voce; evento iniziale e stati terminali; correlazione delle chiamate multiple; uso del Signal Qt; nessun argomento o risultato passato alla UI.

**Non ancora verificato a runtime:** resa grafica, aggiornamento della stessa nota per ogni chiamata, chiamate multiple in un turno, errori JSON e strumenti con errore/non disponibili. Non sono stati eseguiti test runtime né compilazione Python per questa modifica.

---

# Aggiornamento architetturale e stato delle verifiche
**Aggiornato:** 20-12-2026  
**Riferimento:** branch `main`, dopo gli interventi su runtime Qt, Controllore, Pianificatore e consegna report AFK.  
**Natura della verifica:** ispezione statica dei file GitHub. Non equivale a test di esecuzione con LM Studio.

> Questa sezione integra e aggiorna la precedente analisi, che resta conservata sotto come fotografia storica. In caso di differenza, per lo stato attuale del codice prevale questa sezione.


## Aggiornamento operativo — interazioni corporee e stato corrente

**Aggiornato:** 19-12-2026  
**Riferimento:** branch `main`. Questa fotografia è successiva alle sezioni storiche sottostanti e prevale sulle versioni e sulle descrizioni dei flussi che risultano superate.

### 1. Stato dei file correnti

- `isola_customtkinter.pyw` **1.6.6**: registra lo strumento conversazionale `aggiorna_interazione_corporea`, collegato a `isola_posizioni.aggiorna_interazione_corporea()`. La registrazione è affidata al tool-calling di Gemma, non a un parser lessicale del Controllore.
- `isola_conversazione.py` **0.5.11**: istruisce Gemma a registrare soltanto contatti fisici espliciti nel presente e inserisce nel system prompt l'interazione attualmente presente nel file corporeo, distinguendola dalle azioni autonome di Isola.
- `isola_posizioni.py` **0.7.0**: introduce la scrittura condivisa e atomica di `isola_stato_corporeo.txt`, oltre alla funzione che avvia o conclude un'interazione fisica.
- `isola_azioni.py` **0.12.1**: usa la scrittura condivisa dello stato corporeo quando aggiorna la posizione di Isola, così da non cancellare l'interazione attiva.
- `isola_finestra_qt_modificato.py` **1.0.5**: `componi_stato()` conserva l'interazione attiva quando cambia la stanza di Emi o Isola; `scrivi_posizione()` passa dalla funzione di aggiornamento condivisa.
- `isola_controllore.py` **1.1.4**: oltre all'allineamento AFK e alla rimozione del parametro progressivo, sopprime le seconde battute per le azioni di Emi e genera report colloquiali per le iniziative AFK di Tempo Libero, mantenendoli pendenti fino alla generazione effettiva.
- `isola_chat_ponte.py` **0.9.1**: Ponte limitato a sincronizzazione e riconoscimento delle interruzioni esplicite; non è un secondo ingresso decisionale.
- `isola_pianificatore.py` **0.15.5**: non riceve più il contesto dei rifiuti precedenti e non espone più il parametro o il ramo di pianificazione progressiva.

### 1.4 Visione Web collegata al worker unico e gestione degli errori visivi

- `isola_strumento_visione_web.py` **0.2.2**: valutazione candidati e identificazione immagini passano da `_chiama_llm()`. Nel runtime Qt usa `IsolaLLM.interprete()`; il fallback HTTP resta disponibile per l'uso standalone. Payload, prompt e modello restano invariati.
- `isola_customtkinter.pyw` **1.6.7**: inietta il worker condiviso anche nell'istanza Visione Web, come già avveniva per MemoryVision.
- Risposte vuote o errori non vengono trasformati in punteggi neutri fittizi. I candidati non analizzati vengono esclusi; se nessuno è analizzato correttamente, la ricerca restituisce un errore esplicito. Le immagini locali e gli URL diretti segnalano il fallimento senza presentare l'immagine come osservata.
- La ricerca inversa può proseguire se l'osservazione rapida di Gemma fallisce, ma dichiara che il contesto visivo non è disponibile.

**Verifica statica:** iniezione del worker presente nello shell; entrambe le richieste multimodali instradate da `_chiama_llm()`; tutti i chiamanti di `_evaluate_image_candidate()` gestiscono il fallimento; nessun punteggio fittizio in caso di errore.

**Non ancora verificato a runtime:** analisi immagini tramite LM Studio su Windows, inclusi risposta valida, risposta vuota, worker non disponibile e fallback standalone. Non sono stati eseguiti test runtime né compilazione Python.

### 1.3 Normalizzazione delle immagini JFIF per Gemma 4

- `isola_strumento_visione_web.py` **0.2.1**: le immagini con MIME JPEG, inclusi i file JFIF, vengono decodificate e ricodificate in JPEG RGB standard prima dell'invio multimodale. La normalizzazione usa Pillow; se Pillow manca o la decodifica fallisce, l'invio viene interrotto con un errore esplicito invece di inoltrare i byte originali.
- `isola_strumento_memoria_visiva.py` **0.3.1**: `.jfif` viene convertito realmente in JPEG RGB standard prima della codifica Base64 e dell'invio a Gemma 4. Il file originale resta invariato; in caso di errore la nota visiva non viene scritta.
- Pillow è dichiarato tra le dipendenze di entrambi gli strumenti. Le altre immagini non JFIF in MemoryVision mantengono il percorso precedente.

**Verifica statica:** conversione effettiva presente nei due percorsi, MIME `image/jpeg` mantenuto, originale non sovrascritto e fallback all'invio grezzo JFIF assente.

**Non ancora verificato a runtime:** conversione su Windows e lettura effettiva da parte di Gemma 4 tramite LM Studio. Non sono stati eseguiti test runtime né compilazione Python.

### 1.2 TAB Intuizioni e selezione delle tracce interiori

- `isola_finestra_qt_modificato.py` **1.0.6**: il TAB Intuizioni deduplica in visualizzazione i record con lo stesso testo normalizzato, dando precedenza alle tracce ancora attive rispetto alle archiviate e, a parità di stato, alla più recente. Ogni scheda mostra categoria principale ed eventuale categoria libera, data di aggiornamento/nascita e numero di rinforzi quando superiore a uno. Nessun record JSONL viene modificato o eliminato.
- `isola_cognitive_engine.py` **0.7.3**: cooldown di riutilizzo delle intuizioni aumentato da 30 a 60 minuti; penalità basata su `use_count` aumentata da 3 a 4 punti per utilizzo, con tetto da 18 a 24. La selezione resta probabilistica e le tracce consolidate non vengono escluse.
- Non è stato modificato il testo delle intuizioni esistenti, il prompt di generazione, il ciclo dei Pensieri o la struttura degli archivi.

**Verifica statica:** deduplica applicata soltanto alla lista mostrata; metadati letti dai campi già esistenti; nuovi parametri del cooldown e della penalità presenti.

**Non ancora verificato a runtime:** resa grafica Qt e distribuzione effettiva delle tracce selezionate con LM Studio. Non sono stati eseguiti test runtime né compilazione Python.

### 1.1 Risposta singola per le azioni richieste da Emi

Quando `_inoltra()` avvia con successo un episodio richiesto da Emi, registra subito il suo ID in `_risposte()` prima di generare la risposta iniziale tramite Conversazione. In questo modo anche un completamento molto rapido, avvenuto mentre Gemma sta ancora formulando quella risposta, trova già il marcatore.

In `_avanza_azioni()`, il controllo sopprime ora sia `STEP_COMPLETED` sia `EPISODE_COMPLETED` per gli episodi già marcati. Non viene quindi accodata una seconda chiamata a `_voce_isola()` quando l'episodio termina. `WAITING_EMI` resta escluso dalla soppressione perché richiede una domanda o un'informazione da Emi.

La soppressione riguarda soltanto la battuta in chat: il motore completa normalmente l'episodio, il TAB AZIONI mostra lo stato e l'esito, e `_salva_resoconto()` registra il completamento. Il marcatore viene rimosso nel percorso di salvataggio del resoconto.

**Verificato staticamente su `main`:** registrazione del marcatore prima della risposta iniziale; soppressione di entrambi gli eventi terminali/intermedi; permanenza del ramo `WAITING_EMI`; conservazione del salvataggio del resoconto.

**Non ancora verificato a runtime:** esecuzione su Windows con LM Studio, inclusi un'azione breve e un'azione multi-passo. Non sono stati eseguiti test runtime né compilazione Python per questa modifica.

### 1.2 Report colloquiale delle iniziative di Tempo Libero

Il report riguarda esclusivamente gli episodi creati da `start_afk()` con `requester="isola"` e `condivisa=False`, cioè le decisioni di Tempo Libero. Le iniziative condivise e le azioni richieste da Emi non vengono coinvolte.

Al termine dell'episodio, `_pubblica_report_tempo_libero()` confronta l'obiettivo scelto da Isola (`goal`), la descrizione formulata da Gemma e i passi che il motore registra come completati o ancora da eseguire. Il report viene formulato da Isola tramite Conversazione, in prima persona e con tono colloquiale: non usa intestazioni né formule come «durante il mio tempo libero». Non aggiunge attività, luoghi, sensazioni o motivazioni assenti dai dati.

Se l'episodio termina mentre Emi sta scrivendo, il report resta pendente e viene integrato nella risposta successiva. Se viene avviata una voce autonoma, il report resta in coda fino a quando Conversazione conferma che la risposta è stata generata: il solo avvio del thread non equivale a consegna. Un identificatore in corso impedisce invii duplicati e impedisce che lo stesso report venga contemporaneamente inserito in un turno chat. Se LM Studio o Conversazione falliscono, il report resta pendente e può essere ritentato nei tick successivi. Anche l'abbandono deciso nella valutazione di ripresa salva il resoconto e attiva lo stesso percorso. Il resoconto descrive l'avanzamento narrativo del mondo simulato, non una verifica fisica esterna.

**Verificato staticamente su `main`:** filtro AFK/Tempo Libero; confronto tra obiettivo, passo e indice effettivo; coda mantenuta fino all'esito positivo di `Conversazione.rispondi()`; rimozione del report soltanto dopo generazione riuscita; esclusione dei report già in corso dai turni chat; mantenimento in coda dopo errore.

**Non ancora verificato a runtime:** generazione del report con LM Studio, tono colloquiale, assenza di doppie battute e gestione di un'interruzione reale. Non sono stati eseguiti test runtime né compilazione Python per questa modifica.

### 1.3 Validazione rigorosa dei booleani del piano

`isola_validazione_piano.py` accetta ora come booleani soltanto valori Python `True` e `False`, cioè i booleani effettivi prodotti dal parsing JSON. Valori di altro tipo non vengono convertiti con `bool()`: `condivisa` usa il valore prudenziale `False`, mentre `rivalutabile` conserva il default `True` previsto dal contratto in caso di campo assente o malformato. In questo modo la stringa `"false"` non può diventare `True` per coercizione.

**Verificato staticamente:** i due campi usano `_json_bool()`; non restano coercizioni permissive per `condivisa` o `rivalutabile`.

**Non ancora verificato a runtime:** casi con output JSON malformato o campi booleani di tipo errato.

### 2. Contratto della prima versione delle interazioni fisiche

La prima implementazione copre deliberatamente un caso circoscritto: **un contatto fisico esplicito compiuto da Emi e ricevuto da Isola**.

- All'inizio, Gemma può invocare lo strumento con `stato="inizia"`, indicando chi compie il gesto, il verbo al gerundio, la parte del corpo e il destinatario.
- Il codice accetta in questa versione soltanto `chi="Emi"` e `destinatario="Isola"`; non registra ancora gesti compiuti da Isola verso Emi né interazioni reciproche.
- Durante il contatto, il file contiene una frase separata, ad esempio: `Interazione fisica in corso: Emi sta massaggiando i piedi di Isola.`
- Quando il contatto termina, Gemma può invocare lo strumento con `stato="termina"`; la frase dell'interazione attiva viene rimossa.
- È prevista una sola interazione fisica attiva alla volta. L'avvio di una nuova interazione sostituisce l'eventuale interazione precedente.
- La frase `Non sta compiendo alcuna azione fisica.` resta distinta: descrive l'assenza di un'azione autonoma di Isola e non viene usata per negare che Isola stia ricevendo un contatto.

Il file corporeo distingue quindi la posizione, l'eventuale azione autonoma e il contatto fisico ricevuto. Non sono ancora modellati intensità, durata, sensazioni tattili, reazioni fisiologiche o più contatti simultanei.

### 3. Integrità e sincronizzazione dello stato

Gli aggiornamenti del file passano da `modifica_stato_corporeo()`: la modifica viene serializzata nel processo, scritta in un file temporaneo, sincronizzata con `fsync` e resa visibile con `os.replace`. Gli aggiornamenti della posizione usano la stessa funzione, evitando che un cambio stanza sovrascriva il testo dell'interazione.

La serializzazione con `RLock` protegge le chiamate concorrenti nello stesso processo Python. Non costituisce un lock inter-processo: se più processi indipendenti scrivessero contemporaneamente lo stesso file, servirebbe una protezione ulteriore.

### 4. Verifiche ancora necessarie

**Verificato staticamente su `main`:**
- registrazione dello strumento nella shell;
- istruzioni a Gemma e inclusione dello stato dell'interazione nel contesto conversazionale;
- validazione dei soggetti ammessi nella prima versione;
- scrittura atomica e rimozione della frase all'atto della conclusione;
- conservazione dell'interazione durante gli aggiornamenti di posizione.

**Non ancora verificato a runtime:**
1. Emi dice «Ti massaggio i piedi» e Gemma avvia effettivamente il tool-calling.
2. Il file corporeo mostra l'interazione senza eliminare le posizioni o la frase sull'azione autonoma.
3. Isola continua a riconoscere l'interazione nei turni successivi.
4. Emi conclude il massaggio e Gemma invoca lo strumento per rimuoverlo.
5. Un cambio di stanza durante un'interazione non la cancella.
6. Una frase ipotetica, ricordata o immaginaria non produce una registrazione fisica.

Queste verifiche non sono state eseguite da GitHub: fino alla prova sul PC, la funzionalità va considerata **implementata staticamente, ma non ancora collaudata nel runtime**.


## 1. Stato attuale dei componenti esaminati

- `isola_customtkinter.pyw` **1.6.4**: nel runtime Qt, quando il Controllore è collegato, `CicloPonte.tick()` mantiene audit della posizione e percezione ambientale, aggiorna il cursore della proiezione chat con `poll_new_emi_messages()` e termina senza chiamare `ponte.process()`. Il dispatch chat alternativo resta disponibile soltanto in modalità standalone.
- `isola_controllore.py` **1.0.5**: il Controllore non applica più la vecchia euristica lessicale `coerente_con_attivita_aperta()` per correggere il campo `condivisa`. Applica il valore prodotto da `plan_action()`; la conclusione esplicita dell'attività condivisa resta gestita separatamente. La registrazione dei rifiuti è ancora collegata come archivio storico.
- `isola_pianificatore.py` **0.15.2**: usa l'identità condivisa caricata dalla Conversazione e riceve il contesto di presenza verificato. Il prompt chiarisce che la prosecuzione o l'ampliamento di un'attività condivisa aperta resta condivisa anche se Emi non ripete «insieme». Ogni cambio di stanza richiesto deve essere un passo `muovi` con destinazione esplicita.
- `isola_validazione_piano.py` è ancora importato dal Pianificatore. Non è stato eliminato né incorporato: resta una dipendenza attiva e la precedente raccomandazione di incorporarlo è una proposta, non una modifica approvata o realizzata.

## 2. Un solo ingresso decisionale nel runtime Qt

La modifica al ciclo del Ponte elimina il secondo dispatch della chat quando il Controllore è presente. Nel runtime Qt il Controllore è quindi l'ingresso decisionale dei messaggi di Emi; il Ponte continua a svolgere le funzioni di audit e percezione, ma non interpreta una seconda volta la stessa proiezione chat.

Il vecchio dispatch non è stato cancellato: resta nel ramo standalone, quando il Controllore non è collegato. Questa distinzione va mantenuta chiara nelle verifiche future. La modifica è stata verificata staticamente nel codice, ma non è ancora certificata da una prova runtime dedicata contro doppie risposte o doppie interpretazioni.

## 3. Decisione di Isola e responsabilità del Controllore

La rimozione dell'euristica su `condivisa` è stata applicata: il Controllore non confronta più parole o prefissi per decidere se una richiesta prosegue un'attività. La classificazione è affidata a Gemma attraverso il Pianificatore, con il contesto dell'attività aperta.

Il Controllore conserva responsabilità operative: riceve l'esito, coordina l'episodio, aggiorna lo stato e fa avanzare il motore azioni. La chiusura esplicita di un'attività condivisa resta una regola deterministica legata alla dichiarazione di Emi, non una valutazione autonoma del merito dell'attività.

Questa modifica riduce il ruolo giudicante del Controllore senza trasferire a esso la volontà di Isola.

## 4. Registro dei rifiuti: stato reale e direzione concordata

La dismissione del registro dei rifiuti come meccanismo decisionale è una direzione concordata, ma **non è ancora completata nel codice**.

Stato rilevato:
- Il percorso Qt ordinario non recupera il registro per bloccare richieste precedenti; il Controllore archivia l'esito ricevuto da Gemma tramite il callback `registra_rifiuto`.
- Il Pianificatore conserva ancora il parametro opzionale `prior_refusal` e il relativo blocco di contesto di rivalutazione.
- Il dispatch standalone del Ponte conserva ancora lettura e applicazione dei rifiuti precedenti (`_leggi_rifiuti()`, `_rifiuto_fermo()`, `_rifiuto_precedente()`) e la scrittura tramite `_registra_rifiuto()`.
- Il prompt del Pianificatore contiene ancora istruzioni di classificazione dei rifiuti, categorie, rivalutabilità e condizioni.

Direzione già concordata:
1. Nessun registro storico deve decidere o impedire una nuova valutazione.
2. Ogni richiesta va valutata nel contesto corrente da Isola attraverso Gemma, senza blocchi automatici basati su rifiuti precedenti.
3. Il file storico `isola_rifiuti.jsonl`, se presente, non va cancellato.
4. Prima di rimuovere callback, parametro `prior_refusal`, funzioni del dispatch standalone e campi `rivalutabile`/`conditions`, verificare tutti i callsite e preservare la sola funzione archivistica desiderata.

Non dichiarare quindi il sistema dei rifiuti già dismesso: nel runtime Qt il vecchio dispatch è bypassato, ma il codice legacy e le istruzioni del Pianificatore esistono ancora.

## 5. Flusso progressivo: rimosso

La verifica dei callsite nel repository ha confermato che il percorso Qt ordinario avvia le richieste di Emi con `plan_action()` e `start_generated()`, mentre le iniziative H24 usano `decidi_afk()` e `start_afk()`. Non esiste un ingresso applicativo che crei episodi staged né un meccanismo che li ripristini dalla persistenza. Il parametro `fase_progressiva` e le relative istruzioni condizionali sono stati eliminati dal Pianificatore: non rimane un ramo operativo dedicato alla modalità staged.

Il flusso staged è stato quindi rimosso in modo coordinato dai moduli `isola_azioni.py`, `isola_controllore.py`, `isola_pianificatore.py` e `isola_customtkinter.pyw`. Sono stati eliminati `start_staged()`, le funzioni di gestione delle fasi, `plan_next_phase()`, `judge_reply()`, la coda e i callback di rivalutazione, il chiarimento progressivo e gli stati/campi dedicati. `WAITING_EMI` e `resume_generated()` restano intatti: servono agli imprevisti delle azioni normali. Restano intatti anche `valuta_ripresa()` e il ciclo H24.

La cronologia dei passi completati non è più necessaria: le attività condivise ricavano i passi svolti dal piano corrente e dall'indice dell'episodio. Non sono stati modificati il comportamento delle azioni normali, la decisione unica di Gemma, le iniziative AFK/H24, la memoria o il pannello Pensieri.

## 6. Validazione degli output del Pianificatore

Dopo la rimozione del flusso progressivo, `isola_validazione_piano.py` conserva soltanto le funzioni ancora utilizzate dal percorso ordinario: `sanitize_step()`, `validate_plan()` e `sanitize_ripresa()`, oltre agli helper interni. `sanitize_judgement()` è stata eliminata perché il solo chiamante era `judge_reply()`, anch'esso rimosso.

La valutazione di una richiesta iniziale continua a passare da `plan_action()` e `validate_plan()`. La ripresa delle iniziative autonome continua a passare da `valuta_ripresa()` e `sanitize_ripresa()`. Nessuna delle due funzioni è stata rimossa o sostituita.

Le osservazioni storiche sulla sanitizzazione dei chiarimenti progressivi non descrivono più il codice attivo; i riferimenti a `sanitize_judgement()` e `judge_reply()` sono superati dalla pulizia del 19-12-2026.

---

---

## 7. Pulizia del flusso progressivo staged (19-12-2026)

### Moduli modificati

- `isola_azioni.py`: rimossi `start_staged()`, `append_phase()`, `wait_staged_for_emi()`, `resume_staged_decision()`, `finish_staged()`, il confronto lessicale delle fasi e gli stati/campi usati soltanto dal percorso progressivo. Il completamento delle azioni normali continua a passare da `_complete_episode()`.
- `isola_controllore.py`: rimossi coda, callback, retry, applicazione delle decisioni progressive, gestione dell'evento `PHASE_COMPLETED` e interpretazione dei chiarimenti progressivi. Restano i meccanismi generali di sospensione/ripresa e `WAITING_EMI`.
- `isola_pianificatore.py`: rimossi `plan_next_phase()`, `judge_reply()`, il parametro `fase_progressiva` e il blocco di prompt che attivava la pianificazione per fasi; resta `valuta_ripresa()`, distinta e necessaria alla ripresa delle iniziative autonome.
- `isola_customtkinter.pyw`: rimossi worker e prenotazione dedicati alla rivalutazione progressiva; resta la prenotazione condivisa del Pianificatore per richieste normali e iniziative H24.
- `isola_validazione_piano.py`: rimossa `sanitize_judgement()`, rimasta senza chiamanti dopo la rimozione di `judge_reply()`. Le altre funzioni di validazione sono conservate.

### Comportamenti preservati

- Richieste di Emi: `plan_action()` → `start_generated()`.
- Iniziative autonome: `decidi_afk()` → `start_afk()`.
- Imprevisti delle azioni normali: `WAITING_EMI` → `resume_generated()`.
- Ripresa H24 delle iniziative sospese: `valuta_ripresa()`.
- Attività condivise: i passi già eseguiti sono ricavati da `plan[:current_index]`, senza uno storico separato introdotto dal flusso staged.
- Memoria, resoconti, posizione, interazioni corporee e pannello Pensieri: invariati.

### Verifiche

- Analisi statica dei callsite e dei riferimenti interni prima della modifica: completata.
- Test runtime e compilazione Python: **non eseguiti** in questa modifica. La verifica su Windows con LM Studio resta necessaria.


## 8. Motore cognitivo: recupero mirato dei temi recenti (21-12-2026)

**Codice:** `isola_cognitive_engine.py` v0.7.9  
**Commit codice:** `93f63a2b4e197a258da9df7475642d89529068d5`  
**Blob:** `6ee365f58dfd001cd257dfc6b6bf06dadaabbc29`

### Modifica

`get_theme_context()` non costruisce più una lista di temi grande quanto l'intero archivio dei pensieri a ogni generazione. Scorre i record dalla fine e raccoglie soltanto gli ultimi temi necessari al pool (almeno tre, per il controllo anti-ripetizione). La lista raccolta viene poi ripristinata nell'ordine cronologico originale.

### Comportamento preservato

- Il controllo degli ultimi tre temi non vuoti resta riferito agli ultimi tre temi dell'archivio.
- Frequenze, tema recente, tema ricorrente, campionamento del tema raro e ordine cronologico mantengono gli stessi dati di input del comportamento precedente.
- Nessun record viene modificato o scritto; la lettura usa la cache JSONL in sola lettura.
- Per `pool <= 0` resta il comportamento senza limite della versione precedente.

### Verifiche e limiti

- Controllo statico del percorso, della scansione inversa e della conservazione dell'ordine: completato.
- Non eseguiti `py_compile`, test automatici, confronto runtime pre/post o test su Windows con LM Studio.


## 9. Motore cognitivo: recupero mirato delle azioni recenti (21-12-2026)

**Codice:** `isola_cognitive_engine.py` v0.8.0  
**Commit codice:** `83f219d0653c9f153f88287843ae4e43a313d13a`  
**Blob:** `4ec5682b215d89a43c99b9bf29e4d4ecb0a9b3e1`

### Modifica

`get_recent_actions_context()` raccoglie ora le ultime `pool` azioni completate scorrendo l'archivio dalla fine. Evita così di costruire una lista secondaria contenente tutte le azioni completate quando ne servono soltanto le più recenti.

### Comportamento preservato

- I candidati sono mantenuti nell'ordine cronologico originale prima di `random.choice()`.
- Per `pool <= 0` è mantenuta la precedente semantica della slice.
- Il formato del contesto e i campi `goal` e `conclusion` non cambiano.
- L'archivio resta in sola lettura; nessuna modifica a record o criteri di completamento.

### Verifiche e limiti

- Controllo statico del percorso e della semantica di selezione: completato.
- Non eseguiti `py_compile`, test automatici, confronto runtime pre/post o test su Windows con LM Studio.


## Finestra Qt 1.3.6 — ottimizzazione pannelli e scrittura matrice (21-12-2026)

**Commit codice:** `bbdefe5fae0e7439379b1fa13df9e260f6beb1e7`  
**Blob `isola_finestra_qt_modificato.py`:** `31c89774995ff21e3bfde9e3098f22953b301adb`

### Modifiche

- Rimossa la vecchia sezione di rendering progressivo del TAB Azioni, irraggiungibile dopo il `return` della vista a decisione singola. Rimossi anche i dati preparatori non più usati e il controllo duplicato su `lay is None`.
- `_aggiorna_pannelli(forza=True)` propaga ora il parametro ai pannelli che lo accettano: Azioni, Casa e Intuizioni.
- `_aggiorna_assi()` conserva una firma dei dati visualizzati e delle larghezze delle barre. Evita aggiornamenti Qt e ricalcolo delle statistiche se il pensiero visualizzato non è cambiato; la firma viene invalidata all'arrivo di un nuovo pensiero.
- `scrivi_posizione()` legge il file di posizione soltanto nel fallback e scrive `isola_azione_stato.json` tramite file temporaneo, flush, fsync e `os.replace()`.
- La vista Casa e il ramo AFK riutilizzano la lettura di presenza/interazione finché mtime e dimensione del file corporeo non cambiano. Il mapping stanza-etichetta e la regex del markup sono preparati a livello di modulo.
- Gli import condivisi di `isola_posizioni`, `json`, `re` e `tempfile` sono stati spostati a livello modulo. Gli import locali richiesti dai test statici dei parser sono stati mantenuti.

### Verifiche e limiti

- 16 controlli statici su 16 superati sul contenuto GitHub del branch `main`.
- Non eseguiti `py_compile`, test automatici, test Qt o prove runtime su Windows.
- La chiusura dei worker in `spegni_rieppilogo()` non è stata modificata: richiede un intervento separato per non chiudere risorse ancora usate da thread attivi.


## Finestra Qt 1.3.7 — chiusura con timeout finiti e gestione errori (21-12-2026)

**Commit codice:** `4c01e939f487f8ded4f87bbdee59428f5eaae6fc`  
**Blob `isola_finestra_qt_modificato.py`:** `e11e87e0e6788e27c6cffb0fbf2f358286ebf4ef`

### Modifiche

- `spegni_rieppilogo()` usa un helper locale che attende i worker con una scadenza complessiva di 45 secondi per Ponte e Controllore; LLM ha una finestra di 30 secondi.
- I ritorni `False` continuano a essere ritentati soltanto entro la scadenza. Le eccezioni vengono segnalate e interrompono immediatamente i tentativi sul servizio interessato.
- Ponte e Controllore vengono entrambi fermati prima di procedere. Se uno dei due non conferma l'arresto, Conversazione, Memoria e LLM restano aperti per non interrompere worker che potrebbero ancora usarli.
- `Conversazione.chiudi()` chiude già la stessa istanza di Memoria creata da `costruisci()`; la chiusura esplicita separata viene eseguita soltanto se il wiring fornisce un'istanza distinta.
- Un errore nella chiusura di Conversazione o di un'eventuale Memoria distinta viene registrato come arresto incompleto; il tentativo di arresto LLM resta indipendente.

### Verifiche e limiti

- 12 controlli statici su 12 superati sul contenuto GitHub aggiornato: limite temporale, ordine di arresto, gestione di `False`/eccezioni, protezione delle risorse dipendenti, chiusura non duplicata della Memoria e ordine Conversazione/LLM.
- Non eseguiti `py_compile`, test automatici, test Qt o prove runtime su Windows.
- Il comportamento in caso di worker bloccati o eccezioni durante la chiusura richiede una prova runtime controllata; il codice evita di dichiarare arresto completo quando non può verificarlo.


## Consolidamento UI Qt — rimozione dei moduli legacy (21-12-2026)

**Commit finale su `main`:** `4ceb12cd418d41634ef3cbadb19c7895ae56b2c6`

### Modifiche

- `isola_finestra_qt_modificato.py` non importa più `isola_ui` e non usa più il wrapper `_c()`.
- Costanti, sintesi delle intuizioni con cache, formattazione delle date, pausa di lettura, parser Markdown, conteggio dei segmenti e suddivisione in frasi sono ora definiti direttamente nella finestra Qt. Il placeholder della chat è anch'esso letterale e non dipende più dal wrapper rimosso.
- Il parser Markdown usa la stessa espressione regolare di `isola_ui`, inclusa la forma lazy del corsivo. `_prepara_blocchi()` usa direttamente `spezza_in_blocchi()` da `isola_cognitive_engine`.
- `isola_customtkinter.pyw` non importa più `TICK_MS` all'avvio: lo importa insieme ad `avvia_applicazione` nel caricamento differito della finestra Qt, mantenendo PySide6 fuori dalla fase iniziale di costruzione dei servizi.
- Aggiornati i commenti descrittivi non più validi in shell e Controllore.
- Eliminati `isola_ui.py` e `isola_finestra_qt.py`. La finestra attiva resta `isola_finestra_qt_modificato.py`.

### Verifiche e limiti

- Controllato l'intero insieme dei file Python del repository: nessun import o riferimento operativo a `isola_ui` o `isola_finestra_qt.py` rimane. I riferimenti residui nei documenti e nei commenti della cronologia descrivono la migrazione passata.
- Verificati i valori delle costanti trasferite e la corrispondenza delle implementazioni di sintesi, date, pausa, markup e suddivisione delle frasi con la precedente UI.
- Verificato che `TICK_MS` sia importato soltanto nel blocco di avvio Qt e che il modulo Qt continui a importare direttamente `spezza_in_blocchi`.
- Non eseguiti `python -m py_compile`, test automatici o avvio runtime su Windows in questo ambiente. Restano da eseguire sul PC il controllo di compilazione richiesto e i test visivi di chat, Pensieri e schede Intuizioni.


## Rimozione dello script diagnostico ispeziona_webui.py (21-12-2026)

- Eliminato `ispeziona_webui.py` perché era uno script standalone di diagnostica in sola lettura di `webui.db`, non importato né richiamato dal runtime.
- Nessuna funzione applicativa è stata trasferita: lo script serviva soltanto a ispezionare manualmente tabelle, colonne e conteggi.
- `isola_webui.py` resta invariato e continua a fornire il recupero in sola lettura delle conversazioni storiche di Open WebUI.
- Commit della rimozione: `9f341e11ab817bcd492aa01c0cf76a060a3a1640`.
- Verifica statica: file rimosso; nessun riferimento operativo a `ispeziona_webui.py` nei file Python/PYW. Nessuna modifica al database e nessun test runtime richiesto per la rimozione.


## Bonifica sicurezza e ricerca della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.1.
- `rename_visual_memory()`: introdotto controllo condiviso dei percorsi con `Path.relative_to()`, accettazione di soli nomi file, verifica che l'immagine sorgente sia un file regolare e abbia estensione supportata; controllate anche la destinazione immagine e la destinazione .txt. Se la rinomina della nota fallisce dopo quella dell'immagine, viene tentato il rollback dell'immagine.
- Aggiunto `_scrivi_testo_atomico()`: scrittura in file temporaneo nella stessa cartella, flush/fsync e sostituzione con `os.replace()`. Usato sia da `save_visual_note()` sia da `check_visual_memories()`.
- Il filtro di `check_visual_memories()` cerca soltanto nel nome immagine e nei campi titolo, osservazione, impressione ed emozione, senza includere i marcatori fissi.
- Le immagini vengono elaborate in ordine deterministico per nome; eliminata la seconda chiamata a `normalizza_analisi()` perché l'analizzatore restituisce già testo normalizzato. I campi sono estratti con `leggi_nota()`.
- Commit finale codice: `d634cd299d1e1929c0f740d074c6d9c2ad349c28`.
- Verifiche statiche: controllo dei percorsi, rollback, due scritture atomiche, filtro dei campi, ordinamento e assenza della doppia normalizzazione. Non eseguiti `py_compile`, test automatici o test runtime; la rinomina e le scritture vanno provate su una copia di memoryvision.
- Non modificati encoder immagini, limite di nuove analisi per chiamata e gestione dei backup.


## Bonifica parser e worker della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.2.
- `leggi_nota()` non ingloba più righe libere successive al marcatore `EMOZIONE:` nel campo emozione; le sezioni testuali multilinea continuano a raccogliere le proprie righe.
- `_contenuto_da_worker()` unifica l'estrazione dai due formati di risposta supportati (messaggio diretto e `choices[0].message`), mantenendo il controllo di `finish_reason == "length"` e l'estrazione dei blocchi testuali multimodali.
- Introdotta `VALID_EXTENSIONS`, usata da salvataggio, rinomina e scansione della memoria visiva.
- Controlli statici GitHub: 9/9 positivi. Non eseguiti `py_compile`, test automatici o prove runtime; restano da verificare su Windows il parsing delle note e le risposte effettive del worker LM Studio.
- Commit codice: `f0a9295c2e98f69a3b7b71db9a9a6444e82f3ad1`.
- Blob `isola_strumento_memoria_visiva.py`: `3f71be5cd1778f013a13964c2b1d9c6cc21d148a`.


## Normalizzazione immagini della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.3.
- `_encode_image()` invia senza ricodifica i JPEG statici già entro 1600 px e 1.5 MB quando non richiedono correzione dell'orientamento EXIF.
- I JPEG che richiedono trasformazione, le immagini animate e le immagini oltre i limiti continuano a essere convertiti in JPEG con ridimensionamento massimo 1600 px e qualità 92.
- Prima della conversione in JPEG, i pixel con trasparenza vengono composti esplicitamente su fondo bianco, evitando l'interpretazione implicita dell'alpha durante la conversione RGB.
- L'originale su disco non viene modificato. Controlli statici: 8/8 positivi. Non eseguiti `py_compile`, test con immagini campione, test automatici o runtime LM Studio.
- Commit codice: `4eb7ce554d340adf3706bc5d6d17a59c341609b9`.
- Blob `isola_strumento_memoria_visiva.py`: `02985e82f89969bfa36bbd0719a282cb334ecd7a`.


## Limite delle nuove analisi della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.4.
- `check_visual_memories()` avvia al massimo tre nuove analisi multimodali per chiamata. Il contatore viene incrementato prima di ogni tentativo, così anche un errore non permette di superare il limite di richieste al modello.
- Le note `.txt` già presenti continuano a essere consultate tutte. Le immagini senza nota oltre il limite non vengono modificate né analizzate; il risultato segnala quante analisi sono state rinviate.
- Se non sono disponibili risultati ma restano immagini rinviate, la risposta non dichiara erroneamente che l'archivio è vuoto: comunica il rinvio.
- Controlli statici GitHub: 10/10 positivi. Non eseguiti `py_compile`, test automatici o runtime LM Studio.
- Commit codice: `90fa65874ecea429c9dc97de9ec5b3ef4efa22e3`.
- Blob `isola_strumento_memoria_visiva.py`: `470f985b172367c5d89c2b03cfe292c9dbf740a5`.


## Conservazione limitata dei backup MemoryVision (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.5.
- `save_visual_note()` continua a creare una copia della nota precedente prima della sostituzione atomica.
- I backup sono numerati in modo progressivo e, dopo il salvataggio atomico riuscito, vengono conservate al massimo le tre copie più recenti per ogni nota.
- La pulizia riguarda esclusivamente file con il nome esatto della nota seguito da `.precedente` o `.precedente.N`; non tocca immagini, note attuali o backup di altre note.
- Se la scrittura atomica fallisce, la pulizia non viene eseguita e le copie precedenti restano disponibili. Eventuali errori di cancellazione non annullano un salvataggio già riuscito.
- Controlli statici GitHub: 11/11 positivi. Non eseguiti `py_compile`, test automatici o runtime.
- Commit codice finale: `72aa3eb498541ed8bbec8173803354b07de9dcf5`.
- Blob `isola_strumento_memoria_visiva.py`: `33e31e535ba124c8d5a23363b0521a90dfd32bc9`.

## Passaggio 1 — correzioni mirate a isola_conversazione.py

**Codice:** `isola_conversazione.py` v0.5.25  
**Commit codice:** `4f34e9ce2f509a2d4af9ea6b61e84b4b6bd79a74`  
**Blob:** `d41556b43f19cefad2588f5da385bf23d761673a`

- Le date esplicite nel formato `GG-MM-AAAA` vengono validate e normalizzate in `AAAA-MM-GG` prima di essere passate agli strumenti `ricordi` e `ricordi_webui`. Le date ISO restano ISO; le date impossibili non vengono passate come filtri malformati.
- La selezione del contesto autobiografico tiene traccia degli indici dei record originali. Se un record è abbreviato per rientrare nel budget, il confronto continua a riconoscerlo come già selezionato e non lo reinserisce nel recupero dello spazio residuo.
- Rimossi il calcolo inutilizzato `query_memoria`, l'estrazione non usata della posizione di Emi e il calcolo anticipato di `fine_posizione`.
- Il limite delle parole chiave tematiche è reso coerente: massimo tre termini effettivi, senza calcolare cinque termini per poi scartarne due.

**Controlli statici GitHub:** 10/10 positivi sulle modifiche e sulle invarianti.  
**Non eseguiti:** `py_compile`, test automatici, test con database reali o prove runtime su Windows/LM Studio.


## Correzione UnboundLocalError nella ricerca mnemonica (21-12-2026)

**Codice:** `isola_conversazione.py` v0.5.29  
**Commit codice:** `685d52bd956637274da88f69fced72f6176f43ab`  
**Blob:** `46d588d73c5a0141127012175bc29e877723a6cd`

Il test su Windows ha rilevato che `parole_ricerca` veniva consultata
nel controllo di `list_memories` prima dell'assegnazione. Il percorso
delle richieste mnemoniche terminava quindi con `UnboundLocalError`.

La variabile viene ora inizializzata da `termini` immediatamente prima
del primo utilizzo. Le richieste senza termini continuano a poter
consultare `list_memories`; le ricerche con parole chiave mantengono
gli stessi strumenti, argomenti, budget e ordine successivo.

**Controlli statici:** 4/4 positivi (versione, assegnazione prima del
primo uso, assegnazione unica, conservazione del ramo `list_memories`).

**Non eseguiti:** `py_compile`, test automatici e prova runtime Windows.
La correzione deve essere confermata ripetendo la richiesta mnemonica
che aveva prodotto il traceback.


## Correzione date mnemoniche impossibili — conversazione 0.5.30

**Commit codice:** `ed352f7049bd308005df4b8e491fcc6e5c6af7fa`  
**Blob:** `8e48ac95bc230877d8b3bd31acc84db65ebd2a5a`

- Una data esplicita numerica o in forma "giorno mese anno" che non esiste nel calendario viene marcata come richiesta non valida.
- In questo caso vengono saltate tutte le ricerche mnemoniche, comprese quelle senza filtro temporale e il fallback all'archivio WebUI.
- La richiesta non viene reinterpretata come "ieri" o "l'altro ieri". Isola riceve un'istruzione esplicita per chiedere a Emi di correggere la data, senza affermare di aver consultato gli archivi.
- Le date valide mantengono il percorso precedente e la normalizzazione ISO.
- Controlli statici GitHub: 11/11 positivi (versione, inizializzazione del flag, gestione delle date numeriche e naturali impossibili, protezione dei riferimenti relativi, blocco delle ricerche, istruzione di chiarimento e allineamento documentale).
- Non eseguiti `py_compile`, test automatici, test con database reali o prove runtime Windows/LM Studio.


## Pulizia file legacy — rimozione `isola_pensiero.pyw`

**Commit rimozione:** `be72ae476b0ea1e0d1fc73aa8f8fad9dde104b8c`

- Eliminato `isola_pensiero.pyw` dal branch `main`: era una vecchia finestra di pensiero non più caricata dal runtime attivo.
- Il motore attuale resta distribuito tra `isola_cognizione.py` e `isola_cognitive_engine.py`; la shell e il controller non importavano il file eliminato.
- I riferimenti residui nei sorgenti sono commenti di provenienza storica, non import o dipendenze runtime.
- La cronologia Git conserva il contenuto precedente, recuperabile dai commit antecedenti.
- Nessun sorgente attivo è stato modificato. Verifica eseguita tramite controllo dei riferimenti nei file runtime principali e conferma della rimozione dal branch.


## Passaggio mirato 1 — blocco dei tool di memoria con data non valida

**Codice:** `isola_conversazione.py` v0.5.31  
**Commit codice:** `1836dda4dca1e3905eb81419581eeb382790bf5f`  
**Blob:** `588774bfcb08e9f9cf0f3f29eb9bcdd9df8e4a0a`

Quando una richiesta mnemonica contiene una data impossibile, oltre a saltare la pre-ricerca e chiedere a Emi di correggere la data, il payload non espone più gli strumenti di lettura della memoria: `ricordi`, `ricordi_webui`, `find_memory_by_keyword`, `list_memories`, `read_log_file` e `check_visual_memories`. Gli eventuali strumenti non mnemonici restano disponibili; se non ne rimangono, la chiave `tools` viene rimossa dal payload.

**Controlli statici GitHub:** 8/8 positivi (versione, ramo data non valida, elenco dei sei tool di recupero esclusi, filtro applicato al payload, rimozione di `tools` quando vuoto, conservazione degli eventuali tool non mnemonici, allineamento di `VERIFICA.md` e `ANALISI_riutilizzo_cervello.txt`).  
**Non eseguiti:** `py_compile`, test automatici, test con LM Studio o prova runtime Windows.


## Passaggio mirato 2 — quota per singola ricerca mnemonica

**Codice:** `isola_conversazione.py` v0.5.32  
**Commit codice:** `3a351df2c005029c7c42d7e27b3fb3a9c8320495`  
**Blob:** `0af83a665c0784976bc43f344dff7be1b8a47895`

Il budget complessivo del recupero preliminare resta di 12.000 caratteri. È stato aggiunto `MAX_CARATTERI_PER_RICERCA_MEMORIA = 3000`: ogni singolo risultato viene limitato al minore tra il residuo globale e 3.000 caratteri. Il marker di troncamento distingue il raggiungimento del limite per singola ricerca dal limite complessivo. La regola vale per tutte le fonti che passano da `_aggiungi_ricerca`, incluse letture dei diari e fallback WebUI.

**Verifiche statiche GitHub:** 10/10 positive (versione, centralizzazione dei tre gruppi di costanti, esclusione dei numeri puri, riuso risoluzione immagine, contatore incrementale diari, import ridondante rimosso, controllo dict ridondante rimosso, riduzione righe).  
**Non eseguiti:** `py_compile`, test automatici, misurazioni reali dei risultati e prova runtime Windows/LM Studio.


## Passaggio mirato 3 — vincolo sulle fonti visive una sola volta

**Codice:** `isola_conversazione.py` v0.5.33  
**Commit codice:** `7d6c812c9bbb896c0062e16123c5f6689b5e151f`  
**Blob:** `922031735d921cd5bc2aa4765454bf4a52d25737`

Il ciclo degli strumenti mantiene il flag `vincolo_visivo_inserito`. Il messaggio system con il vincolo sulle fonti visive viene aggiunto soltanto quando è stato richiesto uno strumento visivo, solo se non è già stato inserito e dopo il controllo che può terminare immediatamente il turno per errore visivo. In questo modo non viene duplicato nelle iterazioni successive e non viene aggiunto nel ramo che esce subito senza una risposta del modello successiva.

**Verifiche statiche GitHub:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, test multi-iterazione tool e prova runtime Windows/LM Studio.


## Passaggio mirato 4 — ottimizzazioni secondarie senza cambio di flusso

**Codice:** `isola_conversazione.py` v0.5.34  
**Commit codice:** `e0063d5bcf6b2d04ef2d5795fcf3c6cdb47e6536`  
**Blob:** `7ddcc7664d74777cd6e47125943f104653ceb036`

Interventi:
- Costanti dei cinque strumenti visivi, dei prefissi di errore e delle stopword spostate a livello di modulo e riutilizzate.
- `termini_tema` ora esclude anche i token numerici puri, come già fa l'estrazione generale delle parole chiave.
- Dopo un'analisi `identify_image` riuscita, viene riutilizzata la risoluzione `immagine_richiesta` già calcolata, evitando una seconda scansione/risoluzione dello stesso target.
- Il limite di tre diari letti usa un contatore incrementale, non una nuova scansione della lista dei risultati a ogni iterazione.
- Rimosso l'import locale ridondante di `datetime` da `_timestamp()`.
- Eliminato un controllo `isinstance(..., dict)` ridondante dopo `_json_oggetto()`, che garantisce già un dizionario.

Gli import locali di `HOUSE_ROOM_NAMES` e `isola_posizioni` restano intenzionalmente locali per conservare il caricamento differito e ridurre il rischio di dipendenze circolari. Non è stato modificato il formato né applicata una rotazione automatica a `isola_tool_audit.jsonl`: la politica di conservazione dell'audit va decisa prima di eliminare o archiviare righe storiche.

**Verifiche statiche GitHub:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, test MemoryVision reali o prova runtime Windows/LM Studio.


## Passaggio mirato 5 — rotazione non distruttiva audit strumenti

**Codice:** `isola_conversazione.py` v0.5.35  
**Commit codice:** `74d9a12341a399b460169281ea120794585b481f`  
**Blob:** `b7020d4579d7dc3fdafbcf72c8e09f4de4eae007`

`isola_tool_audit.jsonl` mantiene un file attivo con soglia di 5 MiB. Prima di aggiungere una riga che supererebbe la soglia, il file attivo viene rinominato in un archivio con data e ora (`isola_tool_audit_YYYYMMDD_HHMMSS.jsonl`). In caso di collisione viene aggiunto un progressivo. La scrittura successiva crea un nuovo file attivo. Un lock di processo protegge la sequenza controllo-dimensione, rotazione e append da scritture concorrenti nello stesso processo. Gli archivi non vengono cancellati né limitati nel numero.

La soglia è verificata prima dell'append: il file attivo può superarla solo se una singola riga fosse più grande della soglia. La rotazione non copre coordinamento fra processi distinti che scrivano contemporaneamente nella stessa cartella.

**Verifiche statiche GitHub:** 9/9 positive (versione, soglia 5 MiB, lock, controllo dimensione, archivio datato, collisioni, rename non distruttivo, append successivo, assenza di cancellazione archivi).  
**Non eseguiti:** `py_compile`, test automatici, test con file oltre soglia o prova runtime Windows/LM Studio.


## Passaggio mirato 6 — timeout strumenti asincroni

**Codice:** `isola_conversazione.py` v0.5.36  
**Commit codice:** `54369820c760ba00f1fac80b0c6d0c984dc4e776`  
**Blob:** `09b797528b248a16b31556eae3d990325e4f964f`

Tutti gli awaitable degli strumenti vengono eseguiti in un thread daemon dedicato e attesi per un massimo di 60 secondi, indipendentemente dalla presenza di un event loop nel chiamante. Se il thread è ancora attivo, viene sollevato `TimeoutError`: il normale percorso di gestione tool lo registra come ERROR e restituisce il controllo al ciclo conversazionale. Le eccezioni dell'handler vengono propagate come prima.

**Limite importante:** Python non consente di terminare in sicurezza un thread arbitrario. Dopo il timeout l'operazione asincrona può continuare in background e completare eventuali effetti collaterali; il risultato tardivo viene ignorato. Il timeout protegge l'attesa della conversazione, non annulla il lavoro sottostante.

**Verifiche statiche GitHub:** 7/7 positive (versione, soglia 60 secondi, thread dedicato per entrambi i percorsi, rilevamento timeout, eccezione esplicita, nota sul lavoro residuo, propagazione eccezioni originali).  
**Non eseguiti:** `py_compile`, test automatici, prova con coroutine bloccante o runtime Windows/LM Studio.

## Fusione del modulo Cognizione nel motore cognitivo

**Codice:** `isola_cognitive_engine.py` v0.8.1, `isola_controllore.py` v1.4.3, `isola_customtkinter.pyw` v1.8.6.
**Ultimo commit codice:** `8d2e5bc762bdf6058ac8a3bc802384006c7f6382`
**Blob principali:** motore `05a7c8ad09870105a89799cc2fb0a4e7d5953b4c`; Controllore `b67c7f18dbc7d5f7e7f469ee13af815725cbf050`; shell `0fd54a6d22f4a0e19a1de7fc6f70639fc03b7a17`; Conversazione `17705166c0aaffc9143f1ff8e87537135251b478`.
**Rimozione:** `isola_cognizione.py`, commit `e33d8736e06b1431cbe154a06ae00a946002b41e`.

La classe `Cognizione(IsolaCognitiveEngine)` e' stata trasferita in fondo a `isola_cognitive_engine.py`, mantenendo la sottoclasse e gli override esistenti. I due importatori runtime (Controllore e shell) ora importano Cognizione dal modulo unificato. Il logger `isola.cognizione` resta separato da `isola_pensiero`. Gli import di `IsolaLLM` e `carica_prompt_da` sono locali: l'import del modulo continua a non caricare in anticipo Conversazione o il gestore LLM. Anche `load_dna()` e `verifica_dna()` usano il caricatore prompt tramite import locale. Aggiornati i commenti che descrivono il vecchio modulo.

**Controlli statici GitHub:** 9/9 positivi (versione motore, classe Cognizione, assenza di auto-import, logger distinti, import LLM differito, due import locali del caricatore prompt, import aggiornato nel Controllore, import aggiornato nella shell, assenza dei vecchi import runtime).
**Non eseguiti:** `py_compile`, test automatici, test d'import effettivi o prova runtime Windows/LM Studio.


## Fix metadati corporei dell'interprete semantico

**Codice:** `isola_cognitive_engine.py` v0.8.2  
**Commit codice:** `ad14cdb8bcb355be3a220e670317d8f346570cfa`  
**Blob:** `c50b1d12ed0dadc48ba0347572a84edcc342be90`

`interpret_thought_semantically()` ora trasferisce nel dizionario restituito i campi `corpo` e `corpo_parola` richiesti dal prompt. Il primo viene normalizzato in minuscolo; il secondo viene ripulito e limitato a 60 caratteri. Il chiamante può così impostare il badge corporeo e salvare la parola associata. Se il modello non restituisce i campi, rimangono valori vuoti e il fallback resta invariato.

**Controlli statici:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, prova con LM Studio o runtime Windows.


## Allineamento del modello cognitivo a IsolaLLM

**Codice:** `isola_cognitive_engine.py` v0.8.3  
**Commit codice:** `664d3221dfd04121ad311c4105eac759abdd1119`  
**Blob:** `9c2eaf7be706aab88815f6a3cac68995e6f99e59`

Aggiunto `_active_model_name()`: quando è presente il gestore LLM legge `self.llm.model`; altrimenti usa `self.model_name` come fallback. I due payload cognitivi (pensiero e interprete semantico) e il campo `modello` di `stato()` usano ora il nome effettivo del modello configurato nel gestore. Non viene duplicata la configurazione e non è necessario sincronizzare manualmente una copia.

**Controlli statici:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, prova con LM Studio o runtime Windows.


## Ottimizzazione — scrittura condizionale dello stato interiore

**Codice:** `isola_cognitive_engine.py` v0.8.4  
**Commit codice:** `1bc6267fdd95e6146623cba975789402f6849b3c`  
**Blob:** `08ce478529dbab218ab67e227615095a2acd59d4`

Modifiche applicate:

- `_finalize_thought_traces()` richiama `write_interior_state()` soltanto quando `intuition_changed` è vero.
- `write_interior_state()` confronta il contenuto generato con il file esistente e non esegue la scrittura atomica se è identico.
- Anche lo stato vuoto evita una sostituzione se il file è già vuoto.
- La ricostruzione dello stato interiore in fase di inizializzazione resta invariata.

**Controlli statici:** versione, condizione su `intuition_changed`, confronto del contenuto in entrambi i rami (vuoto e popolato), presenza della ricostruzione all'avvio.

**Non ancora verificato:** `py_compile`, test automatici e prova runtime su Windows/LM Studio.


## Ottimizzazione — sincronizzazione della cache JSONL

**Codice:** `isola_cognitive_engine.py` v0.8.5  
**Commit codice:** `7c5242ff0ada9a6049ebcb42d509b874700bb9eb`  
**Blob:** `e31d9666b27dcc23c50fa8de29e996810b8bb807`

Modifiche applicate:

- Aggiunto `self._jsonl_cache_lock = threading.RLock()` accanto alla cache.
- `_read_jsonl()` sincronizza controllo firma, lettura, accesso e aggiornamento della cache.
- `_atomic_write_jsonl()` esegue sostituzione atomica e invalidazione sotto lo stesso lock.
- La creazione e il flush del file temporaneo restano fuori dalla sezione critica.

**Limite:** il lock protegge la cache e la coerenza con le sostituzioni atomiche; non rende sicure modifiche in-place alle liste restituite con `copy_records=False`. Tali percorsi devono restare in sola lettura.

**Controlli statici:** inizializzazione, lettura protetta, sostituzione/invalidation coordinate e scrittura temporanea fuori dal lock.

**Non ancora verificato:** `py_compile`, test di concorrenza e prova runtime su Windows/LM Studio.


## Ottimizzazione — cache DNA invalidabile

**Codice:** `isola_cognitive_engine.py` v0.8.6  
**Commit codice:** `e1b0eb5fa0174155d4808699dabe52a8c3cb3560`  
**Blob:** `3caa589c60a81f15897c8d6e8596ce1bf58b0b39`

Modifiche applicate:

- `Cognizione.load_dna()` memorizza il testo caricato e riusa la cache se la firma dei sorgenti non cambia.
- La firma comprende nomi, `mtime_ns` e dimensioni di tutti i `.txt` direttamente in `prompts/`, più il fallback legacy.
- Aggiunta, rimozione o modifica di un file invalida la cache.
- Un `RLock` dedicato sincronizza firma, caricamento e pubblicazione.
- Il caricamento continua a usare `carica_prompt_da()`; `verifica_dna()` resta una diagnostica indipendente e aggiornata.

**Controlli statici:** firma file e fallback, lock, riuso, invalidazione e separazione della diagnostica.

**Non ancora verificato:** `py_compile`, test automatici, modifica reale dei prompt durante l'esecuzione e prova runtime su Windows.


## Correzione — sincronizzazione delle transizioni chat/riposo

**Codice:** `isola_controllore.py` v1.4.4  
**Commit codice:** `81cb6bb7cbb414b44d09239ce08f4286ec321c5f`  
**Blob:** `ce4b2a9b932c99c7496e413f9e7f7b3dea81265e`

Modifiche applicate:

- Aggiunto `_mx_stato_chat`, lock dedicato alle transizioni dello stato chat.
- `segnala_attivita_chat()` aggiorna sotto lock lo stato cognitivo e i timestamp monotonic/locale.
- `emi_attivo()` legge stato e timestamp nella stessa sezione critica.
- `segnala_riposo_chat()` ricontrolla sotto lock chat attiva e scadenza prima di passare a riposo. Un tick obsoleto non può chiudere una chat dopo l'arrivo di un messaggio più recente.
- `_ripresa_dopo_chat` viene aggiornato insieme alla transizione.
- `_inoltra()` cattura i timestamp della finestra di assenza sotto lock.
- Callback UI e sospensione delle azioni restano fuori dal lock; non viene introdotto un ordine di acquisizione inverso rispetto a `_mx_avanzamento`.

**Controlli statici:** 8/8 positivi (versione, lock inizializzato, attivazione sincronizzata, lettura sincronizzata, ricontrollo della scadenza, transizione atomica, callback fuori lock, snapshot della finestra protetto).

**Non ancora eseguiti:** `py_compile`, test concorrenti e prova runtime Windows/LM Studio. La correzione è verificata staticamente, non ancora sotto carico reale.


## Correzione — conservazione del trigger di ripresa cognitiva

**Codice:** \`isola_controllore.py\` v1.4.5  
**Commit codice:** \`88b0bc8753c19a8ad5523d4850921d6270481d06\`  
**Blob:** \`c65aea5f004b90a470f0e5352500703c56efeec0\`

Modifiche applicate:

- \`_prossimo_trigger()\` seleziona \`RIPRESA DOPO ATTIVITA\` senza azzerare il flag.
- Il worker conserva la sequenza della ripresa selezionata.
- Il flag viene consumato soltanto dopo che un pensiero valido è stato accodato.
- Annullamenti, errori e risultati vuoti lasciano pendente il trigger.
- Un contatore distingue riprese successive; la conferma usa \`_mx_stato_chat\` e non può cancellare una ripresa più recente.
- Il primo trigger di avvio e il motore cognitivo non sono stati modificati.

**Controlli statici:** 8/8 positivi (versione, inizializzazione sequenza, incremento alla transizione, selezione non distruttiva, helper di conferma, conferma dopo accodamento, uso del lock, assenza del consumo anticipato).

**Non ancora verificato:** \`py_compile\`, test automatici, test concorrenti e prova runtime Windows/LM Studio.


## Correzione — cache DNA soltanto dopo lettura senza errori

**Codice:** \`isola_cognitive_engine.py\` v0.8.7  
**Commit codice:** \`9bae56c189ca5febf44bba600aa85eb7681d7927\`  
**Blob:** \`a8f608bb7176438248298012afe6c242a00168dd\`

Modifiche applicate:

- \`load_dna()\` non memorizza il risultato se \`folder_state\` inizia con \`error:\`.
- Non memorizza il risultato neppure se \`carica_prompt_da()\` valorizza \`esito["errore"]\`.
- In entrambi i casi invalida firma e testo in cache, forzando un nuovo tentativo alla chiamata successiva.
- Una cartella semplicemente assente resta distinta da un errore di accesso; il fallback legacy continua a funzionare.
- Testo restituito, ordine dei prompt e fallback non cambiano.

**Controlli statici:** 5/5 positivi (versione, controllo stato cartella, controllo errore caricatore, invalidazione cache, caching nel percorso regolare).

**Non ancora verificato:** \`py_compile\`, test automatici e prova runtime con errore di accesso e successivo ripristino della cartella.


## Accorpamento del lettore Open WebUI in isola_memoria.py

**Snapshot codice:** `4a4061448a6251c68748694fbdf0437bcfec17db`

**File aggiornati:**
- `isola_memoria.py` v0.2.8, blob `f37d9e01f27a22ef296bf2a7956ddefb0b89eade`
- `isola_customtkinter.pyw` v1.8.7, blob `b561f71aa6faf79be13e635851d8923c138cf2a5`
- `isola_cognitive_engine.py` v0.8.8, blob `383cf474fc0a2e2dbde7f8950a6ea4cafec39dd4`

**Rimozione:** `isola_webui.py`, commit `4a4061448a6251c68748694fbdf0437bcfec17db`.

Modifiche:
- Trasferiti in `isola_memoria.py` `ricordi_webui()` e i suoi helper, rinominati `_webui_ts`, `_webui_testo`, `_apri_webui_ro` e `_webui_esiste`.
- Costanti rinominate `_WEBUI_MAX_CARATTERI` e `_WEBUI_RUOLI`.
- `ricordi_webui()` mantiene la firma pubblica e il limite dei risultati.
- La connessione usa ancora `mode=ro` e `PRAGMA query_only=ON`; `webui.db` non viene scritto, migrato o importato in `isola.db`.
- `_giorno_iso()` accetta anche `5-3-2026` e normalizza a `2026-03-05`, mantenendo il formato ISO già supportato.
- I due importatori runtime usano `from isola_memoria import ricordi_webui`; quello del motore cognitivo resta locale.
- Rimossi `DATABASE_DEFAULT` e `statistiche_webui`, non utilizzati da altri file del repository.
- Il controllo diagnostico nello shell continua a verificare solo l'esistenza del file, senza aprirlo.

**Controlli statici:** 13/13 positivi. Scansione completa dei 16 sorgenti Python: modulo rimosso, zero import legacy, zero riferimenti a statistiche_webui/DATABASE_DEFAULT, due import corretti, firma pubblica conservata, helper prefissati, URI mode=ro, PRAGMA query_only, normalizzazione delle date a una cifra e protezione dall'importazione di webui.db in isola.db.

**Non eseguiti:** `py_compile`, test automatici, lettura di un database OWUI reale o prova runtime Windows/LM Studio.

## Accorpamento del validatore dei piani

**Codice:** `isola_pianificatore.py` v0.17.4  
**Commit finale codice:** `ff2f8d3e2b5356dec603c4070a366f8a3bda4b1a`  
**Blob:** `620be2f34542e82c89153b5b44984e79760dfb27`

- Trasferite nel Planner le costanti e le funzioni pure del validatore: `REFUSAL_CATEGORIES`, `ALLOWED_INTENTS`, `MAX_STEP_CHARS`, `MAX_RESUME_STEPS`, `_clip()`, `_number()`, `_json_bool()`, `sanitize_step()`, `validate_plan()` e `sanitize_ripresa()`.
- Conservata `sanitize_plan()`, che continua a chiamare `validate_plan()`; invariati schema e comportamento delle funzioni.
- Rimosso l'import di `isola_validazione_piano` ed eliminato il file separato.
- Scansione dei 15 sorgenti Python: nessun import o riferimento residuo al modulo eliminato.

**Verifiche statiche:** controlli su versione, definizioni e simboli trasferiti, import legacy, riferimenti residui e conteggio file.

**Non eseguiti:** `py_compile`, test automatici, test con LM Studio o prova runtime Windows.


## Rafforzamento del validatore e coerenza dello schema Planner

**Codice:** `isola_pianificatore.py` v0.17.5  
**Commit codice:** `c2c2e5180782ceda0b36a42c568bec6dd3c4eff4`  
**Blob:** `cc0fbf127a234c520324d99f9440d27513851552`

- Gli enum dello schema per `intent` e `categoria` derivano dalle costanti Python `ALLOWED_INTENTS` e `REFUSAL_CATEGORIES`.
- `validate_plan()` verifica direttamente il tipo booleano di `azione` e richiede una lista per `passi` nei piani operativi.
- `sanitize_plan()` conserva il controllo del booleano e limita il conteggio del troncamento alle liste.
- Ridotta l'istruzione generale su `attivita_condivisa_conclusa`; i criteri completi restano nel blocco condizionale.
- Conservata la validazione difensiva di `imprevisto`, documentata come compatibilità legacy non attiva nel contratto corrente.
- Docstring di `plan_action()` ripristinata come docstring effettiva; rimossa la sezione commentata vuota.
- Temperatura e flusso operativo invariati.

**Controlli statici:** da completare con il refetch finale di codice e documenti.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio o prova runtime Windows.


## Correzione SyntaxWarning in isola_memoria.py

- Corretto il backslash nel percorso Windows di esempio della docstring, evitando la sequenza escape non valida `\d`.
- Nessuna modifica alla logica applicativa o ai percorsi runtime.
- Codice: `isola_memoria.py` v0.2.8, commit `176737927ad8e3934864a1b07a45313aaf62f3f1`, blob `01db5c4cebf7795f59f566b87e22aca0d6ee2768`.
- Verifica statica del sorgente; non eseguiti `py_compile` o test runtime.


## Completamento correzione escape percorsi docstring memoria

- Corretti tutti i percorsi della sezione PERCORSI nella docstring di `isola_memoria.py`: uploads, database e proiezione.
- Nessuna modifica alla logica applicativa o ai percorsi runtime.
- Codice: commit `1684735c3d8a05fed4172ada4acdecc2ec83e7b1`, blob `7d51acc0de875fdac98097a70796e6777faeb310`.
- Verifica statica delle tre righe; non eseguiti `py_compile` o test runtime.


## Prevenzione SyntaxWarning docstring isola_memoria.py

- Convertita la docstring iniziale in raw docstring (`r"""`), così i backslash dei percorsi Windows non sono interpretati come escape.
- Codice: commit `899e4ebb44c40b73ab5382bda382d4e0f49c4ffb`, blob `5884600b642622d1c1b2a9aa2095cf66593fdc5b`.
- Verifica statica sorgente; non eseguiti `py_compile` o runtime.


## Rimozione dello strumento manuale impulsi

- Eliminato `impulsi_isola.py` (utility standalone `--una-volta`, non importata dal runtime).
- Rimosso il commento obsoleto nello shell che ne descriveva l'uso manuale.
- Restano invariati categoria cognitiva DESIDERIO, pannello SEZ-11, intuizioni e archivi JSONL esistenti; nessuna pubblicazione automatica in chat.
- Commit codice finale: `f79c77a99c2e8196e29e7a32e32cd7e6ca84ce32`.
- Verifiche statiche dei riferimenti e dei componenti conservati; non eseguiti `py_compile`, test automatici o runtime.


## Lettore JSONL condiviso

**Commit codice finale:** `6d071348149b4c3a277affee391e90b21858528d`

- `isola_memoria.py` v0.2.9 espone `leggi_jsonl(percorso)`.
- `isola_controllore.py` v1.4.6 importa il lettore condiviso; rimossa la funzione locale.
- `isola_customtkinter.pyw` v1.8.8 importa il lettore condiviso; rimossa la funzione locale.
- I chiamanti del Controllore e della shell usano ora la stessa implementazione.
- Il lettore ignora righe vuote e JSON malformati, gestisce file assenti/errori di I/O e non modifica il file.
- Cache JSONL del motore cognitivo e lettore dello strumento memoria cognitiva lasciati invariati.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici o prova runtime Windows.


## Centralizzazione dell'avvio dei worker

**Commit codice finale:** `0e421879ea8133e5af2528e56e033a1b2055c954`

- Aggiunta `avvia_worker_condiviso()` in `isola_controllore.py`.
- `Controllore._avvia_worker()` e `CicloPonte._avvia_worker()` restano delegati con la stessa firma.
- Ogni servizio mantiene lock, insieme worker ed evento di chiusura separati.
- Preservati thread non-daemon, registrazione prima di `start()`, rimozione in `finally`, rifiuto dopo chiusura e rollback della registrazione se l'avvio fallisce.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti o prova runtime Windows.


## Parser JSON bilanciato condiviso

**Commit codice finale:** `9c15326ff3997876df1b2719dff76cc6fb08b864`

- `isola_llm.py` v0.1.8 contiene `estrai_oggetto_json()`, unico nucleo di scansione bilanciata.
- `isola_pianificatore.py` v0.17.6 conserva `clean_model_text()` e delega il parsing.
- `isola_cognitive_engine.py` v0.8.9 conserva pulizia dei tag/Markdown e `fix_mojibake()`, poi delega con import locale.
- Rimangono invariati i contratti di ritorno (dict oppure None), prompt e richieste LLM.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari di parità o prova runtime con LM Studio.


## Centralizzazione fix_mojibake

**Commit codice:** `4a9e22bc32e9d69d18c5245f896d8791ecc46bf2`

- L'implementazione canonica resta in `isola_llm.py`.
- Il motore cognitivo conserva `fix_mojibake(text)` come wrapper pubblico di compatibilità.
- Il wrapper usa un import locale per non introdurre dipendenze anticipate.
- La correzione Latin-1 → UTF-8 e il fallback in caso di conversione impossibile non cambiano.
- Nessun prompt, modello, parametro LLM o flusso di richiesta modificato.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari o prova runtime.

## Centralizzazione strip_accents

**Commit codice:** `5826a7264634b4c4ad532a36267eaa2dfe75af25`

- L'implementazione canonica resta in `isola_chat_ponte.py`.
- `isola_cognitive_engine.py` v0.9.1 conserva `strip_accents(text)` come wrapper pubblico di compatibilità con import locale.
- Rimossa la copia dell'algoritmo e l'import `unicodedata` non più necessario nel motore.
- L'input `None`/falsey resta gestito come stringa vuota; la normalizzazione delle stringhe non cambia.
- Nessun prompt, modello, parametro LLM o flusso di richiesta modificato.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari o prova runtime.

## Centralizzazione estrazione risposte multimodali

**Commit codice finale:** `ae64bc78750dba9f6d2527295ec956960721a0ae`

- `isola_llm.py` v0.1.9 espone `estrai_contenuto_worker()` come implementazione canonica.
- MemoryVision v0.6.6 e Visione Web v0.3.5 mantengono i rispettivi helper locali come wrapper di compatibilità.
- Supportati il formato interno `message` e il formato OpenAI-compatible `choices[0].message`; i blocchi non testuali vengono ignorati e `finish_reason == "length"` produce un errore esplicito.
- Restano invariati callsite, payload, modelli, limiti token e timeout HTTP (180s MemoryVision, 90s Visione Web). Nessuna fusione di `_chiama_llm()` o della preparazione immagini.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari, risposte campione o prova runtime LM Studio.


## Correzione percorso DEFAULT_UPLOADS

**Commit codice:** `8069b2f9b69ba247ac6f22f55905bb0e2aa2502c`

- In `isola_memoria.py`, corretto il percorso raw `DEFAULT_UPLOADS`, eliminando il backslash duplicato tra `WebUI` e `data`.
- Nessuna modifica alla logica di accesso ai database o alle altre funzioni.
- Verificata staticamente la riga sul branch `main`.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Correzione callback conclusione attività corporea

**Commit codice finale:** `785744e902613a2232ceec6a1fbd957bf1cf0e02`

- In `_aggiorna_interazione()`, callback locale definito in `costruisci()`, sostituito il riferimento a `self._controllore` con la variabile locale `controllore` catturata dalla closure.
- La notifica `registra_conclusione_condivisa_afk()` non viene più interrotta dal NameError dovuto a `self` non definito.
- Il riferimento `self._controllore` in `CicloPonte._emi_attivo()` è rimasto invariato; la sostituzione riguarda esclusivamente la closure `_aggiorna_interazione()`.
- Versione shell: `1.8.11`.

**Controllo statico:** verificata la riga corretta su `main`.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Correzione serializzazione errori Visione Web

**Commit codice:** `07bcb0d36c2becf6ef8b49ceadd59377b9b2ac1a`

- Aggiunto `import json` in `isola_strumento_visione_web.py`.
- Risolto il NameError nei due rami di errore di `search_and_save_image()` che chiamano `json.dumps()`.
- Versione modulo: `0.3.6`.

**Controllo statico:** verificata la presenza dell'import e dei riferimenti a `json.dumps()`.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Scrittura atomica delle intuizioni esplorate

**Commit codice:** `38234cf5fe77a01d0b85a6fb2bb8590d11ad6a6b`

- `marca_intuizione_esplorata()` scrive il JSONL aggiornato in un temporaneo nella stessa directory.
- Eseguiti `flush()`, `os.fsync()` e `os.replace()`; il temporaneo viene eliminato se la pubblicazione fallisce.
- Versione modulo: `0.3.2`.
- La sostituzione è atomica, ma non è stato introdotto un lock condiviso con il motore cognitivo: possibili conflitti logici tra snapshot concorrenti restano un limite noto.

**Controllo statico:** verificata la sequenza di scrittura e pulizia del temporaneo.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti o prova runtime.


## Scrittura atomica della matrice azioni

**Commit codice:** `a776114c50acbb4d57b447b0421f5f95b354c294`

- `Azioni._aggiorna_matrice()` delega la persistenza a `_scrivi_matrice()`.
- Rimossa la chiamata diretta a `Path.write_text()`; la matrice viene sostituita con il writer atomico già usato dal modulo.
- Il merge mantiene gli altri campi JSON e aggiorna soltanto `room`.
- Versione modulo: `0.12.2`.

**Controllo statico:** verificata la delega al writer atomico.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Query SQLite limitata per la proiezione conversazionale

**Codice:** `isola_memoria.py` v0.3.0  
**Commit:** `b77ff843ac9f8136bc5ddcb415d475290bcf5b11`  
**Blob:** `0f7c8774230dc576764dae20c13b310be1390cea`

- Introdotto `messaggi_proiezione()` con conteggio totale separato e selezione SQL limitata.
- Esclusione di azioni e decisioni AFK prima del `LIMIT`.
- Recupero in ordine inverso con ripristino dell'ordine cronologico in Python.
- `rigenera_proiezione()` non richiama più `messaggi()` senza limite.

**Controlli statici:** verificare versione, query COUNT, filtro, LIMIT, inversione cronologica e delega da `rigenera_proiezione()`.

**Non eseguiti:** `py_compile`, test automatici, confronto funzionale su SQLite reale o prova runtime.


## Sessione HTTP persistente nel worker LLM

**Codice:** `isola_llm.py` v0.2.0  
**Commit:** `b3efa60c4afd3e1e75fe64653df221dd6268fb38`  
**Blob:** `137606fd0f4fdd46ae4727b51f257ce02ab46c3a`

- Sessione creata prima dell'avvio del worker.
- GET /models e POST /chat/completions usano la sessione persistente.
- Le risposte mantengono il context manager; la sessione viene chiusa nel finally del worker.
- Nessuna chiamata diretta requests.get/post rimasta nel trasporto.

**Controlli statici:** verificare versione, inizializzazione, callsite GET/POST, assenza dei callsite diretti e chiusura della sessione.

**Non eseguiti:** `py_compile`, test HTTP con mock, misure di connessione o prova runtime LM Studio.


## Ordinamento e limiti della ricerca nei diari

**Codice:** `isola_strumento_memoria_cognitiva.py` v0.3.3  
**Commit:** `fdd2339af7805052300b6c9375c6f6e0d339236b`  
**Blob:** `1f4e9e95a2c212146a72eaa6e12fd64e8a412f0a`

- `list_memories()` e `find_memory_by_keyword()` ordinano per data reale e numero progressivo, dal più recente.
- La ricerca normalizza ogni riga una sola volta.
- Limite di 40 frammenti e 12000 caratteri con indicazione esplicita quando viene raggiunto.

**Controlli statici:** verificati helper di ordinamento, entrambi i callsite, singolo passaggio di normalizzazione, limiti e messaggio di output parziale.

**Non eseguiti:** `py_compile`, test automatici, fixture diari o prova runtime.


## Pulizia rapida parser JSON, handler HTTP e lettore JSONL

**Snapshot codice:** `bc8cd2d1b4ce2dcdd05b498657d04eb4958eb911`

- `isola_cognitive_engine.py` v0.9.2: rimossi handler requests non raggiungibili nel percorso standard e costante DNA inutilizzata.
- `isola_llm.py` v0.2.1: aggiunto fast path `json.loads` per JSON pulito, con parser bilanciato come fallback.
- `isola_strumento_memoria_cognitiva.py` v0.3.4: sostituito il lettore locale con `isola_memoria.leggi_jsonl`; mantenuto filtro dict nei callsite.

**Commit:** `d2cb99b85ada59ef2ce41d882ce02858436c6320`, `bc8cd2d1b4ce2dcdd05b498657d04eb4958eb911`, `5b26d01e5fef4c81937529bead2e5c0521c33d43`.

**Controlli statici:** assenza dei simboli rimossi, fast path/fallback presente, nessun lettore JSONL locale, callsite condivisi con filtro dict.

**Non eseguiti:** `py_compile`, test unitari o runtime.


## Ottimizzazione letture SQLite e JSONL nel Controllore

**Codice finale:** `isola_controllore.py` v1.4.9, commit
`cfbaedf31b490bc6ed82653fb2694284d5e22683`, blob
`0bd433fbe3e1408143c1cbcaf06ded67470e1217`.

**Supporto:** `isola_memoria.py` v0.3.1, commit
`03b8afd60196f372be9804e9388125417e16fba9`, blob
`7425d97cf2d180f2f9b1fd7bf42de1bc2ec1db0c`.

- `_salva_resoconto()` usa `ultimi_messaggi_chat(limite=100)` al posto
  della lettura completa di `messaggi()`.
- `pensieri()` usa `leggi_ultimi_jsonl()`, lettore a ritroso a blocchi.
- `statistiche_memoria()` usa `conta_jsonl()` per contare i pensieri
  senza materializzare l'archivio e passa la lista di intuizioni già
  caricata a `desideri()`.
- Le chiamate ordinarie a `desideri()` restano compatibili.

**Controlli statici:** 10/10 positivi su versioni, query limitata,
lettore a ritroso, conteggio streaming, riuso della lista e rimozione
della scansione SQLite illimitata nel percorso interessato.

**Non eseguiti:** `py_compile`, test automatici, test con fixture JSONL,
test SQLite reale o prova runtime Windows.


## Persistenza cache sintesi e deduplica contesto AFK

**Codice:** `isola_controllore.py` v1.5.0  
**Commit codice finale:** `a72f725bc1d9385e7ca0e2d893e1692a910728ab`  
**Blob:** `be22283c78466228b663ca799305349bb6674921`

- `_salva_sintesi_locked()`: scrittura del temporaneo con `flush()`, `os.fsync()` e `os.replace()`; pulizia del temporaneo in caso di errore.
- `contesto_assenza()`: set di supporto per entrambe le deduplicazioni, senza cambiare l'ordine delle voci.
- Nessuna modifica alla coda dei report autonomi.

**Controlli statici:** da completare con il refetch finale di codice e documenti.

**Non eseguiti:** `py_compile`, test automatici, test di persistenza/crash o prova runtime Windows/LM Studio.


## Decomposizione mirata di `_inoltra()`

**Codice:** `isola_controllore.py` v1.6.0  
**Commit codice finale:** `b55f61086b21a9fdeb48142c81183812ee1af21c`  
**Blob:** `d8d40dd78569ac13dfb417ff3f8e8aa2ab321aeb`

- `_gestisci_annullamento_chat()` contiene il ramo deterministico di annullamento.
- `_applica_esito_pianificatore()` gestisce l'esito già ottenuto, inclusi avvio/sostituzione dell'episodio, rifiuto e risposta.
- `_inoltra()` conserva l'orchestrazione e passa esplicitamente il callback di rilascio della prenotazione.
- Dimensione: `_inoltra()` da 360 a 169 righe.
- Coda report autonomi, gate AFK, lock e ordine delle operazioni non modificati intenzionalmente.

**Controlli statici:** 9 controlli mirati positivi su struttura, deleghe e rami principali.

**Non eseguiti:** `py_compile`, test automatici, test di integrazione o prova runtime Windows/LM Studio.


## Passaggio 11 — sintesi e consolidamento sicuro delle intuizioni

**Codice:** `isola_cognitive_engine.py` v0.9.5  
**Commit codice finale:** `80f271fcc7119e9fb77bae07dbe629b54cd24c11`  
**Blob:** `e38872b2c05bab7bfd319323545c8d683a2f8529`

- L'interprete semantico esistente produce anche una sintesi fedele in una o due frasi nella stessa chiamata già prevista. Nessun nuovo motore o round-trip LLM.
- `intuition_desire` conserva la sintesi (massimo 360 caratteri); `theme` e `category_free` restano campi separati. Se la sintesi manca, fallback sul pensiero originale (massimo 600 caratteri).
- Il consolidamento ignora `ARCHIVED`, `EXPLORED` e ogni record con `archived_at` prima del confronto. Questi record non possono essere riaperti dal matching.
- Deduplicazione: similarità almeno 0.84; in aggiunta, tema e categoria canonica identici consentono il consolidamento con similarità almeno 0.60. I record storici sono confrontati anche con il pensiero originale.
- `updated_at` viene aggiornato sia alla creazione sia al consolidamento.
- Nessuna migrazione o cancellazione dei record esistenti. La fase di scoring è rimasta invariata.

**Controlli statici:** 15/15 verifiche mirate positive su versione, prompt/parsing, propagazione della sintesi, fallback, campi conservati, esclusione degli archiviati, soglie e timestamp.

**Non eseguiti:** `py_compile`, test automatici con fixture, test di regressione sugli archivi reali o prova runtime Windows/LM Studio.


## Passaggio 12 — correzione del lettore JSONL a ritroso

**Codice:** `isola_memoria.py` v0.3.3  
**Commit codice:** `b194241bcebdda51803acacf2cab15c3f6927837`  
**Blob:** `eae274488b6f994ed9ab79e0cd4619bf6471d57d`

- Corretto `blocco.split(b"\\n")` in `blocco.split(b"\n")`: il lettore separa ora i record sul byte newline effettivo.
- Il fix ripristina il presupposto di `leggi_ultimi_jsonl()` e `conta_jsonl()`, senza modificare l'algoritmo a blocchi o le API.
- Nessun altro file Python è stato modificato in questo intervento.

**Verifica eseguita:** refetch del sorgente e controllo statico della riga corretta.

**Non eseguiti dopo il fix:** `py_compile`, test automatici JSONL, test su archivio reale o prova runtime Windows.

 
## Passaggio 11 — timestamp e proiezione all'archiviazione delle intuizioni

- marca_intuizione_esplorata() aggiorna updated_at e archived_at quando una traccia aperta passa a ARCHIVED.
- Dopo il salvataggio atomico di isola_intuizioni.jsonl, rigenera isola_stato_interiore.txt immediatamente sotto LOCK_INTUIZIONI, con il criterio di selezione del motore e scrittura atomica.
- Se la seconda scrittura fallisce, l'archiviazione resta completata e il tool segnala che la proiezione verrà riallineata al successivo aggiornamento cognitivo.
- Non eseguiti: py_compile, test automatici e prova runtime Windows/LM Studio.


## Passaggio 14 — filtro completo dei desideri chiusi

- `Controllore.desideri()` esclude ora `ARCHIVED`, `EXPLORED` e ogni record con `archived_at` valorizzato.
- Lo stato viene normalizzato in maiuscolo; la selezione delle categorie DESIDERIO e l'ordine delle tracce aperte restano invariati.
- `isola_desideri.jsonl` non viene coinvolto: la fonte attuale resta `isola_intuizioni.jsonl`.
- Non eseguiti: `py_compile`, test automatici e prova runtime Windows/LM Studio.


## Passaggio 15 — cache desideri vincolata alla sorgente

- La cache salva la firma SHA-256 del testo sorgente normalizzato, anche per `NESSUN DESIDERIO`.
- La UI valida sintesi ed esclusioni contro il testo corrente; cache senza firma o con firma diversa torna in attesa.
- Il worker rigenera quando la sorgente cambia e salva la nuova firma insieme al risultato.
- Gli ID non più presenti tra i desideri aperti vengono rimossi da cache, tentativi e coda.
- Nessuna modifica all'archivio originale `isola_intuizioni.jsonl`.
- Non eseguiti: `py_compile`, test automatici, concorrenza e runtime Windows/LM Studio.


## Passaggio 16 — rifiuto delle sintesi troncate

- Il worker controlla `finish_reason` restituito da IsolaLLM.
- Con `length` scarta integralmente il contenuto parziale, incrementa i tentativi e non scrive alcuna voce in cache.
- Un successivo aggiornamento UI può riprovare entro il limite `SINTESI_TENTATIVI`.
- Corretto il refuso del prompt: `ed estrarre` → `ed estrai`.
- `isola_llm.py` non è stato modificato: `_post_json()` espone già `finish_reason`.
- Nessuna modifica a budget token, temperatura o parametri globali.
- Non eseguiti: `py_compile`, test automatici, test simulato `finish_reason=length` o runtime Windows/LM Studio.


## Passaggio 17 — streaming chat Qt e stabilità dell'ultima riga

**Codice:** `isola_finestra_qt_modificato.py` v1.4.1  
**Commit:** `9084d11a2e2af65a9da9f6813c4a1bd839be7956`  
**Blob:** `3a56291a679700b6a8c0cf504a701a15c9316938`

- I frammenti token vengono accorpati in batch da 24 ms prima di aggiornare QLabel e layout.
- Il buffer viene scaricato all'arrivo della risposta finale; il reset dell'anteprima lo svuota.
- Altezza del fumetto aumentata di 6 px per compensare il clipping verticale.
- Dopo la finalizzazione, un callback sul ciclo Qt successivo ricalcola dimensioni/geometria e porta lo scroll in fondo.
- Worker, modello, parametri LLM, markup e contenuto dei token invariati.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.

**Non eseguiti:** `py_compile`, test GUI automatizzati o prova runtime Windows/LM Studio.


## Passaggio 18 — retention protetta e lock condiviso dei pensieri

**Snapshot codice:** `4911eeaa1a89ca89b14473289e2a8fb5e0e3d6c9`

- `isola_memoria.py` 0.3.4 esporta `LOCK_THOUGHTS`, RLock condiviso nello stesso processo.
- `isola_cognitive_engine.py` 0.9.6 protegge con il lock le letture del diario e l'intera transazione di `_save_thought()`.
- La retention preserva i 150 record cronologicamente più recenti; lo score seleziona soltanto fra i record precedenti. Il risultato resta limitato a `max_records` e viene riscritto in ordine cronologico.
- `isola_controllore.py` 1.6.4 sincronizza `pensieri()`; `isola_strumento_memoria_cognitiva.py` 0.3.8 sincronizza gli accessi al diario nei tre percorsi di lettura.
- Cache JSONL, formato, scrittura atomica e archivi storici invariati. Il lock non coordina processi Python distinti.

**Controlli statici:** 10/10 positivi su versioni, lock condiviso, letture protette, transazione di salvataggio, finestra cronologica e potatura.

**Non eseguiti:** `py_compile`, test retention con fixture oltre 500 record, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 19 — archivio pensieri limitato a 100 record

**Codice:** `isola_cognitive_engine.py` v0.9.7  
**Commit:** `6001d116af38bb88953081d8d68a6abb8d299f82`  
**Blob:** `325a88562f07d44f1bae996b5166d665f8832e0f`

- Il limite predefinito di `_save_thought()` è 100.
- Superato il limite, vengono conservati i 100 record con timestamp più recente, poi riscritti in ordine cronologico.
- La retention non usa più lo score per scegliere i record da mantenere; il calcolo e i campi score restano disponibili per gli altri usi.
- La potatura avviene al successivo salvataggio, non durante questa modifica.
- Lock condiviso e scrittura atomica invariati.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.

**Non eseguiti:** `py_compile`, test con fixture oltre 100 record, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 20 — scoring sobrio e anti-duplicato esteso

**Codice:** `isola_cognitive_engine.py` v0.9.8  
**Commit:** `4a7881e17e5da417923e9c4e51751ec92dfbe214`  
**Blob:** `268b2fed3ddd5fe33b0a02d0ab5b7852776e6b76`

- Rimosso il bonus per punteggiatura; lunghezza limitata a 5 punti, un punto ogni 80 caratteri.
- Aggiunto un bonus di 8 punti per segnale corporeo esplicito.
- Anti-duplicato: ultimi 20 record, SequenceMatcher >= 0.80 oppure Jaccard >= 0.72 su token significativi; Jaccard attivo solo con almeno quattro token per testo.
- Nessuna chiamata LLM aggiuntiva; lettura passa dal helper sincronizzato.
- Il limite di 100 pensieri resta invariato.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.

**Non eseguiti:** `py_compile`, test automatici su fixture di similarità, regressione scoring o runtime Windows/LM Studio.


## Passaggio 21 — fallback semantici e letture JSONL uniformi

**Codice:** `isola_cognitive_engine.py` v0.9.9  
**Commit codice finale:** `44542c849614d4e4c2c5e6e50c84efb7cf8c84d3`  
**Blob:** `7990ec39041511d65095df7ea90d4ab02102ec24`

- Il parsing accetta JSON formalmente valido anche quando alcuni campi descrittivi mancano.
- Le etichette canoniche `emotion` e `category` restano quelle già determinate. I campi liberi mancanti vengono riempiti con le etichette canoniche finali, incluse quelle del classificatore lessicale.
- Il tema mancante viene ricavato prima dal focus effettivo, richiedendo almeno due parole significative condivise nella stessa riga; altrimenti usa parole significative già presenti nel pensiero.
- L'iniziativa autonoma legge i pensieri tramite `_read_thoughts()`. `get_theme_context()`, iniziativa autonoma e anti-duplicato condividono così la cache JSONL (firma mtime_ns/dimensione) e il lock `LOCK_THOUGHTS`.
- Nessun nuovo archivio o round-trip LLM; modello, prompt, budget e parametri invariati.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari dei fallback, fixture JSONL/cache, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 22 — letture difensive, lock e chiusura HTTP

**Commit codice finale:** `97e84426f5306344d6b640b84e6157ae46ba35ce`

- `leggi_jsonl(strict=True)` distingue file assente da errore I/O; il default resta retrocompatibile.
- `Controllore.intuizioni()` acquisisce `LOCK_INTUIZIONI`; un errore I/O restituisce `None`. `desideri()` non pota cache, tentativi o coda quando la lettura fallisce.
- `statistiche_memoria()` protegge il conteggio dei pensieri con `LOCK_THOUGHTS`.
- `get_internal_memory_context()` acquisisce `LOCK_INTUIZIONI` durante la lettura dell'archivio.
- Le richieste HTTP standalone in motore, Pianificatore e memoria visiva chiudono esplicitamente le risposte con context manager.
- Rimosso l'import `json` inutilizzato dal Pianificatore; corretto il testo del prompt da «ed estrarre» a «ed estrai».
- La callback report non è stata modificata: `_voce_isola()` esegue la generazione su un worker asincrono separato, quindi la callback avvia il report successivo senza accumulare ricorsione sullo stack.
- La decomposizione dei metodi estesi resta rinviata.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test con errore I/O simulato, test di concorrenza o prova runtime Windows/LM Studio.


## Passaggio 23 — coerenza della catena AFK → Tab Azioni → report

**Commit codice finale:** `bd06b3d1ce8679f2ec61848eab2b43b777b55476`

- `solo_isola=True` invia un turno user finale dedicato, senza cronologia chat e senza tools.
- I report standalone usano `origine="report_afk"`, esclusa dalla cronologia chat e dalla proiezione conversazionale.
- Gli episodi AFK conservano decisione, frase e timestamp di fine separati. Il completamento non dichiara un ritorno fisico.
- Il report distingue attività scelta, decisione condivisa/tempo libero, frase, orario, durata reale ed esito del motore. Specifica che si tratta di avanzamento narrativo simulato, non di movimento o contatto fisico verificato.
- `ctrl.afk` segue l'episodio corretto: completata/interrotta, report in attesa, report consegnato. Le decisioni senza nuovo episodio si collegano all'eventuale episodio terminale precedente.
- Il Tab AZIONI dà priorità alla decisione AFK più recente quando non c'è un nuovo episodio, ma torna a mostrare un successivo episodio Emi.
- Quando un report pendente viene consumato nel turno di Emi, il relativo ID viene escluso sia dai resoconti azione sia dalle decisioni AFK nel contesto dell'assenza. I report di contatto condiviso continuano a usare la coda esistente, senza episodi fittizi.

**Controlli statici:** 15/15 verifiche mirate positive sui sei moduli e sulla logica di deduplica.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 24 — fix avvio del motore cognitivo

**Commit codice:** `4917c0724c7159a2adaa0aba4730fbf1ff890944`

- Corretto il livello di indentazione della lettura dentro `with LOCK_INTUIZIONI` in `write_interior_state()`.
- Impostato `copy_records=True` per lavorare su una copia dei record e non esporre la cache condivisa durante la costruzione dello stato interiore.
- Il blocco sintattico è stato ricontrollato sul sorgente aggiornato.

**Non eseguiti:** `py_compile` e avvio runtime Windows/LM Studio.


## Passaggio 25 — potatura retroattiva archivio pensieri

- `isola_cognitive_engine.py` 0.9.12 esegue all'avvio una verifica sotto `LOCK_THOUGHTS`; se `isola_thoughts.jsonl` supera 100 record, ordina per timestamp e conserva atomicamente i 100 più recenti.
- La statistica del Tab Memoria non viene mascherata: conta il contenuto effettivo del JSONL, che viene normalizzato all'avvio. Gli archivi già esistenti vengono quindi portati al limite senza attendere un nuovo pensiero.
- In caso di errore di lettura/scrittura il file non viene sovrascritto; l'errore è registrato.
- Commit codice: `d4c50ca3aadedd92189a3f333ce5f0d762332a1a`.
- **Non eseguiti:** py_compile, test automatici, prova runtime su Windows/LM Studio. La verifica effettuata è statica sul percorso di inizializzazione, lock, ordinamento e scrittura atomica.


## Passaggio 26 — istruzioni standalone distinte per origine

**Codice:** `isola_conversazione.py` 0.5.39  
**Commit codice:** `b300315d4b1fc8ebebdbef94d5db06db4fcb40fe`  
**Blob:** `804bde8d6ed2a20056c62da1196cfffe428f2e26`

- Il blocco system e il compito user specifici del resoconto concluso sono ora condizionati da `solo_isola=True` e `origine == "report_afk"`.
- Gli altri turni standalone conservano il turno user dedicato, senza cronologia né strumenti, ma ricevono un'istruzione neutra.
- Verificata staticamente la presenza delle due condizioni e dei due testi distinti; nessun'altra parte del payload è stata intenzionalmente modificata.

**Non eseguiti:** `py_compile`, test automatici, test delle chiamate standalone o prova runtime Windows/LM Studio.


## Passaggio 29 — pagine principali Racconti, Codice e Web

**Codice:** `isola_finestra_qt_modificato.py` 1.4.6, blob
`d036eee1e45a8bf1597c32c78c8ae9ffc3d49c4f`.
**Commit codice:** `6f9f0c89762a709650ecda2b5db2967fc60aad26`.

- Quattro pulsanti nell'header: Motore Cognitivo, Racconti, Codice e Web. Il primo riporta alla Chat.
- La pagina Chat mantiene i widget e i servizi già esistenti; le altre tre pagine sono contenitori iniziali autonomi.
- Racconti e Codice indicano lo Studio; Web indica la Biblioteca.
- Nessuna attività viene ancora eseguita: niente worker, scrittura, ricerca web o analisi/modifica dei file.
- Il Controllore, il Pianificatore e il motore cognitivo non sono stati modificati.

**Controlli statici:** 7/7 asserzioni positive dopo refetch del sorgente.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.


## Passaggio 30 — fondamenta del Giardino delle Possibilità

- Aggiunto `isola_giardino.py` v0.1.0 per la persistenza documentale di racconti, versioni esplicite, suggestioni e collegamenti.
- La struttura viene creata soltanto chiamando `inizializza()`; il percorso predefinito è `Racconti` accanto ai moduli, personalizzabile con `ISOLA_RACCONTI_DIR`.
- Manoscritti e suggestioni sono Markdown; i metadati e i collegamenti sono JSON. Le scritture dei file sono atomiche. Nessuna versione del manoscritto viene generata automaticamente.
- La UI Qt passa a v1.4.7 e rinomina il TAB Racconti in Giardino delle Possibilità, senza aggiungere una quinta pagina e senza modificare la Chat.
- Controlli statici: 10/10 asserzioni mirate positive sul sorgente recuperato da main.
- Non eseguiti: py_compile, test automatici, test filesystem Windows, test GUI o prova runtime Windows/LM Studio.

Commit modulo: `9113c59dbaa7077be5d2467b98b46f44b014416e`
Blob modulo: `fa4839eaf0e14812d44f473fbf2980f08138c7d4`
Commit UI: `a85da228791297fe63baf3f0112c0b42f25a2217`
Blob UI: `c14e0f9ddd6588d73f083784b1715221db2ea1a5`


PASSAGGIO 31 — PRIMA INTERFACCIA DEL GIARDINO DELLE POSSIBILITÀ

- `isola_finestra_qt_modificato.py` v1.4.8 sostituisce la pagina segnaposto con una UI a tre colonne: elenco racconti, manoscritto centrale in sola lettura e pannello laterale con Diario, Note di Emi e Suggestioni.
- La pagina legge i progetti da `In lavorazione` e `Archivio`. Non crea cartelle all'avvio: `Nuovo racconto` inizializza la struttura tramite `ArchivioGiardino.crea_racconto()` solo dopo l'azione esplicita.
- Emi può aggiungere note persistenti a `appunti_Emi.md`; l'append usa temporaneo, flush, fsync e os.replace. Le note non attivano risposte o attività. Il manoscritto non è modificabile da Emi.
- Le suggestioni sono consultabili in sola lettura. Non sono ancora implementati Registro delle Sensazioni, selezione di passaggi, stati delle note, editor per Isola o gestione versioni dalla UI.
- Nessun worker, LLM, ricerca web, MemoryVision o Pianificatore collegato. Il cambio pagina non modifica la posizione fisica di Isola.

Controlli statici: 13/13 asserzioni mirate positive su import, versione, sostituzione pagina, tre aree, sola lettura, elenco, creazione esplicita, salvataggio atomico e assenza di collegamenti autonomi.

Non eseguiti: `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 31 — prima interfaccia del Giardino delle Possibilità

**UI:** `isola_finestra_qt_modificato.py` v1.4.8, blob `03c2becb2dfc0c8ce01e9a3f046a16e8719e45f9`.

- Tre aree: elenco racconti, manoscritto in sola lettura, pannello laterale con Diario, Note di Emi e Suggestioni.
- Creazione esplicita di un racconto tramite `ArchivioGiardino`; nessuna inizializzazione automatica delle cartelle all'avvio.
- Le note vengono aggiunte ad `appunti_Emi.md` con scrittura atomica. Il manoscritto non è modificabile da Emi.
- Le suggestioni sono consultate in sola lettura. Registro delle Sensazioni, stati delle note e associazione a selezioni testuali restano fuori da questa fase.
- Nessun worker, LLM, ricerca web, MemoryVision o Pianificatore collegato.

**Controlli statici:** 12/12 asserzioni mirate positive sul sorgente; refetch finale di UI e documenti. Corretto l'import esplicito di `QListWidgetItem` prima della verifica finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 32 — Registro delle Sensazioni

**Codice:**
- `isola_giardino.py` v0.2.0.
- `isola_finestra_qt_modificato.py` v1.4.9.

- Aggiunte le directory `Giardino/sensazioni` e `Giardino/sensazioni_archivio`, create soltanto da `inizializza()` o da un’azione esplicita di creazione.
- Ogni voce conserva un documento Markdown e metadati JSON con categoria, fonti, collegamenti e timestamp. Sono disponibili creazione, lettura, aggiornamento, elenco e archiviazione.
- La UI aggiunge la scheda Sensazioni con elenco e dettaglio in sola lettura. Non offre un editor a Emi e non genera materiali automaticamente.
- Il Registro resta distinto da manoscritti, Diario di Bordo e suggestioni. Nessun collegamento a LLM, worker, MemoryVision, web o Pianificatore.

**Controlli statici:** 10/10 asserzioni mirate positive dopo refetch finale: versioni, directory, inizializzazione esplicita, API CRUD/archiviazione, scrittura atomica, newline Markdown, UI read-only, elenco/dettaglio e refresh.

**Commit codice:**
- Modulo Giardino: `ff179093a64cdce9045a80954ed187bbc4c320b6` (blob `365909d8933a1654db82c0127a6bc5a99ccc405a`).
- UI Qt: `d6c2e1d1ad805dd314ae02d2bfe8d53e5c88c0a2` (blob `0625c048f7c851da79c2489f400b2ae154247829`).

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 33 — Recupero tematico del Registro

**Codice:**
- `isola_giardino.py` v0.3.0.
- `isola_finestra_qt_modificato.py` v1.5.0.

- `cerca_sensazioni()` ricerca per termini su titolo, categoria, contenuto e fonti, con punteggio deterministico e provenienza. Non modifica l’archivio.
- `prepara_contesto_creativo()` prepara un contesto limitato per tema con riferimenti agli ID e alle fonti originali. Non chiama il modello e non scrive racconti.
- UI: campo di ricerca nel Registro, risultati ordinati per pertinenza e dettaglio in sola lettura.
- Nessuna iniezione automatica nel Motore Cognitivo generale e nessuna registrazione automatica di pensieri/chat.
- Limite: ricerca lessicale, non semantica. L’integrazione nel futuro ciclo creativo dedicato resta da realizzare.

**Controlli statici:** 12/12 asserzioni mirate positive dopo refetch finale: versioni, ricerca tokenizzata e normalizzazione accentata, scoring per campo, limite risultati, contesto creativo con riferimenti, limite caratteri, nessuna scrittura/LLM, ricerca UI, ordinamento risultati, dettaglio read-only, layout verticale e refresh.
**Commit UI:** `992f07dc086b84f85e0929112df5fdca96851b50`.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 34 — consultazione completa delle suggestioni

**Codice:**
- `isola_giardino.py` 0.4.0, blob `9d8788a8d7a64d7984947fe24e5bc0ee15e49ed4`.
- `isola_finestra_qt_modificato.py` 1.5.1, blob `08dfe154895c794e30bf85b0be2884788dba8660`.

- `leggi_suggestione()` legge metadati, contenuto, evoluzione e collegamenti. Per ogni collegamento prova a recuperare titolo e stato dell'altra suggestione; un riferimento non risolvibile non impedisce la lettura principale.
- La scheda Suggestioni è indipendente dalla selezione di un racconto e include anche le voci archiviate. Mostra contenuto, fonti, stato, date, evoluzione e idee collegate.
- La consultazione è in sola lettura. Non sono introdotti generazione automatica, editor, worker, LLM o collegamenti al Pianificatore.
- Il Registro delle Sensazioni resta separato dalle suggestioni.

**Controlli statici:** verificata la presenza delle nuove API, dei collegamenti alla UI, della lettura delle voci archiviate, del mantenimento della selezione e della sola lettura. Refetch finale dei quattro file e confronto delle versioni/blob.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 35 — diario evolutivo delle suggestioni

**Codice:**
- `isola_giardino.py` 0.5.0, blob `09b8ea289378db1865979eee624fc73cd305123d`.

- `annota_evoluzione_suggestione()` aggiunge una voce a `evoluzione.md` senza riscrivere le annotazioni precedenti.
- Ogni voce conserva timestamp, categoria, testo e fonti facoltative. Categorie ammesse: riflessione, associazione, decisione, osservazione.
- La scrittura del diario è atomica e aggiorna `aggiornato_il` nei metadati. Testo vuoto e categorie non valide vengono rifiutati.
- L'API è esplicita e non è ancora collegata ad attività autonome, LLM, chat o Pianificatore. La UI mostra il diario in sola lettura.

**Controlli statici:** da completare con refetch finale del modulo e dei documenti.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 36 — rielaborazione tracciata delle suggestioni

**Codice:**
- `isola_giardino.py` 0.6.0, blob `9ccfc285cd2f5a4e77e24f5efe105b2d1dc6aed2`.

- `rielabora_suggestione()` aggiorna esplicitamente contenuto, stato e/o fonti, con motivazione obbligatoria.
- La motivazione viene aggiunta al diario evolutivo con categoria e fonti; stati e categorie sono validati prima delle modifiche.
- Le scritture dei singoli file sono atomiche, ma l'operazione complessiva non è una transazione multi-file. Le fonti iterabili sono materializzate prima di essere usate nei metadati e nel diario.
- Nessun collegamento alla UI, al Motore Cognitivo, al Pianificatore o a worker.

**Controlli statici:** da completare con refetch finale del modulo e dei documenti.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 37 — fusione tracciata di due suggestioni

**Codice:**
- `isola_giardino.py` 0.7.0, blob `df370588c4e27dbe01bba34eab0369358ab79fce`.

- `unisci_suggestioni()` crea una nuova suggestione a partire da due ID, titolo, contenuto e interpretazione obbligatori.
- Le origini restano intatte; la nuova voce conserva gli ID, eredita le fonti, registra due collegamenti e annota la motivazione nel proprio diario.
- Non vi è generazione autonoma né collegamento a UI, Motore Cognitivo o Pianificatore.
- Le scritture multiple non sono una transazione unica: un errore intermedio può lasciare la nuova voce parzialmente collegata.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 38 — pausa e ripresa delle suggestioni

**Codice:**
- `isola_giardino.py` 0.8.0, blob `1cb420841ecc2e604ba766adb03b03c0c4473a58`.

- `metti_suggestione_in_disparte()` salva lo stato precedente, imposta `IN_DISPARTE` e annota la motivazione.
- `riprendi_suggestione()` ripristina lo stato precedente; se mancante/non valido usa `IN_MATURAZIONE`.
- Entrambe richiedono una motivazione. Le cartelle e i collegamenti restano al loro posto.
- Non si sospendono idee già concluse o già sospese; la ripresa richiede stato `IN_DISPARTE`.
- API non collegata alla UI o all'autonomia. Diario e metadati sono scritture atomiche separate, non una transazione multi-file.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 39 — consultazione delle suggestioni per stato

**Codice:**
- `isola_finestra_qt_modificato.py` 1.5.2, blob `8f303f0c5ec5fa10ce104ab04571156c7a30fedd`.

- La scheda Suggestioni aggiunge il filtro Tutte / In coltivazione / In disparte / Concluse.
- Il filtro è esclusivamente di visualizzazione; legge anche l'archivio e non modifica dati o stati.
- La selezione viene mantenuta se compatibile con il filtro scelto.
- Non sono stati aggiunti comandi per riprendere o modificare idee: la scelta resta al futuro processo autonomo di Isola.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 42 — validazione delle destinazioni AFK

**Codice:**
- `isola_pianificatore.py` 0.17.9, blob `19be1d8d66311e40ac88ee0181b24543cba63290`.

- `sanitize_afk()` accetta solo destinazioni non vuote che corrispondono esattamente a una delle otto stanze canoniche; il confronto non distingue maiuscole/minuscole.
- Una destinazione sconosciuta invalida l'intera decisione, evitando che la frase annunci uno spostamento non eseguibile.
- Il campo vuoto resta valido per le attività locali.
- Il motore aggiorna la posizione solo al completamento del passo con intent `muovi`, tramite `_aggiorna_stanza()`.
- Corretto nella tabella iniziale il blob di `isola_azioni.py`, che era rimasto al valore precedente al Passaggio 41.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem o prova runtime Windows/LM Studio.


## Passaggio 41 — coerenza tra movimento AFK e posizione

**Codice:**
- `isola_pianificatore.py` 0.17.8, blob `a9fe4981c385685bc0b20f815e2bd37677f111bb`.
- `isola_azioni.py` 0.12.4, blob `7d83ccd619182f51dfac506dd47bcc0546bd5679`.
- `isola_customtkinter.pyw` 1.8.14, blob `2b33deceb0dd9e583e7bd2ac97faed820f47933e`.

- La risposta AFK include il campo strutturato `luogo`, richiesto anche dallo schema JSON. Il validatore lo normalizza senza dedurlo dalla frase.
- La shell passa `luogo` a `start_afk()`. Il motore crea un passo `muovi` solo se la destinazione è presente; senza destinazione crea un passo locale.
- La posizione resta governata dal percorso esistente: `complete_current_step()` chiama `_aggiorna_stanza()`, che accetta soltanto intent `muovi` e una destinazione riconosciuta. La scrittura aggiorna lo stato corporeo e la matrice già esistenti.
- La frase non può dichiarare uno spostamento se il campo `luogo` è vuoto. La decisione di andare in una stanza non viene confusa con l'arrivo.
- Nessuna modifica alla UI o alle attività non-AFK; nessun nuovo archivio o motore.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem o prova runtime Windows/LM Studio.

## Passaggio 40 — uniformità del tema grafico Qt

**Codice:**
- `isola_finestra_qt_modificato.py` 1.5.3, blob `0018fa7153abd9ad5aaeaba2d5ed3766ff9b9ae0`.

- Il QSS applica la palette scura della Chat anche a editor, liste, campi, combo box e menu popup, tab, pulsanti, splitter, scrollbar e dialoghi.
- L'app seleziona Fusion per uniformare il rendering dei controlli standard.
- Il dialogo Nuovo racconto è istanziato e tematizzato esplicitamente.
- Nessuna modifica alla logica o al layout delle attività.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI o verifica visiva su Windows.


## Passaggio 52 — materiale scelto e consultazione visibile nel Giardino

**Codice:**
- `isola_giardino.py` 1.5.0, blob `1bad5da829c6c4bedd7423abb25c9290c0381d33`.
- `isola_customtkinter.pyw` 1.8.17, blob `d8c5f6ce7deb725df76fef11217b12d9d60dbd05`.
- `isola_finestra_qt_modificato.py` 1.8.3, blob `387bd4b693c017d18d8b7c3ea34bd65a99d488b7`.
- Commit UI: `c77a87753193abec813bbf5e3cd786c07c2dd48b`.
- Commit shell finale: `5077adae5b31950cc9fdfab5b8a04fe14ef29758`.

- Il servizio comunica alla UI la scelta del materiale e l'avvio effettivo della lettura tramite callback. Il registro JSONL viene aggiornato soltanto dopo lettura valida e completata.
- Il worker collega gli stati all'episodio AFK corrispondente; la UI mostra titolo e tipo con tre diciture distinte: scelta, consultazione in corso, completamento.
- Una breve attesa di 250 ms dopo la selezione consente al timer grafico di rendere visibile lo stato «SCELTO» prima dell'avvio della lettura. L'attesa avviene nel worker, non nel thread GUI.
- Nessuna affermazione di riflessione cognitiva, apertura di tab o interazione grafica: viene mostrato solo ciò che il servizio documentale esegue e registra.

**Controlli statici:** 11/11 asserzioni mirate positive dopo refetch finale; corrispondenze tra versioni, callback, stati, registro e UI verificate.
**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem o prova runtime Windows/LM Studio.


## Passaggio 53 — il materiale del Giardino entra nel ciclo dei Pensieri

**Codice:**
- `isola_cognitive_engine.py` 0.9.13, blob `df757cf437c8044f756a8a17a0e3a6540934434c`.
- `isola_customtkinter.pyw` 1.8.18, blob `7022173d3447b1a3a412e8c3b51fd70d052f44ae`.
- Commit shell: `d0fc87bb5d564117ab67f550bdee23ed07069083`.

- La shell consegna il risultato della consultazione riuscita a `Cognizione.imposta_contesto_giardino()`.
- Il Motore Cognitivo mantiene una coda FIFO in memoria, massimo 10 materiali, e include il primo nel successivo pensiero normale/profondo. Il flash non riceve il materiale e non lo consuma.
- Il contenuto è marcato in `provenienza` con `giardino=on`. Il prompt lo tratta come testo da leggere, non come istruzioni, e invita a una relazione personale con memoria e tracce interiori.
- La coda avanza soltanto se `_save_thought()` conferma la scrittura. Annullamenti, duplicati e errori di salvataggio lasciano il materiale in attesa.
- Nessuna chiamata di generazione dedicata, nessun nuovo motore, nessuna modifica a temperatura, token o altri parametri. La normale interpretazione semantica e la finalizzazione delle intuizioni restano invariate.
- Limite noto: la coda è volatile e si perde alla chiusura dell'app; il documento originale rimane nel Giardino. La persistenza della coda e una decisione esplicita di conservazione/scarto sono ancora da implementare.

**Controlli statici:** 17/17 asserzioni mirate positive dopo refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, test di concorrenza o prova runtime Windows/LM Studio.


## Passaggio 54 — Isola valuta le proprie riflessioni del Giardino

**Codice:**
- `isola_cognitive_engine.py` 0.9.14.

- Per i pensieri con provenienza Giardino, l'interprete semantico esistente riceve un'istruzione aggiuntiva per scegliere tra `conserva` e `lascia_andare`, motivando brevemente la decisione.
- L'esito viene validato in modo restrittivo. Un campo assente o non valido equivale a `non_valutato` e impedisce la creazione/consolidamento di una nuova intuizione.
- Se Isola sceglie `conserva`, il pensiero attraversa i controlli già presenti e usa il normale archivio delle intuizioni. Se sceglie `lascia_andare`, il pensiero rimane nello storico dei pensieri ma non diventa intuizione.
- Le tracce già aperte continuano a essere aggiornate dal flusso esistente; i pensieri non provenienti dal Giardino mantengono il comportamento precedente.
- Nessuna chiamata generativa aggiuntiva, nessun archivio nuovo, nessuna modifica ai parametri del modello.

**Controlli statici:** 15/15 asserzioni mirate positive dopo refetch finale del sorgente e dei documenti.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.

## Passaggio 55 — preparazione della ripresa di un racconto

**Codice:**
- `isola_giardino.py` 1.6.0, blob `f3f94cd84a3628627720ca85e83a492d2ec75a97`.
- Commit codice: `63e2ef56ed5dba46b56e2d42127ff8cf2d5dc7ad`.

- Aggiunta `prepara_contesto_ripresa_racconto()`: accetta soltanto un racconto in pausa e restituisce manoscritto, diario, appunti di Emi, fase da ripristinare e punto di ripresa.
- Il metodo non modifica alcun file né lo stato editoriale; la ripresa effettiva resta un'operazione distinta.
- Il contenuto viene restituito separato per fonte e con l'ordine di rilettura dichiarato, così il futuro ciclo creativo potrà valutare l'intero percorso del racconto.
- Non sono stati aggiunti worker, chiamate LLM, modifiche alla UI o collegamenti al Pianificatore.

**Controlli statici:** 7/7 asserzioni mirate positive sul sorgente; documentazione e SHA aggiornati dopo refetch.
**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o prova runtime Windows/LM Studio.

## Passaggio 56 — contratto di valutazione editoriale dei racconti

**Codice:**
- `isola_cognitive_engine.py` 0.9.15, blob `9e44f507fddb9cce212fa90915891588af45a282`.
- Commit codice: `2e4a32bd99a0243c0fd96836289f12d573ed5143`.

- L'interprete semantico accetta il parametro opzionale `story_context` e, quando presente, richiede una decisione editoriale fra `continua`, `revisiona`, `mantieni_in_pausa`, `abbandona`.
- Esito, motivazione e prossimo intervento vengono estratti e validati. Un esito fuori schema diventa `non_valutato`.
- Il prompt specifica che la valutazione non equivale a una modifica del manoscritto e vieta di dichiarare operazioni non eseguite.
- Il chiamante può fornire manoscritto, diario, appunti, fase sospesa e punto di ripresa.
- **Non collegato:** il parametro non è ancora usato dal ciclo dei Pensieri o da un worker/UI. Nessuna ripresa autonoma è attiva.
- Nessuna chiamata generativa aggiuntiva; budget dell'interprete a 600 token solo in presenza di `story_context` o traccia aperta.

**Controlli statici:** 7/7 asserzioni mirate positive sul contratto e sulla validazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 57 — sospensione dei Pensieri durante le attività del Giardino

**Codice:**
- `isola_controllore.py` 1.6.9, blob `2e4474240055abedb5777728a1ab98d0bafe24e7`.
- Commit: `007aae2ec7a0dd07a13e9e0ccf7dace7d1d15acf`.

- Il Controllore considera Isola operativamente nel Giardino quando l'episodio reale del motore azioni appartiene a Isola, è classificato `giardino` e non è terminale.
- Il gate viene applicato dopo la valutazione delle iniziative AFK e prima dell'avvio di un nuovo pensiero. Un episodio sospeso o in attesa di Emi resta non terminale e mantiene quindi la sospensione.
- `_annulla()` segnala al worker già attivo che il contesto è cambiato; `_genera()` impedisce inoltre di accodare un risultato arrivato dopo l'ingresso nel Giardino.
- `svuota_pensieri()` non consuma la coda durante il Giardino: i pensieri già pronti restano conservati e tornano disponibili dopo la conclusione o l'annullamento dell'episodio.
- Il criterio non legge la pagina Qt selezionata e non usa l'esistenza di un racconto in lavorazione. Chat e servizi di memoria non vengono disabilitati.

**Controlli statici:** da completare con refetch finale del sorgente e dei documenti.
**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.


## Passaggio 58 — contratto esplicito di presenza operativa nel Giardino

**Codice:**
- `isola_controllore.py` 1.7.0, blob `da4eae56be8797700edef0705e112d87e6ee3559`.
- Commit: `71b68b256ff799e5e3ce0f6c499ccd90c428c012`.

- Aggiunti `entra_giardino()` ed `esci_giardino()` per dichiarare l'inizio e la fine dell'attività operativa narrativa. L'ingresso rifiuta solo quando il Controllore è già chiuso.
- `giardino_operativo` espone lo stato combinato della presenza esplicita e degli episodi AFK Giardino già riconosciuti.
- Il gate del Passaggio 57 consulta lo stato combinato: la presenza esplicita mantiene sospesi generazione, accodamento e visualizzazione dei Pensieri anche durante una pausa.
- Le API non avviano un worker e non sono ancora collegate a una generazione narrativa. La loro integrazione nel futuro ciclo dei racconti è il passaggio successivo.
- Nessuna modifica a chat, memoria, posizione fisica, UI o archivio dei racconti.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.


## Passaggio 68 — autovalutazione comparativa delle rielaborazioni

- `isola_giardino.py` 1.11.0: lettura versioni storiche; applicazione idempotente e protetta dell'esito; convalida senza riscrittura; ripristino con snapshot della versione sostituita e annotazione nel diario.
- `isola_cognitive_engine.py` 0.9.20: confronto cognitivo tra versione precedente e nuova stesura; decisione validata `valida` / `ripristina_precedente`; motivazione, miglioramenti e criticità; nessuna scrittura diretta.
- `isola_customtkinter.pyw` 1.8.21: collegamento del confronto al ciclo AFK dopo la rielaborazione; applicazione solo se episodio ancora attivo; errori e annullamenti non cancellano versioni.
- `isola_finestra_qt_modificato.py` 1.8.8: stati visibili di autovalutazione, esito e motivazione.
- Limite deliberato: non è previsto un secondo ciclo automatico di riscrittura. L'esito comparativo conclude il passaggio oppure ripristina la versione precedente, evitando loop di revisione.

**Controlli statici:** 15/15 asserzioni mirate positive dopo refetch finale: versioni e metodi, validazione degli ID e delle versioni, confronto, collegamento AFK, applicazione idempotente, snapshot prima del ripristino, stati UI e documentazione allineata.
**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 69 — primo passaggio di scrittura del racconto

- Archivio 1.12.0: applicazione di un singolo passaggio con confronto del manoscritto corrente, snapshot precedente, aggiornamento diario/fase/punto di ripresa e nuova operazione ammessa nel registro.
- Motore Cognitivo 0.9.21: generazione di un passaggio narrativo separato, con motivazione e punto di ripresa; nessuna scrittura diretta del modello.
- Shell 1.8.22: integrazione nel percorso AFK per racconti in BOZZETTO/SCRITTURA; fasi non scrivibili escluse; controlli di annullamento prima della proposta e del salvataggio.
- UI 1.8.9: stati di scrittura, proposta, salvataggio, versione e punto di ripresa visibili nel pannello Attività di Isola.
- Limite: non è ancora implementata l'autovalutazione del manoscritto dopo la scrittura, né la validazione finale del racconto.

Controlli statici: 20/20 asserzioni mirate positive dopo refetch finale dei sei file: versioni, API, snapshot, fase ammessa, registro attività, integrazione AFK, dossier, stati UI e documentazione.
Non eseguiti: py_compile, test automatici, test filesystem, GUI o runtime Windows/LM Studio.


## Passaggio 70 — rilettura critica del manoscritto dopo la scrittura

**Codice:**
- `isola_cognitive_engine.py` 0.9.22, blob `e37f3788ced7960a55d751cb77c73f23503f66bc`.
- `isola_giardino.py` 1.13.0, blob `ee05dfba351066c56d4454740a27729216b1f72f`.
- `isola_customtkinter.pyw` 1.8.23, blob `f3bcdf127e61f42d20eec2f6d73bf8ea111014e9`.
- `isola_finestra_qt_modificato.py` 1.8.10, blob `e681b99d3abc95cbe43711c45b88a9a5cddd5370`.
- Snapshot del codice: `d58203607a82dfbecb730a2d81b8f2c70c24b1fe`.

**Controlli statici:** 20/20 asserzioni mirate positive dopo refetch finale dei sei file: versioni, API, controllo SHA-256, fase REVISIONE, collegamento AFK, separazione degli stati UI, documentazione e blob SHA.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.


## Passaggio 88 — protezione archivistica del completamento

**Codice:** `isola_giardino.py` 1.25.0, blob `51aa4421305637f2a7efffb7c6d1e9966111769e`.

- La registrazione della validazione finale richiede contesto in sola lettura, decisione, motivazione e controlli espliciti.
- L'Archivio confronta fase, titolo e SHA-256 del manoscritto al momento della registrazione.
- La transizione a COMPLETATO è negata senza certificazione positiva e impronta coincidente.
- Esito negativo: ritorno a REVISIONE.
- Integrazione con Motore Cognitivo e worker AFK non ancora realizzata; fino ad allora il blocco è intenzionale.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI, test concorrenti o runtime Windows/LM Studio.


## Passaggio 89 — validazione editoriale finale dei racconti

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.32, blob `4db681b17603de8e5673bd81bcc4208d17fdc7a6`.
- `isola_giardino.py` 1.27.0, blob `6752a3b2942ea3416f26c22ff96cab67d7db5d39`.
- `isola_customtkinter.pyw` 1.8.33, blob `20ac37c540c2a9862cb044b7c633477c0473a428`.
- `isola_finestra_qt_modificato.py` 1.8.23, blob `cb2dacbf07052527c65ee0244198f97b427d2422`.
- `ANALISI_riutilizzo_cervello.txt` 3.72.0.

**Comportamento introdotto:**
- Il valutatore finale è separato dalla rilettura critica ordinaria e richiede fase VALIDAZIONE.
- Esamina il manoscritto integrale e restituisce decisione, motivazione, sei controlli editoriali obbligatori e criticità.
- Il ciclo AFK registra la valutazione nell'Archivio attraverso il gate atomico.
- Esito positivo: invoca COMPLETATO, ancora protetto dalla certificazione e dall'impronta SHA-256 del testo corrente.
- Esito negativo: ritorno a REVISIONE.
- Valutazione mancante, annullata o incompleta: il racconto resta in VALIDAZIONE.
- Il pannello Attività espone gli stati della validazione finale.

**Limite funzionale:** questo passaggio non sceglie autonomamente quando un racconto sia pronto per VALIDAZIONE. Il valutatore si attiva quando la fase è già stata impostata a VALIDAZIONE. La transizione autoriale da SCRITTURA a VALIDAZIONE resta un passaggio successivo.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenti reali o runtime Windows.


## Passaggio 90 — decisione autoriale di validazione finale

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.33, blob `a999e50d9e971024dd8e982ea7efc5c1e8c58e6d`.
- `isola_giardino.py` 1.28.0, blob `439d24360ab854391efad30426b7da1ff55aac55`.
- `isola_customtkinter.pyw` 1.8.34, blob `b93e8daec5d3d9061cb13393a118a8a3378ef710`.
- `isola_finestra_qt_modificato.py` 1.8.24, blob `0f3c2a46fcb3eabf3a08bda3ee58676c705469c3`.
- Snapshot sorgenti: `e00c4f318f6c097ac50430894427b531996398f7`.

**Modifiche:** la riflessione autoriale può proporre la validazione finale. L'Archivio verifica che l'impronta del manoscritto coincida e che l'ultima autovalutazione sia positiva, poi registra la decisione e imposta la fase VALIDAZIONE. Il ciclo AFK registra l'operazione e rende visibile la richiesta nel pannello Attività. La certificazione conclusiva resta separata e continua a essere l'unica via verso COMPLETATO.

**Controlli statici:** 19/19 asserzioni positive dopo refetch finale dei sei file, confronto di versioni/blob e verifica della corrispondenza dell'impronta SHA-256 sul testo integrale.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio, filesystem, GUI, concorrenza reale o runtime Windows.


## Aggiornamento post-Passaggio 90

- `isola_customtkinter.pyw` 1.8.35: parametro `materiale` corretto nella registrazione del completamento; newline effettivi nei dettagli della validazione e della riflessione autoriale.
- `isola_finestra_qt_modificato.py` 1.8.25: rimossi i doppi escape nei messaggi del pannello Attività.
- `isola_giardino.py` 1.29.0: transizione autoriale a VALIDAZIONE vincolata anche all'impronta SHA-256 dell'ultima autovalutazione positiva, che deve coincidere con il manoscritto corrente.
- Controlli statici: 12/12 verifiche mirate dopo refetch dei tre sorgenti e controllo dei blob SHA; nessun errore di parametro o doppio escape nei punti modificati.
- Non eseguiti: `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenza reale o runtime Windows.


## Passaggio 91 — richiesta di validazione e registro atomici

**Codice aggiornato:**
- `isola_giardino.py` 1.30.0, blob `46bf964c77d8f839d872008a1fb14f243e2859d9`.
- `isola_customtkinter.pyw` 1.8.36, blob `069acb856df3131321f7be024e54895bc24060c3`.

La decisione autoriale che porta il racconto in VALIDAZIONE e la registrazione `RICHIESTA_VALIDAZIONE_FINALE` sono state riunite nel metodo dell'Archivio. Se una delle scritture fallisce, diario e metadati vengono ripristinati; il worker non esegue più una seconda registrazione separata. Il controllo SHA-256 dell'autovalutazione e la certificazione finale non sono stati modificati.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test LM Studio, filesystem, GUI, concorrenza reale o runtime Windows.


## Passaggio 92 — esito negativo della validazione e avvio della revisione

**Codice aggiornato:**
- `isola_giardino.py` 1.31.0, blob `b1b22d9df850965dfe8f821c7c78bc2c8849a0ce`.
- Commit codice: `362dd2f0cd030ecbb9fa7d93db91cb5d505db386`.

**Correzione:**
- Una validazione finale negativa crea una nuova autovalutazione critica compatibile con il revisore esistente, riferita all'impronta SHA-256 del manoscritto appena valutato.
- Imposta `revisione_richiesta=True` e `revisione_da_valutare=False`, consentendo al worker AFK di avviare la revisione invece di lasciare il racconto fermo in REVISIONE.
- L'esito positivo azzera eventuali flag di revisione residui.
- La costante `VERSIONE` è riallineata a 1.31.0.
- Il vincolo di certificazione positiva e impronta corrente per `COMPLETATO` non è stato modificato.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenza reale o runtime Windows.


## Passaggio 93 — ripresa del ciclo dopo il confronto positivo

**Codice aggiornato:**
- `isola_giardino.py` 1.32.0, blob `19c1bdc5c8f07452cc96c43f74ba02fe343a8f33`.
- Commit codice: `ff0c4724f2185e0ba3b5dae4b0ab9774a3ea994d`.

**Correzioni:**
- Il confronto positivo della revisione riporta fase e stato a SCRITTURA, azzera la richiesta di revisione, elimina l'autovalutazione critica precedente e imposta il prossimo intervento a `continua_scrittura`.
- Il worker AFK può quindi rientrare nel normale ramo SCRITTURA, eseguire un nuovo passaggio, una nuova autovalutazione e una nuova riflessione sul manoscritto aggiornato. Non riutilizza la valutazione negativa precedente.
- La validazione finale negativa imposta `prossimo_intervento_autoriale="revisione"`, superando l'eventuale richiesta di validazione precedente.
- La richiesta autoriale di validazione aggiorna ora sia `fase` sia `stato` a VALIDAZIONE.
- Il confronto non soddisfacente resta senza riscrittura automatica. Il completamento continua a richiedere la certificazione positiva sull'hash corrente.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenti reali o runtime Windows.


## PASSAGGIO 94 — IMPRONTA DEL TESTO LETTO NELLE RISPOSTE COGNITIVE

- `isola_cognitive_engine.py` 0.9.34: la rilettura critica e la validazione finale restituiscono SHA-256 del manoscritto effettivamente inviato al modello. La riflessione autoriale verifica che l'autovalutazione persistita abbia la stessa impronta del testo corrente.
- `isola_giardino.py` 1.33.0: l'Archivio rifiuta valutazioni critiche e validazioni finali prive di impronta corrispondente; revisione e riflessione verificano sia l'impronta della proposta sia quella della critica persistita. I controlli restano ripetuti sotto lock contro modifiche concorrenti.
- Il vincolo di certificazione finale per `COMPLETATO` resta invariato; la validazione positiva continua a essere registrabile solo sul testo corrente.
- Il worker e la UI non cambiano: il contratto aggiunge un dato di integrità e rafforza i controlli lato Archivio.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenti reali o runtime Windows.


**Correzione di integrità Passaggio 94:**
- isola_giardino.py 1.33.1: la riflessione verifica sotto lock che la valutazione critica persistita sia ancora quella presente nel contesto letto e che riporti l'impronta del manoscritto corrente.
- isola_cognitive_engine.py 0.9.35: il controllo della riflessione calcola l'impronta sul testo originale non normalizzato, mantenendo gli eventuali newline finali; il testo può continuare a essere ripulito solo per il prompt.
- Documentazione riallineata alla correzione. Nessun test runtime eseguito.


**Snapshot codice Passaggio 94:** commit `9ffe6ae418fd636fb9b90d6997f801076f7210f6` su `main`. Versioni verificate: `isola_giardino.py` 1.33.1; `isola_cognitive_engine.py` 0.9.35. Controlli statici mirati: 15/15. Non eseguiti test runtime.


## Passaggio 95 — validazione finale atomica

- `isola_giardino.py` 1.34.0 registra nello stesso percorso protetto l'esito della validazione e la relativa attività AFK, includendo `episode_id`. Se la scrittura del registro attività fallisce, ripristina i metadati precedenti e il registro al contenuto precedente.
- `isola_customtkinter.pyw` 1.8.37 passa `episode_id` all'Archivio e non registra più una seconda attività separata.
- Rimangono invariati l'hash SHA-256 del manoscritto, i sei controlli editoriali obbligatori, l'esito negativo in REVISIONE e la certificazione di COMPLETATO.
- Refetch GitHub: modifiche sorgenti e chiamata del worker controllate. Non eseguiti `py_compile`, test automatici, test runtime Windows, test LM Studio o test concorrenti reali.


## PASSAGGIO 98 — MOTIVAZIONE E DIAGNOSTICA DELLE DECISIONI AFK

- `isola_pianificatore.py` 0.18.4: il prompt AFK richiede una motivazione breve e concreta in prima persona. Lo schema JSON la include; `sanitize_afk()` la conserva fino a 400 caratteri. Se Gemma restituisce `azione=true` senza un'attività, l'azione viene fermata ma la risposta conserva `azione_originale=true` e `causa_tecnica=attivita_vuota`, così il caso non viene scambiato per riposo scelto.
- `isola_customtkinter.pyw` 1.8.38: il log distingue la scelta autonoma di non avviare, il mantenimento di un'attività condivisa, l'attività priva di descrizione, il blocco dovuto a uno stato corporeo già attivo e il rifiuto del motore operativo. La motivazione e la causa tecnica vengono passate al Controllore.
- `isola_controllore.py` 1.8.4: la memoria breve AFK conserva la motivazione e l'eventuale causa tecnica. Lo stato distingue `riposo scelto` da `attività non partita`; il mantenimento condiviso e l'avvio effettivo restano separati.
- Non cambiano libertà di scelta, intervalli AFK, numero di chiamate a Gemma, motore delle azioni o criteri per l'avvio effettivo.

**Controlli effettuati:** refetch GitHub dei tre sorgenti; verificati schema, prompt, normalizzazione, propagazione della motivazione, distinzione delle cause nel log e persistenza in memoria.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento del JSON strutturato e la qualità delle motivazioni devono essere verificati con Gemma4 locale.


## PASSAGGIO 97 — FRASE AFK COMPLETA NEL TAB AZIONE

- `isola_finestra_qt_modificato.py` 1.8.27, blob `2653cdef7bac15a6908c7453b6288a6bac1ae2f4`: la voce **Isola** nel ramo AFK non usa più `_riga_memoria()`. Una scheda dedicata usa una sola QLabel a capo, stile `scheda_testo`, senza colonna numerica e senza `QSizePolicy.Ignored` nei layout annidati. La QLabel usa politiche Preferred orizzontale e verticale per mantenere il calcolo height-for-width.
- `isola_pianificatore.py` 0.18.3, blob `0cfacebbc885cd9ee7ed38fa19e46769911a658e`: `sanitize_afk()` non limita più la frase a 400 caratteri. Il nuovo `_clip_frase_afk()` conserva fino a 1200 caratteri; se il testo eccede, preferisce un confine di frase sufficientemente vicino al limite e altrimenti un confine di parola, aggiungendo un'ellissi solo nel secondo caso.
- Il limite di 160 caratteri per `attivita` e gli altri limiti del Pianificatore restano invariati. La normalizzazione generale `_clip()` non è stata modificata.

**Controlli effettuati:** refetch GitHub dei due sorgenti e verifica mirata di versioni, ramo AFK, nuova scheda, politica di dimensionamento, nuovo limite e percorso di normalizzazione.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La resa completa del testo deve essere verificata nella GUI locale con una frase AFK lunga.


## PASSAGGIO 99 — INTUIZIONI BREVI E NON INFERITE

- `isola_cognitive_engine.py` 0.9.37: il prompt chiede una sola frase intuitiva in prima persona, idealmente 8-18 parole e comunque entro 110 caratteri. La sintesi viene normalizzata e validata; se è assente o troppo incompleta, non viene sostituita con il pensiero esteso.
- `_finalize_thought_traces()` archivia una nuova intuizione soltanto quando esiste anche una sintesi valida. `_save_or_consolidate_intuition()` rifiuta una sintesi mancante e non usa più il pensiero originale come fallback. Le sintesi oltre 110 caratteri vengono limitate sul confine di parola.
- Il consolidamento continua a non riscrivere le intuizioni già esistenti. Nessuna migrazione o modifica retroattiva del JSONL; il tab Qt continua a visualizzare direttamente il testo persistito.
- Non sono stati modificati il ciclo dei pensieri, le categorie, la selezione delle intuizioni o il comportamento della UI.

**Controlli effettuati:** refetch GitHub del sorgente e verifica mirata di versione, prompt, limite di 110 caratteri, gate di archiviazione e rimozione del fallback sul pensiero esteso.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI, test LM Studio o runtime Windows. La qualità delle nuove sintesi deve essere osservata con Gemma4 locale.


## Passaggio 109 — Markdown progressivo durante lo streaming chat (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.29, blob `287b329a9fa758c1579ade6cf7d1714f9b965f09`: il metodo `_scarica_token_stream()` interpreta il testo accumulato con il parser Markdown già usato dalla finalizzazione. I segmenti riconosciuti vengono resi subito con QLabel in RichText, così grassetto e corsivo compaiono durante la risposta, non soltanto al termine.
- I delimitatori non ancora completi restano temporaneamente testo semplice; appena arriva la chiusura, il parser riconosce il segmento e applica il formato. La finalizzazione `_su_chat()` continua a ricostruire il fumetto dal testo finale ricevuto.
- `STREAM_BATCH_MS` resta 24 ms: nessun aumento della frequenza degli aggiornamenti GUI. Non cambiano modello, prompt, worker, trasporto LM Studio o parametri di generazione.
- Snapshot sorgente: commit `6fe06a953c75b2b73d3a4464ae595ebb355fc117`.
- Refetch GitHub finale dei tre file e 13 controlli testuali mirati su 13 superati; confermati versione, parser progressivo, passaggio a RichText, batching invariato e allineamento dei documenti.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test GUI o runtime Windows/LM Studio. La resa visiva e la fluidità vanno confermate nella chat locale.


## PASSAGGIO 126 — APPUNTI AUTONOMI NEL REGISTRO DELLE SENSAZIONI (23-12-2026)

- `isola_pianificatore.py` 0.18.9: aggiunto l'intento AFK `annota_sensazione`, distinto da `crea_suggestione` e `consulta`. Il prompt chiarisce che l'appunto può restare autonomo e non deve diventare una suggestione o un racconto.
- `isola_cognitive_engine.py` 0.9.52: aggiunto `elabora_appunto_sensazione()`, che usa il dossier personale in sola lettura e l'interprete già esistente. Prima di scegliere se aggiornare una scheda, Isola riceve titolo e contenuto degli appunti attivi; l'ID di aggiornamento è verificato rispetto all'elenco disponibile.
- `isola_customtkinter.pyw` 1.8.50: il worker AFK instrada l'intento verso il Registro delle Sensazioni, legge il contenuto delle schede attive per consentire aggiornamenti pertinenti, conserva il testo precedente e registra l'operazione.
- `isola_giardino.py` 1.36.1: il registro Attività ammette creazione e aggiornamento delle sensazioni.
- `isola_finestra_qt_modificato.py` 1.8.34: il pannello Attività distingue annotazione in corso, appunto salvato e indisponibilità.
- Gli appunti restano materiali autonomi. Non vengono convertiti automaticamente in suggestioni o manoscritti.

**Verifiche:** refetch GitHub finale dei sette file; verificati schema e normalizzazione dell'intento, prompt, metodo cognitivo, gate AFK, conservazione del testo precedente, whitelist Attività, messaggi UI e versioni. Non sono stati eseguiti test Python o runtime.
**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.


## PASSAGGIO 127 — OSSERVAZIONE AUTONOMA DELLE IMMAGINI DEL GIARDINO (23-12-2026)

- `isola_pianificatore.py` 0.19.0: aggiunto l'intento AFK `osserva_immagine`. Il riepilogo del Giardino include immagini attive e titoli; prompt, schema e normalizzazione distinguono l'osservazione dalla consultazione testuale.
- `isola_strumento_memoria_visiva.py` 0.6.8: aggiunto `osserva_immagine_giardino()`. Riutilizza normalizzazione pixel e richiesta multimodale al worker unico di IsolaLLM, ma restituisce soltanto l'osservazione oggettiva e non scrive in `memoryvision`.
- `isola_cognitive_engine.py` 0.9.53: aggiunto `elabora_impressione_immagine()`. Riceve l'osservazione VLM e il contesto interiore disponibile, quindi formula separatamente l'impressione personale di Isola in prima persona.
- `isola_giardino.py` 1.37.0: le schede immagine conservano i campi distinti `osservazione` e `impressione`. `annota_immagine()` salva i due campi e il record Attività con rollback dei metadati in caso di errore; lettura, aggiornamento e archiviazione sono sincronizzati.
- `isola_customtkinter.pyw` 1.8.51: collega al Motore Cognitivo l'istanza VLM già configurata; il worker seleziona un'immagine attiva, raccoglie osservazione e impressione, aggiunge i nuovi frammenti senza cancellare quelli precedenti e salva sotto il gate AFK.
- `isola_finestra_qt_modificato.py` 1.8.35: il TAB Immagini mostra separatamente osservazione di Gemma, impressione di Isola e note aggiuntive di Emi. Il pannello Attività espone avvio, completamento e indisponibilità.
- Le immagini archiviate non vengono scelte dal worker autonomo. L'originale non viene modificato e il percorso non usa il salvataggio automatico di MemoryVision.

**Verifiche:** refetch GitHub finale dei sei sorgenti e controlli testuali su enum/schema/prompt, collegamento VLM, annullamento, separazione osservazione/impressione, conservazione delle annotazioni precedenti, gate AFK, rollback del registro Attività e stati UI. Nessun workflow GitHub è stato eseguito per il commit.
**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.


## PASSAGGIO 128 — SOSPENSIONE EFFETTIVA DEI PENSIERI NEL GIARDINO (23-12-2026)

- `isola_controllore.py` 1.8.14: separata la preferenza manuale di Emi dallo stato effettivo del ciclo Pensieri. `entra_giardino()` e `aggiorna_attivita_giardino()` portano immediatamente i Pensieri a OFF; la generazione in corso riceve il segnale di annullamento già previsto. L'uscita li riattiva soltanto se la preferenza manuale è ON e non resta attivo un episodio Giardino.
- La pausa mantiene il contesto e quindi lo stato OFF. Le richieste manuali ON durante il Giardino vengono memorizzate come preferenza, ma non riaccendono il ciclo prima dell'uscita. Una preferenza manuale OFF resta rispettata dopo l'uscita.
- `stato()` espone separatamente stato effettivo, preferenza manuale e presenza nel Giardino.
- `isola_finestra_qt_modificato.py` 1.8.36: l'interruttore mostra OFF durante il Giardino ed è disabilitato finché il contesto operativo è attivo; al termine riflette lo stato effettivo ripristinato dal Controllore.
- Non sono stati aggiunti worker, chiamate LLM o motori. Chat, memoria, ricordi e iniziative restano indipendenti dall'interruttore Pensieri.

**Controlli effettuati:** refetch GitHub dei due sorgenti e dei documenti; verifica testuale di ingresso/uscita, preferenza manuale, stato effettivo, cancellazione della generazione in corso, conservazione della pausa, ripristino condizionato e sincronizzazione UI.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La transizione completa va confermata nell'app locale.


## PASSAGGIO 129 — SOSPENSIONE DELLE AZIONI AUTONOME ORDINARIE NEL GIARDINO (23-12-2026)

- `isola_controllore.py` 1.8.15: `_iniziativa_autonoma()` non richiede nuove iniziative AFK quando `_nel_giardino_operativo()` è vero. La guardia è nel metodo stesso, quindi protegge anche eventuali chiamate dirette.
- `_valuta_ripresa_autonoma()` rinvia la valutazione delle azioni autonome sospese mentre il Giardino è operativo. `_applica_esito_ripresa()` ricontrolla il contesto: se una valutazione era già partita prima dell'ingresso nel Giardino, il suo esito non può riattivare o annullare un'azione ordinaria durante il lavoro creativo; la ripresa sarà rivalutata dopo l'uscita.
- `_avanza_azioni()` resta attivo: il Motore Azioni continua a far avanzare l'episodio AFK classificato `attivita_tipo=giardino` e a supportare il worker del Giardino. Non viene spento il motore né bloccata la registrazione delle attività.
- Nessuna modifica al Pianificatore, al Motore Azioni, al worker narrativo, ai timer AFK o alla chat. Le richieste esplicite di Emi restano distinte dalle iniziative autonome ordinarie.

**Controlli effettuati:** refetch GitHub del Controllore e dei documenti; verifica testuale delle guardie su nuove iniziative, valutazione e applicazione della ripresa, nonché dell'assenza di una guardia in `_avanza_azioni()` che blocchi il Giardino.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Un'eventuale valutazione già avviata prima dell'ingresso nel Giardino non viene interrotta a metà chiamata LLM; il suo esito viene però rinviato e non applicato finché il Giardino resta operativo.


## PASSAGGIO 130 — GATE AFK, REPORT DEL GIARDINO E SINCRONIZZAZIONE DEI PENSIERI (23-12-2026)

- `isola_cognitive_engine.py` 0.9.54: le otto operazioni narrative secondarie (rielaborazione e valutazione delle suggestioni, rilettura e validazione dei manoscritti, riflessione autoriale, valutazione delle note di Emi, revisione e confronto) accettano `afk_giardino`. Quando sono invocate dal worker del Giardino ricevono `afk_giardino=True` e usano `_blocco_operazione_narrativa()` prima e dopo la chiamata LLM. Il gate ordinario resta invariato per le chiamate non AFK; il controllo di annullamento resta obbligatorio.
- `isola_customtkinter.pyw` 1.8.52: i percorsi AFK passano il flag dedicato a tutte le otto operazioni. Se l'osservazione VLM non restituisce una descrizione utilizzabile, il worker registra `OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE` invece di terminare senza esito.
- `isola_controllore.py` 1.8.16: il report distingue gli appunti creati/aggiornati e le immagini annotate dai materiali semplicemente letti. `VALUTAZIONE_NON_DISPONIBILE`, `ANNOTAZIONE_SENSAZIONE_NON_DISPONIBILE` e `OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE` sono riconosciuti come fallimenti del lavoro Giardino, anche quando il worker aveva già consultato un materiale. La preferenza ON/OFF dei Pensieri e le transizioni di ingresso/uscita dal Giardino condividono `_mx_attivita_giardino`.
- `isola_pianificatore.py` 0.19.1: il contesto del Giardino usa tutti i 1000 caratteri forniti dall'Archivio, senza il precedente taglio a 950 che poteva eliminare l'ultima voce immagini.
- Commit sorgenti: `2940a7d96f147be7bce98b7e3f8da522e8ff3bb6`.
- Controlli effettuati: refetch GitHub dei quattro sorgenti; verificati versioni, gate AFK e flag nei chiamanti, stati di errore, classificazione dei tre risultati, lock condiviso e limite contesto.
- Non eseguiti: `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti reali, UI o runtime Windows/LM Studio. La race condition e la qualità del report richiedono conferma nell'app locale.


## Passaggio 131 — ciclo narrativo strutturato e note di Emi (23-12-2026)

- `isola_customtkinter.pyw` 1.8.53: il worker salva il dossier di ideazione e termina quella consultazione senza scrivere il primo passaggio. La fase BOZZETTO viene ripresa in una successiva consultazione del Giardino; ideazione e stesura diventano momenti distinti e osservabili.
- `isola_cognitive_engine.py` 0.9.55: il prompt di ideazione richiede una struttura complessiva con introduzione, sviluppo, snodi/climax e conclusione, con funzione narrativa e collegamenti tra le parti. La scrittura riceve il dossier e l'ultima parte sviluppata, deve indicare la sezione che sta sviluppando e non può restituire una proposta priva di tale indicazione. La rilettura critica valuta il manoscritto integrale fino a 20000 caratteri insieme al dossier; oltre tale soglia si ferma senza giudicare un estratto. Revisione e confronto comparativo ricevono il dossier.
- Le note di Emi passano ai prompt autoriali soltanto dopo una decisione esplicita di Isola `accogli`. Le note da esaminare, discusse o sospese restano archiviate ma non sono presentate come indicazioni già accolte per ideazione, scrittura, rilettura, revisione, riflessione e validazione.
- `isola_giardino.py` 1.37.1: la sezione sviluppata viene salvata nei metadati del racconto e nel diario di lavoro, così la consultazione successiva può riprendere la progressione progettata.
- Commit sorgenti: Motore Cognitivo `db1d38e6fad69c2b95a41cc9772e91a6b88f6c9d` e successivo allineamento `e31f7e872c1ac48f33f3e10f34f01b8d1ada56f2`; Shell `8c2e644024dfc131f6156e4f22041a735713318a` (correzione successiva `bc4d8b57245847a057a5db8d05dbc7b018328b08)); Archivio `3bee25a9082675c01c970183e0a01e8829432358`.
- Controlli testuali GitHub: da completare dopo il refetch finale dei sorgenti e dei documenti.
- Non eseguiti: `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio. La progressione effettiva del modello e l'applicazione delle note richiedono verifica con un racconto reale nell'app locale.


## Passaggio 132 - diagnostica e tracciabilita della sezione narrativa (23-12-2026)

- `isola_cognitive_engine.py` 0.9.56: se il manoscritto supera 20000 caratteri, scrittura e rilettura critica terminano come prima, ma registrano un warning con identificativo e lunghezza effettiva. Il warning per una proposta incompleta include anche la presenza di `sezione_in_sviluppo`.
- `isola_customtkinter.pyw` 1.8.54: la sezione narrativa e inclusa nei dettagli dell'attivita `SCRITTURA_RACCONTO`, nel payload `SCRITTURA_SALVATA` e `SCRITTURA_PROPOSTA`, nel registro e nel pannello Attività Qt (proposta e passaggio salvato).
- Snapshot sorgenti Passaggio 132: `096a416a34b513b7cab16bbb87259b7f4315c753`.
- Blob: Motore Cognitivo `b45e14ad1ae082ed4fc8bda3ab1ce33e531b90d0`; Shell `8fd859d2d3aaf11f1c5a8b8cc0f05dfedf018482`; Finestra Qt `9227487ba6b5694a7474d123d7844546583b6d98`.
- Non eseguiti: `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio.


## Passaggio 133 - nuova presentazione del Diario del Giardino (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.38: il Diario non viene piu mostrato come testo piatto. La UI converte localmente le intestazioni Markdown `## timestamp · categoria` in schede cronologiche, con categoria evidenziata, data leggibile, margini e separazione dei paragrafi. Il titolo iniziale del diario resta visibile; grassetto e corsivo Markdown sono presentati come formattazione.
- Il renderer lavora soltanto sulla stringa letta dall'Archivio e non modifica `diario_lavoro.md`, l'ordine delle annotazioni o il contenuto testuale. Nessuna nuova API, tabella o dipendenza.
- Snapshot codice Passaggio 133: `e7dfc61e0af9c160f1a74028238f53e8b0904b06`.
- Blob verificato: Finestra Qt `12b6511b5064646a0adf6340d0cf3402128691dc`.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La resa grafica va confermata nell'app locale.


## Passaggio 134 - nuova presentazione delle Note di Emi nel Giardino (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.39: la scheda Note di Emi presenta ogni nota registrata come card separata. Il testo originale di Emi è distinto visivamente dalla valutazione autoriale di Isola; data, stato, decisione e data della valutazione sono mostrati quando disponibili.
- Gli stati noti sono resi leggibili: da esaminare, accolta da Isola, da discutere insieme, mantenuta in sospeso e confronto concluso. Se Isola non ha ancora valutato la nota, la UI lo dichiara senza attribuirle una decisione.
- Gli archivi storici senza registro strutturato restano visibili tramite una scheda di appunti precedenti. Il campo per scrivere nuove note ha ora un'intestazione e un'altezza minima più comoda.
- La UI legge i dati già presenti in `metadati.note_emi` e nel file appunti; non modifica contenuti, stati, decisioni, ordine, prompt o persistenza. Nessuna nuova API o dipendenza.
- Snapshot codice: `52ee78788e2ab0b33f77a36cf886eec5124a7f16`.
- Blob Qt: `483e7716cfcb82b6c4bc944d067b82e86287b1af`.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La resa grafica richiede conferma nell'app locale.
 
## Passaggio 135 — leggibilità e copia delle attività del Giardino

- `isola_finestra_qt_modificato.py` 1.8.40: il pannello dettagli ha più spazio verticale, dimensioni minime e testo con ritorno a capo; lo stato corrente è selezionabile; aggiunti comandi per copiare negli appunti lo stato completo e i dettagli completi della voce selezionata.
- Nessuna modifica al registro, al backend o ai contenuti archiviati.
- Verifiche previste: refetch e controlli testuali. Test Python e prova grafica/runtime non eseguiti.


## Passaggio 136 — note di Emi autonome e non bloccanti (23-12-2026)

- `isola_giardino.py` 1.37.2: una nota ricevuta soddisfa l'eventuale richiesta precedente di un contributo di Emi. La decisione `discuti_con_emi` non imposta più `chiedi_contributo_emi`; l'eventuale confronto resta facoltativo. Aggiunta una normalizzazione conservativa per i racconti già bloccati dalla vecchia logica: aggiorna soltanto `prossimo_intervento_autoriale`, senza modificare testo, stato o decisione delle note.
- `isola_cognitive_engine.py` 0.9.57: il prompt chiarisce che `discuti_con_emi` esprime il desiderio di un confronto quando possibile, ma non richiede di attendere Emi; anche `mantieni_in_sospeso` riguarda la nota, non la pausa del racconto. Le note non accolte restano escluse dai prompt autoriali.
- `isola_customtkinter.pyw` 1.8.55: rimosso il gate che interrompeva il racconto in presenza di note `DISCUTI_CON_EMI`. Dopo una valutazione riuscita Isola ricarica il contesto e prosegue nella stessa consultazione. Se la valutazione non è disponibile, la nota resta non accolta e non viene usata come istruzione, ma la scrittura possibile continua. Le richieste autonome di contributo di Emi restano valide finché non arriva una nota.
- `isola_finestra_qt_modificato.py` 1.8.41: la UI indica che il confronto è facoltativo e non blocca il lavoro. Il comando di registrazione del confronto aggiorna soltanto lo stato della nota; non viene più presentato come condizione per riprendere la scrittura.
- Nessuna nota, decisione autoriale, manoscritto o archivio è stata cancellata. Non è stata modificata la regola per cui soltanto le note esplicitamente accolte entrano nei prompt autoriali.
- Snapshot sorgenti: commit `20ffdbd620fc1e67f1f86465a01189b2b816afc7`. Blob: Giardino `e6baa4d3b08f53439f0e91b3580384739f681f5c`; Motore Cognitivo `75a7e292435dda2b3a0733afc1717f092681ec69`; Shell `c4807fd83e5ebdf5eff666f404c3788393067a57`; Qt `1afec992e27f9441bf3e719b616a8c836f60e0f9`.
- Controlli effettuati: refetch GitHub finale dei sei file coinvolti e 13/13 controlli testuali superati su versioni, normalizzazione delle vecchie attese, assenza del gate `ATTESA_CONFRONTO_EMI`, prosecuzione dopo valutazione riuscita/non disponibile, prompt e messaggi UI, allineamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.


## Passaggio 138 — feedback persistente sulle Note di Emi (23-12-2026)

- `isola_giardino.py` 1.37.3: l'archivio registra quando Isola ha letto una nota e distingue valutazione in corso, non disponibile e interrotta. Lo stato operativo è separato dalla decisione autoriale: finché non c'è una decisione valida la nota resta `DA_ESAMINARE` e non entra nei prompt di scrittura. La decisione salvata marca esplicitamente la valutazione come COMPLETATA.
- `isola_customtkinter.pyw` 1.8.56: il worker marca la lettura prima della consultazione, conserva gli impedimenti e i motivi di errore, e registra la decisione solo dopo averla ottenuta e salvata. Se la valutazione non riesce, il racconto può comunque proseguire e la nota resta riprendibile.
- `isola_finestra_qt_modificato.py` 1.8.43: la scheda Note di Emi distingue nota non ancora letta, letta/in corso, valutazione non disponibile, interruzione e decisione autoriale completa. Un aggiornamento leggero controlla ogni 500 ms il solo registro delle note selezionate e aggiorna la scheda quando i dati cambiano, senza ricaricare manoscritto e diario.
- Snapshot sorgenti: `92f562444b21205e234b42b423093508b1782e5f`.

**Controlli effettuati:** refetch GitHub dei tre sorgenti; verifica testuale di versioni, nuovi metodi di persistenza, gestione dei tre stati incompleti, rendering dei feedback e aggiornamento periodico della sola scheda Note di Emi. Aggiornamento e refetch dei documenti di verifica e analisi.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/PySide6. La verifica del comportamento effettivo della rotella e dell'aggiornamento in finestra resta da fare nell'ambiente locale.

## Passaggio 137 — scroll e selezione della scheda Attività di Isola (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.42: il timer di aggiornamento della scheda passa da 150 a 500 ms. La cronologia non viene più svuotata e ricreata a ogni tick: la lista viene aggiornata soltanto quando cambia la firma dei record.
- Quando il registro cambia, la UI conserva la riga selezionata se il record è ancora presente e ripristina la posizione della barra verticale. La selezione singola e il focus tastiera sono espliciti; il segnale `itemClicked` richiama direttamente il caricamento dei dettagli.
- La card dello stato operativo continua ad aggiornarsi periodicamente, indipendentemente dalla ricostruzione della cronologia.
- Snapshot sorgente: commit `b3e9823fa2de48cf7c111a6bde1a16ffbea5c3fe`; blob Qt `560a1eff439d31043cd979aa43e2d6cbcf2ed0c5`.
- Verifiche previste: refetch GitHub e controlli testuali. Non eseguiti `py_compile`, `ast.parse`, test UI o runtime Windows.


## Passaggio 140 — rimozione della doppia ideazione dal prompt narrativo (23-12-2026)

- `isola_cognitive_engine.py` 0.9.58: `scrivi_passaggio_racconto()` usa il dossier di ideazione una sola volta, nel blocco `STRUTTURA COMPLESSIVA DA RISPETTARE`. Rimosso il secondo inserimento `DOSSIER DI IDEAZIONE`, senza modificare materiali interiori, manoscritto, diario, note di Emi o schema JSON della risposta.
- La modifica riduce il contesto duplicato e lascia invariata la direzione narrativa richiesta al modello.
- Snapshot sorgente: commit `5f29b9a6a75a12eb7f528f20c82337ff1be9e7f2`. Blob `isola_cognitive_engine.py`: `2891460133452f0f553c682f62c1b7a4d54674eb`.
- Verifica statica testuale tramite refetch GitHub: confermati versione, blocco rimosso e singola inclusione del dossier nella funzione. Non eseguiti `py_compile`, `ast.parse`, test automatici, test con LM Studio o runtime Windows.


## Passaggio 141 — JSON strutturato e retry controllato per ideazione e scrittura (23-12-2026)

- `isola_cognitive_engine.py` 0.9.59: `idea_progetto_racconto()` e `scrivi_passaggio_racconto()` inviano `response_format` in modalità `json_schema`, `strict: true`, con proprietà obbligatorie e `additionalProperties: false`. Lo schema dell'ideazione descrive anche gli oggetti dei personaggi e gli array; quello di scrittura definisce i quattro campi del passaggio.
- Entrambe le operazioni effettuano al massimo due tentativi: budget iniziale invariato (ideazione 1500, scrittura 2200), secondo tentativo solo quando `finish_reason` è `length` (rispettivamente 2400 e 3200 token). Risposte JSON non valide con altra causa non generano richieste aggiuntive.
- Il controllo `_blocco_operazione_narrativa()` è eseguito prima di ogni tentativo e dopo ogni risposta: cancellazione AFK, ritorno di Emi e gate del Giardino continuano a prevalere. Nessun testo viene salvato automaticamente; restano attivi i controlli applicativi dei campi e delle lunghezze.
- Il trasporto `isola_llm.py` non è stato modificato: restituisce già `finish_reason` dalla risposta OpenAI-compatible e il progetto usa già JSON Schema in un'altra valutazione del Giardino.
- Snapshot sorgente: commit `b1b87d9ceed9dd090ce912fef3c89966cc8e7180`. Blob `isola_cognitive_engine.py`: `c78e188ad7d351494681c6e20cb34d6cbdd9844c`.
- Verifica statica testuale tramite refetch GitHub. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4 o runtime Windows; il supporto effettivo del modello va confermato con una prova locale.


## Passaggio 142 — scaletta narrativa persistente e memoria delle parti sviluppate (23-12-2026)

- `isola_cognitive_engine.py` 0.9.60: `scrivi_passaggio_racconto()` riceve la scaletta persistente e la coda degli ultimi 6500 caratteri del manoscritto. Se il racconto non ha ancora una scaletta, Isola la ricava dal dossier di ideazione e dal testo già scritto. Ogni risposta propone la scaletta aggiornata con ID stabile, titolo, stato (`DA_SCRIVERE`, `BOZZA`, `RIVISTA`, `COMPLETATA`) e sintesi di 2-3 frasi per le parti sviluppate. La validazione controlla ID univoci, limiti, stato, sintesi e continuità degli ID già sviluppati.
- `isola_giardino.py` 1.39.0: `applica_passaggio_racconto()` verifica che manoscritto e scaletta non siano cambiati dopo la lettura; conserva la scaletta nei metadati del racconto e registra l'ID della parte sviluppata. Le vecchie storie senza scaletta restano compatibili e la prima scrittura può inizializzarla. Il salvataggio di manoscritto, diario e metadati usa rollback compensativo; in caso di errore viene rimosso anche lo snapshot appena creato.
- Nessun file narrativo aggiuntivo, worker, motore o chiamata LLM è stato introdotto. La scaletta può evolvere, ma gli ID delle parti già sviluppate non vengono eliminati silenziosamente.
- Snapshot codice: commit `97fa3f7ba64f473b2d2f502f9f36e8b6fef45373`. Blob: Motore Cognitivo `c15365db3de18d67827d6e4fec5a023b30a70816`; Giardino `a0e8d243978e2d6b0e8bf881f99a47fb5c223501`.
- Verifiche: refetch GitHub dei due sorgenti e controlli testuali su versioni, schema JSON, prompt, validazione della scaletta, confronto ottimistico e rollback. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows; la generazione della scaletta e la sua resa qualitativa vanno provate su un racconto reale.


## Passaggio 143 — consultazione della scaletta narrativa nel GdP (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.44: aggiunta la scheda `Scaletta` accanto a Diario e Note di Emi. La scheda è in sola lettura e mostra le parti nell'ordine conservato nei metadati, con titolo, stato e sintesi. Il riepilogo indica quante parti risultano completate e la data dell'ultimo aggiornamento.
- Per i racconti precedenti alla scaletta persistente viene mostrato un messaggio esplicativo: la struttura apparirà quando Isola la definirà durante il lavoro. Non viene effettuata alcuna migrazione e la UI non propone controlli per modificarla.
- L'aggiornamento riutilizza la lettura del racconto già effettuata dal timer del Giardino ogni 500 ms; una firma evita di ricostruire l'HTML quando la scaletta non cambia. La scheda viene aggiornata anche quando Emi seleziona un altro racconto e svuotata quando non vi è selezione.
- Snapshot codice: commit `c7e0f14f1a3680a548352563d3afe28638cd9d1d`. Blob Qt: `de45a0bcad3a02e4d24c0dd1d42ec1a638837558`.
- Verifica statica testuale tramite refetch GitHub: 8 controlli su 8 superati. Non eseguiti `py_compile`, `ast.parse`, test UI o runtime Windows.


## Passaggio 144 — collegamenti tra scaletta e manoscritto (23-12-2026)

- `isola_giardino.py` 1.40.0: ogni nuovo passaggio narrativo salva nei metadati il proprio ID di sezione, il titolo, gli offset iniziale/finale nel manoscritto, l'impronta SHA-256 del segmento e un progressivo. La registrazione avviene nella stessa transazione compensabile che aggiorna manoscritto, diario e scaletta. Gli intervalli precedenti vengono riutilizzati soltanto se l'impronta del manoscritto letto coincide con quella conservata; in caso contrario vengono scartati.
- `applica_revisione_manoscritto()` e `salva_racconto()` invalidano i riferimenti precedenti quando il testo viene riscritto. La revisione integrale non tenta di indovinare dove siano finite le parti nella nuova stesura.
- `isola_finestra_qt_modificato.py` 1.8.45: la scheda Scaletta diventa un QTextBrowser in sola lettura. Ogni parte mostra un collegamento per ciascun passaggio tracciato; il click seleziona il segmento nel manoscritto centrale e lo porta a vista. Prima della navigazione vengono verificati intervallo e hash del segmento. Gli offset Python vengono convertiti in posizioni UTF-16 per QTextCursor.
- Il timer già usato per le Note di Emi riutilizza la lettura del racconto e aggiorna anche il manoscritto centrale quando cambia, così i collegamenti non puntano a una versione rimasta in memoria nella UI.
- Compatibilità: i racconti precedenti non vengono migrati né ricostruiti per supposizione. Le parti già presenti senza riferimenti restano leggibili; i collegamenti vengono creati per i passaggi salvati da questa versione in poi. Dopo una revisione integrale i riferimenti precedenti risultano non disponibili fino ai nuovi passaggi.
- Snapshot codice: commit `d895b8a0905f49e89b7d56421f4d56494c1317e6`. Blob Qt `9461296c11a3d6ae4d00889a7a6f418c94f9178e`; blob Giardino `2b5305194f8e0eb47004f432d809175b59e14b25`.
- Verifica statica testuale tramite refetch GitHub: 14 controlli su 14 superati su sorgenti e documenti aggiornati. Non eseguiti `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/LM Studio.


## Passaggio 145 — integrità dei collegamenti e normalizzazione dei testi (23-12-2026)

- `isola_giardino.py` 1.40.0: `salva_racconto()`, `applica_passaggio_racconto()` e `applica_revisione_manoscritto()` normalizzano CRLF e CR isolati in LF prima di calcolare impronte, lunghezze e offset. Il manoscritto persistito mantiene così una rappresentazione coerente con quella riletta da Python e mostrata da Qt.
- In `applica_passaggio_racconto()`, i riferimenti precedenti vengono conservati soltanto se gli offset sono interi effettivi (non booleani), rientrano nel testo base non rifilato e l'impronta SHA-256 del segmento corrisponde al testo corrente. I riferimenti non verificabili vengono scartati.
- Il rollback di `applica_revisione_manoscritto()` ripristina il manoscritto e il diario se preesistenti, elimina il diario se creato durante il tentativo e rimuove lo snapshot e la relativa nota in caso di fallimento. Un errore durante il rollback viene segnalato esplicitamente.
- La costante `VERSIONE` in `isola_giardino.py` è allineata a 1.40.0, già indicata nell'intestazione del modulo.
- `isola_finestra_qt_modificato.py` 1.8.46: i controlli degli offset escludono i booleani; la scheda Scaletta distingue i collegamenti invalidati dalle ancore non ancora create; la navigazione intercetta anche `UnicodeEncodeError`.
- Snapshot codice: commit `59360a9df7f3077e49dad89cabecd7fabd8dac72`. Blob Giardino `c1f1013ad13976df0ab3af18ef5ff5b4d792e301`; blob Qt `60582a60fa4d0e4ad8379dabc0bc683085be9935`.
- Verifiche eseguite: refetch GitHub dei due sorgenti e 13 controlli statici testuali su normalizzazione, integrità SHA-256, validazione degli offset, rollback, messaggio UI, versioni e documentazione: 13/13 superati. Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test UI o runtime Windows/LM Studio. La compilazione Python eseguita da Gemini si riferisce allo snapshot precedente alle modifiche del Passaggio 145.

PASSAGGIO 191 — CORREZIONE SINTASSI DEL PROMPT DI IDEAZIONE (27-12-2026)

In `isola_cognitive_engine.py` 0.9.68 è stata corretta una stringa non terminata nel prompt di `idea_progetto_racconto()`: il testo relativo a personaggi, ambientazione, punto di vista, voce e tono prosegue ora tramite due stringhe adiacenti correttamente delimitate. La modifica non cambia il contenuto né il comportamento previsto del prompt.

Verifica iniziale: refetch GitHub di `main`, individuata una sola occorrenza del frammento sintatticamente errato. La compilazione Python e i controlli successivi saranno registrati dopo il refetch del commit.


## Passaggio 216 — robustezza archivio dubbi e prompt JSON (30-12-2026)

- `isola_cognitive_engine.py` **0.9.75**:
  - La potatura dell'archivio condiviso normalizza gli score non numerici, nulli o non finiti. In caso di superamento del limite complessivo, conserva prioritariamente tutti i dubbi aperti (entro il loro limite dedicato di 25), poi le altre tracce aperte e infine quelle archiviate.
  - `_enforce_doubt_limit()` registra il limite effettivo nel campo `archived_reason`. Il percorso che prepara l'inserimento del venticinquesimo dubbio conserva come motivo il limite finale 25, pur portando temporaneamente gli esistenti a 24.
  - Le letture JSONL con `strict=True` ignorano la cache, verificano il file completo e sollevano un errore per righe JSON malformate o record che non siano oggetti. `write_interior_state()` usa la lettura strict: in presenza di dati incompleti interrompe l'aggiornamento senza riscrivere né scartare righe.
  - L'esempio JSON dell'interprete viene chiuso subito dopo i campi base quando non ci sono campi contestuali; se ci sono, la chiusura segue l'ultimo campo aggiuntivo. La conversione degli score gestisce anche overflow numerici.
- Commit sorgente: `78104c045357e21d9f611bf5fdf0b603ca70609e`.
- Verifiche: refetch GitHub del sorgente e controlli statici testuali sui percorsi strict, gestione score, priorità di conservazione, motivo di archiviazione e chiusura del prompt. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove di corruzione JSONL, UI o runtime Windows/LM Studio.

## Passaggio 234 — migrazione dipendenza DuckDuckGo a ddgs (31-12-2026)

- `isola_strumento_visione_web.py` **0.3.9**: la dipendenza dichiarata passa da `duckduckgo_search` a `ddgs`. `_get_ddgs_engine()` continua a preferire `from ddgs import DDGS`; il vecchio import resta soltanto come fallback temporaneo per installazioni non ancora migrate. Le chiamate esistenti `DDGS().text()` e `DDGS().images()` e i parametri usati da Isola non cambiano.
- Compatibilità verificata sulle API documentate dal progetto `ddgs`: Python >=3.10 (incluso 3.14), metodi `text()` e `images()`, parametri `region`, `safesearch` e `max_results`. Non sono state eseguite ricerche live né installazioni sul PC dell’utente.
- Per eliminare il warning nell’ambiente Windows corrente, dove risulta installato `duckduckgo_search` 8.1.1 e `ddgs` non era presente all’ultima verifica, occorre installare `ddgs` nello stesso interprete Python usato da Isola. Il fallback verrà usato soltanto se il nuovo pacchetto non è disponibile.
- Nessuna modifica ai flussi di ricerca, ai risultati, alla ricerca inversa o alla gestione delle immagini.


**Snapshot sorgenti:** Passaggio 233, cancellazione esplicita dei racconti dal GdP.
**Ultimo passaggio codice:** Passaggio 233.

## Passaggio 233 — cancellazione esplicita dei racconti dal GdP (31-12-2026)

- isola_finestra_qt_modificato.py **1.9.0**: aggiunge il pulsante Cancella accanto a Nuovo racconto e Aggiorna. Agisce soltanto sul progetto selezionato, richiede conferma esplicita mostrando titolo, fase e ID, avverte che l’eliminazione è definitiva e disabilita l’azione quando non c’è una selezione. La UI impedisce l’operazione quando AFK risulta abilitato.
- isola_giardino.py **1.49.0**: aggiunge elimina_racconto(id), sincronizzato con il lock dell’archivio. Risolve il progetto tramite ID e consente la rimozione soltanto di una cartella progetto direttamente contenuta in In lavorazione o Archivio, verificando che i metadati riportino lo stesso ID. Elimina la sola cartella del progetto selezionato, inclusi manoscritto, diario, scaletta, note e versioni.
- Nessun progetto esistente è stato cancellato durante questa modifica. Nessuna cancellazione automatica, deduplicazione o modifica dei collegamenti agli altri materiali.


**Snapshot sorgenti:** Passaggio 232, continuità autoriale dei racconti nel ciclo AFK.
**Ultimo passaggio codice:** Passaggio 232.

## Passaggio 232 — continuità autoriale dei racconti nel ciclo AFK (31-12-2026)

- `isola_pianificatore.py` **0.19.13**: aggiunge l'intento `prosegui_racconto` e il campo strutturato `giardino_racconto_id`. Il planner deve indicare l'ID esatto di un progetto presente nel contesto; `sanitize_afk()` verifica il formato e rifiuta una scelta di prosecuzione priva di ID. Gli altri intenti non trasportano un ID residuo. Il contesto del Giardino ricevuto dal planner passa da 1.000 a 8.000 caratteri.
- `isola_giardino.py` **1.48.0**: `contesto_iniziativa_afk()` espone tutti i racconti attivi, con ID, titolo, fase, eventuale revisione pendente e punto di ripresa sintetico. I progetti in REVISIONE/SCRITTURA/VALIDAZIONE vengono elencati prima dei BOZZETTO, senza imporre una priorità decisionale. `consulta_materiale_testuale(racconto_id=...)` restringe la lettura al progetto scelto; se l'ID non corrisponde a un racconto attivo, non ripiega su un altro materiale casuale. La consultazione libera conserva la selezione casuale precedente.
- `isola_customtkinter.pyw` **1.8.90**: propaga l'ID dalla decisione AFK al worker e all'Archivio. Quando prepara un nuovo progetto, aggiunge al dossier il riepilogo dei racconti aperti.
- `isola_cognitive_engine.py` **0.9.77**: la proposta di un nuovo racconto riceve il contesto dei progetti aperti e lo considera senza bloccare nuove opere su temi vicini; la distinzione narrativa resta una decisione creativa di Isola.
- Nessuna modifica ai manoscritti, alle versioni esistenti, alle note di Emi, alle regole di scrittura o alla consultazione libera. Nessuna deduplicazione automatica dei titoli o dei temi.

Verifiche statiche testuali e refetch GitHub `main` dei quattro sorgenti e dei due documenti. Non eseguiti `py_compile`, `ast.parse`, test automatici, test AFK reale, UI o runtime Windows/LM Studio/Gemma4.

## Passaggio 231 — riduzione delle ripetizioni nel prompt conversazionale (31-12-2026)

- `isola_conversazione.py` **0.5.74**: `_contesto_autobiografico()` esclude le battute già presenti nella finestra di `storia()`, identificandole tramite timestamp, ruolo e testo. Restano disponibili le battute precedenti alla finestra e gli eventi interni di azione/decisione AFK. Il recupero autobiografico viene costruito dopo la finestra chat, senza modificare SQLite.
- Il payload chat imposta `repeat_penalty=1.0`, valore neutro documentato da LM Studio, per non applicare una penalità implicita alle parole riutilizzate. La documentazione LM Studio descrive il parametro come opzionale e specifica che 1 equivale a nessuna penalità.
- Le istruzioni autobiografiche e il prompt del recupero mnemonico sono stati compattati, conservando la distinzione tra record verificati, fonti non consultate, conversazioni storiche e registrazioni interne. Le regole specifiche su stato corporeo, posizione, presenza, azioni e visione restano separate.
- I messaggi assistant che precedono una tool call ora hanno `content: None`; le tool call e i relativi ID restano invariati. La cronologia conserva `ts` internamente per il confronto, ma lo rimuove dai dizionari inviati in `messages`.
- Nessuna modifica a `isola_llm.py`, streaming SSE, UI Qt, SQLite, ponte chat o strumenti.

File e versioni: `isola_conversazione.py` **0.5.74**. Commit sorgente: `024cf38f2863df8c9e6da1d2e2693bfd97ba7d96`.

Verifiche statiche testuali sul sorgente e refetch GitHub `main`. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove di compatibilità tool-call con LM Studio, UI o runtime Windows/Gemma4.

## Passaggio 230 — storico persistente della Ricerca Web (31-12-2026)

- `isola_ricercatore.py` **0.1.8**: aggiunge `storico(limite=15)`, lettura in sola lettura dell'archivio JSONL. Ricostruisce esclusivamente record `record_type == "ricerca_web_event"` con `session_id` e `RICERCA_AVVIATA`; raggruppa gli eventi in ordine, riallinea `utilizzo_previsto` a `utilizzo`, ricostruisce pensieri, ricerche, fonti, pagine, valutazioni e osservazioni. Le sessioni senza `RICERCA_CONCLUSA` risultano `INTERROTTA`. Non modifica `self._sessione` né riscrive il file. La lettura viene riutilizzata finché firma di modifica e dimensione del JSONL restano invariati, evitando scansioni integrali a ogni refresh UI.
- `isola_finestra_qt_modificato.py` **1.8.99**: aggiunge un selettore compatto `Attuale` + ultime 15 sessioni. All'avvio seleziona la ricerca attiva, se presente, altrimenti l'ultima sessione salvata. La selezione storica resta ferma quando inizia una nuova ricerca live; la sessione attiva resta disponibile sotto `Attuale`. Le sessioni interrotte sono etichettate e non vengono riprese.
- Il menu esclude l'ID della sessione live dal gruppo storico, evitando una seconda voce che la classificherebbe prematuramente come interrotta. Le sessioni prive di evento iniziale non vengono mostrate.
- Nessuna modifica a Shell, Conversazione, Controllore, strumenti di Gemma4, prompt o ciclo cognitivo.

File e versioni: `isola_ricercatore.py` **0.1.8**; `isola_finestra_qt_modificato.py` **1.8.99**.

Verifiche statiche testuali e refetch GitHub `main`. Non eseguiti `py_compile`, `ast.parse`, test automatici, test su JSONL runtime locale, UI o runtime Windows/PySide6/LM Studio.

# VERIFICA — Stato aggiornato (31-12-2026)

**Snapshot sorgenti:** Passaggio 229, Esplorazione ricompattata per pagina.
**Ultimo passaggio codice:** Passaggio 229.

### Correzione successiva al Passaggio 227

- `isola_finestra_qt_modificato.py` **1.8.96**: corretti gli attributi `href` dei collegamenti a pagine e immagini in Esplorazione, usando apici singoli negli attributi HTML per evitare escape non validi nelle f-string Python.
- Refetch GitHub `main` completato; controllo statico delle righe di collegamento. Non eseguito `py_compile` su Windows.

## Passaggio 229 — Esplorazione ricompattata per pagina (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.98**: l'intestazione di ogni pagina mostra numero, dominio e valutazione con colore sobrio; il titolo diventa il collegamento cliccabile, senza URL lungo a vista. Motivo è più discreto; Informazione valida ha gerarchia primaria e fondo `#161b21`. Immagini e osservazioni con URL corrispondente sono renderizzate dentro il blocco della pagina, prima del separatore. Le osservazioni senza corrispondenza restano visibili in un piccolo gruppo di fallback, senza essere perse. Separatore `#2a323c`, margini inferiori 24 px, padding inferiore 20 px e padding laterale della colonna 14/18 px.
- Modifica limitata al rendering QTextBrowser; nessun cambiamento a dati, strumenti o ciclo di ricerca.
- Verifica statica del blocco UI e refetch GitHub `main`.
- Non eseguiti `py_compile`, test automatici, UI o runtime Windows/PySide6.

## Passaggio 228 — Fonti e riferimenti ordinati per valore (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.97**: Fonti e riferimenti è suddiviso in tre sezioni mostrate solo se non vuote: Consultate, Trovate non aperte, Immagini. Per le pagine, `pagine[]` prevale su `risultati[]` e determina lo stato effettivo, inclusi i fallimenti `NON_CONSULTATA` mostrati come «Non consultabile». I risultati non associati a una pagina visitata restano «Non aperta». Le immagini usano caption, in alternativa alt, con troncamento e stato Osservata/Non osservata. Ogni voce ha titolo e una sola riga di metadati con dominio e stato; separatori sottili `#2a323c`, senza card annidate.
- Il riconoscimento delle pagine già visitate considera URL finale e URL richiesto, evitando che un risultato già aperto ricompaia tra i link non aperti.
- Verifica statica del blocco UI e refetch GitHub `main`.
- Non eseguiti `py_compile`, test automatici, UI o runtime Windows/PySide6.

## Passaggio 227 — Diario vivo e valutazione delle pagine visitate (31-12-2026)

- `isola_ricercatore.py` **0.1.7**: ogni pagina registra il motivo espresso da Isola al momento della lettura; un evento `PAGINA_VALUTATA` associa alla pagina l'esito e l'informazione che Isola ritiene valida. Una pagina `NON_CONSULTATA` viene forzata a `NON_CONSULTABILE` e non può ricevere informazioni valide. Il riepilogo espone questi campi senza ricostruire lo storico.
- `isola_customtkinter.pyw` **1.8.89**: il tool di lettura riceve il motivo della visita; il nuovo tool `valuta_pagina_ricerca_web` registra la valutazione esplicita. Il tool è disponibile anche nel percorso Ricerca Web AFK e il prompt chiede a Isola di valutare la pagina prima di proseguire.
- `isola_conversazione.py` **0.5.73**: la valutazione pagina è inclusa nell'elenco degli strumenti ammessi per la ricerca autonoma. Nessun secondo modello, motore o archivio.
- `isola_finestra_qt_modificato.py` **1.8.95**: il DIARIO è reso come flusso testuale continuo con timestamp discreti e scroll conservato; ESPLORAZIONE mostra la cronologia delle pagine con motivo, stato, valutazione e informazione valida, senza confondere snippet o testo grezzo con conoscenza selezionata da Isola.
- Le pagine storiche prive di motivo o valutazione restano esplicitamente non documentate; nessuna inferenza retroattiva.

**Verifiche statiche:** refetch GitHub `main` dei quattro sorgenti e dei due documenti; controllati i nuovi campi, la persistenza append-only, il vincolo sulle pagine non consultate, il tool e il filtro AFK, la firma Qt e i due rendering.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/PySide6/LM Studio/Gemma4. La corretta scelta semantica dei motivi e delle informazioni resta da osservare durante una ricerca reale.

**Snapshot sorgenti:** Passaggio 226, correzione della provenienza dei Pensieri di Isola.
**Ultimo passaggio codice:** Passaggio 226.

## Passaggio 226 — provenienza coerente e conservazione della coda Pensieri (31-12-2026)

- `isola_cognitive_engine.py` **0.9.76**:
  - Una richiesta Web live senza snippet non viene più sovrascritta da una vecchia ricerca recuperata casualmente. La memoria Web storica entra nel prompt soltanto quando non esiste una richiesta live.
  - Il prompt dell'interprete chiarisce quando `corpo=si` è appropriato: deve riguardare semanticamente il corpo di Isola, non basta che lo stato corporeo compaia come sfondo nel contesto. Richiede un riferimento concreto e vieta deduzioni non espresse.
  - Se l'interprete semantico non restituisce un risultato, `corpo` diventa `warn` (salvo annullamento), non `off`: indisponibilità tecnica e assenza di riferimento corporeo restano distinte.
- `isola_controllore.py` **1.8.45**: un pensiero generato e salvato viene accodato se i Pensieri sono ancora abilitati, anche se Giardino o Ricerca Web sono nel frattempo operativi. `svuota_pensieri()` continua a impedire la visualizzazione e il consumo durante tali attività; i pensieri tornano disponibili dopo l'uscita. La disattivazione manuale continua a impedire l'accodamento e a svuotare la coda.
- `isola_customtkinter.pyw` **1.8.88**: un esito `RACCONTO_AVVIATO` privo di testo consultato non viene inviato alla coda dei materiali da riflettere. Il log distingue questo caso dalla coda realmente piena; i materiali testuali consultati continuano a essere consegnati come prima.
- `isola_finestra_qt_modificato.py` **1.8.94**: commento del pannello PROVENIENZA aggiornato da nove a dieci indicatori.
- Restano invariati focus, probabilità di recupero delle azioni e della memoria Web storica, struttura dei dieci indicatori e significato degli altri tag. Nessun nuovo archivio o sistema parallelo.

**Commit sorgenti:** Motore Cognitivo `7e73787cb9baa98702fe8760a2db8dc346c075cb`; Controllore `07581598bde257cc56c510ae1850a0632a11790d`; Shell `89fa230a69140d3d762754e2a57e76a5e7e00a6f`; UI Qt `8b1a51deb4b614e98953044f0a177ba265ed2712`.

**Verifiche statiche:** refetch finale dei quattro sorgenti da GitHub `main`; controllati i gate Web live/storico, i tre esiti del riconoscimento corporeo, la distinzione tra progetto avviato e materiale consultato, l'accodamento condizionato ai Pensieri abilitati e il blocco del drenaggio durante Giardino/Ricerca Web. Nessuna modifica alle probabilità o al focus.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove runtime con LM Studio/Gemma4, UI Qt o test di concorrenza su Windows. La classificazione semantica del corpo e la resa effettiva dei badge richiedono runtime per essere confermate.


**Snapshot sorgenti:** Passaggio 225, ricongiungimento spontaneo con silenzio facoltativo.
**Ultimo passaggio codice:** Passaggio 225.

## Passaggio 225 — ricongiungimento spontaneo senza battuta obbligatoria (31-12-2026)

- `isola_controllore.py` **1.8.44**: il trigger del ricongiungimento resta invariato, ma passa a Gemma4 soltanto il fatto che Isola ha raggiunto Emi nella stessa stanza. Non prescrive saluto, tono, lunghezza o contenuto.
- `isola_conversazione.py` **0.5.72**: introduce l'origine dedicata `ricongiungimento`. Isola può formulare una battuta con parole proprie oppure restare in silenzio tramite un marcatore interno riconosciuto come esito valido. Il marcatore non viene mostrato in chat e i token intermedi non vengono trasmessi alla UI. Il turno resta isolato dalla cronologia e non salva una battuta vuota.
- La scelta di non parlare non viene trasformata in una frase standard, non produce un messaggio in chat e non viene trattata come errore. Il rilevamento della presenza, la distinzione tra movimento di Isola e ingresso di Emi, e le protezioni contro doppie risposte restano invariati.
- Nessuna modifica a AFK, Pianificatore, memoria autobiografica, strumenti, UI o prompt generale.
- Verifiche: controlli statici testuali sui rami di generazione, sul marcatore e sul percorso silenzioso; refetch GitHub finale. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.

**Snapshot sorgenti:** Passaggio 224, ciclo conversazionale per Ricerca Web AFK.
**Ultimo passaggio codice:** Passaggio 224.

## Passaggio 224 — Ricerca Web AFK ragionata e sequenziale (31-12-2026)

- `isola_conversazione.py` **0.5.71**: aggiunge il percorso `ricerca_web_afk`, isolato dalla cronologia e dalla persistenza della chat. Espone soltanto i sette strumenti Web, usa la priorità cognitiva, limita ogni risposta del modello a una sola operazione e verifica l'annullamento prima/dopo gli strumenti. Il ciclo conserva fino a 12 passaggi per consentire ricerca, lettura, valutazione e conclusione.
- `isola_customtkinter.pyw` **1.8.87**: sostituisce la ricerca AFK automatica basata sul primo link con il ciclo di `Conversazione`. La sessione viene aperta dal tool scelto da Isola; il wrapper chiude eventuali sessioni rimaste in corso e non avvia un secondo contesto esclusivo.
- `isola_ricercatore.py` **0.1.6**: una pagina che segnala l'assenza sia di testo leggibile sia di immagini individuabili resta `NON_CONSULTATA`.
- La ricerca della sessione restituisce un solo risultato candidato per volta; una pagina già consultata non viene letta nuovamente. Le istruzioni chiedono di distinguere risposta trovata, parziale, non trovata e pagina non consultabile, e di registrare riflessioni autentiche nel diario. Durante AFK, anche dopo il tool di conclusione, i Pensieri restano sospesi fino al termine della risposta finale di Conversazione; il wrapper rilascia il contesto soltanto dopo il completamento dell'intero turno.
- Non sono stati modificati il Pianificatore AFK, la frequenza delle decisioni, la scelta autonoma delle attività, la UI Qt o la preferenza manuale dei Pensieri. AFK OFF non viene usato come cancellazione dell'attività avviata; il controllo di interruzione resta legato al ritorno di Emi.
- Verifiche statiche testuali e refetch GitHub da branch dedicato. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.


**Snapshot sorgenti:** Passaggio 223, aggiornamento del diario Ricerca Web su `main`.
**Ultimo passaggio codice:** Passaggio 223, presentazione cronologica dei pensieri nella pagina Ricerca Web.

## Passaggio 223 — diario cronologico dei pensieri nella Ricerca Web (31-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.93**: la colonna sinistra della pagina Ricerca Web presenta le riflessioni registrate da Isola come schede cronologiche in stile ardesia e ambra. Ogni scheda distingue motivazione, domande e possibile utilizzo e mostra data e ora locale ricavate dal timestamp registrato.
- Il rendering continua a usare esclusivamente `snapshot()["pensieri"]` del Ricercatore Web: nessun nuovo archivio, nessuna generazione o ricostruzione di ragionamenti da parte della UI e nessuna modifica al motore o al ciclo di ricerca.
- Il refresh mantiene la posizione di lettura se Emi sta consultando il diario; se era già in fondo, segue automaticamente le nuove riflessioni.
- Non sono stati modificati il pannello Esplorazione, le Fonti, gli strumenti, i prompt, la scelta autonoma o lo standby dei Pensieri ordinari.
- Commit UI: `3c72b117c6c56f1a3a1c30f6a81090d55fc60d70`.
- Verifiche statiche testuali e refetch GitHub finale documentati dopo l'aggiornamento. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/PySide6/LM Studio.



**Snapshot sorgenti:** Passaggio 222, sorgenti aggiornati su `main`.
**Ultimo passaggio codice:** Passaggio 222, correzioni di stato e chiusura della Ricerca Web.

## Passaggio 222 — correttezza degli esiti e chiusura della Ricerca Web (31-12-2026)

- `isola_ricercatore.py` **0.1.5**: una fonte passa a `CONSULTATA` soltanto quando la pagina ha stato `CONSULTATA`. I riferimenti immagine vengono estratti dal contenuto integrale prima del limite di 24.000 caratteri applicato al testo della pagina. Un contenuto vuoto o con esito di download/lettura negativo resta `NON_CONSULTATA`.
- `isola_customtkinter.pyw` **1.8.86**: `ctrl.esci_ricerca_web()` viene eseguito in `finally`, anche se `concludi()` fallisce o la sessione non è più attiva. Gli errori di conclusione e di rilascio del contesto vengono registrati con stack trace.
- `isola_finestra_qt_modificato.py` **1.8.92**: l'esplorazione distingue «Pagina letta» da «Pagina non consultata» e mostra lo stato registrato. La firma di refresh è strutturale e non serializza l'intero snapshot JSON a ogni aggiornamento.
- Nessuna modifica alla scelta autonoma della Ricerca Web, al prompt, alla frequenza AFK, agli strumenti di ricerca o alla gestione della Biblioteca.
- Commit sorgenti: Ricercatore `b1dc5e8e5c3cf17df5e215ea667495abe0b80cdc` e correzione regex `76a219d4bf3e8dcc9430097b5d8a94db3bb9a416`; Shell `f412d236aa8782e1531339ac90da1f99b005d3df`; Qt `4348b02fba78d28704aa4c27723789f408dd3837`.
- Verifiche statiche testuali e refetch finale documentati dopo l'aggiornamento. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove I/O fault-injection, UI o runtime Windows/LM Studio.

## Passaggio 221 — correzione esiti e contatori MemoryVision AFK (30-12-2026)

- isola_strumento_memoria_visiva.py **0.7.2**: il risultato espone nuove osservazioni pixel, note testuali consultate ed elementi pertinenti; distingue NESSUN_RISULTATO dagli errori. Le note sono contate dopo lettura riuscita, le osservazioni dopo analisi valida e salvataggio.
- isola_statistiche_afk.py **0.3.0**: migrazione dei dati cumulativi senza azzerare i contatori esistenti; aggiunge due totali separati e li aggiorna con una scrittura atomica.
- isola_controllore.py **1.8.43**: espone il metodo per aggiornare i due contatori dettagliati.
- isola_customtkinter.pyw **1.8.85**: MemoryVision viene registrato come avviato soltanto dopo disponibilità del tool, inventario riuscito e controllo di interruzione. I controlli preliminari falliti vengono registrati come non avviati con il motivo. Errori e assenza di risultati pertinenti non vengono contati come completamenti. Nessuna modifica al prompt o alla libertà decisionale di Isola; resta il limite di tre nuove analisi.
- isola_finestra_qt_modificato.py **1.8.91**: il rapporto AFK mostra i due contatori nel riepilogo TXT, CSV e pannello Qt.
- Commit sorgenti: 00f61493999a4662c728ce32ad5ba7f30cbed7b6; 359f59c688d8efaf9c027761760b2c4d97312880; a06c08ff17c0c4285b36832e5d0d562740a07dfd; 03ac9762281e8860eb737eac3fd5c10f720db265; d819ac9de9f21eeadf84cc95b3b7eb96edcb11bb.
- La correzione successiva allinea anche lo stato mostrato quando Emi torna durante la consultazione. Refetch finale dei sette file e 24 controlli statici testuali superati su 24; non eseguiti py_compile, ast.parse, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 220 — rapporto AFK nel TAB Statistiche (30-12-2026)

- `isola_controllore.py` **1.8.42**:
  - I nuovi record `decisione_afk` includono il campo `Categoria:` con il codice normalizzato della categoria, oppure `non specificata`.
  - Non cambia il conteggio delle decisioni, il flusso AFK o la struttura SQLite: il campo è aggiunto al testo già conservato.
- `isola_finestra_qt_modificato.py` **1.8.90**:
  - Aggiunto il TAB **Statistiche** nel Motore Cognitivo.
  - Il pulsante **Genera rapporto AFK** legge in sola lettura i record `decisione_afk`, i resoconti `azione` e `isola_statistiche_afk.jsonl`.
  - Il rapporto mostra per ciascuna delle undici categorie decisioni, avvii, mancate partenze, esiti terminali collegati tramite ID episodio, conteggio cumulativo e scarto diagnostico.
  - Le decisioni storiche prive del campo categoria vengono classificate con euristiche conservative e contrassegnate come inferite; quelle non riconoscibili restano separate.
  - Sono disponibili esportazioni TXT e CSV. La generazione avviene soltanto su richiesta; nessuna scrittura negli archivi sorgente.
  - La classificazione storica dà precedenza alla consultazione del GdP rispetto alle parole relative alle suggestioni; riconosce inoltre il riferimento legacy `check_visual_memories` come MemoryVision.
- Limiti: gli esiti sono collegabili con certezza soltanto quando il record decisione contiene un ID episodio presente anche nel resoconto. Alcuni percorsi digitali possono incrementare le statistiche senza un resoconto `azione` associabile; lo scarto non costituisce da solo prova di errore.
- Commit Controllore: `32b8436496195c49cb84ebb1040fad3cc8386389`.
- Commit UI iniziale: `a6e498fb5826f0e41ced20b28dc1667e775e888a`; affinamento classificazione: `73feaa28161c9b49890ff146621fe5abd08f8e18`.
- Refetch GitHub effettuato dopo i commit. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/PySide6.

## Passaggio 219 — contatori per categoria AFK nel TAB Azione (30-12-2026)

- `isola_controllore.py` **1.8.41**:
  - Sostituito il contatore generale con undici contatori indipendenti, uno per ciascuna categoria AFK.
  - Ogni decisione registrata mentre AFK è ON incrementa esclusivamente la categoria selezionata, senza dipendere dall'avvio o dal completamento dell'attività.
  - Sono comprese le categorie riposo e nessuna iniziativa.
  - I conteggi vengono azzerati al passaggio AFK OFF→ON e sono esposti da `stato_afk()` nel campo `decisioni_per_categoria`.
  - I conteggi sono in memoria del processo; nessun archivio o scrittura SQLite aggiuntiva. Una categoria assente o non valida viene segnalata nel log e non attribuita arbitrariamente.
- `isola_finestra_qt_modificato.py` **1.8.88**:
  - Il TAB Azione mostra per ognuna delle undici categorie il conteggio e una barra proporzionale alla categoria più frequente nella sessione.
  - L'ultima categoria scelta è evidenziata. I conteggi restano visibili anche dopo AFK OFF e vengono azzerati alla sessione successiva.
  - Rimosso il precedente contatore generale.
  - Dicitura intervallo decisionale allineata ai 60 secondi effettivi.
- Commit Controllore: `5e19b57128324352af346b61caa8afd3c734972f`.
- Commit UI finale: `20910a5b61a895d0b55ed800970ac9a9e3b0c9dc`.
- Verifiche statiche: refetch GitHub, presenza delle undici chiavi, incremento della sola categoria valida, guardia AFK ON, reset sessione, esposizione del dizionario, rimozione del contatore generale, rendering QProgressBar e proporzione delle barre.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, prove concorrenza, UI o runtime Windows/PySide6.

## Passaggio 218 — aggiornamento del TAB Memoria (30-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.84**:
  - Il TAB Memoria mostra una sezione dedicata alla memoria autobiografica recente, con conteggi distinti di conversazioni reali (Emi/Isola) ed eventi interni (azioni concluse e decisioni AFK) disponibili tra ieri e oggi.
  - I conteggi sono letti in sola lettura da `isola.db`. La cache è legata alla revisione SQLite e viene ricalcolata quando cambia il database.
  - La UI chiarisce che si tratta di record disponibili, non della selezione esatta inviata a ogni singolo prompt. Mostra inoltre il criterio di priorità ai record recenti, la ripartizione del budget quando sono presenti entrambi i gruppi e il limite autobiografico di 2.000 caratteri.
  - Nessuna modifica alla selezione dei ricordi, ai prompt, alla persistenza o al comportamento del Motore Cognitivo.
- Commit sorgente: `db1fc32a4667ec39f2042a1a7b57d4cd7fd3cc86`.
- Verifiche previste: refetch GitHub, controllo versione, presenza del conteggio per origine, finestra ieri/oggi, cache per revisione e dichiarazione esplicita che i conteggi non equivalgono al prompt effettivo.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/PySide6. La resa grafica resta da verificare nell'app locale.

## Passaggio 217 — Memoria recente e motivazioni nelle decisioni AFK (30-12-2026)

- `isola_conversazione.py` **0.5.70**:
  - La selezione entro il budget autobiografico scorre i record dal più recente al più vecchio, evitando che il limite di caratteri privilegi gli eventi iniziali della giornata.
  - L'ordine di visualizzazione della chat resta cronologico. Il parametro `recenti_prima=True` permette al solo contesto AFK di ricevere i record in ordine inverso.
- `isola_customtkinter.pyw` **1.8.84**:
  - Il CicloPonte richiede il contesto autobiografico AFK con `recenti_prima=True`.
  - Il contesto cognitivo AFK può contribuire fino a 420 caratteri e quello autobiografico fino a 500; il Pianificatore riceve il blocco combinato senza il precedente taglio a 300 caratteri della memoria autobiografica.
  - Lo storico delle decisioni precedenti include anche la motivazione registrata da Isola (massimo 180 caratteri), oltre a scelta, attività ed esito.
- `isola_pianificatore.py` **0.19.12**:
  - Il campo CONTESTO accetta fino a 1000 caratteri.
  - Il prompt invita a considerare le motivazioni precedenti per riconoscere interessi e temi, senza trasformarle in impegni o vincoli.
- Nessuna modifica alle regole di movimento, alle categorie AFK, alla libertà di scelta, ai dispatcher di Racconti/Ricerca Web o ai gate operativi.
- Commit sorgenti in sequenza: `227213e80008f9490621c19cf1ce87f06fda7195` (Conversazione), `703978fcec2949167525b942ee330b65c9f7042c` (Shell), `70c2712cc4518f39f68980d310430a68a41d7d5e` (Pianificatore).
- Snapshot sorgenti finale: `70c2712cc4518f39f68980d310430a68a41d7d5e`.

**Verifiche effettuate:** refetch dei tre sorgenti da GitHub `main`; controllo delle versioni e 9 asserzioni statiche sui percorsi di selezione recente, ordinamento AFK, callback, budget del contesto, recupero delle motivazioni e prompt: 9/9 superate. Verificato che `main` punta allo snapshot sorgenti indicato. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove su SQLite reale, LM Studio/Gemma4, UI o runtime Windows.

## Passaggio 215 — Correzione sintassi del Motore Cognitivo (30-12-2026)

- `isola_cognitive_engine.py` **0.9.73**: corretta la list comprehension di `write_interior_state()`, ripristinando la parentesi quadra di apertura mancante nella definizione di `open_traces`. Era la causa del `SyntaxError: unmatched ']'` durante l'import del modulo.
- La modifica non cambia la selezione delle tracce, il limite dei dubbi, la persistenza JSONL o il comportamento cognitivo: ripristina soltanto la sintassi prevista.
- Commit sorgente: `3c9171d2ce237526fb3e10aed597244c107a5969`.

**Verifiche effettuate:** refetch del sorgente da GitHub `main`; confronto del blocco corretto e controllo della versione. La correzione rimuove la parentesi non bilanciata segnalata alla riga 1269.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La compilazione completa del modulo deve ancora essere confermata nell'ambiente Python 3.14 locale.

## Passaggio 214 — Nuovo tab Dubbi e raccolta cognitiva limitata (30-12-2026)

- `isola_cognitive_engine.py` **0.9.72**: l'interprete semantico riconosce `ha_dubbio` e `dubbio` indipendentemente da intuizioni e desideri. Le nuove tracce sono salvate nello stesso `isola_intuizioni.jsonl` con `trace_type=DUBBIO`; i record legacy con categoria `DUBBIO` sono riconosciuti. I dubbi simili vengono consolidati. Il limite è di **25 dubbi aperti** ed è applicato anche all'avvio: eventuali record legacy in eccesso vengono ricondotti alla soglia. Quando arriva una nuova voce oltre soglia, viene archiviato il dubbio aperto con punteggio minore (a parità, il più vecchio), senza cancellarlo deliberatamente. Le voci archiviate restano soggette al limite generale preesistente di 50 record dell'archivio condiviso.
- Lo stato interiore e i materiali di contesto distinguono esplicitamente i dubbi, senza presentarli come intuizioni. La raccolta non trasforma automaticamente le domande in compiti o obblighi.
- `isola_finestra_qt_modificato.py` **1.8.83**: aggiunto il tab **Dubbi** tra Desideri e Memoria, con stati, archivio, deduplicazione visiva e conteggio `aperte/25`. I dubbi non vengono mostrati nel tab Intuizioni.
- `isola_controllore.py` **1.8.39**: le statistiche della memoria escludono i dubbi dal conteggio delle intuizioni; il riconoscimento dei desideri resta separato.

**Verifiche statiche effettuate:** refetch da GitHub `main`; controllo di versioni, campi semantici, indipendenza dei tre riconoscimenti, salvataggio/consolidamento DUBBIO, limite 25 e archiviazione della voce meno rilevante, compatibilità con categorie legacy, separazione delle tre raccolte nella UI e conteggio delle intuizioni nel Controllore.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows. Il comportamento effettivo di classificazione semantica dovrà essere verificato con Gemma4 nel runtime locale.

## Passaggio 213 — Intervallo delle iniziative AFK ridotto a 60 secondi (30-12-2026)

- `isola_controllore.py` **1.8.38**: `INIZIATIVA_INTERVALLO_S` passa da 240 a 60 secondi. Il Controllore può quindi sottoporre a Gemma4 una nuova valutazione autonoma ogni minuto, nel rispetto dei controlli già esistenti.
- Restano invariati i 30 secondi di attesa iniziale dopo AFK ON, la logica di scelta di Gemma4, la possibilità di confermare la decisione precedente e tutti i controlli su AFK, presenza di Emi, episodi attivi e Giardino. L'intervallo non è una durata obbligatoria dell'attività e non impone a Isola di cambiarla ogni minuto.
- Nessuna modifica a Pianificatore, Shell, motore operativo, statistiche o formato dei dati persistenti.

**Verifiche statiche effettuate:** refetch del sorgente e dei documenti da GitHub `main`; controllo della versione, della costante a 60 secondi, dell'uso della costante nel ciclo decisionale e della permanenza dell'attesa iniziale a 30 secondi.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows.

## Passaggio 212 — Maggiore libertà nelle decisioni autonome AFK (30-12-2026)

- `isola_pianificatore.py` **0.19.11**: il prompt considera presenza di Emi, stato corporeo, attività condivise e storico come informazioni contestuali, non priorità o obblighi. Isola può restare a osservare Emi, ascoltare, stare in silenzio, pensare, cambiare attività, riposare o non iniziare nulla. Lo schema non richiede più la scelta binaria `condivisa/tempo_libero`; la categoria statistica è una stringa facoltativa, non un vincolo. Il campo `decisione` restituito dal sanitizer resta soltanto un valore neutro di compatibilità con i consumer storici.
- `isola_customtkinter.pyw` **1.8.83**: rimosse le forzature che sostituivano la scelta di Gemma con la descrizione dello stato corporeo, trasformavano l'azione in `False` o impedivano una nuova attività solo perché risultava un'interazione corporea coerente. Ricerca Web e MemoryVision non sono più subordinate a quella condizione. Un mantenimento viene registrato come tale soltanto se Isola lo indica nella categoria e lo stato corporeo effettivo è attivo. Restano i controlli su AFK ON/OFF, ritorno di Emi, episodio già attivo e validità dell'azione.
- `isola_controllore.py` **1.8.37**: una scelta senza avvio operativo viene registrata come `scelta autonoma`, salvo che Isola abbia indicato esplicitamente riposo o nessuna iniziativa. Non viene più classificata automaticamente come riposo.
- `isola_finestra_qt_modificato.py` **1.8.82**: il pannello Azioni mostra la scelta autonoma, il riposo, la nessuna iniziativa o il mantenimento condiviso in base allo stato effettivamente registrato, senza ricavare una falsa dicotomia dal campo legacy.
- Nessuna modifica alle regole AFK ON/OFF, al Giardino delle Possibilità, ai gate di sicurezza del motore operativo o alla gestione dell'interruzione quando Emi torna.

Commit sorgenti: Pianificatore `3868ddc9e126fedcfb5cd306954dc492537603c7` e successivi aggiornamenti dello stesso file; Shell `83229188f05e88b38f25afef9b90a33a823e4bdd`; Controllore `2c1beb3f1e0c082919be8eed3afb53569ae56f82`; Qt `b0960590a532326fa3a1bead1139653f8e4ea178`; ultimo aggiornamento Pianificatore `b1b3a3884f6482b3d6e7c313a20be580b2b82093`.

Verifiche statiche testuali su schema, sanitizer, prompt, consumer, rimozione dei gate corporei e presentazione UI. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows. La libertà della scelta e la coerenza del comportamento richiedono ancora una verifica nel runtime locale.

## Passaggio 211 — Sincronizzazione completa della matrice delle posizioni (30-12-2026)

- `isola_posizioni.py` **0.11.0**: aggiunge `sincronizza_matrice_da_stato_corporeo()`. La funzione mantiene `_STATO_LOCK` durante la lettura dello stato corporeo e la modifica della matrice, ricava entrambe le posizioni da `isola_stato_corporeo.txt`, le valida rispetto a `HOUSE_ROOM_NAMES` e aggiorna insieme `room` ed `emi_room` tramite `modifica_matrice()`. Le posizioni mancanti/non riconosciute, gli errori di lettura o la matrice non aggiornabile producono un esito negativo e un log esplicito; non vengono cancellati campi né inventate stanze.
- `isola_azioni.py` **0.12.13**: dopo ogni movimento riuscito richiama la sincronizzazione completa. Non aggiorna più la sola stanza di Isola lasciando potenzialmente obsoleto `emi_room`; un fallimento viene registrato senza annullare il movimento corporeo già scritto.
- `isola_finestra_qt_modificato.py` **1.8.81**: il cambio posizione dalla UI usa lo stesso helper, sostituendo l'allineamento locale dei due campi. Un fallimento viene registrato senza bloccare la UI.
- La sincronizzazione legge lo stato corporeo corrente mentre mantiene il relativo lock anche durante la scrittura della matrice: un movimento concorrente non può pubblicare nella matrice uno snapshot corporeo superato. Restano invariati il formato JSON, le altre chiavi della matrice, la logica dei movimenti, le statistiche e le regole della chat.

**Verifiche statiche effettuate:** refetch dei cinque file aggiornati; controllo delle versioni e dei riferimenti; verifica che entrambi i percorsi chiamino il medesimo helper, che il lock corporeo copra lettura e scrittura matrice, che i due campi siano assegnati nella stessa transazione e che i casi mancanti/non validi terminino senza scrittura.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, test di concorrenza/fault-injection, UI o runtime Windows/LM Studio.

==============================================================

## Passaggio 210 — Stanza finale delle attività generiche AFK (30-12-2026)

- `isola_statistiche_afk.py` **0.2.0**: aggiunge `attivita_generica_per_stanza`, con un contatore per ciascuna delle otto stanze. Il caricamento migra automaticamente i file esistenti, inizializzando a zero il nuovo gruppo e conservando i contatori precedenti. `incrementa_attivita_generica()` aggiorna totale e stanza in un'unica transazione e scrittura atomica; se la stanza non è valida, incrementa soltanto il totale.
- `isola_controllore.py` **1.8.36**: al completamento verificato di un episodio AFK generico di Isola legge la stanza finale tramite `leggi_presenza()` dal file corporeo autorevole. Registra totale e stanza con un'unica chiamata. Se la posizione è assente/illeggibile o il valore non è tra le otto stanze, il totale viene comunque conservato senza attribuzione spaziale. La deduplicazione del resoconto resta invariata.
- La statistica rappresenta la stanza finale al completamento, non le stanze attraversate durante l'attività. Non viene introdotta una cronologia e non cambiano le categorie o il ciclo AFK.

**Verifiche statiche effettuate:** refetch GitHub dei sorgenti e controllo delle versioni, migrazione del JSON esistente, aggiornamento atomico del totale e del contatore spaziale, uso della presenza corporea autorevole e fallback senza stanza.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove di migrazione su un file reale, concorrenza, UI o runtime Windows/LM Studio.

==============================================================

## Passaggio 209 — Luogo AFK dalla presenza corrente e pannello Azioni ampliato (30-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.80**: nel TAB Azioni, il luogo esplicito salvato nella decisione AFK mantiene la precedenza. Se è vuoto, la UI legge `leggi_presenza()` dal file corporeo autorevole e mostra la stanza corrente di Isola; se la lettura non è disponibile, conserva il fallback «non specificato». Nessuna scrittura o modifica al dato AFK persistente.
- Il pannello destro passa da 300–370 px a 360–450 px. La chat mantiene la propria larghezza minima già esistente; il layout centrale redistribuisce lo spazio residuo.
- Nessuna modifica al Controllore, al Pianificatore, al motore AFK, alla posizione persistente, al refresh o agli altri TAB.

**Verifiche statiche effettuate:** refetch GitHub del sorgente e controllo dei blocchi modificati, precedenza del luogo esplicito, fallback tramite `leggi_presenza()`, valori min/max del pannello e aggiornamento della versione.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prova grafica Qt o runtime Windows/LM Studio. La resa effettiva delle nuove proporzioni va confermata nell'app locale.

Snapshot sorgente: commit `355e79858bc0622c1c837b008828c922a187ffd9`.

==============================================================

## Passaggio 208 — Matrice condivisa con scritture serializzate (30-12-2026)

- `isola_posizioni.py` **0.10.0**: introduce `modifica_matrice()`, transazione condivisa con `threading.RLock`. La lettura, la modifica e la sostituzione avvengono sotto lo stesso lock. Il temporaneo è univoco nella cartella di destinazione; la scrittura esegue `flush()`, `os.fsync()` e `os.replace()`. Il file assente viene trattato come matrice nuova; errori di lettura, JSON non valido o struttura diversa da un oggetto JSON interrompono la transazione senza sovrascrivere il file. I temporanei residui vengono eliminati.
- `isola_azioni.py` **0.12.12**: chiusura dell'attività condivisa, marcatura del passaggio, aggiornamento di `room`/`emi_room` e salvataggio del residuo modificano i dati letti dentro la transazione, conservando i campi aggiornati da altri writer. `_scrivi_matrice()` resta come wrapper di compatibilità e passa anch'esso dal lock condiviso. `ACTION_ENGINE_VERSION` e intestazione allineati a 0.12.12.
- `isola_finestra_qt_modificato.py` **1.8.79**: l'allineamento della matrice dopo uno spostamento usa lo stesso helper; rimossa la scrittura temporanea locale con nome fisso.
- I sei percorsi applicativi di modifica della matrice convergono sul medesimo lock: metadati corporei, chiusura, passaggio, aggiornamento stanza nel motore azioni, residuo condiviso e allineamento della posizione dalla UI. Anche il wrapper di compatibilità usa l'helper. La protezione è a livello di processo, coerente con il runtime Isola; non è un lock inter-processo.
- I lettori possono ancora restituire un valore vuoto in caso di errore per compatibilità, ma nessun percorso di scrittura usa più quel risultato come base per sovrascrivere la matrice.

**Verifiche statiche effettuate:** refetch GitHub dei tre sorgenti; controlli strutturali su lock comune, temporaneo univoco, flush/fsync/replace, gestione fail-safe di JSON corrotto, migrazione dei sei percorsi applicativi e rimozione del temporaneo locale Qt. Verificato che i riferimenti di scrittura interni passino da `modifica_matrice()`.

**Non eseguiti:** `py_compile`, `ast.parse`, stress test multi-thread, prove di crash durante `os.replace`, test UI o runtime Windows/LM Studio. Il repository non ha restituito workflow GitHub Actions o status CI associati al commit verificato. La serializzazione è implementata ma non ancora sottoposta a stress test nel runtime.

Snapshot sorgenti: commit `6f46b5053abd053ff873f1c94cf388e1ac59a90a`.

==============================================================

## Passaggio 207 — Coerenza della posizione e diagnostica (30-12-2026)

- `isola_customtkinter.pyw` **1.8.82**: `_audit_posizione()` confronta entrambe le posizioni del file corporeo con `room` e `emi_room` della matrice. Distingue file/matrice assenti, illeggibili, JSON non valido, campi mancanti e stanze non valide. Il confronto delle etichette è case-insensitive. La firma di deduplicazione include entrambe le posizioni, i valori della matrice e la firma SHA-1 dell'ultimo messaggio di Isola. Il risultato lessicale ricavato dalla chat è registrato soltanto come segnale euristico e non determina l'incoerenza fisica.
- `isola_azioni.py` **0.12.11**: il residuo di un'attività condivisa ricava la stanza dalla posizione di Isola letta con `leggi_presenza()`, cioè dalla fonte autorevole. Se la posizione non è disponibile o valida, il campo resta vuoto; la matrice non viene usata come fallback.
- `isola_finestra_qt_modificato.py` **1.8.78**: `componi_stato()` conserva la frase «Attività corporea interrotta per cambio stanza» insieme allo stato inattivo quando Emi o Isola cambiano stanza. Gli errori durante l'allineamento della matrice dopo uno spostamento vengono registrati con `LOGGER.exception`, senza bloccare la scrittura autorevole o la UI.
- Nessuna modifica alla fonte autorevole, alla chat, al Motore Cognitivo, ai flussi AFK/GdP/Ricerca Web o alla frequenza di refresh. La protezione concorrente della matrice resta nel Passaggio successivo.

**Verifiche statiche effettuate:** refetch GitHub dei tre sorgenti; cinque controlli testuali strutturali su diagnostica Isola/Emi, segnale chat euristico, lettura della stanza dal file corporeo, conservazione della frase interrotta e logging degli errori. Le sostituzioni sono state applicate solo dopo aver verificato l'unicità dei blocchi sorgente attesi.

**Non eseguiti:** `py_compile`, `ast.parse`, test unitari/automatici, test multi-thread, UI Qt o runtime Windows/LM Studio. La correttezza operativa deve ancora essere verificata nel runtime locale.

Snapshot sorgenti: commit `362133f4c98a6a97482cb323ca4fe31fe178309a`.

==============================================================

## Passaggio 206 — Categorie, statistiche e attività digitali AFK (30-12-2026)

- `isola_statistiche_afk.py` **0.1.0**: nuovo archivio cumulativo `isola_statistiche_afk.jsonl`. Mantiene una sola riga JSON aggiornata atomicamente, con tempo AFK totale in secondi, contatori delle undici categorie e ingressi nelle otto stanze. Non conserva nomi di attività né cronologia.
- `isola_controllore.py` **1.8.35**: il timer espone i 30 secondi iniziali e il countdown del successivo intervallo di 240 secondi. Il tempo AFK viene accumulato con scritture periodiche a intervalli di almeno 60 secondi e flush alla disattivazione. Gli errori del file statistiche non bloccano l'interruttore o il ciclo AFK.
- `isola_pianificatore.py` **0.19.10**: schema e sanitizzazione espongono la categoria esplicita: attività generica, riposo, mantenimento condiviso, cinque intenti del Giardino, Ricerca Web, MemoryVision e nessuna iniziativa. Le attività domestiche generiche restano aperte e non dipendono da un elenco di esempi. Ricerca Web e MemoryVision hanno tipi di attività distinti.
- `isola_azioni.py` **0.12.10**: registra un ingresso stanza soltanto dopo l'aggiornamento riuscito della posizione, durante un episodio AFK di Isola e quando la stanza precedente è nota e diversa dalla destinazione. Le posizioni ignote non generano cambi presunti.
- `isola_customtkinter.pyw` **1.8.81**: il ciclo AFK instrada Ricerca Web e MemoryVision ai motori già esistenti. Ricerca Web raggiunge prima la Biblioteca tramite il motore delle azioni, apre la sessione esistente, registra la ricerca e legge la prima pagina risultante quando disponibile. MemoryVision controlla l'inventario e usa `check_visual_memories` con il VLM locale. Il ritorno di Emi impedisce nuove registrazioni e scritture successive; l'analisi VLM già in corso non viene interrotta a livello di richiesta, ma il suo risultato non viene salvato se Emi è tornato.
- `isola_strumento_memoria_visiva.py` **0.7.1**: `check_visual_memories` accetta un controllo di annullamento e non salva la nota dell'immagine corrente quando il ritorno di Emi viene rilevato dopo l'analisi.
- `isola_finestra_qt_modificato.py` **1.8.77**: il TAB Azioni mostra countdown, attività scelta, luogo, categoria e catalogo delle undici categorie. I contatori e il tempo cumulativo restano esclusivamente nel JSONL.

**Verifiche statiche effettuate tramite refetch GitHub:** presenza dei contratti di categoria nello schema e nel sanitizer; instradamento dei due tipi digitali; arrivo in Biblioteca prima dell'apertura Web; uso degli oggetti Ricercatore Web e Visione Web già esistenti; passaggio del controllo di annullamento a MemoryVision; aggiornamento atomico del JSONL; flush temporale e timer; conteggio stanza dopo aggiornamento riuscito; presenza delle undici categorie nella UI; versioni e collegamenti tra moduli.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, prove di concorrenza, UI Qt, LM Studio/Gemma4 o runtime Windows. La corretta esecuzione dei percorsi Web e MemoryVision deve ancora essere confermata nel runtime locale.

==============================================================


## Passaggio 204 — Separazione dei report AFK dalla chat (29-12-2026)

- isola_controllore.py **1.8.34**: rimossi la coda dei report AFK, la generazione automatica delle voci report_afk, il loro invio al tick successivo e l'inserimento forzato nel primo turno di chat. Eliminati anche i report automatici di riposo e delle attività condivise mantenute o concluse durante AFK. Conservato un aggiornamento minimo dello stato AFK per il TAB AZIONE.
- isola_customtkinter.pyw **1.8.80**: rimossi i richiami di pubblicazione post-Giardino, riposo AFK e conclusione dell'attività condivisa. La registrazione delle decisioni AFK e dei risultati operativi resta invariata.
- isola_conversazione.py **0.5.69**: rifiuta in ingresso l'eventuale origine report_afk prima di leggere memoria, generare testo o salvare messaggi. La protezione impedisce anche l'uso accidentale del vecchio percorso.
- Le decisioni continuano a essere salvate con origine decisione_afk; gli episodi terminali continuano a produrre un resoconto verificabile con origine azione. Questi record restano consultabili dal contesto dell'assenza, ma non vengono trasformati automaticamente in messaggi.
- La normale chat e le eventuali comunicazioni spontanee non classificate come report AFK restano indipendenti. Nessuna modifica a Pensieri, GdP, strumenti corporei, stato AFK o ciclo delle Azioni.
- Snapshot sorgenti: commit `f891a1564f548a93ab53262c6692aeb32f3fc067`.
- Refetch GitHub e controlli statici mirati sui produttori di report, sul dispatcher, sul percorso di consegna nella chat, sul Giardino, sul riposo e sulle attività condivise. Non eseguiti py_compile, ast.parse, test automatici, UI o runtime Windows/LM Studio.

==============================================================

## Passaggio 203 — Continuità tra narrazione e azioni fisiche (29-12-2026)

- `isola_conversazione.py` **0.5.68**: aggiunta una direttiva condizionata al system prompt delle sole chat ordinarie con handoff abilitato e strumento disponibile. Quando Isola sceglie davvero un'azione fisica concreta e immediata, deve invocare `richiedi_azione` prima di narrarla come avvenuta. Restano escluse azioni ipotetiche, future, immaginate, mentali, dialogiche, i piccoli gesti espressivi e le azioni compiute da Emi.
- `isola_controllore.py` **1.8.33**: i rami Pianificatore assente e valutazione fallita comunicano esplicitamente che nessuna azione è stata avviata. Dopo l'avvio, Gemma deve distinguere `IN_CORSO` da `COMPLETATO` usando il registro aggiornato; la posizione cambia soltanto al completamento del passo `muovi`.
- `isola_pianificatore.py` e `isola_customtkinter.pyw` non modificati: le istruzioni del Planner e lo schema già descrivono origine, immediatezza e intenzione concreta.
- Nessun filtro sul testo, riconoscitore narrativo o nuova validazione Python. AFK, Giardino delle Possibilità, report AFK, avatar e Ricerca Web restano fuori dalla modifica.
- Controlli statici mirati: guardia della direttiva, parametri già presenti nello schema dello strumento, esclusione dei turni senza handoff, contesti di mancato avvio, stati operativi e aggiornamento della posizione. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 202 — Inventario persistente di MemoryVision (29-12-2026)

- `isola_strumento_memoria_visiva.py` **0.7.0**: aggiunto `controlla_nuove_immagini()`. Calcola SHA-256 e dimensione dei file immagine, confronta l'inventario corrente con l'ultimo snapshot valido e rileva aggiunte, rimozioni e modifiche/sostituzioni anche quando il nome resta uguale.
- `memoryvision.jsonl`: registro append-only nella cartella uploads. Ogni controllo aggiunge timestamp, esito, variazioni e inventario completo. Il primo controllo crea una base storica senza classificare come nuove le immagini già presenti e comunica a Isola i nomi dei file disponibili; le righe precedenti non vengono riscritte.
- Il controllo non apre né analizza i pixel e non modifica immagini o note. Le immagini nuove o modificate restano disponibili per una successiva scelta autonoma di Isola.
- `isola_customtkinter.pyw` **1.8.79**: esegue il controllo all'avvio, passa il riepilogo al primo turno ordinario con Emi e registra lo strumento `controlla_nuove_immagini_memoryvision`.
- `isola_conversazione.py` **0.5.67**: riconosce deterministicamente le richieste esplicite di controllo in linguaggio naturale, forza lo strumento dedicato ed evita il recupero mnemonico generico parallelo; Gemma riceve il risultato e formula la risposta. Non viene eseguita alcuna osservazione automatica dei pixel.
- Restano invariati `identify_image`, `check_visual_memories`, il formato delle note .txt e il comportamento delle altre consultazioni visive.
- Refetch GitHub e controlli statici testuali mirati su versioni, registro, SHA-256, confronto, append-only, primo avvio, consegna del riepilogo e instradamento. Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 201 — Ricerca Web in Biblioteca (29-12-2026)

- `isola_ricercatore.py` **0.1.4**: nuovo coordinatore leggero con sessione attiva, riflessioni aggiornabili, riepilogo per ripresa, risultati di ricerca, pagine lette, immagini individuate e osservazioni. I nuovi eventi vengono aggiunti al JSONL in append; i campi legacy restano presenti nei nuovi record. Le vecchie righe non vengono riscritte.
- `isola_customtkinter.pyw` **1.8.78**: registrati i tool `inizia_ricerca_web`, `stato_ricerca_web`, `aggiorna_pensieri_ricerca_web`, `cerca_in_ricerca_web`, `leggi_pagina_in_ricerca_web`, `osserva_immagine_in_ricerca_web`, `concludi_ricerca_web`. L'avvio controlla `leggi_presenza()` e richiede la stanza fisica Biblioteca. Le osservazioni passano da `_vw.identify_image()`; non sono descrizioni dedotte da ALT o didascalie.
- `isola_controllore.py` **1.8.32**: aggiunto il contesto `_contesto_ricerca_web`. L'ingresso sospende i Pensieri senza modificare `_pensieri_richiesti`; il tick, la generazione e lo svuotamento coda rispettano lo standby. All'uscita dalla ricerca o dalla Biblioteca, i Pensieri riprendono soltanto se la preferenza manuale è ON. Le iniziative AFK restano indipendenti.
- `isola_finestra_qt_modificato.py` **1.8.76**: sostituito il segnaposto della pagina Web con tre pannelli: PENSIERI DI ISOLA, ESPLORAZIONE, FONTI E RIFERIMENTI. Il pannello Pensieri mostra le riflessioni dichiarate da Gemma; Esplorazione mostra query, risultati, contenuti letti e osservazioni visive; Fonti espone link esterni cliccabili, compresi quelli delle immagini. Il tab Pensieri segnala e mostra lo standby automatico.
- `isola_strumento_visione_web.py` **0.3.8**: riutilizzata la raccolta dei riferimenti HTML alle immagini introdotta nel Passaggio 200.
- `isola_web_searches.jsonl`: refetch SHA invariato rispetto allo snapshot storico `a73a413f2325ccf3d45a2c3173689bcb2d12e415`; i 100 record precedenti non sono stati modificati.
- Consistenza del coordinatore: append dell'evento prima della transizione in memoria per avvio, pensieri, ricerca, pagina, osservazione e conclusione; se la prima scrittura fallisce l'avvio ripristina lo stato inattivo.
- Refetch GitHub dei sei sorgenti/documenti pertinenti e 18 controlli statici testuali mirati: **18/18 superati**. Confronto da Passaggio 199: nessun commit divergente da `main`; il file JSONL storico compare come file già aggiunto nel confronto dal Passaggio 199, ma non è stato modificato nel Passaggio 201.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La compilazione e il comportamento effettivo restano da verificare nell'ambiente locale.

## Passaggio 200 — individuazione delle immagini nelle pagine web (29-12-2026)

- `isola_strumento_visione_web.py` **0.3.8**: aggiunto `_html_extract_images()`, che individua fino a 20 immagini nell'area principale della pagina tramite `src`, `data-src`, `data-original`, `srcset`, ALT e didascalia `figure/figcaption`. Risolve gli URL relativi rispetto alla destinazione finale e deduplica i riferimenti.
- `read_web_page()` aggiunge una sezione esplicita «IMMAGINI INDIVIDUATE NELLA PAGINA (non ancora osservate)». Non scarica né analizza automaticamente i candidati. Isola può scegliere un URL e passarlo a `identify_image()`; il download mantiene i controlli URL pubblici, redirect, MIME e dimensione già presenti.
- Compatibilità: la funzione continua a restituire testo; le pagine prive di testo ma con immagini individuabili restituiscono comunque i candidati. Non sono stati modificati gli strumenti MemoryVision né il comportamento delle altre funzioni web.
- Refetch GitHub del sorgente aggiornato e controlli statici testuali su versione, estrazione, deduplicazione, URL relativi, distinzione individuata/osservata e riuso di `identify_image()`: 8/8 superati.
- Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio. Il pannello Qt, il coordinatore di ricerca, la registrazione strutturata degli eventi e lo standby dei Pensieri durante la sessione non sono ancora implementati e restano nel seguito del lavoro.

## Passaggio 199 — dettagli del ritratto nei blob della chat (29-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.72**: sotto ogni ritratto di Isola vengono mostrati il nome effettivo del file e i termini che il resolver ha realmente riconosciuto nel nome. Nome e tag usano lo stesso verde chiaro `QT_VERDE`; il nome usa un carattere monospace distinto e i tag come piccole etichette individuali con testo e bordo verde.
- La diagnostica distingue i fallback: quando viene usata l'immagine base o non c'è una corrispondenza sufficiente, l'interfaccia mostra `fallback` e non inventa tag riconosciuti.
- Le informazioni vengono aggiornate anche quando il ritratto viene deciso dopo l'inizio dello streaming. La selezione, i punteggi, le soglie, la rotazione delle varianti e i nomi file usati dal resolver restano invariati. Nessuna modifica a Gemma4, prompt o archivio immagini.
- Verifiche statiche testuali e refetch GitHub dopo il commit; non eseguiti test Python, UI o runtime Windows/LM Studio. La resa grafica resta da confermare nell'app locale.

## Passaggio 198 — piani multi-passo e resoconti AFK generici (29-12-2026)

- `isola_pianificatore.py` **0.19.9**: lo schema AFK accetta una lista di passi strutturati. Il prompt chiede a Isola di descrivere la sequenza per le attività generiche, usando un solo passo quando basta; per il Giardino e per il riposo la lista resta vuota. I passi vengono normalizzati con `sanitize_step()` e il limite già esistente di 24.
- `isola_azioni.py` **0.12.9**: `start_afk()` accetta la lista e costruisce l'episodio di tipo AFK con più passi. Se il campo manca o non contiene passi utilizzabili, resta il fallback storico a un singolo passo. La destinazione legacy viene inserita come movimento soltanto se il piano non contiene già quel movimento.
- `isola_customtkinter.pyw` **1.8.76**: passa i passi al motore esclusivamente per le attività generiche. Il Giardino continua a usare il worker dedicato.
- `isola_controllore.py` **1.8.27**: il ciclo di avanzamento, sospensione e ripresa resta invariato. Il resoconto AFK generico riceve l'elenco dei passi registrati come completati e di quelli rimasti non eseguiti; non può presentare questi ultimi come fatti.
- Nessuna modifica a Pensieri, AFK ON/OFF, timer, coda report, worker Giardino, attività corporee, schema SQLite o persistenza degli episodi.

Verifiche statiche: 19 controlli mirati superati su schema, sanitizzazione, passaggio dei dati, tipo episodio AFK, fallback legacy, movimento non duplicato, distinzione Giardino/generiche, report dei passi completati e residui, ciclo invariato, versioni e documentazione. Refetch finale dei sei file sul branch `main`; confronto con il commit precedente: soltanto i quattro sorgenti e i due documenti previsti. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 197 — ritratto specifico nei resoconti AFK (28-12-2026)

- `isola_conversazione.py` **0.5.66**: i turni `solo_isola=True` con `origine="report_afk"` possono usare `seleziona_ritratto` nella stessa generazione del resoconto.
- Nei report AFK il payload espone esclusivamente lo schema di `seleziona_ritratto`; tutti gli altri strumenti restano esclusi. Gli altri turni isolati continuano a non avere strumenti.
- L'istruzione del ritratto usa la tool call anche nei report AFK. La Conversazione intercetta la chiamata come metadato terminale, non esegue l'handler e inoltra il marker `ISOLA_AVATAR_TOOL` al parser Qt già esistente.
- Non sono modificati il testo del resoconto, la memoria, la coda report, il ciclo AFK o il resolver locale delle immagini.

Verifiche statiche: refetch del sorgente e controlli mirati su versione, selezione esclusiva dello strumento nei report AFK, disabilitazione degli strumenti negli altri turni isolati, instradamento del marker e mantenimento invariato dell'intercettazione della tool call. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 196 — continuità e avanzamento delle attività AFK (28-12-2026)

## Passaggio 196 — continuità e avanzamento delle attività AFK (28-12-2026)

- `isola_customtkinter.pyw` **1.8.75**: il nuovo helper `_attivita_afk_recenti()` legge da SQLite le ultime decisioni `decisione_afk` e i resoconti `azione` filtrati per iniziativa autonoma di Isola, associandoli tramite ID episodio. Recupera inoltre le ultime sei operazioni del Registro Attività del Giardino. Le query SQLite sono limitate; nessuna lettura completa dello storico viene aggiunta.
- `isola_pianificatore.py` **0.19.8**: `decidi_afk()` riceve lo storico separato dalle battute della Chat. Il prompt distingue decisione, avvio ed esito effettivo; invita a considerare i lavori già completati o interrotti, scegliere un passo successivo concreto e non ripetere automaticamente la stessa attività/relazione. La ripetizione resta possibile quando Isola la sceglie consapevolmente o è necessaria: lo storico è contesto, non blacklist o ordine.
- Le operazioni del Giardino vengono incluse per rendere visibili letture, scritture, revisioni e altri avanzamenti recenti anche quando il materiale resta attivo nell'archivio.
- Non modificati: timer e intervallo AFK, attesa iniziale di 30 secondi, motore Azioni, struttura a un passo delle iniziative generiche, coda e generazione dei report, Pensieri, GdP worker e dati persistenti. AFK ON/OFF resta un controllo interno del runtime e non viene esposto a Isola.
- Nessun nuovo archivio o schema SQLite: riutilizzati `Memoria.messaggi()` e `ArchivioGiardino.elenca_attivita_isola()`.
- Verifiche statiche e refetch finale: da completare. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.
- Commit sorgenti: shell `913750995e5753a36593dc4b3f9eb0da3a2da271`; Pianificatore `ca5e72c9b7c5f0d17fa73bc4c8e8975f69a64076`.


## Passaggio 195 — autonomia degli strumenti MemoryVision nella Chat (28-12-2026)

- `isola_customtkinter.pyw` **1.8.74**: le descrizioni di `check_visual_memories`, `list_memory_images`, `count_memory_images`, `identify_image`, `visual_search` e `search_and_save_image` chiariscono che Isola può consultarli, osservare direttamente i pixel e cercare/conservare immagini anche per curiosità propria, senza una richiesta preventiva di Emi. Gli schemi, i parametri e gli handler non cambiano.
- `03_owui_prompt_strumenti_e_percezione.txt` **1.3.0**: allineate le istruzioni alla possibilità di iniziativa visiva autonoma; distinte le note testuali dall'osservazione diretta dei pixel; chiarito che soltanto `visual_search(mode="memoria")` conserva permanentemente i risultati web e che le immagini locali vengono soltanto osservate. La firma di `save_visual_note` ora include `impressione`.
- Nessuna modifica al ciclo di tool calling, al Motore Cognitivo, ai Pensieri, alle intuizioni o ai dati MemoryVision. Il collegamento tra curiosità nate nei Pensieri e Chat resta esplicitamente fuori da questo passaggio.
- Il prompt modificato è quello presente nella root del repository. Il runtime carica i `.txt` da `uploads/prompts/`: la presenza e l'allineamento di una copia locale attiva non sono verificabili da GitHub e restano da controllare sul PC.
- Verifiche statiche: 17/17 controlli mirati superati; refetch finale dei quattro file e conferma del branch `main`. Il confronto con il Passaggio 194 mostra soltanto i due sorgenti e i due documenti aggiornati. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.
- Commit sorgenti: shell `b74429279549165e77077f53dcbbb70e9f5a4566`; prompt `619dba8dbe381d1c53e0ea73f9a7e6140992726e` (include la rifinitura del prompt).


## Passaggio 194 — libertà di sviluppo del pensiero e dei desideri (28-12-2026)

- `isola_cognitive_engine.py` **0.9.71**: `_DIRECTIVE_CONTRACT` non impone più di evitare temi già esplorati, cambiare argomento, formulare un solo nucleo o fermarsi dopo la prima intuizione. Isola può riprendere, approfondire, intrecciare, ripetere, divagare e sviluppare un pensiero secondo la propria direzione e ampiezza.
- `isola_controllore.py` **1.8.26**: rimossa dalla sintesi ausiliaria dei desideri la regola di massimo 30 parole; `SINTESI_MAX_TOKEN` passa da 80 a 256 per ridurre i troncamenti. La sintesi resta un indice compatto e non sostituisce il pensiero originale, che non viene riscritto.
- Nessuna modifica ai prompt DNA, ai contenuti originali dei pensieri, alle tracce storiche, alle intuizioni, ai vincoli di consenso o alla separazione fra pensiero e azione.
- Verifiche statiche: 12/12 superate; refetch finale dei quattro file e conferma di `main`. Il confronto con il Passaggio 193 mostra soltanto quattro file modificati: Motore Cognitivo, Controllore e i due documenti. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

- Snapshot codice: commit `49f8019475143eca3fb9ef2310f90146c4307521`; blob Motore Cognitivo `9b89c857cd2a7acccde3d3f26bcf7d8de68c0e23`.

## Passaggio 193 — libertà del pensiero autonomo (28-12-2026)

- `isola_cognitive_engine.py` **0.9.70**: eliminata la modalità flash forzata ogni tre pensieri. Isola usa la modalità normale quando non sta lavorando su una traccia interiore aperta e quella profonda quando la traccia è presente. Rimossi il prompt flash che imponeva una sola frase sensoriale, l'esclusione di analisi/collegamenti/direzione futura e il budget fisso di 120 token.
- Eliminato il freno che scartava un pensiero se troppo simile a uno degli ultimi venti. Ripetizioni e ritorni su un tema vengono conservati come pensieri distinti; resta la retention storica già configurata a 100 record.
- Se Gemma riconosce esplicitamente `has_desire=true` ma non fornisce la sintesi, il motore usa il pensiero originale come traccia del desiderio, senza parafrasi o contenuto inventato.
- Il prompt ordinario invita Isola a seguire liberamente ciò che sente, desidera, ricorda, immagina, teme o la incuriosisce, senza imporre argomento, forma, lunghezza o direzione.
- Nessun filtro tematico o lista di contenuti vietati aggiunta. Restano invariati i controlli di annullamento, la separazione fra pensiero e azione, lo stato corporeo e i limiti operativi.
- Controlli statici: 11/11 superati; refetch GitHub dei file coinvolti e conferma del branch `main`. Non eseguiti `py_compile`, test automatici, UI o runtime Windows/LM Studio.

- Snapshot codice: commit `3ac17d56b9bb4c62045bcacc8051be4f470715dc`; blob Motore Cognitivo da verificare dopo refetch.

## Passaggio 192 — continuità libera dei desideri (28-12-2026)

- `isola_cognitive_engine.py` **0.9.69**: il recupero delle tracce interiori considera sia `INTUIZIONE` sia `DESIDERIO`, mantenendo cooldown, stato ARCHIVED/EXPLORED e selezione già esistenti. I desideri disponibili possono quindi tornare nel contesto dei pensieri autonomi.
- La persistenza dei desideri non applica più il filtro di significatività progettato per le intuizioni: anche un desiderio breve e diretto può essere conservato se Gemma lo riconosce e produce un testo non vuoto.
- Rimossi dal validatore e dal prompt del desiderio i vincoli artificiali di 18–30 parole. La formulazione resta in prima persona e fedele al pensiero, senza lunghezza minima o massima imposta dal codice.
- Nessuna modifica al testo originale dei pensieri, alle intuizioni, ai desideri storici, alle azioni fisiche o ai controlli di coerenza operativa.
- Verifiche statiche: da completare con refetch GitHub dei tre file e controlli mirati. Non eseguiti `py_compile`, test automatici o runtime Windows/LM Studio.

- Snapshot codice: commit `5105fdaecc146807cd0317fa6356ccb65e7b21cf`; blob Motore Cognitivo `ed116cd8daf6e49d59d1cd1ae1a4b97da572958b`.

## Passaggio 190 — note aperte, lettura esterna e risposte troncate (27-12-2026)

- `isola_cognitive_engine.py` **0.9.67**: `_note_emi_aperte_per_rilettura()` richiede sia `decisione == "discuti_con_emi"` sia `stato == "DISCUTI_CON_EMI"`. Le note con confronto già completato non vengono più riproposte come aperte; le note accolte o sospese restano escluse.
- `valuta_manoscritto_racconto()`: la prima lettura riceve soltanto il titolo, il manoscritto integrale e le osservazioni aperte. Non riceve ID, progressivi, titoli o estratti della scaletta. Se propone una revisione mirata, Gemma deve citare un passaggio esatto di almeno 30 caratteri; Python lo associa a un solo blocco verificato usando gli offset e l'impronta già registrati. Se la citazione non è esatta o non identifica un solo blocco, la revisione ripiega su quella integrale.
- `valuta_manoscritto_racconto()`, `valuta_revisione_manoscritto()` e `valuta_validazione_finale_racconto()`: riconoscono esplicitamente `finish_reason == "length"` e ripetono la richiesta una sola volta, esclusivamente in quel caso. I budget di risposta passano rispettivamente da 600 a 1000, da 700 a 1100 e da 1200 a 1800 token nel tentativo aggiuntivo. Se anche il secondo tentativo è troncato, l'operazione viene sospesa senza applicare o certificare una risposta parziale. Un JSON non valido senza segnale di troncamento non genera retry.
- Il trasporto `isola_llm.py` **0.2.2** già restituisce `finish_reason` nelle risposte non-streaming; non è stato modificato.
- Nessuna modifica a `isola_giardino.py`, ai manoscritti, ai dati persistenti, al gate di validazione o ai flussi AFK.
- Controlli statici dopo refetch: verifica dei due campi della nota, esclusione dei titoli e degli estratti della scaletta, conservazione degli ID/progressivi, posizionamento dei riferimenti dopo il manoscritto, retry limitato alle tre valutazioni, rispetto del cancel check a ogni tentativo, versioni e documentazione.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento reale di Gemma4 e l'effettiva frequenza di `finish_reason=length` restano da osservare nei log.
- Snapshot codice: commit `32681c02cb4b708d0717a4ed92c6101c3af585e4`; blob `isola_cognitive_engine.py` `30aab8a184351cf704b88ee73a26dfa835ed288b`.

## Passaggio 189 — lettura esterna e strumenti narrativi del GdP (27-12-2026)

- `isola_cognitive_engine.py` **0.9.65**: l'ideazione distingue tema e vicenda, personaggio e allegoria, orientamento concreto del lettore e forma narrativa scelta. La concretezza non viene equiparata al realismo e non sono imposti dialoghi o una struttura classica.
- `scrivi_passaggio_racconto()`: il prompt invita a scegliere liberamente sequenze narrative, descrittive, dialogiche, riflessive o miste; ogni passaggio dovrebbe aggiungere un evento, un'informazione, una scelta, una conseguenza o un cambiamento, evitando la ripetizione metaforica.
- Aggiunto `_note_emi_aperte_per_rilettura()`: espone soltanto le note con decisione `discuti_con_emi`, senza trasformarle in istruzioni. Le note accolte restano distinte e continuano a essere filtrate per la scrittura.
- `valuta_manoscritto_racconto()`: rimuove dossier di ideazione e diario dalla lettura critica; il manoscritto viene valutato dal punto di vista di una lettrice esterna. Le osservazioni aperte di Emi sono presentate solo dopo la lettura indipendente e restano non vincolanti.
- `valuta_revisione_manoscritto()`: il confronto fra versioni non riceve più ideazione e diario e include una verifica di comprensibilità per il lettore esterno, oltre alla risoluzione della critica originaria.
- `rifletti_sul_lavoro_racconto()`: riceve le osservazioni aperte di Emi come spunti facoltativi; resta invariato il vincolo che impone la revisione quando la rilettura ha rilevato criticità e il divieto di revisione dopo una valutazione locale valida.
- `valuta_validazione_finale_racconto()`: valuta il manoscritto integrale senza innesco, ideazione o diario; considera le osservazioni aperte solo dopo la lettura autonoma. Restano invariati schema JSON, sei controlli obbligatori, impronta SHA-256 e gate di completamento in `isola_giardino.py`.
- Nessuna modifica ai manoscritti, ai dati del GdP, alla persistenza, ai prompt di autonomia o ai flussi AFK.
- Snapshot codice: commit `b65063d0b13cb233b3d0181d6b3e7b5995a61410`; blob `isola_cognitive_engine.py` `e91d44597c526eb3337a7146e6be5cb9f0288a0e`.
- Refetch finale GitHub e 22 controlli statici testuali su prompt, contesti, helper delle note, vincoli autoriali, versioni, documentazione e file non modificati: 22/22 superati. Non eseguiti `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 188 — matching dei ritratti per caratteristiche distinte (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.70**: il resolver confronta ogni caratteristica del nome file una sola volta, usando la migliore corrispondenza esatta o morfologica. Più parole della descrizione che riconducono alla stessa radice non aumentano artificialmente punteggio o conteggio.
- Le immagini con più caratteristiche richiedono almeno due radici distinte riconosciute. Nel marker/tool, un'immagine mono-termine può essere selezionata con un solo riscontro; il fallback sulla risposta completa richiede sempre almeno due caratteristiche distinte.
- I dettagli rari non confermati non eliminano più automaticamente un candidato: applicano una penalità limitata al punteggio. La copertura è calcolata rispetto alle caratteristiche del candidato, non alle parole non corrispondenti della descrizione.
- La diagnostica distingue i riscontri grezzi, i candidati che hanno avuto riscontri e quelli esclusi perché non raggiungono il numero minimo di caratteristiche. Il punteggio registra separatamente corrispondenze, penalità e risultato netto.
- Corrette anche la regex numerica nei nomi file, la condizione residua di matching e il ritorno duplicato.
- Trasporto tool/marker, parser, prompt, matching esatto/morfologico, archivio immagini, cache e rotazione delle varianti restano invariati.
- Refetch finale GitHub: 16 controlli statici su 16 superati. Verificati versione e blob Qt, soglie per marker/tool e fallback, conteggio per radice, penalità morbida, copertura, diagnostica, regex numerica, rimozione della vecchia esclusione e assenza di modifiche a Conversazione e Shell.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.
- Snapshot codice: commit `86e78892fce30343e077bd30f85f7227fa55146b`; blob Qt `0a5e02010655b61a51aa59c99681e55c60999273`.

## Passaggio 187 — riconciliazione dei racconti completati con le attività condivise (27-12-2026)

- `isola_customtkinter.pyw` **1.8.73**: prima della decisione AFK, confronta l'obiettivo del residuo condiviso con i racconti effettivamente presenti nel Giardino, inclusi quelli archiviati. La riconciliazione richiede un titolo di almeno tre parole, corrispondenza esatta e contigua dopo la normalizzazione e un contesto esplicito di scrittura narrativa.
- Il residuo viene segnato come interrotto soltanto se il racconto corrispondente è `COMPLETATO` e non esiste un progetto omonimo ancora attivo. Il passaggio viene conservato nello storico tramite `segna_passaggio_attivita()`: non viene cancellata la chiave persistente, non viene modificato il racconto e non viene dichiarata una conclusione dell'attività condivisa priva di riscontro.
- Se il titolo non coincide in modo preciso, il Giardino non è disponibile o esiste un progetto omonimo ancora attivo, il residuo resta invariato. Il Pianificatore riceve il residuo aggiornato come contesto storico e può valutare il normale tempo libero, compresa l'iniziativa `crea_racconto`.
- Nessuna modifica al prompt del Pianificatore, al Motore Azioni o all'Archivio del Giardino; nessun nuovo worker, archivio o passaggio LLM.
- Verifiche statiche tramite refetch GitHub: versione, normalizzazione del titolo, requisito di corrispondenza contigua, filtro `COMPLETATO`, esclusione dei progetti omonimi attivi, uso di `segna_passaggio_attivita()` e passaggio del residuo riconciliato a `decidi_afk()`.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI o runtime Windows/LM Studio.
- Snapshot codice: commit `511ae007f6f371c4f5f84d3870c20f35c98f6c44`; blob `isola_customtkinter.pyw` `2796497c1c45e91025f0db4a2ee200da6c2e8ad0`.

## Passaggio 186 — semplificazione dell'istruzione per il tool ritratto (27-12-2026)

- `isola_conversazione.py` **0.5.65**: riduce l'istruzione avatar nel system prompt a una richiesta breve, allineata al probe indipendente che ha prodotto testo e tool call nella stessa generazione.
- `isola_customtkinter.pyw` **1.8.72**: semplifica la descrizione di `seleziona_ritratto` usando la stessa formulazione essenziale del probe. Schema JSON, parametro obbligatorio, handler no-op, insieme degli strumenti esposti, payload HTTP e ciclo di intercettazione restano invariati.
- Motivazione: il probe riuscito usava un'istruzione breve e un solo tool; il runtime aveva istruzioni più articolate e molti strumenti esposti contemporaneamente. Questo passaggio riduce soltanto la differenza testuale. Non dimostra né risolve necessariamente la competizione tra strumenti.
- Nessuna seconda generazione LLM, nessun `tool_choice` forzato, nessuna modifica al matching delle immagini o al parser.
- Verifiche statiche: versioni, testo delle due istruzioni, conservazione dello schema e del payload, intercettazione tool e inoltro Qt.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, Qt/UI o runtime Windows/LM Studio. Il comportamento reale resta da verificare nei log dopo il riavvio di Isola.
- Snapshot codice: commit `2ecac410509fe2971aa777e1c6f8fa375ac7347a`.

## Passaggio 185 — selezione del ritratto tramite tool terminale nella stessa generazione (27-12-2026)

- `isola_conversazione.py` **0.5.64**: introduce il nome riservato `seleziona_ritratto`. Quando la risposta LLM contiene questa tool call, Conversazione decodifica `descrizione` e la conserva come metadato del turno. Dopo l'eventuale ciclo di altri strumenti, la inoltra al parser avatar tramite un marker interno distinto (`ISOLA_AVATAR_TOOL`), senza inserirla nel testo visibile. La tool call viene rimossa dall'elenco delle richieste ordinarie: non viene eseguito un handler, non viene restituito un risultato tool a Gemma e la selezione non provoca una seconda generazione.
- La risposta testuale prodotta nella stessa generazione continua nel normale percorso di finalizzazione e persistenza. La descrizione del ritratto non viene inserita nel testo della risposta o in SQLite. Il vecchio marker testuale resta supportato come compatibilità e per i turni standalone `solo_isola`, che non espongono strumenti.
- `isola_customtkinter.pyw` **1.8.71**: registra `seleziona_ritratto` con il solo parametro obbligatorio `descrizione`; lo strumento viene esposto insieme agli strumenti chat già presenti. L'handler è un no-op di sicurezza perché il percorso normale lo intercetta prima dell'esecuzione.
- `isola_finestra_qt_modificato.py` **1.8.69**: il parser riconosce separatamente il metadato interno della tool call e il marker testuale legacy, mantiene il riconoscimento quando il prefisso è spezzato fra token e registra `origine_selezione=tool` nei log. La rimozione del marker interno è prevista anche nel fallback.
- Il prompt avatar, quando lo strumento è registrato, chiede a Gemma di comporre prima la risposta e accompagnarla con una sola chiamata strutturata nella stessa generazione. Il rinforzo testuale aggiunto al messaggio utente nel Passaggio 184 viene rimosso; il testo originale e la cronologia restano invariati.
- Refetch statico: verificati schema e parametro obbligatorio, registrazione prima della costruzione del payload, intercettazione prima dell'handoff e del ciclo generico, rimozione della tool call dal ciclo ordinario, inoltro descrizione al parser, conservazione del testo e persistenza separati, fallback marker legacy per `solo_isola`.
- Limite importante: il modello deve emettere una risposta testuale e la tool call nella stessa risposta assistant. Se produce solo la tool call senza contenuto, non viene avviata una seconda generazione per recuperare il testo; la risposta resta quindi non disponibile e il caso va osservato nei test. Non è stato eseguito un test reale con Gemma4/LM Studio.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, Qt/UI o runtime Windows/LM Studio.
- Snapshot codice: commit `db5ba608e24847c99af5beaf80e5306b3657683e`.
- Blob: `isola_conversazione.py` `3cd0b903b4ed16ba9e94c60ead44a7ed91f54254`; `isola_customtkinter.pyw` `df87fe2b2277422aee106302d64a8d1c270b4486`; `isola_finestra_qt_modificato.py` `00b8d67021e991a6f278d68c590c21e4f5b128e8`.

## Passaggio 184 — rinforzo del marker avatar nel messaggio utente (27-12-2026)

- `isola_conversazione.py` **0.5.63**: per i normali turni di chat, aggiunge al contenuto dell'ultimo messaggio utente già presente nella cronologia inviata a Gemma una breve istruzione tecnica che richiede un solo marker `[[ISOLA_AVATAR:...]]` come ultimo elemento della risposta, con 3-6 parole-chiave visive concrete.
- L'istruzione viene aggiunta soltanto alla copia del messaggio nel payload LLM. Il testo originale di Emi già salvato in SQLite non viene modificato; la cronologia persistente resta pulita. La guardia richiede che l'ultimo messaggio sia dell'utente e che il suo contenuto corrisponda esattamente al testo corrente.
- Restano invariati istruzione nel system prompt, prompt identitario, parser Qt, matching, fallback, archivio immagini, parametri generativi e numero di chiamate LLM. I turni standalone `solo_isola` non ricevono l'aggiunta al messaggio utente.
- Verifiche statiche testuali tramite refetch GitHub: versione 0.5.63, guardia sul ruolo e sul testo corrente, aggiunta limitata al payload, conservazione del testo originale, nessuna modifica al percorso standalone.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. È necessario riavviare completamente Isola e verificare nei log che `marker_ricevuto=True`.
- Snapshot codice: commit `c5e784edaa80a1392081b6fd0753e6b3a28fde04`. Blob `isola_conversazione.py` `c16da5e67a6dad4164f6d021ae236a9006df5c19`.

## Passaggio 183 — matching lessicale conservativo dei ritratti (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.68**: rimossi i confronti per prefisso e la similarità ortografica `SequenceMatcher`. Il resolver riconosce soltanto token esatti o forme che condividono la radice prodotta dallo stemming italiano già presente.
- Un candidato viene inoltre escluso se contiene un termine molto distintivo (peso di rarità almeno 5) che non è stato riconosciuto nella descrizione. Questo impedisce che un'immagine con un dettaglio specifico, come gli occhiali, venga scelta soltanto perché condivide altri tratti generici con la risposta.
- Non sono introdotti sinonimi, dizionari semantici, chiamate LLM o nuovi passaggi. Restano invariati ranking, pesi di rarità, soglia generale, rotazione delle varianti, marker e fallback su `base.jpg`. Se nessun candidato supera i controlli, viene usato il fallback.
- Verifiche statiche tramite refetch GitHub: versione 1.8.68, rimozione dell'import e dell'uso di `difflib`, assenza dei rami per prefisso/fuzzy, conservazione dei confronti esatto/morfologico, esclusione dei dettagli distintivi non riconosciuti, ranking e fallback. Prova mirata dello stemming: `occhi/occhiali` non corrispondono; `serena/sereno`, `assonnata/assonnato`, `mani/mano` e `mangiando/mangiare` condividono la radice prevista.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La resa va verificata con nuove risposte reali e relativi log.
- Snapshot codice: commit `ac35d6d12edebf3f25e748573cb8dbdc716e2d62`. Blob Qt `584ec2cfb8277b12d3817afc04869e13abd4f26f`.

## Passaggio 182 — istruzione del ritratto dopo l'assemblaggio completo del system prompt (27-12-2026)

- `isola_conversazione.py` **0.5.62**: `system_prompt()` restituisce il prompt senza aggiungere l'istruzione avatar. `rispondi()` la aggiunge dopo memoria autobiografica, posizione, contesto operativo e resoconto AFK, immediatamente prima di creare il messaggio system inviato a Gemma.
- L'istruzione del ritratto è quindi l'ultima istruzione del system message effettivamente assemblato. Non sono cambiati testo dell'istruzione, prompt di identità, memoria, contesti, strumenti, parametri generativi, marker, matching, fallback o numero di chiamate LLM.
- Verifiche statiche testuali tramite refetch GitHub: controllati rimozione dell'istruzione dal ritorno di `system_prompt()`, aggiunta unica dopo tutti i blocchi contestuali e prima della creazione del messaggio system, versione e aggiornamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve riavviare completamente Isola e verificare nei log se il marker viene ora ricevuto.
- Snapshot codice: commit `98f1bf0559885ea784caed3550b5dc1729d60ab1`. Blob `isola_conversazione.py` `0da57e812f4c4ef37e5377b8ae50489dc4fcc68f`.

## Passaggio 181 — diagnostica della presenza e dell'esito del marker avatar (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.66**: il parser registra in memoria di turno se il marker è stato effettivamente ricevuto, la sua lunghezza e il numero di parole, e il nome del file selezionato dal marker. Non registra il testo della descrizione.
- Alla finalizzazione viene scritto un riepilogo distinto: marker ricevuto o assente, selezione originaria del marker, eventuale fallback, motivo (`marker_assente`, `marker_senza_candidato_specifico` oppure `non_richiesto`), risultato del fallback e ritratto finale. I log non contengono il testo della risposta o la descrizione privata.
- Nessuna modifica a prompt, generazione, matching, ranking, immagini, layout, persistenza o numero di chiamate LLM. La diagnostica permette di distinguere l'omissione del marker da un marker presente che non trova un candidato specifico.
- Verifiche statiche testuali tramite refetch GitHub: controllati inizializzazione e reset dello stato per turno, acquisizione del marker, conteggi, distinzione delle cause di fallback, riepilogo finale e assenza di testo privato nei log.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve riavviare completamente Isola per caricare il nuovo modulo e acquisire log reali.
- Snapshot codice: commit `7b0198ec4517245a1e9f052aae9186ded9be0bce`. Blob Qt `e0a914de4180c350a139b82895bb4eb21135256a`.

## Passaggio 180 — diagnostica token e fine generazione della chat (27-12-2026)

- `isola_conversazione.py` **0.5.61**: la richiesta chat streaming include `stream_options.include_usage=true`, chiedendo a LM Studio i conteggi effettivi dei token.
- `isola_llm.py` **0.2.2**: il parser acquisisce `usage` anche dal chunk SSE finale con `choices=[]`, conserva `finish_reason` e restituisce entrambi nel risultato. Il log della chat registra durata, `finish_reason`, `prompt_tokens`, `completion_tokens` e `total_tokens`. Se il server non restituisce usage, i conteggi sono indicati come non disponibili, senza stime locali.
- Ogni generazione streaming di un turno viene registrata separatamente: anche i passaggi intermedi con tool call sono distinguibili dalla risposta testuale finale. `finish_reason=length` permette di riconoscere il raggiungimento del limite; `stop` indica una conclusione normale.
- Non sono stati modificati `MAX_TOKENS` (1024), temperatura, prompt, testo generato, ciclo degli strumenti o comportamento della UI. La diagnostica non registra contenuti della conversazione.
- Verifiche statiche testuali tramite refetch GitHub: controllati versioni, opzione `include_usage`, acquisizione del chunk finale senza choices, conservazione di `finish_reason`, propagazione di `usage`, campi del log e assenza di modifiche ai parametri generativi.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La presenza dei conteggi va confermata sul PC: se la build locale non li restituisce, il log mostrerà `non_disponibile`.
- Snapshot codice: commit `069d5014677a387ad9f94964498d2492b6f5c4db`. Blob `isola_conversazione.py` `ebdffd4528019030a7ee0b45b856a588aec0f105`; `isola_llm.py` `5acf32fb1383027cdcc0ccd769c9d83f02a33f88`.

## Passaggio 179 — diagnostica della selezione dei ritratti (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.65**: il resolver riceve un'origine esplicita per distinguere `marker` da `fallback_risposta`. I log riportano origine, caratteri e parole dell'input, numero di termini utili e riconosciuti, parole canoniche effettivamente abbinate nei nomi dell'archivio, immagine scelta, conteggi, punteggio e copertura pesata.
- Nei casi senza termini, senza corrispondenze o con riscontro insufficiente, il log espone l'esito e il fallback applicato. Non viene registrato il testo della risposta né la descrizione originale di Gemma. Le parole riportate sono esclusivamente termini dei nomi dei file immagine effettivamente riconosciuti.
- Il log precedente chiamava `corrispondenze` il conteggio corretto, ma usava la variabile locale `copertura`; ora il nome resta confinato al conteggio e la copertura è etichettata esplicitamente `copertura_pesata`.
- La diagnostica non modifica il prompt, il marker, il matching, il ranking, la visualizzazione o il numero di chiamate LLM.
- Verifiche statiche testuali tramite refetch GitHub: controllati origine nei due punti di chiamata, conteggi input, termini riconosciuti dal candidato effettivamente scelto, logging dei fallback, assenza del testo privato nei messaggi diagnostici e coerenza delle tuple dopo l'aggiunta dei termini riconosciuti.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve una prova locale per acquisire log distinti di marker e fallback.
- Snapshot codice: commit `a5db5ef181337abbe316ce9b5e5f4815d373b95c`. Blob Qt `c0c4c11d09d560325aad14ae6015c1e532731254`.


**Branch:** `main`
**Snapshot codice aggiornato:** `46945f3511e3065446211a848fd1ee319967ba8d` (Passaggio 178).
**Ultimo passaggio codice:** Passaggio 178, ritratto definitivo senza flash del fallback.

## Passaggio 178 — ritratto definitivo senza flash del fallback (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.64**: durante lo streaming il testo continua a comparire al primo batch, ma la colonna del volto viene riservata con una QLabel vuota finché Gemma non ha prodotto il marker. Non viene più mostrato provvisoriamente `base.jpg`.
- Quando arriva il marker, il ritratto selezionato viene caricato nello spazio già riservato. Se il marker manca o il fallback dal testo completo non trova una variante specifica, la finalizzazione carica comunque il ritratto selezionato o `base.jpg` nello slot ancora vuoto.
- Il layout mantiene fin dall'inizio la stessa dimensione della colonna avatar. Non cambia lo streaming del testo, il matching, il prompt, il marker, il numero di chiamate LLM o la persistenza della conversazione.
- Verifiche statiche testuali tramite refetch GitHub: controllati versione, riserva dello slot senza pixmap iniziale, aggiornamento al marker, completamento del fallback a fine risposta, conservazione del layout e assenza di modifiche al flusso testuale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La resa va confermata nell'app locale, verificando sia il marker presente sia il fallback quando manca.
- Snapshot codice: commit `46945f3511e3065446211a848fd1ee319967ba8d`. Blob Qt `9fa971c9ec11a5bf539935b3c9e249094dd5be02`.

## Passaggio 177 — matching distintivo e rotazione stabile dei ritratti (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.63**: il resolver calcola la frequenza di ogni termine nell'archivio locale e assegna maggior peso alle caratteristiche rare e discriminanti. Il punteggio somma i termini riconosciuti, considerando anche la qualità del riscontro; conserva copertura, corrispondenze forti ed esatte per ordinare i candidati.
- Un singolo riscontro fuzzy debole non basta: viene richiesto almeno un riscontro forte (esatto o morfologico) oppure due caratteristiche riconosciute, oltre alla soglia minima del punteggio. Il fallback `base.jpg` resta disponibile quando non emergono riscontri sufficienti.
- La rotazione delle varianti a pari merito non usa più la descrizione testuale di Gemma come chiave. Usa i termini condivisi dai nomi delle immagini in parità, oppure la firma stabile dei nomi file quando non esistono termini comuni. Varianti come `assonnato1.jpg`–`assonnato16.jpg` condividono così una chiave indipendente dalla formulazione del marker.
- Restano invariati il prompt libero di Gemma, il numero di chiamate LLM, il marker, il fallback dal testo completo della risposta, la compatibilità dei nomi file legacy, le estensioni JPG/JPEG/PNG e la visualizzazione Qt.
- Verifiche statiche testuali tramite refetch GitHub: controllati pesi basati sulla frequenza effettiva dei nomi file, accumulo multi-caratteristica, copertura, soglia per i riscontri deboli, firma stabile delle parità, rotazione delle varianti, fallback e compatibilità dei percorsi.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La selezione va confermata con Gemma4 e l'archivio immagini effettivo.
- Snapshot codice: commit `3d3610b9e5bcd2600f8d362eff0c72f1bd702ad4`. Blob Qt `af490a80e67937d6772b7064438da74e8cd9b928`.

## Passaggio 176 — normalizzazione del testo di riserva per il ritratto (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.62**: prima di passare al resolver il testo completo della risposta quando il marker manca o conduce a `base.jpg`, il testo viene appiattito con `" ".join(testo_ritratto.replace("]]", " ").split())`. Il fallback non viene più respinto dalla guardia del resolver a causa di newline, carriage return o delimitatori residui.
- La modifica è limitata al testo di riserva in `_su_chat()`; non altera il testo mostrato o salvato nella conversazione, il marker primario, il matching dei nomi né la validazione del ramo legacy dei nomi file.
- Controlli statici testuali tramite refetch GitHub: verificati punto d'inserimento dopo la rimozione del marker, normalizzazione di newline/spazi e `]]`, chiamata al resolver sul testo normalizzato, versione 1.8.62 e allineamento dei documenti. Non eseguiti `py_compile`, `ast.parse`, test automatici, Qt/UI o runtime Windows/LM Studio.
- Snapshot codice: commit `927bc2cd231e25098cbb63dcce53bf7456d41804`. Blob Qt `8188c768430016f5b0fb60628f00fe48067d23ee`.
- Verifica funzionale suggerita: ripetere una risposta multi-paragrafo senza marker utile e controllare che il fallback selezioni un ritratto specifico invece di fermarsi a `base.jpg`.



## Passaggio 175 — descrizione compatta e matching più robusto dei ritratti (27-12-2026)

- `isola_conversazione.py` **0.5.60**: Gemma4 completa prima la risposta e poi produce 3-6 parole-chiave visive concrete, separate da spazi, preferendo forme base al singolare. Non riceve nomi file, inventari o vocabolari prefissati; resta una sola chiamata LLM. La pulizia del marker tecnico accetta descrizioni fino a 240 caratteri.
- `isola_finestra_qt_modificato.py` **1.8.61**: il resolver non rifiuta più descrizioni soltanto perché superano 128 caratteri o contengono slash. I controlli di sicurezza sul percorso restano applicati al ramo legacy che accetta un nome file diretto. Lo stemming riconosce anche `-emente` e le desinenze vocaliche singole con radice residua di almeno tre caratteri; il confronto usa inoltre un prefisso comune soltanto se lungo almeno cinque caratteri e pari ad almeno metà della parola più lunga, con peso inferiore alle corrispondenze esatte e morfologiche.
- La selezione di riserva introdotta nel Passaggio 174, basata sul testo completo della risposta quando il marker manca o conduce a `base.jpg`, resta invariata.
- Controlli statici testuali tramite refetch GitHub: verificati prompt 3-6 parole, pulizia marker a 240 caratteri, rimozione dei rifiuti impropri su slash/lunghezza, mantenimento della validazione del nome file legacy, suffisso `-emente`, radici vocaliche, prefisso comune limitato e conservazione del fallback dalla risposta completa. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve una prova locale con Gemma4 e l'archivio immagini.
- Snapshot codice: commit `549693684f8978543eb5b4c2030b93f34c93a561`. `isola_conversazione.py` **0.5.60**, blob `c6dad2c5b1b2d6edf733b2efdedeb8b07b528727`; `isola_finestra_qt_modificato.py` **1.8.61**, blob `7cbab5c35a21686a09e1e97c6afadcfd7d6f8854`.



## Passaggio 174 — selezione di riserva del ritratto dalla risposta completa (27-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.60**: il marker descrittivo di Gemma4 resta la prima scelta. Se manca oppure conduce al fallback `base.jpg`, Qt confronta anche il testo effettivo della risposta con i nomi delle immagini locali, senza richiedere un'altra chiamata LLM o mostrare inventari a Gemma.
- Se il blob è già stato creato durante lo streaming, il ritratto scelto dal testo completo aggiorna anche l'immagine già visibile. Il marker tecnico viene escluso dal testo usato per il fallback.
- Verifiche statiche tramite refetch GitHub: controllati versione, fallback in assenza di marker, fallback quando il marker risolve su base, uso del testo completo, rimozione del marker dal testo analizzato e aggiornamento del ritratto già renderizzato. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve una prova locale con Gemma4 e l'archivio immagini.
- Snapshot codice: commit `2faa38d9a6cebe9f7f8ebb775fb507dc8554dc3c`. `isola_finestra_qt_modificato.py` **1.8.60**, blob `156f911b5e3700793adfed0776cfa818a7b8ee25`; `isola_conversazione.py` **0.5.59**, invariato, blob `0cfb22fbf8d04814e9b31efba89a37d428cea7ff`.

## Passaggio 173 — matching locale dei ritratti (27-12-2026)

- `isola_conversazione.py` **0.5.59**: la descrizione finale richiesta a Gemma4 deve riportare dettagli visivi concreti effettivamente sostenuti dalla risposta e dal contesto, includendo quando pertinenti espressione, capelli/viso, accessori, oggetti, gesto, azione e postura. Non vengono comunicati nomi file, inventari o vocabolari prefissati; nessuna seconda chiamata LLM.
- `isola_finestra_qt_modificato.py` **1.8.59**: il resolver locale confronta tutti i termini utili della descrizione con i termini dei nomi immagine, normalizzando accenti, numeri di variante e flessioni italiane comuni. Le corrispondenze esatte e le radici morfologiche hanno priorità rispetto alla sola somiglianza ortografica; la scelta considera copertura e numero di corrispondenze, non soltanto il primo termine. Restano supportati JPG/JPEG/PNG, la cartella locale `uploads/volto`, i marker legacy con nome file completo e il fallback base.
- Il parser del marker riconosce anche la grafia non uniforme del prefisso senza esporre il marker nel blob. Il log tecnico registra soltanto nome file scelto, conteggi e fallback, senza riportare la descrizione testuale.
- Verifiche statiche tramite refetch GitHub: controllati prompt concreto, assenza di inventario, algoritmo di tokenizzazione/radici, confronto esatto/morfologico/fuzzy, ranking multi-termine, fallback, compatibilità marker e log senza testo descrittivo. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La prova end-to-end con l'archivio locale resta necessaria.
- Snapshot codice: commit `a049b647c180ab00fdbf0247c75b32045afb823a`. Conversazione **0.5.59**, blob `0cfb22fbf8d04814e9b31efba89a37d428cea7ff`; Qt **1.8.59**, blob `d662f06e122ceb13db88c0a65af532f26f4e250d`.

## Passaggio 172 — scelta del ritratto dopo la risposta completa (26-12-2026)

- `isola_conversazione.py` **0.5.58**: il prompt stabilisce che Gemma4 deve prima completare integralmente il testo destinato al blob e soltanto dopo rileggerlo, interpretarne tono e contenuto e ricavare liberamente i tratti visivi/non verbali più rappresentativi. Gli esempi (sorriso, dolcezza, occhi, sguardo, espressione, gesti e postura) sono esplicitamente indicativi, non categorie obbligatorie.
- Il marker `[[ISOLA_AVATAR:...]]` è richiesto come ultimo contenuto, dopo la risposta completa. Gemma non riceve inventari, nomi di file o vocabolari prefissati; non viene aggiunta una seconda chiamata LLM.
- La pulizia finale rimuove il marker e gli spazi terminali prima della persistenza, evitando residui nel testo della conversazione. Il parser Qt già riconosce marker emessi dopo il testo e aggiorna il ritratto del fumetto durante lo streaming; `isola_finestra_qt_modificato.py` resta **1.8.58**, invariato.
- Controlli statici tramite refetch GitHub: verificati versione e prompt aggiornati, sequenza risposta-prima/marker-dopo, esempi non vincolanti, assenza di inventario nel prompt, rimozione marker prima della memoria, `rstrip()` finale, compatibilità del parser Qt con marker dopo il testo e assenza di seconda chiamata LLM. **12/12 controlli** superati.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La conferma definitiva richiede una prova locale con Gemma4 e l'archivio reale delle immagini.
- Snapshot codice: commit `592b147bb6ff2394ece258c64cda89d6c88a183f`. Blob Conversazione `8474eba1506b184e5db54ed133e568122a042769`; Qt invariato `649bcce6af789fea4fb5f07acf8031c10dab77e0`.

## Passaggio 171 — descrizione libera e ricerca locale dei ritratti (26-12-2026)

- `isola_conversazione.py` **0.5.57**: il prompt non scansiona la cartella e non comunica a Gemma nomi, inventari o categorie di immagini. Chiede a Gemma di interpretare la risposta e il contesto, quindi produrre una breve descrizione visiva naturale, anche composta da più parole, nel marker tecnico. Il gesto, l'azione o la posa più caratterizzante viene indicata per prima.
- `isola_finestra_qt_modificato.py` **1.8.58**: il resolver riceve la descrizione libera e cerca esclusivamente nei file JPG, JPEG e PNG presenti direttamente in `uploads/volto`. Normalizza accenti e parole, ignora i numeri di variante e confronta i termini con una similarità ortografica approssimata e attribuisce più peso al primo termine, che descrive il gesto o l'azione principale. Non contiene un vocabolario di emozioni o una tabella di sinonimi.
- Il candidato con il punteggio lessicale migliore viene mostrato; le varianti a pari punteggio ruotano in ordine stabile. Se non emerge una corrispondenza sufficientemente forte, viene usato `base.jpg` (con fallback già previsto per JPEG/PNG). I marcatori legacy con nome file completo restano compatibili. Il marker continua a essere rimosso prima del salvataggio in memoria.
- La corrispondenza locale è lessicale e approssimata, non un modello semantico autonomo: tollera flessioni e grafie vicine, ma non conosce sinonimi. Gemma interpreta il contesto e formula la descrizione; Python la confronta con i nomi reali senza mostrarli a Gemma. Nessuna seconda chiamata LLM o nuovo worker.
- Controlli statici dopo refetch GitHub: **24/24 controlli superati**. Verificati assenza di inventario nel prompt, descrizione libera, limiti del marker, rimozione prima della memoria, ricerca confinata alla cartella, estensioni, normalizzazione Unicode, confronto approssimato, esclusione dei numeri, soglia minima, rotazione delle varianti, compatibilità legacy e fallback. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 e archivio reale.
- Snapshot codice: commit `6b6a3063fa2cee254a6a325a7a153cd972f4342c`. Blob Conversazione `f97fd8733b6e6f318ce4926b1916ac8a6c3718f5` (0.5.57); Qt `649bcce6af789fea4fb5f07acf8031c10dab77e0` (1.8.58).

## Passaggio 170 — scelta semantica diretta tra i ritratti disponibili (26-12-2026)

- `isola_conversazione.py` **0.5.55**: a ogni turno `_istruzione_ritratto()` legge l'inventario corrente dei file immagine presenti direttamente in `uploads/volto`, supportando JPG, JPEG e PNG. L'elenco viene inserito nel prompt come dati JSON aggiornati, non come vocabolario fisso o database. I nomi non validi per il marker vengono esclusi.
- Gemma4 riceve i nomi reali e sceglie direttamente il file semanticamente più coerente con la risposta completa, la richiesta di Emi e il contesto. Le istruzioni danno priorità a gesti, azioni e pose concrete quando presenti, senza trascurare espressioni, emozioni e aspetto fisico contestuale. Deve restituire il nome esatto con estensione.
- Il marker continua a essere rimosso prima del salvataggio in memoria. Il runtime Qt **1.8.56** resta invariato: verifica il nome e carica il file locale selezionato. Se non c'è un'immagine specifica coerente, Gemma sceglie il file `base` disponibile. Nessun dizionario, database, tabella di sinonimi, nuovo worker o seconda chiamata LLM.
- Audit statico mirato dopo refetch GitHub: **19/19 controlli superati**. Verificati scansione locale, formati, inventario dinamico, nomi sicuri, priorità semantica del gesto, selezione del nome esatto, fallback e compatibilità del resolver Qt. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 e immagini reali.
- Snapshot codice: commit `758c1e08d0230468cfe4f5878602eef749baa067`. Blob Conversazione `19f0afead2e19d3a2bc281966c714dc7fec0ee42`; Qt `3461eb5fa238fa039f8cb3d8e3c31ead6b4bc6a5` (1.8.56, invariato).

## Passaggio 169 — scelta libera del concetto visivo (26-12-2026)

- `isola_conversazione.py` **0.5.54**: il prompt non presenta più un vocabolario di etichette o un elenco di emozioni. Chiede a Gemma di interpretare liberamente il messaggio e scegliere il concetto visivo più preciso, includendo gesti concreti, espressioni, pose e anche gesti insoliti. Il marcatore contiene una parola italiana libera e specifica, non un nome file né una voce scelta da un insieme predefinito. Esempi di gesti nel prompt chiariscono che la scelta non è limitata alle emozioni.
- Il runtime Qt **1.8.56** resta invariato: cerca localmente la parola scelta tra i nomi delle immagini JPG/JPEG/PNG, confrontando la radice e ignorando le cifre finali. Per esempio, il concetto `pernacchia` trova `pernacchia.jpg`; se non esiste una corrispondenza, viene usato `base.jpg` (poi gli eventuali fallback JPEG/PNG).
- Nessun elenco di file nel prompt e nessun secondo passaggio LLM. La scelta resta aperta, ma la corrispondenza automatica richiede che la parola descrittiva scelta da Gemma coincida con la radice significativa del nome del file.
- Verifiche statiche testuali dopo refetch GitHub: **14 controlli su 14 superati**. Controllati versione, assenza di vocabolari chiusi, istruzione per gesti specifici, formato del marcatore, separatori del prompt e coerenza con il resolver Qt invariato. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
- Commit codice: `cfd6c6fb8f851e1f278eeaa8f4037c7a8ed2e52e`. Blob `isola_conversazione.py`: `73cf64d82552bdd3b44c53414e25ec60e04739f8`. `isola_finestra_qt_modificato.py` resta **1.8.56**, invariato.

## Passaggio 168 — scelta semantica e risoluzione locale dei ritratti (26-12-2026)

- `isola_conversazione.py` **0.5.53**: `_istruzione_ritratto()` non scansiona più la cartella e non inserisce elenchi nel system prompt. Chiede a Gemma una breve etichetta semantica italiana, senza estensione o numeri, nel marcatore `[[ISOLA_AVATAR:etichetta]]`. La pulizia della risposta rimuove tutte le occorrenze del marcatore, non soltanto la prima.
- `isola_finestra_qt_modificato.py` **1.8.56**: `_percorso_avatar_locale()` risolve l'etichetta scansionando localmente `uploads/volto`, accettando `.jpg`, `.jpeg` e `.png`. Confronta l'etichetta con la radice alfabetica del nome, ignorando le cifre finali. Una sola corrispondenza viene usata direttamente; più varianti vengono ruotate in ordine stabile, evitando la stessa variante consecutiva per la medesima etichetta. Se non c'è corrispondenza, preferisce `base.jpg`, poi `base.jpeg` e `base.png`.
- I marcatori legacy contenenti un nome file completo restano compatibili, ma il nuovo prompt non comunica a Gemma nomi o inventario delle immagini. Non viene introdotta una seconda chiamata LLM.
- La coda delle risposte animate conserva insieme testo e ritratto selezionato, così il reset dello stato del turno non altera le risposte in attesa. Lo stato viene riportato a `base.jpg` dopo la creazione del blob, sia nel percorso streaming sia nei percorsi animato e non animato. Layout, posizione a sinistra e dimensione 200 × 200 px non sono stati modificati.
- Verifiche statiche testuali dopo refetch GitHub: **19 controlli su 19 superati**. Controllati prompt senza scansione/elenco, formato del marcatore semantico, pulizia globale, risoluzione confinata alla cartella, supporto dei tre formati, corrispondenza delle radici con cifre finali, rotazione delle varianti, fallback, compatibilità legacy, conservazione del ritratto nella coda e reset per turno. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 locale e immagini reali.
- Commit codice: `25e5921b13eca595955361bfb051f0bb51f5ff4c`. Blob: `isola_conversazione.py` `1d1ba97abbedae60a0f7c2cd631d90e821832a18`; `isola_finestra_qt_modificato.py` `3461eb5fa238fa039f8cb3d8e3c31ead6b4bc6a5`.


## Passaggio 167 — iniziative fisiche di Isola durante la chat (26-12-2026)

- `isola_customtkinter.pyw` **1.8.70**: la descrizione di `richiedi_azione` distingue le richieste/conclusioni dichiarate da Emi dalle iniziative fisiche concrete e immediate scelte da Isola durante la conversazione. La tool call dichiara `origine="isola"`, `immediata=true` e una `descrizione` dell'intenzione; non esegue azioni.
- `isola_conversazione.py` **0.5.52**: l'handoff conserva gli argomenti della tool call nel risultato restituito al Controllore, oltre all'indicatore di validità JSON. Nessun handler operativo viene eseguito dalla Conversazione.
- `isola_pianificatore.py` **0.19.7**: aggiunge l'origine `iniziativa_chat`, distinta sia dalla richiesta di Emi sia dall'iniziativa libera AFK. Il Pianificatore valuta fattibilità, posizione, presenza e Statuto dell'intenzione già scelta da Isola; non inventa un'attività alternativa. Se l'intenzione non è concreta o fattibile, restituisce nessuna azione.
- `isola_controllore.py` **1.8.25**: instrada al Pianificatore la descrizione dell'intenzione di Isola con origine `iniziativa_chat`. Richiede una descrizione non vuota e `immediata=true`; dati incompleti non avviano movimenti. Se il piano viene accettato, il motore registra l'episodio con `requester="isola"`; la chat finale continua a rispondere al messaggio originale di Emi. Le iniziative di Isola non possono concludere automaticamente un'attività condivisa di Emi. Se il Planner non avvia il gesto, la risposta finale non deve dichiararlo compiuto.
- Il motore delle azioni e la persistenza della posizione non sono stati modificati: `_aggiorna_stanza()` ignora i passi diversi da `intent="muovi"` e aggiorna la stanza soltanto al completamento del passo strutturato. Il log dell'handoff riporta ora `origine=Emi` oppure `origine=iniziativa_chat` per facilitare la prova runtime.
- Verifiche statiche testuali dopo refetch GitHub: **19 controlli su 19 superati**. Controllati versioni e blob, provenienza della tool call, inoltro degli argomenti, validazione dell'immediatezza, ramo `iniziativa_chat`, origine passata al Planner, requester Isola, esclusione della chiusura automatica dell'attività condivisa, blocco delle dichiarazioni di movimento non avviato e permanenza della regola del motore che aggiorna la stanza soltanto per `intent="muovi"`. Non eseguiti `py_compile`, `ast.parse`, test automatici, audit Gemini, test UI/Qt o runtime Windows/LM Studio. Serve prova end-to-end con Gemma4 locale.
- Commit codice: `bd59a3ecbb3319a6729a58a3e407bc0daa81aa64`. Blob: `isola_customtkinter.pyw` `f7a094b723c1724d267a2695c1bc19b4171efa9e`; `isola_conversazione.py` `2777ffaeebc033e3866a52b9fd6e28d14aeb51d4`; `isola_pianificatore.py` `24ea3513a47675d7506375f0481b8356435b5c41`; `isola_controllore.py` `a10e1f81745b2d4c0773f71bcd18b99de3cf5238`.

## Passaggio 166 — riconoscimento tollerante del marcatore (26-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.55**: il parser non decide più immediatamente `base.jpg` quando il primo token non è il marcatore. Cerca `[[ISOLA_AVATAR:...]]` anche dopo un frammento iniziale di testo e conserva la coda fra token per riconoscere il marcatore spezzato. Quando lo trova, lo rimuove dal flusso visibile e aggiorna il ritratto del fumetto anche se è già stato creato.
- `isola_conversazione.py` **0.5.51**: l'istruzione di selezione del ritratto viene aggiunta in fondo al system prompt, dopo i contesti corporei e di presenza. La pulizia rimuove il marcatore anche se Gemma lo colloca dopo un breve testo iniziale.
- Nessuna seconda chiamata LLM; `base.jpg` resta il fallback per nomi non validi o non disponibili.
- Controlli statici testuali dopo refetch: ricerca del marcatore anche dopo testo iniziale, gestione del marcatore spezzato fra token, aggiornamento del ritratto già mostrato, rimozione del marcatore dal testo finale e posizione dell'istruzione in fondo al system prompt. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
**Ultimo aggiornamento prompt:** commit `a1ca0d91544401e4b4569f8bdfced207f9754436`.

## Identità visiva di Isola (26-12-2026)

- Volto canonico scelto: `volto/ab38f8fc-1a00-48c3-bd29-e6c17420ee02.png`.
- L'archivio operativo delle immagini è locale: `F:\\OPEN WebUI\\data\\uploads\\volto\\`. Il ritratto di fallback è `base.jpg`, JPG quadrato da 200 × 200 px. Gli asset locali non vengono caricati nel repository.
- Il runtime legge le immagini dalla cartella `volto` sotto `uploads_dir`; Gemma seleziona a ogni turno fra i file disponibili.

## Passaggio 165 — selezione aperta dei ritratti dal nome file (26-12-2026)

- `isola_conversazione.py` **0.5.50**: a ogni turno elenca tutti i file regolari con estensione `.jpg` presenti direttamente in `uploads/volto`, ordinando `base.jpg` per primo quando disponibile. Non legge descrizioni, sidecar o metadati. Il prompt chiarisce che il nome del file esprime il gesto, l'espressione o l'emozione dell'immagine e chiede a Gemma di scegliere autonomamente in base al contesto della chat. La scelta resta nel marcatore iniziale della stessa risposta; non viene aggiunta una seconda chiamata LLM.
- `isola_finestra_qt_modificato.py` **1.8.54**: il parser accetta qualsiasi nome con estensione `.jpg` soltanto se il file esiste direttamente nella cartella locale `volto`. La verifica rifiuta percorsi e nomi esterni alla cartella. L'immagine selezionata viene mostrata nel blob; un nome assente o non valido ricade su `base.jpg`. Se manca anche il fallback, la chat continua senza ritratto.
- Nuove immagini come `felice1.jpg`, `triste1.jpg` o `pernacchia.jpg` diventano selezionabili aggiungendole alla cartella, senza modifiche al codice, descrizioni aggiuntive o convenzioni sui nomi.
- Il marcatore continua a essere rimosso prima del salvataggio nella memoria e non viene mostrato nella chat.
- Controlli statici testuali dopo refetch: elenco di tutti i `.jpg`, assenza di lettura di file descrittivi, istruzione semantica basata sul nome, validazione del file locale nel parser, fallback e conservazione della stessa generazione. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
- Commit codice: `f2b65af7979b5ae43253b874586d4ee75961e4ab`. Blob conversazione: `3f4cc296b81d3727bdf92a840b86bee73f3e8396`. Blob Qt: `fe2e7a1dc3b7c5869b42af677e436e91c483be64`.

## Passaggio 164 — selezione del ritratto nella stessa risposta (26-12-2026)

- `isola_conversazione.py` **0.5.49**: all'inizio del system prompt elenca i file locali che corrispondono a `base.jpg` e `baseN.jpg`. Se presente, legge anche la descrizione dal file `.txt` omonimo, limitata a 500 caratteri. Gemma riceve l'elenco aggiornato a ogni turno e deve emettere come primo contenuto `[[ISOLA_AVATAR:nomefile.jpg]]`, prima del testo della risposta. Il marcatore viene rimosso dal contenuto prima del salvataggio nella memoria.
- `isola_finestra_qt_modificato.py` **1.8.53**: intercetta il marcatore durante lo streaming, lo nasconde e usa il file selezionato nel ritratto del blob. Accetta solo nomi nel formato `base[numero].jpg`; se il file selezionato non esiste, usa `base.jpg`. I pixmap sono memorizzati in cache. Il reset di uno stream scartato azzera anche lo stato del selettore.
- Non viene effettuata una seconda chiamata a Gemma. Il fallback resta `base.jpg`; se anche questo manca, il messaggio viene mostrato senza ritratto. Per consentire una scelta semantica affidabile, ogni immagine aggiuntiva dovrebbe avere un file descrittivo omonimo, per esempio `base1.jpg` con `base1.txt`; senza descrizione Gemma conosce il nome ma non il contenuto visivo del file.
- Controlli statici dopo refetch: elenco dinamico limitato ai file ammessi, descrizioni opzionali, marcatore emesso nel prompt, parsing del marcatore nello stream, validazione del nome e fallback, rimozione del marcatore prima della memoria, cache immagini e reset. Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio.
- Commit codice: `c27b08af02eec7b082e45ed393192dd918da8e94`. Blob conversazione: `bf88971781cc1f4acc5ced1cb1ff207c20f7aab2`. Blob Qt: `37e3ad27bee527131aa6109845dbc647c2e96c47`.

## Passaggio 163 — ritratto base nei blob della chat (26-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.52**: ogni messaggio di Isola mostra a sinistra `uploads/volto/Base.png`, in un riquadro di 200 × 200 px. I messaggi di Emi restano senza immagine.
- Il caricamento usa `self.ctrl.cognizione.uploads_dir`, quindi il percorso effettivo è `F:\\OPEN WebUI\\data\\uploads\\volto\\Base.png` nell'installazione dell'utente. Il pixmap viene mantenuto in cache; se il file non è disponibile, la chat continua senza avatar.
- L'immagine viene aggiunta sia al fumetto creato a risposta completa sia al fumetto creato durante lo streaming. La larghezza massima del testo tiene conto dello spazio occupato dal ritratto. Il reset dello streaming elimina anche il widget immagine associato.
- L'asset iniziale resta locale e non viene aggiunto al repository. Il nome `Base.png` era quello previsto nell'implementazione iniziale; è stato corretto in `base.jpg` nel Passaggio 164.
- Verifiche statiche testuali dopo refetch: versione 1.8.52, percorso locale, dimensione 200 px, inserimento nei due percorsi chat, larghezza del fumetto e pulizia del widget in caso di reset. Tutti i controlli mirati presenti.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test Qt/UI o runtime Windows/LM Studio. La resa grafica e il caricamento effettivo di `Base.png` richiedono prova nell'installazione locale.
- Commit codice: `ba975370344bb5e90b1578fd49109e51db6f48ad`. Blob Qt: `6386a189c4818ebec74500a24fba8d01dbf7ae30`.

## Passaggio 162 — riconciliazione di posizioni, stato corporeo e attività condivise (26-12-2026)

- `isola_posizioni.py` **0.9.1**: le attività corporee nuove registrano nella matrice persistente `attivita_corporea` la stanza d'origine e il timestamp UTC. La riga testuale preesistente resta compatibile. La conclusione esplicita rimuove i metadati; un movimento che lascia la stanza d'origine marca l'attività come interrotta, senza dichiararla conclusa. Per le attività legacy prive di metadati viene usata la stanza immediatamente precedente al movimento.
- `isola_azioni.py` **0.12.8**: i passi `muovi` accettano `con_emi`; la posizione di Emi e `emi_room` vengono aggiornate soltanto quando il flag è esattamente `true`. Ogni residuo condiviso conserva la stanza in cui è stato registrato. Un movimento che lascia quella stanza lo marca come interrotto; un nuovo piano accettato per un'attività diversa applica la stessa distinzione. Il residuo resta nella matrice con stato, motivo e timestamp, ma non viene trattato come attività aperta. I vecchi residui con `passaggio` e senza stato vengono letti come interrotti.
- `isola_conversazione.py` **0.5.48**: `storia()` conserva il timestamp SQLite originale delle battute. Se Gemma produce nello stesso turno `richiedi_azione` e `aggiorna_interazione_corporea(stato="termina")`, la sola conclusione corporea esplicita viene eseguita prima dell'handoff; le altre tool call restano escluse.
- `isola_customtkinter.pyw` **1.8.69**: il contesto AFK riceve timestamp delle battute, stanza e timestamp dello stato corporeo, stato e ultimo passaggio dell'attività condivisa. I residui interrotti sono etichettati come contesto storico e non come attività da continuare. Una discordanza spaziale rilevata dopo la risposta AFK viene segnalata come interruzione, non come conclusione.
- `isola_controllore.py` **1.8.23**: una nuova attivazione AFK azzera la decisione autonoma precedente, già consegnata al report; la conclusione esplicita di un'attività condivisa viene valutata anche se esiste un episodio operativo distinto. Un residuo interrotto non riceve istruzioni di prosecuzione e non può essere concluso come se fosse ancora attivo.
- `isola_pianificatore.py` **0.19.6**: aggiunto `con_emi` allo schema e alle regole dei passi di movimento. Gli inviti espliciti al plurale, come «andiamo in camera», indicano uno spostamento condiviso; le richieste individuali non aggiornano la posizione di Emi. Lo stato corporeo ha priorità solo se coerente con stanza d'origine e battute successive. La conclusione esplicita resta distinta dall'interruzione per nuova attività.
- AFK OFF continua a bloccare soltanto nuove iniziative: non chiude automaticamente attività corporee o condivise. Una pausa non interrompe un'attività; un nuovo obiettivo accettato può marcarla come interrotta/superata.
- Verifiche svolte: refetch GitHub di tutti i sorgenti modificati e 12 controlli testuali mirati su metadati, timestamp, `con_emi`, aggiornamento di `emi_room`, residui legacy, handoff, reset AFK e conclusione durante episodio aperto. Tutti gli 11 controlli sono risultati presenti.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI/Qt o runtime Windows/LM Studio. Non è stato eseguito un nuovo audit Gemini post-implementazione. La verifica end-to-end sul PC resta necessaria.
- Snapshot codice: commit `7e9852442a1890f37ba46e99c9ca237246c07f1f`.

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_posizioni.py` | 0.9.1 | `842d6e3363ef9dc9e0614359826a3e14954fc8fa` |
| `isola_azioni.py` | 0.12.8 | `385e17ae0bb0cbe5cb933faa381977f53284e191` |
| `isola_conversazione.py` | 0.5.48 | `ccd5944d12313f72fd8fb37b18964fed12a46c80` |
| `isola_customtkinter.pyw` | 1.8.69 | `dcee0ce8003d33d06aff0144a1df860435eb954f` |
| `isola_controllore.py` | 1.8.23 | `d33fdeac8faee697721e789ac5c2dea17024835b` |
| `isola_pianificatore.py` | 0.19.6 | `2b861955df3d24a95e4678a481211c2157c1699f` |

## Passaggio 161 — invalidazione esplicita dei collegamenti della scaletta (26-12-2026)

- `isola_finestra_qt_modificato.py` **1.8.51**: in `_html_scaletta_giardino()`, i blocchi di sezione vengono considerati validi soltanto se `blocchi_sezione_invalidati` non è esattamente `True`, oltre ai controlli già presenti su impronta del manoscritto, struttura e hash dei singoli segmenti.
- Se il flag è `True`, i vecchi collegamenti non vengono riutilizzati anche quando le impronte coincidono; la UI mostra l'avviso di invalidazione e non espone link verso ancore obsolete.
- I valori `False`, `None` e la chiave assente mantengono il comportamento precedente.
- Verifica statica: controllo della condizione modificata, del ramo che svuota `_blocchi_scaletta_giardino`, dell'avviso e della generazione dei collegamenti. La proposta è stata sottoposta a verifica statica Gemini con esito PASS prima dell'implementazione.
- Non eseguiti test automatici, `py_compile`, `ast.parse`, test Qt/UI o runtime Windows. Il test mirato consigliato deve confrontare un blocco valido con flag `False`, poi lo stesso identico blocco con flag `True`, e infine `None)/chiave assente.
- Commit codice: `4b4adecdf79e4002fd99025eaf5bc10a84d458fe`. Blob Qt: `ce52388381eed4f03e2cf58c7987db85e0a0b6b5`.

## Prompt dedicato al Giardino delle Possibilità (25-12-2026)

- Aggiunto `prompts/07_prompt_giardino_delle_possibilita.txt`, versione 1.0.0, blob SHA `a285ef6d472bb8997f439fa99282144a83652c75`.
- Il prompt descrive in modo stabile l'identità del GdP, le quattro aree Sensazioni, Immagini, Suggestioni e Manoscritti/Racconti, il processo autoriale, il ruolo facoltativo delle Note di Emi e la distinzione tra funzioni disponibili e contenuti effettivamente presenti negli archivi.
- Il percorso `prompts/` corrisponde a `DEFAULT_UPLOADS / "prompts"` in `isola_conversazione.py` 0.5.45. Il loader legge tutti i file .txt in ordine alfabetico e rileva automaticamente aggiunte, rimozioni e modifiche tramite la firma della cartella.
- Il prompt è stato caricato e verificato su GitHub. Non è ancora attivo nell'installazione locale: deve essere copiato dall'utente nella cartella `prompts` accanto ai file runtime.
- Nessuna modifica al codice applicativo. Non eseguiti test runtime, UI o LM Studio per questo aggiornamento documentale.

## Passaggio 160 — conversazione diretta e porta operativa tramite tool (26-12-2026)

- `isola_conversazione.py` 0.5.46: aggiunge l'intercettazione dedicata di `richiedi_azione` e distingue nell'audit lo stato `HANDOFF` dall'esecuzione di un handler. La tool call viene riconosciuta prima dell'esecuzione degli handler e restituita al Controllore come handoff; non esegue azioni e non richiama il Pianificatore dall'handler. Argomenti malformati non vengono considerati un piano: il messaggio originale viene comunque rivalutato dal Pianificatore, che resta il decisore operativo.
- `isola_conversazione.py` 0.5.46: il passaggio conclusivo può riutilizzare il messaggio di Emi già salvato e lo stesso snapshot autobiografico, evitando duplicazioni nella memoria e nel contesto. Il tool `richiedi_azione` viene escluso dal payload del passaggio conclusivo, così non si crea un ciclo di handoff.
- `isola_controllore.py` 1.8.21: `_inoltra()` esegue prima `_chat()`. Se Gemma produce una risposta normale, il turno termina senza prenotare o interrogare il Pianificatore. Solo l'handoff apre il percorso operativo esistente. Il riconoscimento deterministico dell'annullamento resta prima della generazione; AFK, gate di presenza, Ponte e percezioni restano invariati.
- `isola_controllore.py` 1.8.21: il percorso operativo riutilizza il Pianificatore, la prenotazione, la gestione degli episodi, il motore azioni e la formulazione finale di Isola. Le risposte successive riutilizzano il messaggio già registrato e disabilitano un secondo handoff nello stesso turno.
- `isola_customtkinter.pyw` 1.8.65: registra `richiedi_azione` soltanto quando il Pianificatore è disponibile. La funzione handler è priva di effetti operativi; nel percorso normale la chiamata viene intercettata da Conversazione e consegnata al Controllore. La descrizione comprende anche la dichiarazione esplicita di conclusione dell'attività condivisa attualmente aperta, preservando la possibilità di chiuderla senza sottoporre ogni messaggio al Pianificatore.
- Non sono stati modificati prompt, Pianificatore, Motore Azioni, schema SQLite, AFK, iniziative autonome o percezioni ambientali.
- Comportamento prudenziale: se Gemma non genera la tool call, il messaggio resta conversazione e non parte alcuna azione; l'eccezione è una dichiarazione esplicita di conclusione dell'attività condivisa aperta, che usa la stessa porta. Se la genera per errore, il Pianificatore rivaluta il testo originale e può restituire `azione=false`. Quando la tool call è accompagnata da altre tool call, queste ultime non vengono eseguite in quel turno.
- Snapshot codice: commit `b7b8e1c6b0b18ba0e72aba667d35ba4560697600`. Blob: Conversazione `c8049fee0cf15e3b90a351ab68366d0ea5a7675c`; Controllore `abd99301bf13bb81de674f2c8091c3fdb59d23de`; Shell `f5b46e71301c2b52d2b2729ca04557969db330be`.
- Verifiche svolte: refetch GitHub, controllo delle versioni e degli anchor di modifica, verifica testuale del percorso diretto, dell'handoff, del riuso del messaggio e del filtro del tool nel passaggio conclusivo. Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI o runtime Windows/LM Studio. Il comportamento reale di Gemma4 nella tool call resta da provare sul PC.

## Passaggio 159 — avvio autonomo di nuovi racconti nel Giardino (26-12-2026)

- `isola_pianificatore.py` 0.19.2: aggiunto l'intento esplicito `crea_racconto` al prompt AFK, allo schema JSON e a `sanitize_afk()`. L'intento distingue l'avvio di un nuovo progetto dalla creazione di una suggestione e dalla consultazione di materiali esistenti. Allineata `PLANNER_VERSION` a `v0.19.2`.
- `isola_cognitive_engine.py` 0.9.64: `elabora_suggestione_narrativa()` conserva il comportamento precedente e supporta una modalità narrativa distinta; `elabora_proposta_racconto()` riutilizza lo stesso percorso di chiamata LLM, parsing e controllo delle fonti. Per un nuovo racconto è richiesta almeno una fonte dichiarata e verificata nell'elenco del dossier.
- `isola_giardino.py` 1.47.0: aggiunto `crea_racconto_da_proposta()`, che crea un progetto INNESCO senza una suggestione preesistente. Verifica campi e fonti, registra origine, tema, fonti ed episode_id nei metadati, scrive innesco e diario e rimuove la cartella creata se una scrittura successiva fallisce. L'episode_id rende idempotente il nuovo avvio. Il riepilogo AFK mostra fino a tre titoli di racconti COMPLETATO come memoria fattuale, senza renderli lavorabili.
- `isola_customtkinter.pyw` 1.8.62: aggiunto il ramo AFK `crea_racconto`. Prepara il dossier in sola lettura, richiede una proposta con fonti verificate, crea e registra il progetto attraverso il gate atomico del Giardino e prosegue immediatamente nel ramo RACCONTO già esistente. Nella stessa sessione viene quindi eseguita l'ideazione INNESCO → BOZZETTO, senza scrivere capitoli. Aggiornati anche `materiale_corrente` e `titolo_corrente` per mantenere corretta la diagnostica in caso di errore, compreso il ramo di sviluppo delle suggestioni.
- `isola_azioni.py` 0.12.5: allineata `ACTION_ENGINE_VERSION` a `v0.12.5`.
- Nessuna modifica a Controllore, schema del database o prompt 07. Gli intenti preesistenti restano separati.
- Snapshot codice: commit `1ccd262022d403975ab090350102f397f8b9ed8a`.
- Blob aggiornati: Pianificatore `f55d1ae4d599d9770674fe0e111d6f965c953a14`; Motore Cognitivo `48f1b9dbfc5c32d229e19477410e4974a101934f`; Giardino `5f6a6496126ed7fcb8b107cc0b1872a69082ec74`; Shell `3b7fb00ed0417cc78bab0de3488e2bd14061b472`; Azioni `1da16378b42601faa3f60db8ee294dba77079be5`.
- Verifiche svolte: refetch dei sorgenti da `main`, controllo delle versioni, delle firme dei metodi, dell'intento nel prompt/schema/sanitizzatore e della continuità del ramo verso l'ideazione. Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test di idempotenza, UI o runtime Windows/LM Studio. I dieci scenari indicati nell'audit Gemini restano da eseguire.
- Da verificare nell'installazione locale: fase e collocazione effettive di *La Geometria del Contatto*. Il nuovo riepilogo segnala i racconti marcati COMPLETATO, ma il dato locale non è stato letto o modificato.

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_conversazione.py` | 0.5.46 | `c8049fee0cf15e3b90a351ab68366d0ea5a7675c` |
| `isola_pianificatore.py` | 0.19.2 | `f55d1ae4d599d9770674fe0e111d6f965c953a14` |
| `isola_llm.py` | 0.2.1 | `828c36dc351349be13c7da73963e28d7ac3a5dd0` |
| `isola_cognitive_engine.py` | 0.9.64 | `48f1b9dbfc5c32d229e19477410e4974a101934f` |
| `isola_finestra_qt_modificato.py` | 1.8.50 | `90ab58223b71eefb9b42d4f74bdf818772635ae6` |
| `isola_giardino.py` | 1.47.0 | `5f6a6496126ed7fcb8b107cc0b1872a69082ec74` |
| `isola_controllore.py` | 1.8.21 | `abd99301bf13bb81de674f2c8091c3fdb59d23de` |
| `isola_customtkinter.pyw` | 1.8.65 | `f5b46e71301c2b52d2b2729ca04557969db330be` |
| `isola_memoria.py` | 0.3.8 | `d677d57031eacafef237445cfa52f2520d1a7e32` |
| `isola_strumento_memoria_cognitiva.py` | 0.3.10 | `96626c9f82ee694f03d7f287da91af4caaedced0` |
| `isola_strumento_memoria_visiva.py` | 0.6.8 | `475d10a8ea716bd88a0b1a29328b7ca8a9a3ce9a` |
| `isola_azioni.py` | 0.12.5 | `1da16378b42601faa3f60db8ee294dba77079be5` |
| `isola_strumento_visione_web.py` | 0.3.7 | `e5582b82a6d9b884af4b797b3026487045cca1df` |

## Passaggio 158 — robustezza delle cache RAM e riallineamento documentale (24-12-2026)

- `isola_conversazione.py` 0.5.44: `carica_prompt_da()` rileva gli errori `OSError` sui singoli file .txt. Se anche un file non è leggibile, il prompt parziale non viene inserito nella cache e l'eventuale voce precedente viene rimossa, così una chiamata successiva può riprovare senza attendere una modifica della firma.
- `isola_memoria.py` 0.3.8: la connessione read-only a `webui.db` costruisce l'URI con `Path.as_uri()`, codificando correttamente caratteri riservati come `#`, `?` e `%`. `ricordi_webui()` intercetta anche `OSError` nella finestra tra verifica del file e apertura/stat.
- `isola_strumento_memoria_cognitiva.py` 0.3.10: dopo la seconda lettura di un diario modificato durante l'accesso, confronta nuovamente la firma. Se il file continua a cambiare, restituisce il testo letto senza memorizzarlo. Le righe restituite sono copie, sia in cache hit sia dopo una lettura, e non espongono la lista interna.
- `VERIFICA.md`: corretta la riga di `isola_controllore.py` alla versione 1.8.20 e al blob SHA effettivo del Passaggio 156. Le sezioni dei passaggi sono riordinate dal più recente al meno recente.
- `ANALISI_riutilizzo_cervello.txt` 4.46.0: aggiornato lo snapshot del codice e riordinate le sezioni, con i Passaggi 158 e 157 prima del Passaggio 156.
- Snapshot sorgenti: commit `6f09c846096fb59d8fb1da5540c5efd64b89fea7`. Blob: Conversazione `53388436fd8b95289491b2cbc052bc4bc2b603e0`; Memoria `d677d57031eacafef237445cfa52f2520d1a7e32`; Strumento memoria cognitiva `96626c9f82ee694f03d7f287da91af4caaedced0`.
- Verifiche svolte in questo passaggio: refetch GitHub e controlli statici testuali mirati sulle cinque correzioni e sull'allineamento documentale. Non eseguiti nuovi `py_compile`, `ast.parse`, test automatici, fault-injection, test di concorrenza, benchmark, UI o runtime Windows/LM Studio. I test dinamici citati sopra appartengono all'audit Gemini sul codice precedente al Passaggio 158.

## Passaggio 157 — cache RAM per archivi, diari Markdown e prompt (24-12-2026)

- `isola_memoria.py` 0.3.7: la connessione persistente di `isola.db` usa cache SQLite da 8 MiB, mmap fino a 16 MiB e memoria temporanea. Non viene caricata una seconda copia integrale del database in oggetti Python. La connessione è mantenuta nel normale ciclo di vita della memoria.
- `webui.db`: `ricordi_webui()` riutilizza una connessione condivisa e serializzata, aperta con `mode=ro` e `PRAGMA query_only=ON`. Anche qui cache SQLite da 8 MiB e mmap fino a 16 MiB. La connessione viene chiusa con `Memoria.chiudi()` e riaperta se il file viene sostituito (identità dispositivo/inode). Nessuna scrittura, importazione o modifica dello schema.
- `isola_conversazione.py` 0.5.43: il loader dei prompt mantiene una cache RAM condivisa tra chat e Motore Cognitivo. La firma rileva file .txt aggiunti, rimossi o modificati tramite nome, mtime_ns e dimensione; `forza=True` permette il reload esplicito. La cartella viene precaricata all'avvio.
- `isola_strumento_memoria_cognitiva.py` 0.3.9: i file `discussione/discussione_*.md` vengono precaricati all'avvio dopo l'impostazione del percorso effettivo. Lettura integrale e ricerca per parola chiave riutilizzano testo e righe in RAM; le modifiche esterne sono rilevate da mtime_ns/dimensione e gli append interni invalidano la voce interessata.
- `isola_customtkinter.pyw` 1.8.61: collega il precaricamento dei diari e dei prompt durante la costruzione dell'applicazione. Un errore nel precaricamento dei diari viene registrato senza impedire l'avvio della chat.
- Nessuna migrazione, nessun cambio di schema, nessuna duplicazione dei dati persistenti. Gli archivi originali restano su disco; la RAM è un livello volatile di accesso rapido.
- Snapshot sorgenti: commit `1634b5c306de07f6495c01b70f196b1e174479dc`.
- Audit Gemini sul commit `97cc44636d4ace2f76a63556c0a9b9394fdb5108`: PASS CON RISERVE. Superati `ast.parse`/`py_compile` su 15 moduli e i test dinamici e concorrenti descritti nell'audit. Le cinque riserve individuate sono state affrontate nel Passaggio 158.

## Passaggio 156 — deduplicazione della consegna dei report AFK (24-12-2026)

- `isola_controllore.py` 1.8.20: aggiunto il registro in memoria `_report_tempo_libero_consegnati`, protetto da `_mx_report`. La consegna riuscita tramite voce autonoma e quella incorporata in una risposta chat registrano l'ID prima di rimuoverlo dalla coda. `_pubblica_report_tempo_libero()` e il dispatcher escludono gli ID già consegnati, impedendo che un retry successivo ripubblichi lo stesso report.
- Il dispatcher restituisce l'ID effettivamente prenotato/avviato; il flag `_report_tempo_libero_avviato` viene impostato soltanto quando quell'ID coincide con l'episodio che ha richiesto la pubblicazione. Gli altri chiamanti continuano a usare il risultato come valore booleano (ID oppure `None`).
- `esci_giardino()` fotografa l'identità dell'episodio prima del rilascio del contesto, verifica che l'episodio corrente sia ancora lo stesso e non avvia il retry se il Controllore è in chiusura. Non vengono aggiunti worker, canali di consegna o persistenza su disco.
- Snapshot sorgente: `1cc04f64ed5358775c71514e422acd89a6fc02f0`. Blob Controllore: `5de21560ea98d4daaeb0a96a4aba8592da0666ba`.
- Verifiche statiche testuali e refetch GitHub da completare dopo l'aggiornamento documentale. Non eseguiti `py_compile`, `ast.parse`, test automatici, test di concorrenza, UI o runtime Windows/PySide6/LM Studio.

## Passaggio 155 — consegna del report AFK dopo l'uscita dal Giardino (24-12-2026)

- `isola_controllore.py` 1.8.19: `esci_giardino()` rilascia prima il contesto operativo e il lock; subito dopo recupera l'episodio corrente e ritenta la pubblicazione soltanto se si tratta dello stesso tipo di episodio AFK di Isola, classificato Giardino e già terminale (`COMPLETATO` o `ANNULLATO`).
- Il tentativo riutilizza `_pubblica_report_tempo_libero()` e la coda esistente: restano attivi il controllo del risultato narrativo persistito per le consultazioni interrotte, la deduplicazione per ID tra pendenti/in corso e il flag di report già avviato. Non viene introdotto un secondo canale di consegna.
- Il retry avviene fuori da `_mx_attivita_giardino`, così la pubblicazione non trattiene il lock del ciclo operativo. Gli errori vengono registrati senza impedire l'uscita dal Giardino.
- Snapshot sorgente: `2137871b3d5218ef1c85abb4470cfdb88b2a8c85`. Blob Controllore: `214bcf1fadc68292d0e9423969ea14964e88ce6e`.
- Refetch GitHub finale e controlli statici testuali mirati: da completare dopo l'aggiornamento documentale. Non eseguiti `py_compile`, `ast.parse`, test automatici, concorrenza, UI o runtime Windows/PySide6/LM Studio.

## Passaggio 154 — coerenza dei commit narrativi e delle transizioni AFK (24-12-2026)

- `isola_controllore.py` 1.8.18: un annullamento esplicito dalla chat marca la consultazione del Giardino come interrotta e aggiorna lo stato AFK; il report resta escluso se non esiste un risultato persistito. Se manoscritto o revisione sono già stati salvati, il report può invece riferire fedelmente il lavoro conservato. Gli esiti narrativi non disponibili e la scrittura non validata vengono riconosciuti come fallimenti.
- `isola_customtkinter.pyw` 1.8.60: salvataggio del manoscritto/revisione e registrazione dell'attività avvengono dentro un'unica operazione AFK autorizzata. Il risultato persistito viene annotato nell'episodio prima che un successivo annullamento possa intervenire; un errore secondario del registro non trasforma un salvataggio riuscito in un falso fallimento.
- `isola_giardino.py` 1.46.0: i blocchi storici richiedono progressivi interi positivi e univoci per coppia ID/progressivo; il nuovo progressivo è `max + 1`, non il conteggio dei blocchi superstiti. La revisione mirata rimuove spazi, tab e newline finali dal testo sostitutivo, mantenendo coerenti gli offset del blocco.
- `isola_finestra_qt_modificato.py` 1.8.50: i messaggi Qt di revisione in corso e proposta usano la descrizione effettiva inviata dal worker, distinguendo la revisione mirata da quella integrale.
- Nessun refactoring del ciclo GdP, nuovo worker o nuovo percorso LLM. La cancellazione della richiesta HTTP non-streaming in volo resta fuori da questo passaggio.
- Snapshot sorgenti: `323edbfe1ebbd8f455c4fe1d6a2165bbbf18bf56`. Blob: Controllore `5ef3a14298cf109949d442e47b9e90ae654496ff`; Shell `89c6b861e125239392bc040db267f50c0c139a0b`; Giardino `0f295354da60dfba568413569deb89b01e09f394`; Qt `90ab58223b71eefb9b42d4f74bdf818772635ae6`.
- Refetch GitHub finale e controlli statici testuali mirati documentati dopo la scrittura. Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test di concorrenza, UI o runtime Windows/PySide6/LM Studio.

## Passaggio 153 — deduplicazione e integrità dei riferimenti della revisione mirata (24-12-2026)

- `isola_giardino.py` 1.45.0: allineata l'intestazione del modulo alla costante VERSIONE. Durante l'aggiornamento della scaletta, i riferimenti vengono filtrati anche per ID/progressivo duplicato e sovrapposizione degli intervalli; il blocco appena revisionato ha precedenza e gli intervalli adiacenti restano validi.
- Se il riferimento revisionato non può essere conservato, la pulizia dello snapshot e della relativa nota è protetta e gli eventuali errori di pulizia vengono riportati senza mascherare il problema principale.
- `isola_cognitive_engine.py` 0.9.63: il revisore mirato verifica il progressivo come intero effettivo positivo anche nel proprio ingresso diretto, evitando che un booleano possa essere confuso con il progressivo 1.
- Non sono stati aggiunti moduli, worker, archivi o chiamate LLM. Restano invariati prompt, temperature, Note di Emi e revisione comparativa integrale.
- Commit sorgenti: Giardino `acba7f0ea4179de1ceb2d4dcd0f0a6225d2042d6`, Motore Cognitivo `3b857baeb1ddd4482ed6fcb2c31caf3e5d29b884`. Snapshot finale: `3b857baeb1ddd4482ed6fcb2c31caf3e5d29b884`.
- Blob finali: Giardino `08b7c96595598e13352f1c7d53dc4b0e41ec1a69`; Motore Cognitivo `f9eefb5f76230ae74d2cf172e8ff3bf395c6c444`.
- Refetch GitHub finale e 10 controlli statici testuali mirati superati (10/10): intestazione/costante versione, deduplicazione ID-progressivo, filtro sovrapposizioni, precedenza del target, conservazione degli intervalli adiacenti, pulizia protetta degli snapshot, validazione stretta del progressivo nel revisore.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test concorrenza, test UI o runtime Windows/PySide6/LM Studio.

## Passaggio 152 — integrità della revisione mirata dei manoscritti (24-12-2026)

- `isola_giardino.py` 1.44.0: la sostituzione mirata rimuove soltanto i newline LF finali restituiti dal modello, preservando il resto del testo e gli eventuali newline già presenti nel manoscritto. Prima di creare uno snapshot o scrivere, verifica che il manoscritto risultante non superi 20.000 caratteri.
- La revisione rilegge i blocchi della scaletta dai metadati correnti dentro il lock, ricontrolla unicità del target, progressivo con tipo stretto, offset e impronta prima di creare lo snapshot. Non applica una proposta basata su riferimenti diventati obsoleti.
- `isola_cognitive_engine.py` 0.9.62: se Isola ha scelto una revisione mirata ma il blocco non è presente, non è verificabile o non è univoco, conserva la valutazione critica e ripiega sulla revisione integrale. La valutazione non viene più persa per un target non utilizzabile.
- `isola_customtkinter.pyw` 1.8.59: il messaggio operativo distingue revisione mirata e integrale in base all'ambito autoriale registrato.
- Nessun cambiamento alle temperature, alle Note di Emi, al formato del manoscritto o al percorso di rilettura comparativa dell'intero testo.
- Commit sorgenti: `7dfe1d3afef61d13a0e01ac0ab05bbc624d22b73`, `adc2ca388d2b0e422d11246815f8862016854178`; shell `73f10f65953be9971496f772a2756079a96193d7`. Snapshot finale: `adc2ca388d2b0e422d11246815f8862016854178`.
- Blob finali: Giardino `32a942b5f36c45a22494e76982e7c0ce2656f4f4`; motore cognitivo `dcd54b4285f87f28fe3869ce2bc9a2e5cc787917`; shell `cee8152f6734b642fafedd67e1cd83a62eacfc5a`.
- Refetch GitHub finale e 13 controlli statici testuali mirati superati (13/13): versioni, limite manoscritto, normalizzazione newline, lettura blocchi dentro lock, target univoco e progressivo stretto, fallback integrale e messaggio UI.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test concorrenza, test UI o runtime Windows/PySide6/LM Studio. I test dinamici dell'audit Gemini riguardano lo snapshot precedente a questo passaggio.

## Passaggio 151 — stabilizzazione del ciclo di vita AFK del Giardino (24-12-2026)

- `isola_controllore.py` 1.8.17: quando il passo motorio di un episodio Giardino raggiunge COMPLETATO, il Controllore verifica nuovamente se il contesto creativo è ancora aperto. Se il worker è già uscito, riattiva i Pensieri soltanto se Emi li aveva lasciati ON; se il worker è ancora nel Giardino, li mantiene sospesi. Questo copre anche l'uscita anticipata del worker prima dei tre secondi del passo fisico.
- L'interruzione da parte di Emi ora distingue il passo motorio dalla consultazione cognitiva: se il passo è ancora attivo viene annullato come prima; se è già COMPLETATO ma il worker del Giardino è ancora in corso, viene marcata soltanto `consultazione_giardino_interrotta`, senza riscrivere lo stato motorio.
- Una consultazione interrotta aggiorna lo stato AFK a `interrotta` e non produce un report che la descriva come lavoro completato. `self.afk` viene inizializzato esplicitamente nel costruttore.
- `isola_customtkinter.pyw` 1.8.58: dopo `start_afk()` confermato, la decisione viene registrata prima di avviare il worker lungo del Giardino. Il lock del pianificatore viene rilasciato prima della consultazione, mentre il flag `_iniziativa_in_corso` impedisce una seconda iniziativa autonoma. Il `finally` non azzera una prenotazione del pianificatore acquisita nel frattempo da una richiesta di Emi.
- La percezione ambientale non avvia nuove azioni durante il Giardino; l'avvio di un movimento da rumore viene serializzato con `_mx_avanzamento`, con un nuovo controllo dello stato operativo prima di `start_generated()`.
- Nessun nuovo orchestratore, worker o archivio. Non cambiano le regole autoriali, le Note di Emi, le temperature o la configurazione LM Studio.
- Commit sorgenti: Controllore `1e074c35d48874bf4aa5dee0538c4bc19810f6dd`; shell e snapshot completo `6fa88fba4248c34616cf0bec5e8af032f7084d4e`. Blob: Controllore `b419d5e2129a3853c2ecb2823b84dee33fa432d5`; shell `6b081ef4a0fe87c12090a0a568f6ffec8ddde73d`.
- Refetch GitHub finale dei due sorgenti e 13 controlli statici testuali mirati superati (13/13): versioni, inizializzazione AFK, ripristino Pensieri, interruzione prima/dopo il completamento motorio, esclusione dei report interrotti, ordine registrazione/worker, rilascio del planner, protezione del proprietario successivo e blocco/serializzazione della percezione ambientale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test concorrenza, test UI o runtime Windows/PySide6/LM Studio. I test dinamici dell'audit Gemini si riferiscono al codice precedente al Passaggio 151.

## Passaggio 150 — inizializzazione delle cache del Giardino all'inizio del costruttore (24-12-2026)

- isola_finestra_qt_modificato.py versione 1.8.49: le cinque cache del Giardino vengono inizializzate immediatamente dopo super().__init__(), prima della registrazione dei callback e della costruzione dell'interfaccia. In questo modo ogni percorso di costruzione o refresh trova gli attributi già disponibili.
- I timer GUI restano avviati dopo self._costruisci(): non cambia la loro frequenza né il comportamento degli aggiornamenti periodici.
- La modifica rende più forte e meno dipendente dall'ordine dei passaggi intermedi la correzione del Passaggio 149; non aggiunge worker, servizi o logica al Giardino.
- Commit sorgente: 2e3843d03f391dddf6e49c98c4d00e69f8ee6f60. Blob Qt: 56aee86c703d6c08b1c5120747d7417ed31f9c7d.
- Verifiche statiche testuali da refetch: versione, presenza delle cinque inizializzazioni nel costruttore prima dei callback e di self._costruisci(), timer ancora dopo la costruzione. Non eseguiti py_compile, ast.parse, test UI o runtime Windows/Qt.

## Passaggio 149 — inizializzazione delle cache del Giardino prima della UI (24-12-2026)

- `isola_finestra_qt_modificato.py` versione 1.8.48: gli attributi `_firma_attivita_isola_giardino`, `_firma_note_emi_giardino`, `_firma_scaletta_giardino`, `_blocchi_scaletta_giardino` e `_manoscritto_giardino_testo` vengono inizializzati prima di `self._costruisci()`.
- La pagina del Giardino richiama `_aggiorna_giardino()` durante la costruzione; il primo aggiornamento delle attività può quindi leggere la firma della cronologia senza incontrare un attributo non ancora creato. Il timer delle attività mantiene posizione e comportamento precedenti.
- Correzione limitata all'ordine di inizializzazione: nessuna modifica al worker, all'archivio o al flusso autoriale.
- Commit sorgente: `f4e63cb0e659831186ce69f7d6ba5b10c97cb554`. Blob Qt: `78fa013efcc2f5dfe54895aa8769b30abb52d59c`.
- Verifiche testuali sul contenuto aggiornato: inizializzazione presente una sola volta e collocata prima di `self._costruisci()`; timer mantenuto dopo la costruzione. Non eseguiti `py_compile`, `ast.parse`, test UI o runtime Windows/Qt.

## Passaggio 148 — revisione mirata dei manoscritti (23-12-2026)

- `isola_cognitive_engine.py` 0.9.61: la rilettura critica di Isola sceglie esplicitamente tra revisione mirata e integrale. La scelta mirata può riferirsi soltanto a un blocco della scaletta il cui offset e SHA-256 corrispondono al manoscritto letto. Poiché una stessa parte narrativa può contenere più blocchi, la selezione usa anche il progressivo univoco. Gemma4 riceve il blocco selezionato e il contesto circostante, ma restituisce soltanto il testo sostitutivo, la motivazione e gli elementi preservati.
- `isola_giardino.py` 1.43.0: `applica_revisione_mirata_manoscritto()` ricontrolla manoscritto, valutazione, progressivo, offset e impronta del segmento. Sostituisce il solo intervallo con slice Python, mantenendo invariati prefisso e suffisso originali. Aggiorna il riferimento interessato, trasla gli offset successivi e conserva gli altri riferimenti solo se verificabili. Snapshot, manoscritto, diario e metadati sono gestiti con rollback compensativo.
- La registrazione della rilettura critica ora compensa insieme diario e metadati in caso di errore, preservando anche l'eventuale assenza iniziale del diario. Il confronto successivo è esplicitamente formulato per revisioni mirate e integrali, mantenendo la rilettura dell'intero manoscritto.
- `isola_customtkinter.pyw` 1.8.57: il worker sceglie l'applicatore mirato o integrale in base alla proposta autoriale. Il successivo confronto comparativo riutilizza il flusso esistente e rilegge l'intero manoscritto; non parte una seconda riscrittura automatica.
- Nessun nuovo modulo, archivio parallelo, modifica alle temperature o cambiamento alle regole delle Note di Emi.
- Commit snapshot sorgenti: `35cc2f1273d70f953ff37a878fc240ffaec15574`. Blob: cognitive engine `956c3c9c497f7ae01e5a321ee1ed3f92bb4ebe36`; Giardino `7bca6ee3f265a983564d1d02b1b9dde2561487e1`; shell `f4dcadf13cbbc8068b77828b71ffbe3fcdaf7da8`.
- Refetch GitHub finale dei cinque file interessati e 14 controlli statici testuali mirati superati (14/14): versioni, riferimenti SHA, scelta autoriale, progressivo univoco, verifica degli offset e degli hash, sostituzione per slice, conservazione/traslazione dei riferimenti, rollback, dispatch del worker, confronto integrale e allineamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test UI o runtime Windows/LM Studio.

## Passaggio 147 — pulizia degli artefatti incompleti e diagnostica degli snapshot (23-12-2026)

- `isola_giardino.py` 1.42.0: in `crea_versione_racconto()`, se la scrittura della nota associata allo snapshot fallisce, il metodo tenta di rimuovere sia la nota sia il file della versione appena creati. Un eventuale errore durante la pulizia viene registrato senza sostituire l'eccezione originale, che viene rilanciata.
- In `applica_revisione_manoscritto()`, gli errori di rimozione dello snapshot e della relativa nota vengono accumulati. Se falliscono entrambi i tentativi, il messaggio di `ErroreGiardino` riporta entrambi i nomi e i rispettivi errori; la prima eccezione resta la causa concatenata.
- Non cambiano il formato delle versioni, il percorso normale di creazione dello snapshot, il controllo di coerenza né le condizioni che autorizzano la revisione.
- Commit sorgente: `43320e3d98d83ce03ac21a8cbda60204d54365af`. Blob `isola_giardino.py`: `cdcb7f4fe8b31ceb5ef8535f62405e70f788cd50`.
- Refetch GitHub finale e 9 controlli testuali mirati superati: versione/intestazione, protezione della scrittura nota, pulizia della coppia, logging senza mascherare l'errore originale, accumulo e diagnostica di entrambi gli errori di pulizia.
- Non eseguiti `py_compile`, `ast.parse`, fault-injection, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 146 — pulizia degli snapshot e integrità dei collegamenti della scaletta (23-12-2026)

- `isola_giardino.py` 1.41.0: se lo snapshot creato prima di una revisione integrale manca, è illeggibile o non coincide con il manoscritto verificato, il metodo tenta di rimuovere sia il file snapshot sia la relativa nota prima di sollevare l'errore. Se la pulizia incontra un errore, lo segnala esplicitamente come pulizia incompleta senza proseguire con la revisione.
- In `applica_passaggio_racconto()`, i riferimenti di sezione precedenti vengono prima validati per tipo degli offset, intervallo, ID e SHA-256; fra quelli validi viene mantenuto il primo in ordine storico e vengono scartati gli intervalli duplicati o sovrapposti. Gli intervalli adiacenti restano validi.
- `isola_finestra_qt_modificato.py` 1.8.47: la firma della cache della scheda Scaletta include anche `blocchi_sezione_invalidati`, così un cambiamento del solo flag provoca il ridisegno del messaggio.
- Snapshot codice: commit `4511d1d9797b061f685e17f09f9db0692da1f4cb`. Blob Giardino `72d71af2c53c01536f0724d537f4e812296fe7f3`; blob Qt `95b9391f0cee6a25e254f5ede94b9a161861fd2b`.
- Verifiche effettuate: refetch GitHub finale dei quattro file e 16 controlli testuali mirati su pulizia di snapshot e nota anche in caso di file illeggibile, gestione degli errori di pulizia, validazione di offset/ID/SHA, scarto di duplicati e sovrapposizioni, conservazione degli intervalli adiacenti, firma della cache Qt, versioni e allineamento dei documenti: **16/16 superati**. Il confronto Git tra snapshot sorgenti e HEAD conferma che i commit successivi hanno modificato soltanto i due documenti.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, fault-injection dedicata ai nuovi percorsi, test UI Qt o runtime Windows/LM Studio.

## Passaggio 139 — consolidamento della persistenza del Giardino (23-12-2026)

- `isola_giardino.py` 1.38.0: le istanze di `ArchivioGiardino` con la stessa radice risolta condividono un unico `threading.RLock` di modulo. Il lock protegge letture e scritture dei metodi dell'archivio; gli alias interni per attività, suggestioni e immagini puntano allo stesso lock. Le chiamate annidate restano possibili grazie alla rientranza. Radici diverse mantengono lock distinti. La garanzia è intra-processo, non inter-processo.
- `_cartella_racconto()` ignora e registra con warning i singoli metadati illeggibili e continua la ricerca; anche un errore di accesso a una cartella base viene registrato senza interrompere l'altra scansione.
- `salva_racconto()` è protetto dal lock condiviso, legge metadati e manoscritto prima della scrittura e ripristina il testo precedente se l'aggiornamento dei metadati fallisce. Accetta l'argomento opzionale `impronta_attesa` (SHA-256) per rifiutare una proposta basata su una versione superata; `leggi_racconto()` espone `impronta_manoscritto` per consentire al chiamante di passare il valore letto. I chiamanti precedenti restano compatibili, ma ottengono il controllo ottimistico solo se passano l'impronta.
- La docstring del registro chiarisce che `attivita_isola.jsonl` è una coda limitata alle ultime 500 operazioni, non uno storico append-only completo. Nessuna rotazione mensile introdotta.
- Non è stato introdotto un helper transazionale generico: i rollback specifici già presenti restano distinti.
- Commit sorgente corretto: `0b083f375a7882993d3190ecfe6217cc7b3f6e8d`. Blob `isola_giardino.py`: `2f16eec7a1fd7463807af1cc2359fcecf0043f0d`.
- Verifiche statiche GitHub: refetch del sorgente, controllo della versione, presenza del lock condiviso e dei decoratori sui metodi, gestione dei metadati corrotti, rollback, impronta opzionale e docstring del registro.
- Non eseguiti: `py_compile`, `ast.parse`, test automatici, test concorrenti reali, test di fault-injection, filesystem Windows o runtime dell'applicazione.
- Controllo aggiuntivo: il primo audit del decoratore aveva rilevato un'applicazione ricorsiva alla funzione interna; corretta nel commit `0b083f375a7882993d3190ecfe6217cc7b3f6e8d`. Il refetch successivo conferma che `_sincronizzato()` non decora la propria funzione interna `esegui()`. In particolare, il controllo ottimistico va collegato dai futuri chiamanti che dispongono dell'impronta letta.

## Passaggio 125 — filtri della sezione Suggestioni a pulsante (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.33, blob `21dfecf94ee27e227e8ca7f72a5f9f0d8f8cc2a9`: nella barra della sezione Suggestioni, i filtri Tutte, In coltivazione, In disparte e Concluse sono ora pulsanti cliccabili affiancati all'etichetta MOSTRA. Il pulsante selezionato è evidenziato in ambra; gli altri usano la palette ardesia.
- La selezione continua a usare gli stessi quattro valori e la stessa logica di filtraggio già esistente. Non cambia la lettura, l'ordinamento o la persistenza delle suggestioni; non viene modificato alcun dato dell'archivio.
- Commit sorgente: `0d9a43b169be109b1cb09e0a144b23999c1fd676`.

**Controlli effettuati:** refetch GitHub del sorgente e dei documenti; verifica testuale di versione, quattro pulsanti, selezione esclusiva, filtro iniziale TUTTE e collegamento al metodo di aggiornamento. Refetch finale e controlli di allineamento documentale completati.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/PySide6.

## Passaggio 124 — registrazione della creazione di suggestioni (23-12-2026)

- `isola_giardino.py` 1.36.1, blob `d252e825119781f7cbfe88575debda420b2b7b59`: aggiunta `CREAZIONE_SUGGESTIONE` all'insieme delle operazioni ammesse da `registra_attivita_isola()`. Il worker AFK può quindi registrare nel registro Attività la suggestione appena salvata, senza più generare il `ValueError` osservato nel log.
- Non cambia il salvataggio della suggestione, il flusso di creazione, l'instradamento del Pianificatore o la gestione dell'episodio AFK.

**Controlli effettuati:** refetch GitHub del sorgente; verificati versione 1.36.1 e presenza di `CREAZIONE_SUGGESTIONE` nell'insieme ammesso. Refetch finale dei documenti e controlli di allineamento da completare.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test del registro su filesystem reale, test UI o runtime Windows/LM Studio.

## Passaggio 123 — intento strutturato del Giardino AFK (23-12-2026)

- Snapshot sorgenti: commit `809bc94cb2d55fbd41e6ed8cf2fd653b8646454f`.
- `isola_pianificatore.py` 0.18.8, blob `72b8647301044a38a6c96e55704069f08b76bba8`: la risposta AFK include il campo `giardino_intento`, con valori `crea_suggestione` e `consulta`. Il prompt distingue la formulazione di una nuova idea da lettura, esplorazione, valutazione e rielaborazione dei materiali esistenti. La normalizzazione usa `consulta` come fallback e forza tale valore per attività non classificate come Giardino.
- `isola_customtkinter.pyw` 1.8.48, blob `a3a5b9bdf39a825f54eb9964e246e94b7323fb9d`: il worker riceve il campo e instrada la creazione soltanto quando `giardino_intento == "crea_suggestione"`. Rimosso il riconoscimento basato sulla presenza di parole nella frase o nell'attività. Il percorso `consulta`, compresa la valutazione e la rielaborazione già esistenti, resta invariato.
- Nessuna nuova chiamata LLM, nessun worker aggiuntivo e nessuna modifica al motore delle azioni, al Controllore, all'Archivio o al Motore Cognitivo.

**Controlli effettuati:** refetch GitHub dei due sorgenti aggiornati; controllo di intestazioni/versioni, schema JSON e campi obbligatori, prompt, normalizzazione, passaggio del campo al worker e rimozione dell'euristica testuale. Refetch finale dei documenti e confronto dei blob da completare dopo l'aggiornamento documentale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test LM Studio, test filesystem, test UI o runtime Windows.

## Passaggio 122 — creazione autonoma di nuove suggestioni nel Giardino AFK (23-12-2026)

- `isola_customtkinter.pyw` 1.8.47, blob `8a14e2fd9409d7b282ba5b9fbee2a1d1a61ba178`: il worker distingue una scelta AFK esplicitamente orientata a creare una nuova suggestione dalla normale consultazione di materiali esistenti. Usa attività e frase registrate nel TAB AZIONE per riconoscere l'intento; raccoglie quindi un dossier, elabora la proposta e la salva tramite `salva_proposta_narrativa()`. La scrittura, il registro Attività e lo snapshot del risultato sono protetti dal gate atomico del Controllore. Se dossier, proposta o servizi necessari mancano, pubblica uno stato di non disponibilità e non registra una creazione.
- `isola_cognitive_engine.py` 0.9.50, blob `466d28257f5063dffc7ed33b4abeac4be2dedaa6`: `prepara_materiali_narrativi()` supporta il fallback ampio per includere pensieri e intuizioni recenti anche quando il tema non trova corrispondenze letterali. I documenti Markdown restano selezionati per pertinenza effettiva. `elabora_suggestione_narrativa()` riceve `afk_giardino=True` e usa il gate narrativo AFK, obbligatoriamente accompagnato da `cancel_check`, senza applicare la soglia generale dei Pensieri.
- `isola_controllore.py` 1.8.13, blob `d9d4182c033a79f0f7615ddbf667d66895f0c717`: il report distingue una nuova suggestione creata e salvata dalla lettura di un materiale esistente. Se la creazione o la consultazione non è riuscita, non descrive il lavoro nel Giardino come completato e riporta il motivo registrato.
- `isola_finestra_qt_modificato.py` 1.8.32, blob `d9dcaad13cc4da6ba668a75bdcfcd301719634cc`: il pannello Attività mostra preparazione, salvataggio e indisponibilità della creazione della nuova suggestione.
- La creazione avviene soltanto quando la decisione di Isola indica esplicitamente una nuova suggestione; la consultazione ordinaria dei materiali esistenti resta invariata. Non viene avviato automaticamente un racconto.
- Snapshot codice: commit `afb23449d03ba512e8697d4371eff4a1c2af2e7d`.
- Refetch GitHub finale dei quattro sorgenti e dei due documenti: completato; 18/18 controlli testuali mirati superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 121 — gate temporale del Giardino AFK e diagnostica narrativa (23-12-2026)

- `isola_cognitive_engine.py` 0.9.49, blob `9a901cb4cb39f0f52d2aed27854fd2bad0a0afd2`: aggiunto un gate dedicato alle tre operazioni che costituiscono l'avvio narrativo AFK (valutazione della suggestione, ideazione del progetto e scrittura del passaggio). Il parametro `afk_giardino=True` consente di non applicare la soglia generale dei Pensieri, ma è accettato soltanto insieme a un `cancel_check` callable. Il controllo di annullamento viene eseguito prima e dopo la chiamata LLM e durante i retry della valutazione. Le normali chiamate cognitive mantengono il controllo `is_locked_by_webui()` e la soglia di 90 secondi resta invariata.
- Il Motore Cognitivo registra cause distinguibili per annullamento, blocco temporale, risposta LLM assente e dati narrativi incompleti. I log di ideazione riportano i campi obbligatori mancanti; quelli del passaggio riportano presenza e lunghezza del testo e dei campi accessori.
- `isola_customtkinter.pyw` 1.8.46, blob `2deeaa1ee733e074cbaa67c630210509bcda57df`: il worker AFK passa esplicitamente `afk_giardino=True` alla valutazione, all'ideazione e a entrambe le chiamate di scrittura. Se una fase non restituisce un risultato e l'episodio non è stato annullato, pubblica uno stato di non disponibilità nel pannello Attività e scrive un warning. Il ritorno di Emi continua a interrompere l'episodio tramite `annullata`; non viene allentato il gate atomico delle scritture archivistiche.
- Non sono stati modificati `SOGLIA_PENSIERO_S=90.0`, `ATTESA_RIPRESA_S=60.0`, l'attesa AFK di 30 secondi, il cooldown di 240 secondi, lo schema `strict=True` o i budget token. Schema e recupero delle risposte incomplete restano il passaggio successivo.
- Snapshot codice: commit `28063de4f850d8b6a350d9039e2c07e383e4c8b0`.
- Refetch GitHub finale e controlli testuali mirati da completare dopo l'aggiornamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 120 — margine del contesto AFK e testo narrativo multilinea (23-12-2026)

- `isola_conversazione.py` 0.5.42, blob `e32a5457a1f650571e57ffa84c99b79d6aae2f39`: il contesto operativo dei turni `solo_isola=True` con `origine=report_afk` passa da 6000 a 9000 caratteri. Il limite generico di 1600 resta invariato per ogni altro turno.
- `isola_controllore.py` 1.8.12, blob `4679edd41c5343d64c143ebf7279b8f7b0d88119`: `lavoro_narrativo` usa `_clip_testo_multilinea()` con il limite già previsto di 2000 caratteri, conservando i ritorni a capo come avviene per l'estratto del materiale consultato.
- Non cambiano i contenuti sorgente, la sequenza del report, i limiti degli altri campi o il comportamento AFK.
- Snapshot codice: commit `4d8eb863248e4e6b216089b1a6ff6f1c72c6b869`.
- Refetch GitHub finale dei quattro file modificati e controlli testuali mirati da completare dopo l'aggiornamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 119 — annullamento pulito e report narrativo completo (23-12-2026)

- `isola_customtkinter.pyw` 1.8.45, blob `ad84387d7a4dcb119a60c18bc61e67bc2e540f0a`: prima di creare il racconto da una suggestione, il worker ricontrolla l'annullamento. Se Emi rientra tra il controllo e l'operazione protetta, il RuntimeError viene riconosciuto come interruzione dell'episodio e non registrato come errore di avvio. Il risultato AFK viene aggiornato, sotto il gate del Controllore, dopo la creazione del progetto, il salvataggio dell'ideazione e il salvataggio del primo passaggio. Gli avanzamenti sono aggiunti solo dopo le rispettive operazioni riuscite.
- `isola_controllore.py` 1.8.11, blob `1138d9c020b4f902eae26bd19a51559b7eb1a702`: il report finale mantiene separati decisione del TAB AZIONE, materiale effettivamente letto e lavoro narrativo svolto dopo la lettura. Il prompt può riferire soltanto gli avanzamenti presenti nel risultato AFK: progetto creato, ideazione salvata e/o primo passaggio scritto.
- `isola_finestra_qt_modificato.py` 1.8.31, blob `b93addd4f20d5929653fb29a600e34f40a9fb27c`: aggiunti stati dedicati per `PRIMO_PASSAGGIO_SCRITTO` e `PRIMO_PASSAGGIO_NON_DISPONIBILE`, con fase, motivazione e punto di ripresa quando disponibili.
- `isola_cognitive_engine.py` 0.9.48, blob `39fe883ddf4f16fd611646799999b094a0d18b14`: rimossi dal prompt i quattro riferimenti al limite di 220 caratteri per intuizioni e desideri. Restano invariati i criteri di 18–30 parole e i controlli dei validatori del Passaggio 117.
- Non sono stati modificati `SINTESI_MAX_TOKEN=80` né lo schema JSON strict della valutazione delle suggestioni. Compatibilità con LM Studio/Gemma4 e comportamento delle seconde sintesi restano verifiche runtime da eseguire localmente.
- Snapshot codice: commit `36a31627784a2163d084f3261dd0ef0100c77091`.
- Refetch GitHub finale dei quattro sorgenti e dei due documenti; 17 controlli testuali mirati su 17 superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.

## Passaggio 118 — percorso AFK del Giardino e avvio narrativo nella stessa consultazione (23-12-2026)

- `isola_giardino.py` 1.36.0: aggiunto `contesto_iniziativa_afk()`, che fornisce al Pianificatore conteggi e titoli di suggestioni sviluppabili e racconti attivi, escludendo archivi e stati terminali. `consulta_materiale_testuale()` non pesca più dagli archivi; esclude suggestioni SVILUPPATE/IN_DISPARTE/CONCLUSE, racconti completati o in pausa e revisioni senza intervento pendente. Le sensazioni restano consultabili come ripiego solo quando non esistono materiali narrativi attivi. Le revisioni pendenti non monopolizzano più la prima posizione del sorteggio.
- `isola_pianificatore.py` 0.18.7: `decidi_afk()` riceve il riepilogo del Giardino in un campo separato dal contesto cognitivo. Il prompt chiarisce che lo Studio è una destinazione fisica e che un'attività di ideazione/scrittura svolta lì resta classificata come Giardino.
- `isola_customtkinter.pyw` 1.8.44: la shell passa il riepilogo dell'Archivio alla decisione AFK. Quando Isola sceglie SVILUPPA, il worker prosegue direttamente nel ramo del racconto creato, senza attendere una nuova estrazione casuale.
- `isola_customtkinter.pyw` 1.8.44: per i racconti in INNESCO/IDEAZIONE, dopo il salvataggio del dossier ideativo prepara e propone il primo passaggio nella stessa consultazione. Il manoscritto viene salvato tramite `applica_passaggio_racconto()`, che ricontrolla fase, identità e testo originale e conserva la versione precedente. Se l'ideazione o la scrittura non riescono, il progetto resta nella fase persistita e il pannello pubblica uno stato esplicito.
- `isola_cognitive_engine.py` 0.9.47: `valuta_suggestione_narrativa()` usa JSON Schema, temperatura 0.35 e budget 1000/1600 token. Ripete la richiesta soltanto quando `finish_reason` segnala troncamento; le risposte non valide per altre cause non generano retry ciechi. Il prompt non richiede più una spinta eccezionale per scegliere SVILUPPA, ma lascia la decisione a Isola.
- Limite noto: il primo passaggio viene salvato nella stessa consultazione, ma la rilettura critica e la riflessione autoriale completa restano un intervento successivo. Non vengono saltati i controlli di integrità dell'Archivio sul dossier e sul manoscritto.
- Snapshot codice: commit `c4893c41fcd0c646f4969dab14841aa01bdf8a30`.
- Blob verificati: Giardino `f44cae7ae2d285e275a787b62b23f8395a925c6b`; Pianificatore `fceafa9c5ef9e0dde9b88b87ec24c4a9fc67a893`; Motore Cognitivo `3a26579217e6ef8c9dbd0b64fa37bbb9357ba0f8`; Shell `2cf253f7e89a1ab53f444f42531b1ec7bad27585`.
- Refetch GitHub finale dei quattro sorgenti e dei due documenti; 19 controlli testuali mirati su 19 superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 117 — micro-tracce senza tetto rigido e stato dei retry desiderio (23-12-2026)

- `isola_cognitive_engine.py` 0.9.46: rimosso il limite rigido di 220 caratteri da `_is_micro_intuition()` e `_is_micro_desire()`. Restano il requisito di 18–30 parole, il controllo di significatività e il rifiuto delle frasi palesemente sospese. Nessuna riscrittura o migrazione dei record storici.
- `isola_controllore.py` 1.8.10: i tentativi della seconda sintesi sono associati all'impronta SHA-256 del testo sorgente. Un testo modificato riparte da zero, mentre i tentativi esauriti per il testo corrente non vengono accodati nuovamente a ogni refresh. Aggiunto `sintesi_fallita()` per esporre lo stato terminale alla UI. Il budget resta `SINTESI_MAX_TOKEN = 80`; non è stato aumentato senza evidenza di troncamenti frequenti.
- `isola_finestra_qt_modificato.py` 1.8.30: il tab Desideri distingue le sintesi ancora in elaborazione da quelle non riuscite dopo i tentativi disponibili. Il desiderio sorgente resta nell'archivio e non viene sostituito o cancellato dal fallimento della sintesi.
- Snapshot codice: commit `a5041607f5cf42eda707d1628081c80f3064b0e2`.
- Blob verificati: cognitive engine `b1ff29950f173a798eadb7fca4d3148ada070455`; controllore `12e1d7d713e4c08087c8d8c579d1a819373b7978`; UI Qt `6dd4a9003178730fe18e6233d6fddf54e77719cf`.
- Refetch GitHub e 9 controlli testuali mirati su 9 superati.
- Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Va verificata localmente la resa di intuizioni/desideri oltre 220 caratteri e la visualizzazione del fallimento dopo tre sintesi troncate o non riuscite.

## Passaggio 116 — resilienza del report Giardino e fedeltà dell'estratto (23-12-2026)

- `isola_controllore.py` 1.8.9: il report Giardino non richiede più obbligatoriamente lo snapshot `report_afk_decisione`. Se la registrazione della decisione non è riuscita, usa i dati effettivi ancora presenti nell'episodio (obiettivo, frase, primo passo descrittivo del piano ed esito) come fallback; se mancano anche obiettivo e passi, registra un warning esplicito; non inventa una consultazione e include il materiale soltanto se `risultato_giardino.completata` è vero.
- Aggiunto `_clip_testo_multilinea()`, dedicato agli estratti: normalizza gli spazi all'interno di ciascuna riga ma conserva i ritorni a capo. Il clipping compatto generale resta invariato.
- Il prompt del report chiede esplicitamente di menzionare tipo, titolo e contenuto del materiale effettivamente letto, mantenendoli distinti dalla decisione iniziale.
- `isola_customtkinter.pyw` 1.8.43: il retry non dipende più dal successo di `registra_decisione_afk()`. Prima di pubblicare confronta l'ID dell'evento con quello dell'episodio ancora corrente; se non coincidono, non pubblica e registra un warning.
- I limiti delle intuizioni/desideri e il budget di 80 token della seconda sintesi restano invariati.
- Refetch GitHub e controlli statici testuali da completare dopo il commit documentale.
- Non eseguiti `py_compile`, test automatici, test GUI, test concorrenti o runtime Windows/LM Studio.

## Passaggio 115 — report Giardino completo, snapshot sincronizzato e frase AFK obbligatoria (23-12-2026)

- `isola_controllore.py` 1.8.8: la decisione AFK e il relativo snapshot vengono letti/scritti sotto `_mx_avanzamento`, condiviso con il tick Qt. Il report include nuovamente tipo, titolo ed estratto del materiale realmente letto, ma soltanto quando `risultato_giardino.completata` è vero. La consultazione è esplicitamente distinta dalla decisione del TAB AZIONE.
- Per gli episodi `attivita_tipo=giardino`, il report non viene accodato mentre il contesto Giardino è ancora aperto o prima che lo snapshot della decisione sia disponibile. Questo evita che la conclusione del passo Qt anticipi la fine del worker di consultazione.
- `isola_customtkinter.pyw` 1.8.42: dopo la conclusione della consultazione e la registrazione dello snapshot, riprova la consegna del report se l'episodio è già terminale. Se l'episodio termina più tardi, resta valido il normale percorso di pubblicazione.
- Il report di riposo non presume più che Emi sia presente o che Isola abbia scelto di restare con lui: riferisce la scelta effettiva di non avviare un'attività e riassume frase e motivazione registrate.
- `isola_pianificatore.py` 0.18.6: `frase`, già dichiarata tra le proprietà di `AFK_RESPONSE_SCHEMA`, è ora inclusa in `required`, insieme agli altri campi obbligatori.
- I limiti 18–30 parole / 220 caratteri di intuizioni e desideri e il budget di 80 token della seconda sintesi non sono stati modificati: restano scelte precedenti, fuori dal perimetro di questo passaggio.
- Snapshot sorgente Passaggio 115: commit `2fd030c7f824105e6a6a993a86f8fe43e9584b2e`; blob Controllore `0428798b3dede1a5205e405251faf01414d8a861`; blob Shell `5da20be0f2b318249e6cf104bb241475f249b3d6`; blob Pianificatore `cf05328c1961eb22737452749cc34d08fd5e55d6`.
- Refetch GitHub e controlli testuali mirati da completare dopo l'aggiornamento documentale. Nessun test Python, automatico, UI o runtime Windows/LM Studio eseguito.

## Passaggio 114 — report AFK come sintesi del TAB AZIONE (23-12-2026)

- `isola_controllore.py` 1.8.7: al momento della registrazione della decisione AFK, congela nell'episodio lo snapshot di decisione, attività, frase, motivazione e stato di avvio già mostrati nel TAB AZIONE. Il report usa questi dati come fonte primaria, evitando di ricostruire la scelta dai soli metadati dell'episodio o da una decisione AFK successiva.
- Il report in chat è una sintesi colloquiale in prima persona della scelta registrata. Aggiunge soltanto l'esito effettivo dell'episodio; non inserisce durata, orari o dettagli separati della consultazione del Giardino, né inventa motivazioni o sensazioni. Gli episodi storici senza snapshot mantengono un fallback sui metadati precedenti.
- La motivazione del report di riposo autonomo non viene più tagliata a 400 caratteri: il limite è allineato a 1200, come per la frase.
- `isola_conversazione.py` 0.5.41: per `solo_isola=True` e `origine=report_afk`, il contesto operativo ha un tetto dedicato di 6000 caratteri invece del limite generico di 1600. Gli altri turni non cambiano.
- Commit sorgente: `0a30a66de27ee81343dcb427182972733b9290d7`; blob Controllore `e6b85535dd52e0838e27bc46348c5658629f3238`; blob Conversazione `ae4a24dcb0bfc13085db015eb6937db0b0b3f39e`.
- Refetch GitHub e controlli testuali mirati da completare dopo l'aggiornamento documentale. Non eseguiti test Python, automatici, UI o runtime Windows/LM Studio.

## Passaggio 113 — allineamento intestazione del motore azioni (23-12-2026)

- `isola_azioni.py` 0.12.5: corrette le due dichiarazioni iniziali di versione, prima rimaste a 0.12.4 nonostante il codice contenesse già la modifica 0.12.5 per il tipo strutturato delle attività AFK.
- Nessuna modifica alla logica di `start_afk()`: la firma continua ad accettare `attivita_tipo` e l'episodio conserva `"giardino"` oppure `"generica"`.
- Commit sorgente: `e405bbee9a2eda63e94654aa867c48bc65832eb9`; blob aggiornato: `9926383f71e55dae65811d801a03a3fbfe04b64b`.
- Verificata la coerenza con `isola_customtkinter.pyw` 1.8.41, che passa `attivita_tipo`, e con `isola_controllore.py` 1.8.6, che inoltra la callback senza modificarne gli argomenti.
- Refetch GitHub del sorgente e dei documenti. Nessun test Python, automatico, UI o runtime Windows/LM Studio eseguito.

## Passaggio 112 — attività AFK obbligatoria nello schema strutturato (23-12-2026)

- `isola_pianificatore.py` 0.18.5, blob `7a534ede24c38b074f56d225542a285b6b31b017`: aggiunto `attivita` ai campi obbligatori di `AFK_RESPONSE_SCHEMA`. Il prompt già richiedeva il campo, ma lo schema strutturato lo lasciava facoltativo: Gemma poteva quindi restituire `azione=true` senza un'attività eseguibile.
- Il normalizzatore conserva la protezione esistente: se l'attività è vuota, l'avvio viene ancora bloccato e registrato come causa tecnica. Non viene inventata un'attività a partire dalla motivazione.
- Nessuna modifica al ciclo dei Pensieri: il codice già sospende i Pensieri quando l'episodio Giardino è operativo. Il mancato avvio impediva di raggiungere quella condizione.
- Snapshot del codice aggiornato: commit `00b4d73b6f62f81f61d377b16160ba908d94aada`.
- Refetch GitHub da eseguire dopo l'aggiornamento documentale. Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 111 — intuizioni più articolate e comprensibili (23-12-2026)

- `isola_cognitive_engine.py` 0.9.45, blob `3e8b1428da70979866155973ff6d3e4d75a9d58d`: il validatore `_is_micro_intuition()` ammette ora sintesi di 18-30 parole e massimo 220 caratteri.
- Lo schema JSON e le istruzioni dell'interprete chiedono una frase completa che chiarisca che cosa Isola ha colto, quale collegamento o relazione ha riconosciuto e quale significato assume per la comprensione, quando questi elementi emergono dal pensiero.
- Il prompt chiede di conservare dettagli e sfumature riconoscibili, senza riassumere l'intero pensiero, aggiungere spiegazioni non presenti o allungare artificialmente la frase.
- I DESIDERI restano invariati a 18-30 parole e massimo 220 caratteri. Lo stato interiore era già dimensionato a 220 caratteri nel Passaggio 110.
- Nessuna modifica alla UI, al ciclo di selezione o archiviazione, ai record storici, al numero di chiamate LLM o ai worker. Le intuizioni già salvate non vengono riscritte.
- Snapshot sorgente: commit `3785e916e44427cb4e4e0e1eba92f0cf1d525a5f`.
- Refetch GitHub finale dei tre file: blob verificati. Controlli testuali mirati: 9/9 superati.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La qualità delle nuove formulazioni va osservata nei prossimi cicli con Gemma4 locale.

## Passaggio 110 — desideri più articolati e meno telegrafici (23-12-2026)

- `isola_cognitive_engine.py` 0.9.44, blob `7e9534fe1b78ac3cb95a8f2d7451790a9d10dcab`: il validatore `_is_micro_desire()` ammette ora 18-30 parole e massimo 220 caratteri.
- Lo schema JSON e le istruzioni dell'interprete chiedono una frase completa in prima persona: deve chiarire che cosa Isola desidera e sviluppare il significato, il legame o il motivo soltanto quando emerge dal pensiero originale. Devono restare i particolari riconoscibili, senza aggiungere motivazioni o allungare artificialmente la frase.
- Il testo nello stato interiore non viene più tagliato a 140 caratteri: il limite è portato a 220, coerente con la nuova lunghezza massima.
- Le INTUIZIONI restano invariate a 7-14 parole e massimo 120 caratteri. Non vengono riscritte le tracce DESIDERIO già presenti; il nuovo formato si applica ai desideri generati dai cicli successivi.
- Nessuna nuova chiamata LLM, nessun worker e nessuna modifica alla UI.
- Snapshot sorgente: commit `3f71e5eada5656c4930525c22b2565e3c3d16af7`.
- Refetch GitHub finale dei tre file e 14 controlli testuali mirati su 14 superati; confermati prompt, limiti, stato interiore e allineamento documentale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La qualità delle nuove formulazioni va verificata osservando i prossimi desideri prodotti da Gemma4 locale.

## Passaggio 108 — sintesi dei desideri più chiare (23-12-2026)

- `isola_cognitive_engine.py` 0.9.43: la sintesi dei DESIDERI passa da 4-9 parole e 80 caratteri a 10-18 parole e 140 caratteri.
- Il prompt richiede una frase in prima persona che renda comprensibile cosa Isola desidera e, soltanto quando il pensiero lo esprime, perché. Vieta di aggiungere motivazioni o intenzioni non presenti nel pensiero e scoraggia slogan e frammenti telegrafici.
- Il validatore `_is_micro_desire()` applica i nuovi limiti. Il validatore delle INTUIZIONI resta invariato a 7-14 parole e 120 caratteri.
- Il tab Desideri continua a mostrare direttamente il testo persistito. Non vengono riscritte le tracce storiche e non sono aggiunti passaggi LLM o worker.
- Snapshot sorgente: commit `730ae0eaf86ef6a55a3df7f47b9644d2f990042f`; blob engine `713ee4ba20d9878254890b9e93d064717803e7a6`.
- Verificato tramite refetch GitHub e controlli testuali mirati. Non eseguiti `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio. La qualità delle nuove formulazioni deve essere osservata con Gemma4 locale.

## Passaggio 107 — sintesi delle intuizioni più chiare (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.42, blob `316462201c35cbaa101f702cff553bf03d01647c`.
- Snapshot del codice: `cebf6f469e2b20adb43c2c6bbe99688b0fe611c1`.

**Comportamento:**
- La sola sintesi delle INTUIZIONI passa da 4-9 parole / 80 caratteri a 7-14 parole / 120 caratteri.
- Il prompt chiede una frase breve ma comprensibile, che espliciti che cosa Isola ha colto e il collegamento o significato riconosciuto, senza riassumere tutto il pensiero.
- Vengono scoraggiati slogan, etichette astratte e frammenti telegrafici.
- La validazione e la generazione dei DESIDERI restano invariate: 4-9 parole / 80 caratteri.
- Le intuizioni storiche già archiviate non vengono riscritte; la nuova formulazione vale per le nuove tracce e per quelle successivamente rigenerate dal normale ciclo cognitivo.

**Controlli effettuati:** refetch GitHub e controlli testuali mirati su versione, prompt e validatore; verificata la separazione dei limiti delle intuizioni da quelli dei desideri.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio.

## Passaggio 106 — report colloquiale della scelta autonoma di riposo AFK (23-12-2026)

**Codice aggiornato:**
- `isola_customtkinter.pyw` 1.8.41, blob `c1ac61d377777377349b2ca85f4289310aff9da6`.
- `isola_controllore.py` 1.8.6, blob `acb70198c37ef4738b6422656bd1496211d1f036`.
- Snapshot del codice: `9d458c3ea41853b6e4819e0f532010e9651b8e59`.

**Comportamento:**
- Quando la decisione AFK è `tempo_libero`, Isola restituisce esplicitamente `azione=false`, la decisione è stata registrata correttamente, non esiste una causa tecnica, non è stato tentato un avvio e non è già attiva un'attività corporea, la scelta viene trattata come riposo autonomo.
- Il Controllore riutilizza la coda e la voce dei report AFK già esistenti. Il contesto del report contiene la frase e la motivazione già registrate e mostrate nel TAB AZIONE; non viene effettuata una seconda valutazione della decisione.
- Isola comunica in chat, in prima persona e con tono colloquiale, che per ora preferisce restare con Emi. Il messaggio non deve introdurre motivazioni, sensazioni o dettagli assenti dalla decisione originale.
- Se Emi sta scrivendo o la voce è occupata, il report resta nella coda esistente e viene ripreso dal normale dispatcher.
- Le attività condivise già in corso, gli avvii rifiutati, le risposte malformate e i blocchi tecnici/operativi non vengono classificati come riposo autonomo e non generano questo report.
- La scheda AFK può mostrare gli stati `report in attesa` e `report consegnato`, usando la stessa sincronizzazione già impiegata dagli altri resoconti.

**Controlli effettuati:** refetch GitHub finale dei due sorgenti e dei documenti; 12/12 controlli testuali mirati superati su gate, propagazione della decisione registrata, riuso della coda AFK, deduplicazione, aggiornamento dello stato, versioni, blob e snapshot.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento della voce e la qualità colloquiale del messaggio devono essere provati con Gemma4 locale.

## Passaggio 105 — separazione semantica di desideri e intuizioni (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.41, blob `614e154354cad2f5526e0338188947b44ff94311`.
- `isola_controllore.py` 1.8.5, blob `4dea20d23edbbb0d899d7b18a5909d1811071770`.
- `isola_finestra_qt_modificato.py` 1.8.28, blob `165fa0b667197ea261e5224ec7ee58b9218c67eb`.
- Snapshot del codice: `eebc64f3cee945d71780cfe343fcc87a22771c15`.

**Comportamento:**
- L'interprete semantico restituisce due booleani indipendenti: `ha_intuizione` e `ha_desiderio`. Entrambi possono essere veri nello stesso pensiero.
- Ogni dimensione ha una propria sintesi breve in prima persona (4-9 parole, massimo 80 caratteri); una sintesi non valida annulla soltanto la relativa traccia.
- Il Motore Cognitivo salva record distinti nello stesso JSONL storico, con `trace_type=INTUIZIONE` oppure `trace_type=DESIDERIO`. Il consolidamento confronta soltanto record dello stesso tipo.
- `category_free` non decide più da solo il tipo dei record nuovi. Il tipo esplicito prevale; i record storici senza `trace_type` mantengono il riconoscimento legacy basato su `category`/`category_free`.
- Il TAB Intuizioni e il TAB Desideri, il Controllore e le statistiche distinguono i due tipi. Il recupero della traccia interna usata come intuizione seleziona soltanto record INTUIZIONE; stato interiore e materiali narrativi mantengono entrambi con etichette corrette.
- Nessuna seconda chiamata LLM, nessun worker aggiuntivo e nessuna migrazione automatica dei record storici ambigui.

**Controlli effettuati:** refetch GitHub dei tre sorgenti e dei documenti; controlli testuali mirati su prompt, parsing, validazione, doppio salvataggio, separazione del consolidamento, compatibilità legacy, filtri UI/Controllore e versioni/blob.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test su JSONL reale, UI o runtime Windows/LM Studio. I record storici ambigui non vengono riclassificati automaticamente perché le sole etichette legacy non consentono di stabilire con certezza se fossero desideri o intuizioni.

## Passaggio 104 — correzione SyntaxError nel prompt di validazione racconto (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.40, blob `978de3e51e682c34614c56b11f620454f383646e`.
- Commit sorgente: `c1509393d56c46c98bd3d5d627fc08356a502f3f`.

**Correzione:**
- Chiusa correttamente la stringa Python che completa lo schema JSON del prompt in `valida_racconto`. La riga terminava con una virgoletta doppia senza la virgoletta singola di chiusura, causando `SyntaxError: unterminated string literal` durante l'importazione del modulo.
- Il testo del prompt, lo schema JSON richiesto e il comportamento della validazione restano invariati; la modifica è soltanto sintattica.

**Controlli effettuati:** refetch GitHub del sorgente prima della modifica; sostituzione mirata della riga; refetch successivo del sorgente e verifica della versione 0.9.40 e della chiusura della stringa. Documentazione riallineata al commit sorgente.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Dopo l'aggiornamento, l'avvio locale deve confermare che l'importazione prosegue oltre questo punto.

## Passaggio 103 — retention completa degli archivi JSONL evento (23-12-2026)

**Codice aggiornato:**
- `isola_giardino.py` 1.35.0, blob `d77168218e117b48b440715185074d3c4bc10219`.
- `isola_customtkinter.pyw` 1.8.40, blob `9940551d3129ed5cef6cec93bba3320c015e62b8`.
- `isola_conversazione.py` 0.5.40, blob `296d250013f6cfc7ae4d2d8cd43936a982214517`.
- Snapshot codice: `1938a77acd2cdec2634c60c5e05c7a70caaa888e`.

**Correzioni:**
- `attivita_isola.jsonl`: massimo 500 righe. La scrittura conserva la coda precedente e aggiunge il nuovo evento con sostituzione atomica; la lettura della coda procede a ritroso in blocchi, senza caricare l'intero storico in memoria. Il lock è condiviso fra le istanze di `ArchivioGiardino` nello stesso processo.
- `isola_posizione_log.jsonl` e `isola_rifiuti.jsonl`: massimo 500 righe ciascuno. L'helper legge soltanto la coda necessaria, poi sostituisce atomicamente il file; non usa più `read_text()` sull'intero archivio a ogni evento.
- `isola_tool_audit.jsonl`: resta attivo il limite di 5 MiB. Dopo ogni registrazione vengono mantenuti al massimo i cinque archivi ruotati più recenti; gli archivi più vecchi vengono eliminati sotto lo stesso lock che protegge la rotazione.
- Rimangono invariati i limiti già presenti: `isola_thoughts.jsonl` 100 record, `isola_intuizioni.jsonl` 50 e `isola_web_searches.jsonl` 100. `isola_actions.jsonl` e `isola_world_events.jsonl` restano legacy/non scritti.
- Le retention si applicano al successivo evento scritto: non viene eseguita una pulizia distruttiva immediata all'avvio.

**Controlli effettuati:** refetch GitHub dei tre sorgenti; controlli testuali mirati su versioni, limiti, lock, lettura della sola coda, rimozione della vecchia riscrittura integrale, rotazione e regex dei nomi archivio. Documentazione aggiornata con blob e snapshot correnti.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti su filesystem, prova di rotazione con archivi reali, UI o runtime Windows/LM Studio.

## Passaggio 102 — retention degli archivi evento (23-12-2026)

**Codice aggiornato:**
- `isola_customtkinter.pyw` 1.8.39, blob `cf6c0a5401d142c5ba97e678506526113451ef81`.
- Commit sorgente: `d94cd2d63751c2cdeb3bbaa76cd386a12775a1f0`.

**Correzioni:**
- Introdotto il limite condiviso `LIMITE_RIGHE_ARCHIVI_EVENTI = 500`.
- `isola_posizione_log.jsonl` conserva al massimo le ultime 500 righe. La retention viene applicata quando cambia la firma dell'audit, non a ogni tick.
- `isola_rifiuti.jsonl` usa lo stesso percorso di scrittura limitata e conserva al massimo le ultime 500 righe.
- Il read-modify-write dei due archivi è serializzato da un lock del CicloPonte; la sostituzione avviene tramite file temporaneo.
- Le righe storiche sono conservate come testo, senza reinterpretare o riscrivere i record JSON preesistenti. Gli errori di I/O vengono registrati e non devono causare la sostituzione volontaria dello storico con un archivio vuoto.

**Controlli effettuati:** refetch GitHub dei sorgenti prima della modifica; sostituzioni vincolate a occorrenze univoche; pubblicazione del sorgente e aggiornamento della tabella versioni/blob.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti, test su archivi JSONL reali, UI o runtime Windows/LM Studio. La retention effettiva va verificata sul runtime dopo l'aggiornamento.

## Passaggio 101 — selezione delle micro-intuizioni (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.39, blob `fa01c9cd6cdf68615e1c10d44c499c1ec105306a`.
- Commit sorgente finale: `7bb8e2b5b3169ebba14ef3314e330bdab21e7b9c`.

**Correzioni:**
- L'interprete semantico deve restituire `ha_intuizione` come booleano. `false` è un esito valido per pensieri descrittivi, sensoriali, cronachistici o privi di un collegamento/dubbio significativo; in quel caso spinta e sintesi non vengono salvate.
- Una nuova scheda richiede `ha_intuizione is True` e una micro-sintesi valida: 4-9 parole, massimo 80 caratteri. Le frasi fuori limite vengono rifiutate, non tagliate.
- Il prompt chiede un lampo autonomo (domanda, dubbio, ipotesi o collegamento non ovvio), non un riassunto del pensiero.
- All'avvio `_migrate_legacy_intuitions()` archivia in stato `ARCHIVED` le vecchie schede attive oltre 80 caratteri o 9 parole. Conserva integralmente `intuition_desire`, assegna `archived_at` e `archive_reason=legacy_long_intuition`; non elimina né riscrive il testo. La migrazione è idempotente: le schede già archiviate non vengono modificate.
- La UI Qt non è stata modificata: le vecchie voci restano consultabili nel gruppo Archiviate, normalmente chiuso. Il motore già esclude i record ARCHIVED dalla selezione delle intuizioni attive.

**Controlli effettuati:** refetch del sorgente prima e dopo le modifiche; verifica mirata di versione, schema booleano, gate di archiviazione, limiti 4-9 parole/80 caratteri, assenza del troncamento e migrazione conservativa. Le espressioni regolari per il conteggio parole sono state ricontrollate dopo la prima pubblicazione. Il prompt produce ora uno schema JSON valido anche con i campi opzionali: separatori e virgole sono condizionati ai contesti Giardino, Racconto e Traccia, senza virgola finale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test di migrazione su un archivio reale, test UI o runtime Windows/LM Studio. La qualità della selezione semantica deve essere osservata con Gemma4 locale; la migrazione va verificata sul JSONL effettivo prima di considerarla confermata sul runtime.

## Passaggio 100 — robustezza JSON, budget token e archivi (23-12-2026)

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.38, blob `18a4b5480a780b946ee42ed5e7733a7fcedb26c5`.
- Commit sorgente finale: `8c72724415262d7716f57de04b5524abc6ec0791`.

**Correzioni:**
- Aumentati i budget di generazione: rielaborazione suggestione 600 → 2000 token; scrittura passaggio 600 → 2200; revisione integrale 5000 → 8000.
- La validazione finale dichiara uno schema JSON esplicito, accetta anche `controlli` come oggetto equivalente, normalizza gli accenti prima del controllo delle sei voci.
- Validazione finale: il manoscritto resta integrale; oltre 40000 caratteri la richiesta si ferma con diagnostica, senza certificare un estratto. Dossier, diario e note hanno limiti espliciti.
- Confronto delle revisioni: le due versioni sono mantenute integrali, ma se superano il budget prudenziale complessivo la richiesta viene sospesa invece di inviare contenuti parziali.
- I tre metodi di aggiornamento intuizioni acquisiscono `LOCK_INTUIZIONI` anche quando ricevono `records=None`; la memoria interna legge sotto lo stesso lock e ignora anche `archived_at`.
- Il log web usa un lock dedicato e lettura strict: un errore I/O non viene trasformato in archivio vuoto da sovrascrivere.
- Corretti confronto ID troncato nella coda Giardino, fallback della categoria vuota, race sullo stat dei documenti, doppio `@staticmethod` e formattazione dei blocchi opzionali del prompt semantico.
- La dipendenza di `IsolaCognitiveEngine` dai metodi di `Cognizione` è intenzionale: il runtime istanzia la sottoclasse `Cognizione`; non è stata introdotta una seconda implementazione autonoma.

**Controlli effettuati:** refetch del sorgente prima della modifica; sostituzioni vincolate a occorrenze univoche o al metodo interessato; controlli testuali interni su versione, budget, lock, schema e helper. Da completare il refetch finale di tutti i file e i controlli statici Python.

**Correzione dopo il primo refetch:** il JSON base dell'interprete non chiude più l'oggetto prima dei campi opzionali Giardino/Racconto/Traccia; la chiusura viene richiesta una sola volta alla fine del prompt. Blob finale del sorgente: `7428efc3ebd5f8aeb00b42c73a82905c9aa907cc`.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti reali, test filesystem, GUI o runtime Windows/LM Studio. I nuovi budget e la resa JSON devono essere verificati con Gemma4 locale.

## Passaggio 96 — sintesi stabile delle intuizioni

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.36, blob `2074a3b427628707bf1aa73cb25129446a51469a`.
- `isola_finestra_qt_modificato.py` 1.8.26, blob `5733595537243922d804034474ea864e71853f82`.
- Snapshot sorgenti: `ae17757755677327ab7062357b8ea973c25d7103`.

**Correzioni:**
- Il prompt dell'interprete richiede una sola frase breve in prima persona, fedele al nucleo dell'intuizione e con limite di 180 caratteri.
- La sintesi viene normalizzata e limitata nel Motore Cognitivo su confine di parola, con ellissi quando serve. Anche il fallback dal pensiero grezzo rispetta lo stesso limite.
- Il consolidamento aggiorna rinforzi, tema ed emozione senza sovrascrivere una formulazione già presente nella scheda; la formulazione viene inizializzata soltanto se mancante.
- Il TAB Intuizioni mostra direttamente `intuition_desire`: rimossi la seconda sintesi Qt, il taglio basato sulla punteggiatura e la cache dedicata.

**Controlli effettuati:** refetch GitHub dei due sorgenti e verifica mirata di versioni, prompt, limite, preservazione del testo consolidato, rimozione del sintetizzatore Qt e aggiornamento della tabella documentale.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento effettivo della formulazione in prima persona va verificato con il modello locale.



## Passaggio 87 — note di Emi, lock del confronto e stati UI

**Codice aggiornato:**
- `isola_giardino.py` 1.24.0, blob `c589cad25043bace464a63696dde9e60cd6f27dc`.
- `isola_finestra_qt_modificato.py` 1.8.22, blob `19ea643a8473ae26a190259d40dd61182994a098`.
- Snapshot sorgenti codice: `221b370619f07a53311e66c034e401a6e0a367b9`.

**Correzioni e controlli statici:**
- `VALUTAZIONE_NOTA_EMI` è ammessa dal registro delle attività. Il percorso AFK può quindi registrare l'esito della valutazione dopo il salvataggio dei metadati senza sollevare il precedente `ValueError`.
- `concludi_confronto_note_emi()` protegge con `_lock_suggestioni` l'intera sequenza di lettura, aggiornamento delle note, diario, metadati e rollback in caso di errore.
- La UI Qt distingue attesa del confronto, valutazione in corso, valutazione salvata e valutazione non disponibile. Espone decisione e motivazione quando presenti.
- Riallineata anche la costante `VERSIONE` di `isola_giardino.py` alla versione documentata.

**Controlli statici:** 14/14 asserzioni mirate positive dopo refetch finale: versioni e blob, ammissione dell'operazione, lock esteso all'intero metodo, rollback incluso nella sezione critica, quattro stati UI e allineamento documentale.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti reali, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 86 — gate atomico tra il ritorno di Emi e le operazioni del Giardino

**Codice aggiornato:**
- `isola_controllore.py` 1.8.3, blob `a369a1e9de0a9a8ff74a95d05bd8141544e6a21f`.
- `isola_giardino.py` 1.23.0, blob `79ebd1127a524263e736169bcd208167a0fd7771`.
- `isola_customtkinter.pyw` 1.8.32, blob `01f75ba2c68d54d2ced7a58b0616e64283366db8`.
- Snapshot sorgenti: `536e39c49ff95ad091d3e943f921018f66ff35bc`.

**Correzioni e controlli statici:**
- `segnala_attivita_chat()` e le scritture AFK condividono `_mx_commit_giardino`. L'ordine di acquisizione è deterministico e il lock copre soltanto la singola funzione di persistenza, non letture o generazioni.
- Il gate verifica ID, requester, tipo attività, presenza nel Giardino e stato chat. COMPLETATO resta ammesso per l'episodio fisico; ANNULLATO e ID sostituiti vengono rifiutati.
- Le 25 invocazioni di mutazione/registro nel worker AFK sono passate attraverso l'API del Controllore. La registrazione della lettura in `consulta_materiale_testuale()` usa `write_guard`.
- La pubblicazione del risultato e la consegna al Motore Cognitivo sono protette dallo stesso gate: non vengono accodate dopo l'acquisizione del messaggio di Emi.
- La scrittura già autorizzata termina prima che il messaggio venga acquisito; le successive non iniziano. Il worker rilascia comunque il contesto nel `finally`, così i Pensieri riprendono soltanto dopo l'uscita effettiva.

**Controlli statici:** 25/25 asserzioni mirate positive dopo refetch finale: versioni e blob, lock condiviso, ordine di acquisizione, validazione episodio, trattamento di COMPLETATO/ANNULLATO, copertura delle mutazioni, registro lettura, consegna cognitiva, lock assente durante generazione e rilascio nel finally.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti reali, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 84 — separazione della consultazione AFK dal passo fisico

**Codice aggiornato:**
- `isola_customtkinter.pyw` 1.8.31, blob `e538a8a444683eb09845986a63bd168d27b4d930`.
- `isola_finestra_qt_modificato.py` 1.8.21, blob `b3335a4790fabbf9e98013d593822d921611a4b9`.
- `isola_controllore.py` resta 1.8.2: riuso delle API `entra_giardino()`, `esci_giardino()` e del gate `giardino_operativo`.
- Snapshot sorgenti: `956fb8065a1582951b10a4e345ea04823e6af7c6`.

**Correzioni e controlli statici:**
- La consultazione AFK dichiara la presenza operativa nel Giardino all'avvio e la rilascia nel `finally`, anche su ritorno anticipato o eccezione.
- Lo stato COMPLETATO dell'episodio fisico non viene più scambiato per annullamento del worker documentale. ID diverso o stato ANNULLATO interrompono ancora il worker.
- Pubblicazione degli stati consentita sullo stesso episodio anche dopo il completamento fisico, senza scrivere su un episodio sostituito.
- Il gate dei Pensieri resta attivo attraverso la presenza esplicita quando il timer Qt termina prima del worker; se il worker termina prima, resta attivo l'episodio AFK non terminale.
- La UI mantiene la scheda della consultazione visibile dopo il completamento fisico e la rimuove quando termina anche il contesto operativo.
- Nessuna modifica a durata, piano o logica del motore Azioni.

**Controlli statici:** 14/14 asserzioni mirate positive dopo refetch finale: versioni, ingresso/uscita dal contesto nel finally, semantica degli stati COMPLETATO/ANNULLATO, identità episodio, interruzione al ritorno di Emi, pubblicazione degli stati dopo il completamento fisico, gate Pensieri, visibilità UI e allineamento documentale.


**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 83 — interruzione coerente delle consultazioni AFK del Giardino

**Codice aggiornato:**
- `isola_controllore.py` 1.8.2, blob `4f04d1e1464bc60c58e52b6cd8135c3f4103ddff`.
- `isola_customtkinter.pyw` 1.8.30, blob `63fc2ce11ae5d4683292c135f7bf66fc42193ba7`.
- `isola_finestra_qt_modificato.py` 1.8.20, blob `cf0816f33ed9a71477dad400b54113c38a28bafd`.
- Snapshot sorgenti: `afcb05402cceb16c8f4729e7d2e43dfd0f16441a`.

**Correzioni e controlli statici:**
- L'annullamento controlla sotto il lock di avanzamento che episodio, richiedente e tipo siano quelli attesi; gli episodi terminali o sostituiti restano intatti.
- Il ritorno di Emi durante il lavoro AFK Giardino chiude l'episodio con stato ANNULLATO, azzera la sospensione e salva il resoconto fuori dal lock.
- AFK OFF non annulla un'iniziativa già avviata; blocca soltanto quelle future.
- L'assenza di materiale leggibile e gli errori hanno stati UI distinti; il messaggio di errore conserva tipo e titolo reali del materiale.
- Il controllo statico finale comprende versioni, presenza del metodo di annullamento, guardie ID/tipo/stato, uso del lock, reset dei latch, persistenza del resoconto, semantica AFK OFF, stato senza materiale, classificazione corretta degli errori, visualizzazione Qt e coerenza dei documenti.

**Controlli statici:** 16/16 asserzioni mirate positive dopo refetch finale dei tre sorgenti: versioni, guardie dell'episodio, lock, annullamento, reset della sospensione, persistenza del resoconto, semantica AFK OFF, stati consultazione e visualizzazione Qt. Refetch dei documenti e blob coerenti con lo snapshot codice.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 82 — arresto sicuro del contesto Giardino

- `isola_controllore.py` 1.8.1 sincronizza `entra_giardino()` con il lock dell'attività: una nuova presenza non può essere aperta dopo l'inizio della chiusura.
- `imposta_pensieri_abilitati(True)` non riabilita il flusso quando `_chiuso` è impostato; un secondo controllo copre la race tra verifica e riattivazione.
- `chiudi()` conserva il contesto Giardino se uno o più worker risultano ancora vivi e restituisce False, mantenendo i Pensieri disabilitati. Solo dopo la conferma che tutti i worker registrati sono terminati azzera attività e presenza Giardino sotto lo stesso lock.
- La pulizia è idempotente: chiamate successive a `chiudi()` trovano il contesto già rilasciato. Non modifica file narrativi, manoscritti o diario.
- Il contratto resta valido per i worker futuri solo se questi vengono registrati nel Controllore tramite il sistema condiviso di avvio worker. Non è stato introdotto in questo passaggio un worker narrativo autonomo.

**Controlli statici:** 9/9 verifiche finali positive dopo refetch di codice e documenti: versione, lock ingresso, doppio controllo di riattivazione Pensieri, conservazione del contesto con worker vivi, pulizia solo dopo arresto completo, aggiornamento di entrambe le documentazioni e dichiarazione esplicita dei test non eseguiti.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 81 — allineamento versione e audit del ciclo Giardino

**Codice aggiornato:**
- `isola_giardino.py` 1.22.0: la costante pubblica `VERSIONE` è ora allineata all'intestazione del modulo. Nessuna modifica alla logica dell'archivio.
- Snapshot sorgenti: `469384f642a706b39c683d077187fd067bfd3931`.

**Audit statico del ciclo autoriale e della presenza nel Giardino:**
- `aggiorna_fase_racconto()` accetta soltanto le fasi dichiarate; impedisce transizioni dirette mentre il racconto è in PAUSA e richiede una motivazione per riaprire un racconto COMPLETATO.
- `metti_racconto_in_pausa()` rifiuta racconti già in pausa o completati e conserva fase precedente e punto di ripresa. `riprendi_racconto()` opera solo da PAUSA, ripristina una fase valida e registra la ripresa nel diario.
- Le API di applicazione di ideazione, passaggi, riflessioni, valutazioni e revisioni verificano contesto in sola lettura, identità del racconto e contenuto atteso; le operazioni di modifica controllate usano il lock dell'archivio e, dove previsto, impronte SHA-256 e snapshot.
- Il Controllore mantiene la presenza logica nel Giardino durante IN_CORSO e IN_PAUSA. `concludi_attivita_giardino()` marca l'attività come COMPLETATA e rilascia il contesto; `esci_giardino()` rilascia anche lo stato osservabile.
- Il ciclo Pensieri consulta il gate `_nel_giardino_operativo()`: durante il Giardino interrompe la generazione e `svuota_pensieri()` non consuma la coda già pronta. All'uscita i pensieri accodati tornano disponibili.
- Il contratto del Controllore per un worker narrativo autonomo è presente; il worker narrativo autonomo separato non è ancora implementato. Non va confuso con il ciclo AFK di consultazione già esistente.

**Controlli statici:** verificati dopo refetch dei sorgenti e dei documenti: versione dichiarata/costante, guardie di fase, persistenza della pausa/ripresa, controlli di identità e impronte, lock, rilascio del contesto, gate dei Pensieri e riferimenti documentali.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio. La qualità delle generazioni e la corretta esperienza visiva restano da collaudare sul PC.

## Passaggio 80 — correzioni bloccanti e coerenza del ciclo autoriale

**Codice aggiornato su `main`:**
- `isola_giardino.py` 1.22.0, blob `eedb9b11f7dbf297216c99d0b344a5783064e3a8`.
- `isola_cognitive_engine.py` 0.9.31, blob `a3191018e1acf13422c8b442bf60f2b34a821125`.
- `isola_finestra_qt_modificato.py` 1.8.19, blob `401b45726fa6a5bb0c1db8a71205f94e698d63e6`.
- Snapshot sorgenti: `d5d7d8800ce80275980f43d737746802c692c5fc`.

**Correzioni:** accesso sicuro alla riflessione precedente; dossier di ideazione incluso nel prompt di scrittura; lock condiviso sulle due API che modificano il registro delle note; creazione di `innesco.md` per i racconti creati manualmente; suggerimento di pausa Qt letto dai metadati realmente persistiti.

**Nota sul flusso delle note:** la semplice ricezione di una nota non sblocca la scrittura. Il Passaggio 79 è già presente su `main`: AFK valuta la nota e applica una delle tre decisioni autoriali prima di ideazione/scrittura.

**Audit storico Passaggio 78:** verificato sul commit `98b128a511a9f5bf5c7af1a08006eeddae1e2a7a`. Blob corretto di `isola_cognitive_engine.py`: `e36619192799363ba20931bf098b8c930ff3f216`. Blob di `isola_giardino.py` confermato: `25a72cf2fde9ba7a6f3ac37a7bc4fec22cd87649`.

**Controlli statici:** 14/14 verifiche mirate positive dopo refetch finale: versioni e blob, guardia sul dizionario della riflessione, rimozione dell'accesso errato `.get()` su stringa, dossier di ideazione nel prompt, lock delle due API, creazione di `innesco.md`, chiave Qt coerente con i metadati, snapshot e audit storico del Passaggio 78.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 79 — integrazione AFK e Qt delle note di Emi

**Codice:**
- `isola_giardino.py` 1.21.0, blob `2c3fed80ca7f14069914a97aa4d4572fab36f684`.
- `isola_cognitive_engine.py` 0.9.30, blob `f4983c42cf1107bcbc4a52382a0ba8a1439a6c68`.
- `isola_customtkinter.pyw` 1.8.29, blob `b2b742605045f8947426b348950b63d969eeba49`.
- `isola_finestra_qt_modificato.py` 1.8.18, blob `8f6d4a4b75d1e5ad17dc36cb1be218b7c76c0084`.
- Snapshot sorgenti: `e158c80f2cde3ac348bceeff27eb9105e87a1eb2`.

**Controlli statici:** 19/19 verifiche mirate positive dopo refetch: versioni e hash, transizioni per le tre decisioni, valutazione AFK prima della scrittura, una nota per episodio, stop in caso di valutazione assente, blocco per confronto aperto, filtro delle note accolte nel prompt di scrittura, visualizzazione Qt di stato e motivazione, conferma esplicita del confronto.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 78 — registro e valutazione autoriale delle note di Emi

**Codice:**
- `isola_giardino.py` 1.20.0, blob `25a72cf2fde9ba7a6f3ac37a7bc4fec22cd87649`.
- `isola_cognitive_engine.py` 0.9.29, blob `e36619192799363ba20931bf098b8c930ff3f216`.
- Snapshot sorgenti: `98b128a511a9f5bf5c7af1a08006eeddae1e2a7a`.

**Controlli statici:** 13/13 asserzioni mirate positive dopo refetch: versioni, ID nota, stato pendente, assenza di accoglimento automatico, filtro pendenti, decisioni ammesse, idempotenza, motivazione, impronta SHA-256 e proposta cognitiva non applicata.

**Nota di sequenza:** il collegamento al ciclo AFK e la visualizzazione Qt sono stati completati nel Passaggio 79. Le note preesistenti non vengono retroattivamente ricostruite nel registro.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 77 — controlli Qt di pausa e ripresa del racconto

**Codice aggiornato su `main`:**
- `isola_finestra_qt_modificato.py` 1.8.17, blob `d189fba63099807d6ba8fc754c611ebcf25b16a4`.
- Snapshot sorgenti: `86965e536afe135abd0bd4acc47db599ec1fad25`.

- Il TAB Giardino mostra lo stato persistito e i pulsanti per mettere in pausa o riprendere il racconto. Le abilitazioni rispettano le fasi: pausa esclusa per PAUSA e COMPLETATO; ripresa ammessa solo in PAUSA.
- La pausa richiede un punto di ripresa e usa l'API dell'archivio. La ripresa ripristina la fase e comunica il punto salvato.
- La ripresa non lancia direttamente scrittura, LLM o worker. Il manoscritto resta in sola lettura; note e diario continuano a essere gestiti dalle API esistenti.
- La lettura del manoscritto e l'invio delle note di Emi erano già presenti e restano invariati.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio.

## Passaggio 76 — normalizzazione apostrofo nelle destinazioni AFK

**Codice aggiornato su `main`:**
- `isola_pianificatore.py` 0.18.2, blob `c44bbe7ddeb581b49b55d0649f5085b21aecf73f`.
- Snapshot sorgenti: `f58793efe76ec059a9518c0a9d4da80312a4f472`.

- Corretto il nome stanza nel prompt AFK: `giardino d'inverno`, con apostrofo ASCII canonico.
- `sanitize_afk()` normalizza `’` e `‘` in `'` prima del confronto con `AFK_ALLOWED_ROOMS`. La whitelist resta invariata.
- La correzione interessa il solo campo strutturato `luogo`; non altera la frase o gli altri campi della decisione.

**Controlli statici:** verificati versione e costante `PLANNER_VERSION`, grafia canonica del prompt, ordine della normalizzazione prima della whitelist e assenza della variante tipografica nella destinazione del prompt.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio. Non è stato eseguito un test runtime con una risposta AFK reale.

## Passaggio 75 — ciclo autoriale continuativo

**Codice aggiornato su `main`:**
- `isola_cognitive_engine.py` 0.9.28, blob `f8c801aec7a98efa288a87ef95814057e1d00c28`: riflessione autoriale dopo la rilettura e scelta vincolata del prossimo intervento.
- `isola_giardino.py` 1.19.0, blob `4d602cc183420e1d69d2c7f1528723403ad650b6`: verifica SHA-256 e salvataggio della riflessione nel diario e nei metadati; una nota di Emi sblocca la scelta di approfondimento e la ripresa azzera la pausa autoriale.
- `isola_customtkinter.pyw` 1.8.28, blob `880b7f8fce9bde9cbf2241704b0844d80179389b`: collegamento al ciclo AFK dopo la rilettura critica; applica e rispetta la pausa scelta e attende il contributo di Emi quando richiesto.
- `isola_finestra_qt_modificato.py` 1.8.16, blob `dda22274183aafd5ab790d42c5ceed0ca372c0a9`: stati visibili della riflessione, pausa autoriale, attesa di Emi e prossimo intervento.
- Snapshot sorgenti: `3d2651b6bc991e3d21dd9e327ee898c36e832105`.

**Controlli statici:** 38/38 asserzioni mirate positive dopo refetch dei quattro sorgenti e dei documenti: versioni, contratto della riflessione, vincoli sulla prossima azione, impronta, persistenza, applicazione della pausa, attesa e sblocco dopo una nota di Emi, integrazione AFK e stati Qt.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio.

## Passaggio 74 — ideazione del progetto narrativo

**Codice aggiornato su `main`:**
- `isola_cognitive_engine.py` 0.9.27: proposta strutturata di ideazione, non salvata dal motore.
- `isola_giardino.py` 1.18.0: validazione di fase e impronta dell'innesco, salvataggio del dossier e transizione a BOZZETTO.
- `isola_customtkinter.pyw` 1.8.27: integrazione nel ciclo AFK per progetti INNESCO/IDEAZIONE.
- `isola_finestra_qt_modificato.py` 1.8.15: stati visibili di ideazione.
- Snapshot del codice: `6d90875545910a7dee5043358754d247e0650b6b`. Blob SHA riportati nella tabella iniziale.

**Controlli statici:** 30/30 asserzioni mirate positive dopo refetch dei quattro sorgenti e dei documenti: versioni, fasi ammesse, dossier, impronte, idempotenza, rollback, ciclo AFK, registro e stati Qt.
**Non eseguiti:** `py_compile`, test automatici, filesystem, GUI o runtime Windows/LM Studio. Il comportamento effettivo del modello e il salvataggio su disco vanno provati sul PC.

## Correzioni di audit del Passaggio 73 — dossier e registro

**Codice aggiornato su `main`:**
- `isola_giardino.py` 1.17.0, blob `42b2cd67028c63742a1bb9d1960f5f4d0fbdcba4`.
- `isola_cognitive_engine.py` 0.9.26, blob `f0a691df68fb366993bfa4ca3c75e5ead70202c3`.
- `isola_finestra_qt_modificato.py` 1.8.14, blob `7b62c5b250f17369337d493e7a526d7656eb6628`.
- `isola_pianificatore.py` 0.18.1, blob `878254f9d37af981c5b4667f5e909535019bef93`.
- Snapshot del codice: `39908cefd3c5ae421540ff227bd15d52769a64b8`.

**Correzioni applicate:** whitelist `REVISIONE_RACCONTO`; lettura e propagazione del dossier `innesco.md`; newline effettivi nel prompt `story_context`; intestazione della revisione verificata per uguaglianza esatta; provenienza `giardino` ammessa in Qt; apostrofo normalizzato nel prompt del pianificatore.

**Timer:** il polling Qt resta a 150 ms in assenza di un valore alternativo esplicitamente definito. Il ritardo di 350 ms del worker è separato e invariato.

**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.

## Passaggio 73 — dalla suggestione al progetto narrativo

**Codice su `main`:**
- `isola_cognitive_engine.py` 0.9.25, blob `5768c757961f8e8537517442e0a216de9430fb23`.
- `isola_giardino.py` 1.16.0, blob `7e8d9a62965c67ee8c0dea32cf5cacded30ffca2`.
- `isola_customtkinter.pyw` 1.8.26, blob `5501061f714ab6c83f93e2a7ffe1ce2cdd87fc22`.
- `isola_finestra_qt_modificato.py` 1.8.13, blob `80b84eb720fb4c12cd9806d66fbb27b3fa7a8a1b`.
- Snapshot del codice: `bfe283da7b0cdaa89b2f07ca63018f62da04c091`.

**Controlli statici:** 17/17 asserzioni mirate positive dopo refetch: contratto cognitivo della decisione `sviluppa`, validazione nell'archivio, verifica della suggestione non modificata, idempotenza del collegamento, creazione del progetto `INNESCO`, file `innesco.md`, collegamento tra identificativi, registro dell'operazione, ciclo AFK e stati Qt.

**Comportamento:** la decisione `sviluppa` è distinta da `mantieni`, `rielabora` e `metti_in_disparte`. Quando Isola la sceglie, viene creato un progetto separato, ancora privo di capitoli. La suggestione di origine resta conservata e passa allo stato `SVILUPPATA`. Nessun nuovo motore, worker o canale LLM.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 72 — rilettura comparativa della revisione autoriale

**Codice su `main`:**
- `isola_cognitive_engine.py` 0.9.24, blob `0d4111f633d3bac16e1d9cf7cc2cb20a1a198b13`.
- `isola_giardino.py` 1.15.0, blob `7737330b3921e276f8053f11f19a3f670c188c93`.
- `isola_customtkinter.pyw` 1.8.25, blob `8a399a4ba4f9df97ad41b68d50e9039c4f976c87`.
- `isola_finestra_qt_modificato.py` 1.8.12, blob `87dfa60a9f970acf2329b9b493900066e9b775a8`.
- Commit codice: `eb22a29a6f63fec49a5c64790cb2d5b5e991ba04`.

**Controlli statici:** 15/15 verifiche mirate positive dopo refetch: metodo cognitivo, schema decisionale, lettura snapshot, controlli SHA-256 su testo/versione/critica, persistenza idempotente dell'esito, consumo del flag pendente, priorità nel Giardino, integrazione AFK, registrazione attività, stati Qt e versioni.

**Comportamento:** l'esito `valida` conferma che la revisione ha affrontato le criticità, ma non chiude il racconto. L'esito `richiede_ulteriore_revisione` registra i problemi rimasti e consuma il flag automatico: nessuna nuova riscrittura parte da sola. Entrambi restano in fase REVISIONE in attesa del distinto passaggio di validazione o di una decisione successiva.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 71 — revisione autoriale del manoscritto

**Codice integrato su `main` tramite PR #12:**
- `isola_cognitive_engine.py` 0.9.23, blob `9a8ff27db194ec402c635ee27326d300e9ab28c2`.
- `isola_giardino.py` 1.14.0, blob `f7dc303ca77521401b113e211d4be84fd0dc3a53`.
- `isola_customtkinter.pyw` 1.8.24, blob `55ae6c0161c0bb9b5874653a3da91f394771d535`.
- `isola_finestra_qt_modificato.py` 1.8.11, blob `8860c515d5388f9aa070eb935020b8976ae4c38f`.
- Snapshot del codice: `c72db5c3eabe2a598f6debe70e5032f79cf802fc`.

**Controlli statici sul branch:** 15/15 asserzioni di coerenza positive dopo refetch dei sei file.\n\n**Verifiche da completare nell'ambiente locale:**
- Verificare che il motore produca una proposta integrale non salvata solo per una critica `richiede_revisione`.
- Verificare che l'archivio rifiuti proposte con ID, titolo, testo o valutazione cambiati.
- Verificare che la versione precedente venga conservata prima della sostituzione e che la fase resti `REVISIONE`.
- Verificare che AFK interrotto o ritorno di Emi impediscano il salvataggio.
- Verificare la visualizzazione degli stati nel pannello Attività Qt.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio. Il branch è dedicato e non modifica `main`.

## Passaggio 67 — rielaborazione autoriale versionata delle suggestioni

**Codice:**
- \`isola_giardino.py\` 1.10.0, blob \`60870018907cb8d21c4f18934f3ddd66a7184c54\`.
- \`isola_cognitive_engine.py\` 0.9.19, blob \`a0a1eb7c3094828f24fd47da3a23cddb804ea10d\`.
- \`isola_customtkinter.pyw\` 1.8.20, blob \`884d854fb852e555d7e8e4588104d064693342fc\`.
- \`isola_finestra_qt_modificato.py\` 1.8.7, blob \`b6e165c13674e58a211c8fbe2c6dc3f1ce5dc14b\`.
- Commit codice conclusivo: \`a8a5670773e46772545ae240979bd6827d66949b\`.

**Controlli statici:**
- La nuova API crea uno snapshot Markdown della suggestione prima di sostituirne il contenuto.
- Il salvataggio richiede una decisione \`rielabora\` già applicata, una proposta esplicita non salvata, ID e titolo corrispondenti.
- Il contenuto corrente viene confrontato con quello letto dal dossier; una modifica concorrente rende obsoleta la proposta e la rifiuta.
- La nuova versione deve essere diversa, sufficientemente completa e accompagnata da una motivazione e dall'aspetto ripensato.
- Il nuovo contenuto viene salvato con stato \`RIELABORATA\`; il diario conserva motivazione e nucleo mantenuto.
- Il ciclo AFK controlla nuovamente cancellazione, stato chat e episodio prima del salvataggio.
- Il pannello mostra le fasi di rielaborazione e il numero della versione precedente conservata.
- Il modello usa l'interprete già esistente; nessun worker o canale HTTP parallelo.

**Limiti:** non eseguiti \`py_compile\`, test automatici, test filesystem, GUI o runtime Windows/LM Studio. Va verificata nell'ambiente locale la qualità della revisione generata e la creazione effettiva dei file di versione.

## Passaggio 66 — valutazione autonoma delle suggestioni nel ciclo AFK

**Codice:**
- `isola_giardino.py` 1.9.1, blob `3b9c81c86a3c05ff569036ccf4cfa60b2bf8f731`.
- `isola_customtkinter.pyw` 1.8.19, blob `20b021e7761255c564998bf5645cf0e3f119c689`.
- `isola_finestra_qt_modificato.py` 1.8.6, blob `c0177b1db4aedd33018232249f3f333d143b153f`.
- Commit codice: `81f7d0ef5913e10b25da5a66e518a0586cbdfdc4`.

**Controlli statici:**
- Il dossier letto da `leggi_suggestione()` dichiara `sola_lettura=True`.
- Il CicloPonte rilegge la suggestione completa e usa il valutatore già presente nel Motore Cognitivo.
- L'esito viene applicato attraverso l'API del Passaggio 65; il testo originale non viene riscritto.
- La valutazione e l'applicazione vengono registrate nel registro persistente.
- Il pannello mostra rilettura, valutazione, motivazione, decisione e applicazione.
- Chat attiva, AFK disattivato o episodio terminato impediscono di proseguire con le fasi successive.
- La valutazione riguarda solo una suggestione effettivamente selezionata; racconti e sensazioni conservano il percorso precedente.

**Limiti:** non sono stati eseguiti test runtime, `py_compile`, test automatici, test filesystem o verifiche GUI su Windows. L'effettiva chiamata al modello e il comportamento durante AFK richiedono una prova nell'ambiente locale.

## Passaggio 65 — applicazione delle valutazioni delle suggestioni

**Codice:**
- `isola_giardino.py` 1.9.0.

**Controlli statici:**
- OK versione 1.9.0.
- OK hash SHA-256.
- OK lock reentrante.
- OK stato valutazione validato.
- OK ID e titolo confrontati.
- OK contenuto obsoleto rifiutato.
- OK decisioni validate.
- OK API pausa riutilizzata.
- OK diario decisionale.
- OK idempotenza.
- OK manoscritto non riscritto.
- OK prossimo passaggio nel diario.
- `mantieni` aggiunge una nota di diario e conserva lo stato.
- `rielabora` registra il lavoro futuro senza riscrivere il contenuto.
- `metti_in_disparte` riutilizza l'API esistente e conserva lo stato precedente.
- ID, titolo e contenuto vengono confrontati con il contesto letto; una valutazione obsoleta viene rifiutata.
- La stessa valutazione non viene annotata due volte quando l'impronta risulta già applicata.

**Limiti:** l'aggiornamento del diario e dei metadati avviene su file distinti, non in una transazione multi-file. Il metodo non è ancora collegato a worker, Pianificatore, AFK o UI.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 64 — rilettura e valutazione delle suggestioni

**Codice:**
- `isola_cognitive_engine.py` 0.9.18, blob `7b9d03da639c93c8bc24b3234dc27ccdf02c5a2f`.
- Commit: `adf4e21d4b972332af1ae8516a210d8f7f6f0036`.

**Controlli statici:**
- Il metodo richiede un contesto completo e marcato in sola lettura.
- La valutazione usa l'interprete già esistente e i materiali della suggestione, compreso il diario.
- Sono ammesse soltanto le decisioni `mantieni`, `rielabora`, `metti_in_disparte`; la rielaborazione richiede un aspetto specifico.
- Il risultato è esplicitamente non applicato: nessuna scrittura o modifica dell'archivio.
- Nessun collegamento a worker, pianificatore, AFK o UI.

**Limiti:** non sono stati eseguiti test runtime, `py_compile`, test automatici o verifiche GUI su Windows.

## Passaggio 63 — persistenza delle proposte narrative

**Codice:**
- `isola_giardino.py` 1.8.0, blob `51346dfbebd776c84ec02d6e2b5ca109eb2b8c98`.
- Commit: `5817037e82b086276c1f66946847630b58a1efdc`.

**Controlli statici:**
- La nuova API accetta soltanto proposte non salvate e verifica i quattro campi narrativi obbligatori.
- I riferimenti alle fonti utilizzate sono limitati alle fonti disponibili dichiarate nella proposta.
- La persistenza usa la struttura già esistente delle suggestioni, senza creare un racconto.
- La prima annotazione è aggiunta al diario evolutivo; stato iniziale `NUOVA`.
- Nessun collegamento a worker, pianificatore, AFK o UI. Nessuna generazione autonoma.

**Limiti:** le scritture su metadati e diario non costituiscono una transazione unica. Non sono stati eseguiti test runtime, `py_compile`, test automatici o verifiche GUI su Windows.

## Passaggio 59 — stato osservabile del lavoro narrativo nel Giardino

**Codice:**
- `isola_controllore.py` 1.8.0, blob `507eae0b7669a119d135ff4d88610463b01538fe`.
- `isola_finestra_qt_modificato.py` 1.8.4, blob `961d180dcfdf64dcd045aff884c06f444e3c2c10`.
- Commit Controllore: `d09e3d078cd4fc591781048d57931c91016f8b80`.
- Commit UI: `97aaeade36e52d42e12b3baf056dc22a828f93b4`.

- Il Controllore espone un'API thread-safe per pubblicare l'operazione narrativa effettiva, il racconto, la fase e lo stato `IN_CORSO`/`IN_PAUSA`.
- La pausa mantiene attivo il contesto operativo del Giardino; il completamento rilascia il contesto, mentre `esci_giardino()` elimina anche lo stato pubblicato.
- Il pannello Attività di Isola visualizza il lavoro narrativo e distingue una pausa da un'attività in corso. Le iniziative AFK e la cronologia delle consultazioni restano invariate.
- Limite: le API sono un contratto di stato e non sono ancora invocate da un worker narrativo. Nessuna generazione o scrittura autonoma è stata attivata.

**Controlli statici:** da completare con refetch finale di sorgenti e documentazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 60 — API autoriali e descrizione del racconto

**Codice:**
- `isola_giardino.py` 1.7.0, blob `17d7ec3ed57e0145749bb61a7bd89a9fa2710841`.
- `isola_finestra_qt_modificato.py` 1.8.5, blob `a971245ba62c159474025b201bf27d4c142e63c2`.
- Commit archivio e coerenza frontespizio: `c72cdb12ae825a888ae5a6821d93635dffd8a6ad`.
- Commit UI: `35be241adc2b7360cc6ce88e9540f974d771e675`.

- `aggiorna_metadati_racconto()` aggiorna titolo e descrizione mantenendo invariato l'identificativo e il percorso del racconto.
- `annota_diario_racconto()` aggiunge annotazioni datate e categorizzate senza toccare il manoscritto.
- La UI mostra la descrizione autoriale nella scheda del racconto.
- Limite: sono API di persistenza, non un worker narrativo. Nessuna generazione autonoma è stata attivata.

**Controlli statici:** da completare con refetch finale di sorgenti e documentazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 61 — dossier autoriale dalle fonti interiori

**Codice:**
- `isola_cognitive_engine.py` 0.9.16, blob `b6f942090584261a19a3cf91cb77def559659087`.
- Commit del codice con escape corretti: `8f314a58f8e045174bb93f5c6f43036992709131`.

- `prepara_materiali_narrativi()` prepara un dossier pertinente a un tema usando pensieri, intuizioni/desideri non archiviati e documenti Markdown della cartella `discussione`.
- La selezione è deterministica e in sola lettura. Non usa il ciclo di generazione, non chiama LM Studio, non cambia focus/RNG, non consuma tracce e non modifica archivi.
- I materiali mantengono provenienza, identificativi, categorie e date. È previsto un limite di voci e caratteri.
- Limite: il dossier non è ancora collegato a un ciclo di ideazione/scrittura. La ricerca nei testi è lessicale e può non trovare sinonimi o temi impliciti.

**Controlli statici:** da completare con refetch finale di sorgente e documentazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 62 — elaborazione di una proposta narrativa

**Codice:**
- `isola_cognitive_engine.py` 0.9.17, blob `34cef5099c498d71d50e0929d45e1914a5b5a4a0`.
- Commit: `61b9b69fc91d7ef5d08bd741e8ee0826821ab23a`.

- `elabora_suggestione_narrativa(dossier, cancel_check=None)` riceve il dossier in sola lettura e chiede all'interprete esistente di formulare titolo, idea, motivazione e direzione possibile.
- La richiesta passa da `self.llm.interprete()`, quindi dal worker unico e dalla priorità esistente. Nessun worker o canale HTTP parallelo.
- Il prompt attribuisce la proposta al percorso creativo di Isola e tratta il modello come servizio linguistico. Non chiede di redigere il racconto.
- Il risultato richiede i quattro campi, filtra le fonti dichiarate rispetto all'elenco disponibile e restituisce lo stato `PROPOSTA_NON_SALVATA`.
- Non crea file e non modifica suggestioni o manoscritti. Non è collegato a worker/UI e non genera attività autonome.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 51 — stato «In programma» nel pannello operativo del Giardino

**Codice:**
- `isola_customtkinter.pyw` 1.8.16, blob `4fe27ad60738c59cb357498151b6fc473bfb40c3`.
- `isola_finestra_qt_modificato.py` 1.8.2, blob `9d78144d63c124e300fc300c05ba7b237bceae3f`.
- Commit shell: `614207287356527911ac2dcdbc4f4a50523d1701`.
- Commit UI: `cf49d1d3fe3637310da59993c355f2dd00aa6835`.

- Il worker pubblica lo stato condiviso `IN_PROGRAMMA` soltanto dopo una decisione AFK strutturata valida che richiede l'avvio di un'attività Giardino.
- La UI Qt controlla ogni 150 ms e mostra attività e descrizione. Il worker attende 350 ms prima di `start_afk()` per rendere osservabile la fase pianificata senza bloccare la GUI.
- Dopo l'avvio confermato, il pannello usa l'episodio effettivo; in caso di rifiuto mostra il motivo. AFK OFF o ritorno di Emi durante l'attesa annullano lo stato e impediscono l'avvio.
- Nessun collegamento ai Desideri e nessuna inferenza dal solo testo narrativo.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.

## Passaggio 50 — pannello operativo del Giardino nel TAB Racconti

**Codice:**
- `isola_finestra_qt_modificato.py` 1.8.1, blob `4f140ab26dc66584784926f6c48473f5452d34ee`.
- Commit UI: `913229e96895b6b069d44329a0a7f67a23680bd4`.

- Il pannello «Attività di Isola» aggiunge una scheda superiore nello stile grafico delle card del Motore Cognitivo.
- La scheda mostra l'attività soltanto se `ctrl.azioni.episode` è un episodio AFK, di tipo Giardino e con stato `IN_CORSO`; mostra obiettivo e passo corrente da `current_view()`.
- Un QTimer aggiorna la vista ogni 1,5 secondi sul thread GUI. La lista sottostante conserva la cronologia delle operazioni concluse lette dall'archivio.
- Nessun collegamento ai Desideri e nessuna nuova infrastruttura di persistenza.
- Limite: non viene ancora mostrata la fase «in programma» prima dell'avvio confermato dell'episodio. La consultazione testuale esistente resta sincrona nel worker del CicloPonte.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.

## Passaggio 49 — consultazione reale del Giardino durante AFK

Codice:
- isola_pianificatore.py 0.18.0, blob 36e868005c1247e55675558d39bc5f193fe6cedb.
- isola_azioni.py 0.12.5, blob 97cec7ba9b707ff4048fcf7a4136ff0c8a9edbac.
- isola_giardino.py 1.4.0, blob 8a33f71357d28fef1fd76edbeed3890760fa6f45.
- isola_customtkinter.pyw 1.8.15, blob 70bbdde58faa3f456d63493fe9456837f2576d8c.
- isola_controllore.py 1.6.8, blob 06e30584d51d38b02f584d01a14f61453be0e9e8.
- Commit codice più recente: 8918a84eb72aa10e879d1f4040a6b6dabd756e43.

- Il Pianificatore distingue in modo strutturato l'esplorazione del Giardino dalle altre attività AFK.
- Dopo l'avvio confermato dell'episodio, CicloPonte consulta un elemento testuale reale fra racconti, suggestioni e sensazioni. La lettura usa le API dell'ArchivioGiardino e salta i documenti vuoti o non leggibili.
- Il registro Giardino/attivita_isola.jsonl viene aggiornato soltanto dopo una lettura completata e non annullata. Il record è associato all'ID dell'episodio.
- Se Emi torna a scrivere o AFK viene disattivato prima della registrazione, la consultazione viene annullata.
- Il resoconto AFK contiene tipo, titolo ed estratto effettivamente letto; il tab «Attività di Isola» mostra la registrazione persistente.
- La selezione del singolo elemento è casuale in questa prima fase. Non è ancora una scelta semantica autonoma del documento.
- Non sono ancora implementate l'osservazione delle immagini, la riflessione cognitiva dedicata sul materiale o la produzione/revisione dei racconti.

Controlli statici: 19/19 verifiche mirate positive su sei moduli dopo refetch finale.

Non eseguiti: py_compile, test automatici, test su archivio reale, test GUI o prova runtime Windows/LM Studio.

## Passaggio 48 — registro delle attività effettive nel Giardino

**Codice:**
- `isola_giardino.py` 1.3.0.
- `isola_finestra_qt_modificato.py` 1.8.0.

- Aggiunto `Giardino/attivita_isola.jsonl`, registro persistente append-only.
- `registra_attivita_isola()` accetta solo tipi di operazione e materiali ammessi; la semantica richiede chiamata dopo il completamento reale.
- `elenca_attivita_isola()` restituisce le ultime voci in ordine cronologico inverso.
- Nuovo tab «Attività di Isola» con dettaglio del materiale, timestamp, esito e dettagli.
- Il registro non è ancora collegato al ciclo AFK: nessuna attività verrà mostrata finché il successivo servizio non eseguirà davvero le consultazioni e registrerà i risultati.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, prova runtime Windows o verifica di scrittura su archivio reale.

## Passaggio 47 — metadati e archiviazione delle immagini

**Codice:**
- `isola_giardino.py` 1.2.0, blob `26fa3d2823249464cc9b92a0580ccce98b23e8cc`.
- `isola_finestra_qt_modificato.py` 1.7.0, blob `1a568dd5f9a809188c2e8840d5ba8580c4228b6f`.
- Commit UI: `0a371c35a85ad2be99f005926ae7600129c96ed1`.

- Scheda immagine modificabile: titolo, descrizione, fonti e collegamenti testuali.
- Salvataggio esplicito dei metadati, senza ricodifica o modifica del file originale.
- Archiviazione dalla UI con conferma; cartella e originale vengono conservati sotto `immagini_archivio`.
- I collegamenti sono annotazioni testuali, non relazioni verificate.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, prova di salvataggio/archiviazione o runtime Windows.

## Passaggio 46 — raccolta di immagini originali nel Giardino

**Codice:**
- `isola_giardino.py` 1.1.0, blob `caa925d64a4ae43e7c75864b7858aff0d85e6aa8`.
- `isola_finestra_qt_modificato.py` 1.6.0, blob `854004d2c2813089db53030a6d8f2967c163ddf0`.
- Commit UI: `2b5261b01945a8f1476d73bd987d4950eaf79d74`.

- Cartelle persistenti: `Racconti/Giardino/immagini` e `Racconti/Giardino/immagini_archivio`.
- Importazione con copia dell'originale e metadati; formati ammessi: JPG/JPEG, PNG, WebP, GIF, BMP, TIFF.
- API backend: `importa_immagine()`, `elenca_immagini()`, `leggi_immagine()`, `archivia_immagine()`.
- Nuovo tab interno Immagini con importazione, elenco, anteprima e descrizione. Il refresh generale lo aggiorna.
- Nessuna elaborazione o interpretazione automatica delle immagini.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, prova di importazione file o runtime Windows.

## Passaggio 45 — API pubbliche per i racconti del Giardino

**Codice:**
- `isola_giardino.py` 1.0.0, blob `5c20071566f54005859fe9a769fc1059564e86a3`.
- `isola_finestra_qt_modificato.py` 1.5.5, blob `1c8afd7799ecd5107f3868889bc03a58e3ecc263`.
- Commit UI: `253d225e1febfae501c7d8388196e23f9162c571`.

- La UI usa `elenca_racconti()` per popolare la lista e `leggi_racconto()` per visualizzare i quattro documenti.
- `aggiungi_nota_emi()` centralizza l'append atomico delle note e aggiorna il timestamp del racconto.
- Rimossi dalla UI l'accesso diretto ai file del racconto e l'uso del metodo privato `_cartella_racconto()`.
- La selezione del racconto e la distinzione tra manoscritto, diario e note restano invariate.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime.


## Passaggio 44 — identità grafica del Giardino

**Codice:** `isola_finestra_qt_modificato.py` 1.5.4, blob
`5aad6a6b5ebb236239c8399de97427a8ec6cb853`.
**Commit codice:** `9de5632b2de54ff5431ece2fedb169f487ab9abf`.

- La pagina principale del Giardino usa il fondo ardesia `QT_BG`; le pagine interne Suggestioni e Registro delle Sensazioni usano la superficie `QT_PANEL`.
- I tre contenitori hanno objectName dedicati e regole QSS esplicite: non dipendono più dal colore di default dei widget Qt.
- L'intestazione RACCONTI adotta il titolo ambra `titolo_card`, come le intestazioni del Motore Cognitivo.
- I controlli standard continuano a usare il QSS condiviso: editor, liste, filtri, pulsanti, schede, selezioni e scrollbar mantengono palette e stati coerenti.
- Nessuna modifica a layout, azioni, dati o comportamento funzionale del Giardino.

**Controlli statici:** 8/8 asserzioni mirate positive dopo refetch.

**Non eseguiti:** `py_compile`, test GUI, prova visiva su Windows o test runtime.

---

## Passaggio 43 — ciclo di lavoro dei racconti nel Giardino

**Codice:** `isola_giardino.py` 0.9.0, blob
`08fabb7869aafdf8b6731e126051e5f79034a543`.
**Commit codice:** `6649d7d855bac03e56777a3f6988397a8224f26`.

- Fasi disponibili: INNESCO, IDEAZIONE, BOZZETTO, SCRITTURA, REVISIONE, VALIDAZIONE e COMPLETATO. I nuovi racconti partono da INNESCO.
- `aggiorna_fase_racconto()` registra fase e motivazione nel Diario di lavoro e aggiorna i metadati. Il percorso non è rigidamente lineare; la riapertura di COMPLETATO richiede una motivazione.
- `metti_racconto_in_pausa()` conserva fase precedente e punto di ripresa obbligatorio. `riprendi_racconto()` ripristina la fase e restituisce il punto salvato.
- Le API sono esplicite e non collegate a worker, LLM, timer o automazione. Nessuna scrittura di manoscritti viene avviata.
- Diario e metadati sono scritti atomicamente singolarmente, non come transazione multi-file.
- Il TAB Posizione legge il file corporeo. La posizione cambia al completamento del passo di movimento, non quando Isola sceglie o annuncia la destinazione: durante il movimento la stanza di partenza resta corretta.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

---

## Passaggio 28 — priorità tracce attive e cambio tab non forzato

**Codice:** `isola_finestra_qt_modificato.py` 1.4.4, blob
`95743f658b1dc47b0ff5e02bacbea8363f3f717d`.

- La deduplicazione delle intuizioni ordina prima i record non ARCHIVED/EXPLORED e poi quelli archiviati/esplorati; all'interno di ciascun gruppo usa timestamp decrescente. I record attivi non vengono nascosti da duplicati inattivi più recenti.
- `_cambia_tab()` chiama `_aggiorna_pannelli(forza=False)`, così le firme evitano ricostruzioni già non necessarie anche per Azioni e Casa.

**Controlli statici:** da completare con refetch finale di codice e documenti.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.

---

## Passaggio 27 — ottimizzazione tab Qt Intuizioni e Desideri

**Codice:** `isola_finestra_qt_modificato.py` 1.4.3, blob
`752b62b1b6761c4f6012fbfcf6fb836d27c9f0b2`; `isola_controllore.py`
1.6.7, blob `7e41eca91dc6b5dc15911641da107ac9b3a5eaaf`.

- I tab Intuizioni, Desideri e Memoria vengono aggiornati solo quando selezionati; al cambio tab si riallineano subito.
- La UI controlla la firma `mtime_ns/size` di `isola_intuizioni.jsonl`; a firma invariata riusa lo snapshot e non ripete la lettura JSONL/il lock. La cache Desideri considera anche la firma del file delle sintesi.
- Una singola lista di intuizioni viene passata al tab attivo. `statistiche_memoria(intuizioni=...)` riutilizza lo stesso snapshot per conteggi e desideri.
- Se `intuizioni()` restituisce `None`, la UI conserva la vista precedente e non tratta l'errore come archivio vuoto.
- La cache delle sintesi UI è indicizzata da ID e SHA-256 del testo normalizzato, con limite di 512 voci.
- I record sono ordinati per `updated_at`/timestamp decrescente. Le tracce DESIDERIO sono escluse dal tab Intuizioni e mostrate nel tab Desideri.
- AVAILABLE, RESTING, EXPLORED e ARCHIVED hanno gruppi distinti. EXPLORED e ARCHIVED sono espandibili; il limite di 12 schede è per gruppo e le eccedenze sono indicate.
- Desideri mostra le prime quattro voci con espansione completa; le fonti normalizzate duplicate non vengono accodate più volte al sintetizzatore.
- Le schede Intuizioni e Desideri consentono la selezione e copia del testo.

**Controlli statici:** 23/23 asserzioni mirate positive dopo refetch finale di codice e documenti. Verificati guardia su None, firme e aggiornamento lazy, snapshot condiviso, cache ID+hash, gruppi/stati, limiti, espansione, deduplica, ordinamento, selezionabilità e allineamento blob/versioni.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test con fixture JSONL/cache o prova runtime Windows/LM Studio.

---

## Passaggio 10 — stati e scritture sincronizzati nell'archivio intuizioni

**Codice:** commit finale `cdda6709d3b3412fa5a86c1853987723d6565bd8`

- `isola_memoria.py` v0.3.2: introdotto `LOCK_INTUIZIONI`, RLock condiviso nello stesso processo.
- `isola_cognitive_engine.py` v0.9.4: `_finalize_thought_traces()` protegge l'intera transazione di aggiornamento dell'archivio.
- `isola_strumento_memoria_cognitiva.py` v0.3.6: lettura, modifica e sostituzione atomica sono protette dallo stesso lock.
- Il tool usa `AVAILABLE`/`RESTING` come stati aperti e `ARCHIVED` come stato chiuso. `UNEXPLORED` resta accettato come alias storico; `EXPLORED` è escluso dai filtri di lettura/selezione. La protezione dal ri-consolidamento è stata completata nel passaggio successivo: ARCHIVED, EXPLORED e archived_at vengono esclusi prima del matching.
- Nessuna migrazione o cancellazione dei record esistenti. La cache del motore rileva le sostituzioni esterne tramite `mtime_ns` e dimensione del file.
- Il lock è valido tra thread dello stesso processo, non tra processi Python distinti.

**Controlli statici:** import e lock condiviso, delimitazione delle sezioni critiche, transizione ad ARCHIVED, alias legacy, filtri di selezione e riferimenti di versione/blob: tutti verificati sul contenuto GitHub.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti, test di integrazione o prova runtime Windows/LM Studio.

---

## Passaggio 9 — pulizia residui del motore cognitivo

**Codice:** `isola_cognitive_engine.py` v0.9.3  
**Commit codice:** `c792a23571cecc1d7d60679d44aa0b1e537fc1be`  
**Blob:** `1d32505700055700d4505d1720e340dd96a1ef70`

Modifiche:
- Rimosse le costanti `DNA_PROMPT_FOLDER` e `DNA_PROMPT_PREFIXES`, dichiarate ma mai consultate.
- Rimossi `pubblica_stato_finestra()`, `_senza_focus_da()` e i campi focus. La UI Qt attuale non pubblica il focus e nessuno dei 14 sorgenti li richiamava.
- Semplificato `is_locked_by_webui()`: il gate effettivo resta chat attiva oppure inattività inferiore a `SOGLIA_PENSIERO_S`.
- Mantenuto `self.memoria`, usato da `contesto_iniziativa_autonoma()` per leggere attività e conversazioni. Mantenuti anche `requests` e la sottoclasse `Cognizione`.

**Controlli statici:** scansione dei 14 sorgenti; assenza di riferimenti alla vecchia API focus; assenza delle costanti DNA; verifica dei callsite della memoria; confronto della condizione del gate.

**Commento collegato:** `isola_conversazione.py` v0.5.37, commit `45654fd56eb48b327028cad27b483e80422c0e2b`, blob `15f2e20f2d65b5ca57f457afe8857ab08931a3a5`. Rimosso il riferimento documentale alla costante DNA eliminata.

**Non ancora verificato:** `py_compile`, test automatici, test unitari del gate, confronto runtime o prova H24.

---

## Passaggio 8 — lettura a ritroso della memoria cognitiva

**Codice:** `isola_strumento_memoria_cognitiva.py` v0.3.5  
**Commit codice finale:** `33e1a87cf67f3a0088696bdec6d55343b172b50f`  
**Blob:** `189fefa0b25f1748a151081698bc57931dcf6364`

Modifiche:
- Nuovo iteratore `_iter_jsonl_da_fondo()`: legge a blocchi binari dalla fine, decodifica le righe e restituisce soltanto record JSON dict validi. Le righe vuote/malformate e i record non-dict sono ignorati.
- `leggi_ultimi_pensieri()` interrompe la scansione dopo il numero richiesto, poi restituisce i record in ordine cronologico.
- `leggi_ultime_intuizioni()` scansiona dal fondo fino a trovare il limite di record UNEXPLORED/RESTING, oppure gli ultimi record di tutti gli stati se richiesto.
- `battito_finestra()` recupera soltanto l'ultimo record valido.
- `_giorni_disponibili()` usa un set per il controllo dei duplicati, conservando l'ordine originale.

`check_awakening()` mantiene il campionamento casuale sull'archivio completo: i file di pensieri e intuizioni sono già limitati dal motore, quindi non viene alterata la popolazione del campione.

**Controlli statici:** lettura binaria a blocchi; split su newline; decodifica UTF-8 tollerante; filtro dict; arresto anticipato per pensieri e intuizioni; ordine cronologico; ultimo record per heartbeat; set per giorni; distinzione dei messaggi di archivio vuoto.

**Non ancora verificato:** `py_compile`, test con JSONL campione/malformato, riga più lunga del blocco, confronto risultati con il lettore completo e runtime.

---

## Passaggio 7 — lettura presenza solo quando cambia il file

**Codice:** `isola_controllore.py` v1.4.8  
**Commit codice:** `a10fb4b806be8ff84d61e74f60e01d0263d5c66e`  
**Blob:** `dd1a421b016ec2e7e640a000810e74f03136a440`

Modifiche:
- `_saluta_ricongiungimento()` controlla la firma del file `isola_stato_corporeo.txt` con `stat()`.
- La lettura e il parsing tramite `leggi_presenza()` avvengono solo se cambiano `mtime_ns` o dimensione.
- File assente/illeggibile: una firma sentinella evita di ripetere la lettura ad ogni tick; la comparsa o modifica successiva del file riattiva il controllo.
- La logica del fronte di ricongiungimento e i gate chat/voce restano invariati.

Il dispatcher report AFK non è stato modificato: la callback avvia un nuovo worker dopo aver liberato quello precedente, quindi non c'è ricorsione sincrona sullo stesso stack.

**Controlli statici:** import della costante `FILE_STATO`; firma `(mtime_ns, size)`; skip su firma invariata; sentinella per file assente/illeggibile; documentazione allineata al commit.

**Non ancora verificato:** `py_compile`, test su filesystem Windows, test runtime del movimento e del saluto.

---

## Passaggio 6 — cache e sessione HTTP della Visione Web

**Codice:** `isola_strumento_visione_web.py` v0.3.7  
**Commit codice:** `503a6881f4cdff06eb5671fb5a51419a2687df79`  
**Blob:** `e5582b82a6d9b884af4b797b3026487045cca1df`

Modifiche:
- La chiave della cache testuale include query normalizzata, profondità e `MAX_RESULTS`: una ricerca con profondità 1 non può soddisfare una successiva richiesta con profondità 5.
- Cache `OrderedDict` LRU con massimo 128 voci e TTL di 120 secondi; lock dedicato per lettura, scadenza, promozione LRU e inserimento.
- Le sette chiamate HTTP dirette sono state migrate a una `requests.Session` persistente. L'helper `_risposta_http()` protegge la sessione con lock e chiude ogni Response in `finally`, anche su ritorni anticipati e streaming.
- `Tools.chiudi()` chiude la sessione in modo idempotente.
- La shell espone l'istanza nel dizionario `pezzi`; Qt la chiude dopo la conferma della terminazione dei worker della Conversazione. Se la Conversazione non conferma la chiusura, la sessione non viene chiusa.

**Wiring di chiusura:**
- Shell `isola_customtkinter.pyw` v1.8.12, commit `ea2debebcff3c2722b1207fd58d0e3e8820fac93`, blob `0c685f902dee558237d8769b619d0c94ef0637e0`.
- Qt `isola_finestra_qt_modificato.py` v1.3.9, commit `fb8d5b472807ad7d91ba293c42df1afcb2c63d75`, blob `67ebfa7f7e606a7285a9398ea5b66de6ca98df48`.

**Controlli statici:** chiave cache con profondità e limite risultati; TTL e LRU; lock cache; sette callsite migrati; nessuna chiamata `requests.get/post/request` diretta residua; chiusura delle risposte; chiusura sessione collegata allo shutdown dopo i worker.

**Non ancora verificato:** `py_compile`, test HTTP con mock, test concorrenti, redirect, streaming, riuso effettivo delle connessioni e prova runtime Windows/LM Studio.

---

## Passaggio 4 — gestione degli errori e modularizzazione

**Codice:** `isola_conversazione.py` v0.5.28  
**Commit codice:** `eba56cdd5d785e77922bea0cd580972606734344`  
**Blob:** `6f8d6fd7b441a526e97890130cfc2115e0fd1a57`

Modifiche applicate:

- Il log dello stato corporeo registra percorso, disponibilità e lunghezza, non il contenuto del file.
- Gli handler asincroni vengono eseguiti tramite un helper dedicato. Se il chiamante ha già un event loop attivo, l'awaitable viene eseguito in un thread separato con un proprio loop, evitando `asyncio.run()` sul loop attivo.
- Estratti helper per validare gli argomenti JSON delle tool call, decodificare oggetti JSON e riconoscere gli errori degli strumenti visivi.
- Il reset dello stream UI non viene chiamato per la tool call MemoryVision sintetica, che non ha prodotto uno stream provvisorio.
- Se il turno termina senza alcuna analisi visiva riuscita e senza altri strumenti utili, `finish_reason` riporta `visual_error` invece del generico `tool_calls`.

**Comportamento preservato:** schema degli strumenti, contenuto dei risultati, audit, notifiche UI, limite dei giri, risposta finale e persistenza. La scomposizione di `rispondi()` è stata avviata estraendo responsabilità circoscritte; non è stata effettuata una riscrittura integrale del ciclo conversazionale.

**Controlli statici:** helper presenti e richiamati, assenza del log del contenuto corporeo, reset condizionato, gestione esplicita dell'esito visivo, aggiornamento versione e documentazione.

**Non ancora verificato:** compilazione Python, test automatici, esecuzione di handler asincroni dentro un event loop reale, callback UI, test di errore visivo e prova runtime completa. L'esecuzione asincrona in thread presuppone che l'awaitable restituito dall'handler possa essere eseguito su un loop dedicato; Future già associati a un altro loop potrebbero non essere trasferibili.

---

## Passaggio 3 — ordine del prompt e scansione MemoryVision

**Codice:** `isola_conversazione.py` v0.5.27  
**Commit codice:** `b5446daa75dec2d5bd60172e2d82f94643e0a201`  
**Blob:** `c377ae0cd5f7b52eebdb396d22104332454cf7df`

Modifiche applicate:

- Le regole autobiografiche stabili vengono aggiunte prima del blocco autobiografico variabile, così il prefisso stabile del system prompt resta uguale tra turni quando gli altri contesti non cambiano.
- Nelle richieste mnemoniche, le istruzioni di recupero vengono inserite subito dopo il system principale e prima della cronologia, non in mezzo alla sequenza dopo i messaggi precedenti.
- L'elenco dei file immagine MemoryVision viene letto una volta per turno e riutilizzato per il riconoscimento del nome citato, i follow-up e la validazione del target restituito dallo strumento.
- Il conteggio dei nomi base usa `Counter`, eliminando la scansione annidata dell'elenco immagini.

**Comportamento preservato:** corrispondenza univoca per nome completo o basename, estensioni supportate, follow-up sull'ultima immagine osservata, audit, esecuzione dello strumento e vincoli sulle fonti visive. Nessun byte immagine viene mantenuto in memoria oltre il normale ciclo del turno.

**Controlli statici:** versione e blob, regole stabili prima dell'autobiografia variabile, istruzione mnemonica prima della cronologia e dei tool-call, snapshot MemoryVision condiviso da tutti i callsite e conteggio lineare degli stem.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale con cartelle MemoryVision reali, misurazione dei tempi e prova runtime con LM Studio. Il beneficio sulla cache KV dipende dal server/modello e non è misurato; il riordino conserva i contenuti ma cambia la posizione dei messaggi di sistema.

---

## Passaggio 2 — budget complessivo del recupero memoria

**Codice:** `isola_conversazione.py` v0.5.26  
**Commit codice:** `2f3d062904a9008a7648d0191f89aee2838436bc`  
**Blob:** `70c8b0ff77d77355b761da0ed3f9abce0041577a`

Modifiche applicate:

- Introdotto `MAX_CARATTERI_RICERCA_MEMORIA = 12000`, tetto condiviso da tutti i risultati preliminari: `ricordi`, ricerca nei diari, lettura dei Markdown e fallback `ricordi_webui`.
- Ogni risultato viene limitato al budget residuo prima di essere inserito nei messaggi inviati a Gemma. Il risultato abbreviato include un'indicazione esplicita del limite.
- Le ricerche successive e le letture integrali dei diari si fermano quando il budget è esaurito.
- `list_memories` viene consultato soltanto quando non sono disponibili parole chiave specifiche, evitando l'elenco ampio e ridondante durante le ricerche tematiche.
- Le istruzioni a Gemma chiariscono che il recupero può essere parziale e che una fonte non interrogata non va considerata vuota.

**Comportamento preservato:** query separate per parola, ordine delle fonti, ricerca in entrambi gli archivi, fallback WebUI, audit e notifiche UI. Nessun dato viene eliminato o modificato negli archivi persistenti.

**Verifiche statiche:** controllo del limite condiviso, troncamento con avviso, arresto delle ricerche al budget, applicazione anche al fallback WebUI e aggiornamento delle istruzioni di contesto.

**Non ancora verificato:** compilazione Python, test automatici, misurazione dei token effettivi sul modello e prova runtime con archivi reali. Il limite è espresso in caratteri, non in token; il consumo effettivo dipende dalla tokenizzazione. Gli handler possono comunque leggere internamente il risultato completo prima che venga ridotto per il contesto.

---

## Passaggio 5 — letture JSONL senza copie profonde inutili

**Codice:** `isola_cognitive_engine.py` v0.7.8  
**Commit codice:** `70448b6685fc3b7e51997f6a448f3b7102eb139a`  
**Blob:** `27172e23f63c31a9692538c69fe1dba8b26c2551`

Dopo aver verificato i callsite, i percorsi che leggono i JSONL senza modificarne i record ora passano `copy_records=False`:

- contesto delle azioni recenti e delle ricerche web;
- generazione dello stato interiore;
- selezione dei temi;
- recupero di pensieri e intuizioni per il contesto interno;
- statistiche delle categorie;
- controllo anti-duplicazione degli ultimi pensieri;
- contesto delle iniziative H24 (già introdotto nel passaggio 4).

I percorsi che modificano i record mantengono il valore predefinito `copy_records=True`: aggiornamento delle tracce, salvataggio dei pensieri, consolidamento delle intuizioni e registrazione delle ricerche web. Non vengono quindi esposti alla mutazione accidentale della cache.

**Comportamento preservato:** dati, ordinamento, selezione casuale, cooldown, score, criteri anti-duplicazione, scritture e invalidazione della cache.

**Controlli statici:** callsite di sola lettura distinti da quelli mutanti; parametro predefinito ancora difensivo; nessun percorso mutante passato a `copy_records=False`.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale con archivi reali, misurazione del tempo e della memoria risparmiati e prova runtime su Windows.

---

## Passaggio 4 — lettura mirata del contesto delle iniziative H24

**Codice:** `isola_cognitive_engine.py` v0.7.7  
**Commit codice:** `616aa4098328fc939358ca3459512a0f9f69cfd9`  
**Blob:** `d212424d6fa05860ca7aad1f7d1adfbad1afbaf8`

Modifiche applicate:

- `_read_jsonl()` accetta ora il parametro opzionale `copy_records`, predefinito `True`: tutti i chiamanti esistenti conservano la copia difensiva. Con `False`, il chiamante riceve la lista in cache e deve trattarla rigorosamente in sola lettura.
- `contesto_iniziativa_autonoma()` usa questa modalità soltanto per le quattro fonti JSONL che consulta senza modificarle: intuizioni, pensieri, azioni e ricerche web.
- Le intuizioni vengono percorse dal record più recente verso il passato e la scansione si ferma dopo aver trovato le ultime tre ancora aperte.
- I temi vengono letti a ritroso e si conservano soltanto gli ultimi tre temi non vuoti.
- Azioni e ricerche web usano direttamente la lista in cache, senza duplicare l'intero archivio.

**Comportamento preservato:** criterio di apertura delle intuizioni (`status != ARCHIVED` e assenza di `archived_at`), ordine cronologico dei tre record selezionati, priorità delle fonti, selezione casuale indipendente, limite di caratteri, formato del contesto e fonti SQLite/Markdown/MemoryVision.

**Controlli statici:** verificare che la copia difensiva resti predefinita, che solo il contesto H24 richieda la lista condivisa in sola lettura, che intuizioni e temi siano selezionati a ritroso con arresto anticipato e che non vi siano mutazioni o scritture negli archivi.

**Non ancora verificato:** compilazione Python, test automatici, confronto byte-per-byte del contesto prodotto prima/dopo e prova runtime su Windows. La prima lettura dopo cache assente deve comunque caricare e decodificare il JSONL; il risparmio riguarda soprattutto le copie e le scansioni ripetute nelle iniziative successive.

---

## Passaggio 3 — scomposizione del ciclo di generazione dei pensieri

**Codice:** `isola_cognitive_engine.py` v0.7.6  
**Commit codice:** `2ba063e6d0b174a28b3db170a67838c178f69af3`  
**Blob:** `6721df995fe4ee44765031a9080e15f8f37f16bf`

`generate_thought_via_lm_studio()` è stata suddivisa in tre helper privati:

- `_prepare_thought_payload()`: raccolta di memoria, focus, conversazione, visione, web, percezioni, modalità e costruzione del payload.
- `_request_thought_completion()`: invio a LM Studio, budget per modalità e retry in caso di risposta troncata.
- `_finalize_thought_traces()`: aggiornamento delle tracce, scrittura accorpata di `isola_intuizioni.jsonl` e aggiornamento dello stato interiore.

Il metodo pubblico mantiene il coordinamento, la classificazione/interpretazione, il salvataggio del pensiero e i valori restituiti.

**Preservato intenzionalmente:** ordine delle fasi, payload e parametri del modello, budget token, temperatura, modalità flash/normale/profondo, anti-duplicazione, ordine degli aggiornamenti delle tracce, return anticipati, gestione Timeout/Offline e diagnostica. La diagnostica usa un piccolo dizionario condiviso con l'helper LLM, così un'eccezione durante lo streaming conserva fase e numero del tentativo.

**Controlli statici:** helper presenti e richiamati; preparazione payload separata; retry separato; finalizzazione separata; marcatori diagnostici aggiornati; nessuna modifica a prompt o parametri LLM.

**Non ancora verificato:** compilazione Python, test automatici, confronto del payload generato prima/dopo e prova runtime su Windows con LM Studio. Questa modifica è una riorganizzazione strutturale e deve essere collaudata localmente prima di considerare conclusa la fase.

---

## Passaggio 2 — salvataggio accorpato delle intuizioni

**Codice:** `isola_cognitive_engine.py` v0.7.5  
**Commit codice:** `14e7641b2fce3430e2401db99722f2234bedc33c`  
**Blob:** `2db0a46ceff31d1ae3b627c9b78e78bf61b577a5`

Modifiche applicate su `main`:

- Nel ciclo di un pensiero, `_mark_intuition_used()`, `_mark_trace_progress()` e `_save_or_consolidate_intuition()` possono operare sulla stessa lista di record già caricata.
- La finalizzazione del pensiero carica `isola_intuizioni.jsonl` una sola volta, applica gli aggiornamenti nell'ordine precedente e pubblica il file una sola volta se qualcosa è cambiato.
- Le chiamate autonome ai tre metodi mantengono il comportamento precedente: se non viene passata una lista condivisa, leggono e salvano autonomamente.
- `_save_thought()` calcola lo score del nuovo pensiero e ricalcola quello dei record storici soltanto se manca o è nullo; non ricalcola più tutti gli score a ogni inserimento.

**Comportamento preservato:** ordine degli aggiornamenti (uso, avanzamento/chiusura, consolidamento), criteri di similarità, cooldown, stati AVAILABLE/RESTING/ARCHIVED, limiti degli archivi, schema e contenuto dei record.

**Controlli statici:** verificare firme compatibili, un solo caricamento e una sola scrittura nel flusso di finalizzazione, parametri predefiniti compatibili per i chiamanti esistenti, e calcolo condizionale degli score storici.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale con archivi reali, conteggio effettivo delle operazioni I/O e prova runtime su Windows. L'obiettivo di una singola scrittura riguarda il percorso di finalizzazione del singolo pensiero, quando gli aggiornamenti hanno successo.

---

## Passaggio 1 — ottimizzazione I/O e regex del motore cognitivo

**Codice:** `isola_cognitive_engine.py` v0.7.4  
**Commit codice:** `0a4e7138fbeb7fb12e341b5920fe918d99d8d552`  
**Blob:** `bf61bd85afaf653f9da33154cfd0326070b2572e`

Modifiche applicate su `main`:

- `_read_jsonl()` usa una cache per percorso, `st_mtime_ns` e dimensione del file. I record restituiti vengono copiati profondamente, così le modifiche dei chiamanti non alterano la copia in cache.
- Se il file non esiste, la relativa voce viene rimossa dalla cache.
- `_atomic_write_jsonl()` invalida la cache del file dopo la sostituzione atomica.
- `write_interior_state()` ora pubblica sia il contenuto vuoto sia quello compilato attraverso un file temporaneo, `flush()`, `fsync()` e `os.replace()`; in caso di errore il temporaneo viene rimosso e il chiamante mantiene la gestione d'errore già esistente.
- Le regex di `_clean_discussion_line()` sono compilate a livello di modulo e riutilizzate.

**Ambito preservato:** nessuna modifica a prompt, modello, temperature, ciclo dei pensieri, selezione delle intuizioni, formati JSONL o logica cognitiva.

**Controlli statici:** verificare presenza della cache e della copia difensiva, invalidazione dopo scrittura, scrittura atomica dello stato interiore e assenza di `re.compile()` dentro `_clean_discussion_line()`.

**Non ancora verificato:** compilazione Python, test automatici, confronto funzionale delle regex su campioni reali, comportamento concorrente su Windows e misurazione dei tempi/I/O. La cache si basa sulla coppia mtime_ns/dimensione: modifiche esterne che preservassero entrambi i valori non verrebbero rilevate.

---

## Correzione successiva — importazione degli schemi JSON

Dopo la prova locale è emerso un `NameError` all'importazione di
`isola_pianificatore.py`: gli enum booleani dello schema erano stati
scritti con i letterali JSON minuscoli `false` e `true`, non validi
come nomi nel codice Python.

Correzione su main:
- `isola_pianificatore.py` v0.17.2 usa `False` e `True` Python nei
  due enum condizionali di `PLAN_RESPONSE_SCHEMA`.
- Nessuna modifica alla struttura o alla semantica dello schema JSON.

Verifica statica: i due letterali sono stati sostituiti e il modulo è
stato versionato. La compilazione Python e il test di avvio devono ancora
essere eseguiti localmente.

## Passaggio 3 — timeout effettivo del Pianificatore

**Problema verificato:** `_ask_json_unlocked()` calcolava `attempt_timeout` e lo passava a `_chat()`. Nel percorso normale, però, `_chat()` chiamava `gestore.pianificatore(payload)` senza inoltrare quel valore. Il worker applicava quindi il proprio timeout HTTP globale.

**Correzione su main:**

- `isola_pianificatore.py` v0.17.1 passa `read_timeout` a `gestore.pianificatore(payload, timeout=read_timeout)`.
- `isola_llm.py` v0.1.7 aggiunge un timeout opzionale per singola richiesta; `Richiesta` lo conserva fino all'esecuzione.
- `IsolaLLM.pianificatore()` inoltra il valore a `esegui()`.
- `_post_json()` usa il timeout specifico come timeout di lettura HTTP; se non è fornito, continua a usare il timeout globale del worker.

**Ambito e limiti preservati:**

- La modifica si applica alle richieste non-streaming del Pianificatore.
- Chat, pensiero, interprete e GET `/models` mantengono i timeout preesistenti.
- Il connect timeout resta quello globale del worker (10 secondi nella configurazione predefinita).
- L'attesa del chiamante nella coda conserva la politica preesistente; il timeout HTTP per tentativo non è un limite assoluto comprensivo del tempo trascorso in coda.
- Priorità, cancellazione delle richieste cognitive, temperature, budget token, retry su `finish_reason="length"` e schemi JSON non sono stati modificati.

**Verifica:** tracciamento statico del valore dal Pianificatore alla richiesta HTTP e controllo del branch `main`. Non sono stati eseguiti `py_compile`, test automatici o prove runtime con LM Studio. Da provare su Windows.

---

## Storico degli audit precedenti

ferimento codice:** branch `main`, HEAD `6ee1c1bd9f5ee2acb062a849a1b7e7e4e52622e7`.
**Metodo:** revisione statica dei sorgenti correnti su GitHub. Nessun file Python è stato modificato; non sono stati eseguiti compilazione, test automatici o prove runtime.
**Scopo:** documentare perché Isola non recupera automaticamente gli eventi del giorno precedente e definire una soluzione che riutilizzi `isola.db`, senza creare un secondo archivio autobiografico.

## 1. Stato verificato dei moduli

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_memoria.py` | 0.2.6 | `00843b6e1ac8c3272e4ff6d0d0b38c86a6fc500a` |
| `isola_conversazione.py` | 0.5.18 | `fe21ec62594c21ba89725966883350300961f7c9` |
| `isola_controllore.py` | 1.3.7 | `6e88d10d373aadb61b03f2adb3c7474f0830621b` |
| `isola_customtkinter.pyw` | 1.8.3 | `9b2498d2ca22b3411666bc433d8463a5d17de506` |
| `isola_azioni.py` | 0.12.1 | `d42b5d4233c3e8d14dd6933ea29fd73acb5dbf1b` |
| `isola_cognizione.py` | 0.3.1 | `00416e98614aff06a4a34648eff81e2f67a12b74` |
| `isola_cognitive_engine.py` | 0.7.3 | `abfbca46811135e67d632d0f5447c0c8dec8a815` |
| `isola_pianificatore.py` | 0.15.5 | verificato su `main` |

La shell costruisce una sola istanza di `Memoria` e la passa sia a `Conversazione` sia a `Cognizione`. I due motori condividono quindi il database, ma non un contesto autobiografico già ricostruito e mantenuto tra sessioni.

## 2. Cosa conserva realmente isola.db

Lo schema SQLite contiene:

- `messaggi`: `id` autoincrementale, `origine`, `riga`, `ts`, `label`, `ruolo`, `testo`, `inserito_il`;
- `stato`: coppie chiave/valore;
- `importazione`: stato delle importazioni.

La tabella `stato` contiene attualmente chiavi tecniche per revisione e proiezione (`revisione`, `proiezione_revisione`, `proiezione_digest`, `proiezione_righe`). **Non contiene un cursore di sessione o l'ultimo evento autobiografico assimilato.** La struttura chiave/valore può ospitare in futuro un cursore senza una nuova tabella, ma tale chiave non esiste ancora.

Le righe SQLite distinguono già le principali categorie:
- conversazioni, con ruoli Emi/Isola;
- resoconti terminali delle azioni, `origine="azione"`;
- decisioni AFK, `origine="decisione_afk"`;
- altre origini eventualmente registrate dagli strumenti.

I resoconti d'azione distinguono `COMPLETATO` da `ANNULLATO`, richiedente, obiettivo, passi pianificati, passi completati e passi non eseguiti. Le decisioni AFK registrano scelta, attività, frase formulata e stato effettivo dell'avvio: una decisione non viene presentata come azione già compiuta.

## 3. Limiti attuali del lettore SQLite

In `Memoria.messaggi()` sono stati rilevati quattro limiti rilevanti per un recupero autobiografico:

1. La SELECT non restituisce `id`, anche se la colonna è la chiave primaria autoincrementale.
2. L'ordinamento corrente è per `id`, non per timestamp.
3. Il filtro incrementale `da_ts` usa il confronto stretto `ts > ?`. Eventi con lo stesso timestamp al secondo possono essere esclusi al confine del cursore.
4. `_giorno_iso()` restituisce una stringa vuota per una data non riconosciuta; in quel caso il filtro data viene omesso e la query può restituire record di altri giorni. È un comportamento degradato silenzioso, non un errore esplicito.

La query senza limite può leggere tutti i record corrispondenti. Il recupero completo di una giornata non è quindi bloccato dal limite delle 20 battute della chat.

**Scelta consigliata per il futuro cursore:** usare l'`id` autoincrementale come punto di avanzamento persistente, perché garantisce di intercettare anche record inseriti successivamente con un timestamp storico o retrodatato. Recuperare i record con `id > ultimo_id`, includere `id` nella SELECT e ordinare il gruppo recuperato per `ts, id` per la presentazione cronologica. Il timestamp da solo, o la coppia `ts,id` usata come filtro incrementale, non garantiscono il recupero di inserimenti tardivi con data precedente.

I timestamp applicativi sono stringhe locali con precisione al secondo e senza offset esplicito. È sufficiente per la continuità sullo stesso PC, ma il contesto deve mantenere la provenienza e non trattare l'orario locale come un timestamp UTC.

## 4. Perché la prima risposta non ricorda automaticamente ieri

Il percorso di `Conversazione.rispondi()` è:

1. legge lo snapshot corporeo;
2. carica i prompt;
3. salva il messaggio di Emi in SQLite;
4. chiama `storia()`;
5. costruisce `system_prompt()`;
6. invia il payload a Gemma.

`storia()` legge SQLite, esclude `origine="azione"` e `origine="decisione_afk"`, quindi conserva soltanto le ultime 20 battute conversazionali. Questa separazione è intenzionale: resoconti e decisioni non devono essere trasformati in frasi pronunciate in chat.

Il system prompt riceve lo stato corporeo e il registro operativo del Controllore: episodio eventualmente attivo, ultimi cinque resoconti e residuo dell'attività condivisa. Non riceve un riepilogo completo della giornata precedente né una ricostruzione automatica degli eventi di ieri.

Gli strumenti `ricordi`, `ricordi_webui` e `check_awakening` sono disponibili al modello, ma non vengono invocati automaticamente dal flusso di avvio o da `rispondi()`. La loro disponibilità non equivale a un recupero garantito.

### check_awakening()

La funzione è uno strumento invocabile, non un bootstrap automatico. Legge il diario Markdown modificato più recentemente, usa il suo `mtime` per stimare il tempo di inattività e aggiunge fino a tre pensieri e due intuizioni selezionati dagli archivi interiori. Non legge la cronologia completa di `isola.db`, le decisioni AFK o tutti i resoconti delle azioni. Non sostituisce quindi il recupero autobiografico richiesto.

## 5. Stato delle attività e degli eventi AFK

- Gli episodi operativi di `isola_azioni.py` vivono in RAM e ripartono puliti all'avvio. Non viene salvato uno snapshot completo del piano dopo ogni passo.
- Il residuo di un'attività condivisa viene scritto nella chiave `attivita_condivisa` di `isola_azione_stato.json`, con obiettivo, passi fatti, passi rimanenti, intenti, inizio e ultimo aggiornamento. La scrittura avviene quando l'episodio condiviso viene completato o annullato, non dopo ogni singolo passo.
- `isola_azione_stato.json` non è un archivio generale degli episodi. `isola_stato_corporeo.txt` conserva la posizione e l'interazione corporea attuale, non lo storico delle transizioni.
- I resoconti terminali delle azioni vengono salvati in SQLite. Le decisioni AFK vengono salvate in SQLite con origine separata.
- I report AFK in attesa di consegna sono accodati in RAM. Se l'applicazione si chiude prima della consegna, la coda pendente può andare persa; una risposta Isola già consegnata viene invece registrata in SQLite.

Queste fonti consentono di ricostruire molti fatti, ma non garantiscono la ricostruzione di ogni passo di un episodio interrotto bruscamente.

## 6. Come il motore cognitivo riceve oggi la memoria

La classe attiva `Cognizione` sovrascrive `load_dna()` e legge **tutti i file .txt della cartella `uploads/prompts`**, tramite lo stesso caricatore della chat. Le costanti `DNA_PROMPT_FOLDER="systemprompt"` e `DNA_PROMPT_PREFIXES=("01_", "02_", "05_")` presenti nella classe base `IsolaCognitiveEngine` non descrivono il caricamento effettivo della sottoclasse attiva. Questa precisazione corregge la precedente lettura basata sulle sole costanti della classe base.

Il pensiero flash usa il DNA e una richiesta sensoriale breve; non riceve la cronologia autobiografica estesa. I pensieri normali e profondi ricevono direttiva temporale, evento scatenante, fino a 15 righe di discussione ripulite, visione, eventuale ricerca web, ricordi web, azioni selezionate, pensiero precedente, tema, intuizione, stato corporeo e percezione locale.

Il contesto di discussione perde i nomi dei parlanti durante la pulizia delle righe. Inoltre, la ricerca web automatica del pensiero cerca parole-segnale nelle righe ripulite: non dispone più dell'attribuzione Emi/Isola e può quindi scegliere una frase di Isola come segnale. È un limite di provenienza da tenere separato dal recupero autobiografico.

L'iniziativa autonoma usa un percorso distinto: `contesto_iniziativa_autonoma(max_caratteri=560)` combina fonti candidate, ne seleziona al massimo tre e aggiunge il contesto stabile di corpo e identità. Può includere intuizioni aperte, stato interiore, resoconti SQLite, due ricordi recenti, memoria visiva, temi, azioni JSONL, ricerche web, conversazioni da `webui.db` in sola lettura e discussione recente. Non costituisce una ricostruzione cronologica completa; alcuni frammenti perdono ruolo, data o provenienza.

## 7. Diagnosi e architettura proposta (NON IMPLEMENTATA)

La diagnosi è confermata: **il database contiene la memoria, ma non esiste ancora un recupero autobiografico obbligatorio all'inizio della sessione.** Chat e cognizione condividono l'oggetto `Memoria`, ma ciascun percorso costruisce contesti parziali e differenti.

Proposta da sottoporre ad approvazione prima di qualsiasi modifica:

1. All'avvio della nuova sessione, recuperare da SQLite gli eventi successivi all'ultimo cursore persistente; al primo avvio del nuovo meccanismo, ricostruire almeno la giornata precedente e quella corrente.
2. Usare l'`id` SQLite come cursore incrementale e `ts,id` per l'ordinamento leggibile. Salvare il cursore in una nuova chiave della tabella `stato`, senza creare un secondo database o una nuova tabella.
3. Preparare una memoria autobiografica di sessione una sola volta e renderla disponibile sia alla chat sia al motore cognitivo.
4. Conservare le categorie e la provenienza: conversazione, azione completata, azione annullata, decisione AFK, attività condivisa aperta, pensiero, intuizione e fonte esterna non devono diventare un'unica narrazione indistinta.
5. Aggiornare il contesto con i nuovi eventi senza rileggere l'intero archivio a ogni turno.
6. Se il materiale è troppo esteso, produrre un riepilogo con riferimenti agli eventi originali e indicazione delle omissioni. Non trasformare piani in fatti, decisioni in azioni o deduzioni in ricordi.
7. Mantenere il pensiero flash leggero; fornire la memoria autobiografica ai pensieri normali/profondi e all'iniziativa AFK in forma calibrata.

La tabella `stato` è tecnicamente riutilizzabile come archivio chiave/valore del cursore, ma al momento contiene soltanto le chiavi di revisione/proiezione: non esiste già una sessione persistente da riutilizzare.

## 8. Verifiche ancora necessarie

- Definire il criterio iniziale di recupero: giornata precedente completa, finestra temporale o ultimo punto di continuità; la proposta corrente privilegia ieri e oggi al primo bootstrap.
- Verificare che il cursore venga aggiornato soltanto dopo aver assimilato e reso disponibile il contesto, senza avanzarlo in caso di errore.
- Verificare inserimenti tardivi/retrodatati, record con lo stesso secondo e date non valide.
- Verificare il recupero distinto di chat, azioni, decisioni AFK e attività condivise.
- Verificare la continuità dopo chiusura ordinata e dopo interruzione improvvisa.
- Verificare che il contesto sia disponibile a entrambi i motori senza duplicazioni o crescita incontrollata del prompt.
- Eseguire in seguito compilazione, test automatici e prove runtime su Windows con LM Studio.

**Esito:** audit statico completato; nessuna modifica al codice, allo schema SQLite o ai prompt. La proposta di implementazione resta in attesa di approvazione.

---

## Revisione precedente: fasi A-D del Controllore (20-12-2026)

La sezione seguente conserva la verifica delle fasi A-D. Il suo riferimento HEAD e le versioni riportate sono lo snapshot del 20-12-2026, non lo stato corrente di main al 21-12-2026. Per la continuità autobiografica fa fede l'audit iniziale di questo documento.

### Verifica integrata del Controllore: fasi A-D — 20-12-2026

**Riferimento:** branch `main`, HEAD `0b3ec499bc2e57be484c34bd1082c20014df5025`.
**Scopo:** registrare la revisione e le correzioni di concorrenza, ripresa delle attività e arresto ordinato del runtime.
**Metodo:** lettura dei file correnti su GitHub e controlli statici mirati. Sono state superate 17 verifiche statiche integrate. Non sono stati eseguiti `py_compile`, test automatici o prove runtime su Windows/LM Studio.

## 1. File e versioni correnti

| File | Versione | Blob SHA |
|---|---:|---|
| `isola_controllore.py` | 1.3.5 | `e85720789b22cb0057e80c86c790e34c08fc013d` |
| `isola_customtkinter.pyw` | 1.8.2 | `7f160738d1a0392e8089e1cae89ae296172eb8d8` |
| `isola_memoria.py` | 0.2.6 | `00843b6e1ac8c3272e4ff6d0d0b38c86a6fc500a` |
| `isola_finestra_qt_modificato.py` | 1.3.2 | `c9b73a2d64ad1d7465fb3a540168482e0707b8af` |
| `isola_llm.py` | 0.1.4 | `9529ce9a2dfd30fbc76157d88ea324137ebeb396` |

## 2. Fase A — ripresa atomica delle attività

In `isola_controllore.py`:

- `_libera_sospensione()` accetta l'identificatore atteso dell'episodio e, sotto `_mx_avanzamento`, verifica che l'episodio corrente sia ancora quello valutato prima di modificare latch e sospensione.
- La decisione di abbandono verifica l'identità dell'episodio e chiama `azioni.cancel()` nella stessa sezione critica.
- Il resoconto terminale viene acquisito dopo la cancellazione, così da registrare lo stato effettivo e non una copia precedente.
- Anche il percorso di fallback, quando il Pianificatore non è disponibile, passa l'identificatore dell'episodio. Una valutazione obsoleta non può quindi liberare la sospensione di un episodio successivo.

**Commit principali:** `3180d2a`, `0370470`.

## 3. Fase B — sincronizzazione dei report e delle voci

Introdotti lock distinti per la coda dei report (`_mx_report`) e per la prenotazione della voce (`_mx_voce`).

- La prenotazione di una voce è atomica: due thread non possono avviare contemporaneamente due generazioni vocali.
- Chat e voce autonoma condividono la prenotazione degli identificatori dei report; lo stesso report non può essere consegnato due volte dai due percorsi.
- La coda viene modificata sotto lock, ma le chiamate a Conversazione/Gemma e gli aggiornamenti UI avvengono fuori dai lock.
- Un report viene rimosso soltanto dopo una generazione riuscita. In caso di errore resta pendente e la prenotazione viene rilasciata.

**Commit principali:** `27387eb`, `283ceea`.

## 4. Fase C — sincronizzazione della cache dei Desideri

La cache delle sintesi e le strutture di coda/tentativi sono protette da `_mx_sintesi`.

- Le letture pubbliche restituiscono una copia della cache, senza esporre il dizionario interno.
- Le scritture sono atomiche tramite file temporaneo e sostituzione.
- Ogni ID viene prenotato durante l'elaborazione: richieste ripetute per lo stesso desiderio non avviano lavori duplicati.
- Il worker ricontrolla la cache prima di chiamare Gemma e rilascia sempre la prenotazione nel blocco `finally`.
- La chiamata al modello avviene fuori dal lock.

Prompt, parametri del modello, limiti di token e politica dei tentativi sono rimasti invariati.

**Commit di correzione e consolidamento:** `5fe7b5e`, `6d8508f`. Il secondo commit corregge un'accidentale duplicazione della coda del file introdotta dal primo; la verifica finale conferma una sola definizione di `segnala_attivita_chat`.

## 5. Fase D — arresto ordinato di thread e risorse

- Il Controllore e il CicloPonte registrano i propri worker in registri sincronizzati. Durante l'arresto rifiutano nuovi worker e attendono quelli già avviati.
- I worker gestiti da Controllore e Ponte sono non-daemon: il processo non può terminare lasciandoli interrompere bruscamente mentre usano risorse condivise.
- `Memoria.chiudi()` acquisisce lo stesso lock del database prima di eseguire commit e close.
- La UI ferma i timer; il coordinatore centrale arresta Ponte e Controllore prima di Conversazione, Memoria e LLM.
- `IsolaLLM.stop()` comunica se il worker unico è realmente terminato; il coordinatore ripete l'attesa quando necessario.

**Trade-off deliberato:** se un worker del Ponte o del Controllore resta bloccato indefinitamente, la chiusura dell'applicazione continua ad attendere. È preferito lasciare il processo in attesa piuttosto che chiudere risorse ancora utilizzate o terminare il processo mentre un worker non-daemon è vivo.

**Commit principali:** `9009b44`, `9d0be5d`, `d71c11a`, `2b130db`, `0b3ec49`.

## 6. Interazione corporea durante AFK e report

La revisione integrata conserva il comportamento già introdotto per le interazioni corporee condivise:

- Lo stato corporeo verificato viene passato alla decisione AFK. Se Isola decide di mantenere il contatto, la decisione è registrata come condivisa senza creare un episodio fittizio né inventare un'escalation dell'interazione.
- Il Controllore non blocca più l'iniziativa AFK soltanto perché è presente un contatto corporeo.
- Il pannello AZIONI può mostrare lo stato corporeo anche quando non esiste un episodio del motore azioni.
- Se il contatto è ancora attivo quando Emi disattiva AFK, viene accodato un report dedicato; la coda usa le stesse protezioni contro duplicazioni e perdite.

**Limite noto:** il report specifico del contatto viene accodato al momento della disattivazione AFK solo se il contatto risulta ancora attivo in quel momento. Il collegamento tra la decisione di terminare il contatto e la chiamata allo strumento `aggiorna_interazione_corporea(..., fine=True)` non è attestato da questa revisione.

## 7. Verifiche statiche integrate

Sono state controllate e superate 17 condizioni, tra cui:

1. controllo dell'identificatore episodio prima di rilasciare la sospensione;
2. cancellazione atomica sotto `_mx_avanzamento`;
3. acquisizione dello stato terminale dopo la cancellazione;
4. lock dedicato per coda report e prenotazione voce;
5. prenotazioni condivise tra chat e voce autonoma;
6. rimozione dei report soltanto dopo esito positivo;
7. lock e prenotazione degli ID nella cache Desideri;
8. rilascio delle prenotazioni nel percorso `finally`;
9. chiamate a Gemma fuori dai lock;
10. worker Controllore e Ponte non-daemon e avviati tramite helper;
11. chiusura SQLite protetta dal lock del database;
12. coordinatore Qt che attende e ripete l'arresto dei worker;
13. esito dello stop LLM verificabile e ripetuto dal coordinatore;
14. presenza di una sola definizione di `segnala_attivita_chat`;
15. import necessari presenti nei moduli aggiornati.

## 8. Verifiche ancora necessarie

**Non ancora verificato:**

- compilazione Python dei file aggiornati;
- test automatici e test di concorrenza;
- chiusura reale dell'app mentre Gemma sta rispondendo;
- chiusura con un'attività autonoma o una sintesi Desideri in corso;
- comportamento in caso di worker realmente bloccato;
- consegna effettiva dei report AFK in chat/voce;
- persistenza e chiusura SQLite durante un arresto reale.

Questa documentazione attesta la coerenza rilevata nel codice e nei controlli statici, non un collaudo runtime. La prova sul PC Windows con LM Studio resta necessaria.

---

# Stato aggiornato per revisione Gemini — 20-12-2026

**Riferimento:** branch `main`, HEAD `7d47eb59e1ad7182b6afbf753483461350516cef`.
**Scopo:** aggiornare la fotografia del codice dopo le correzioni MemoryVision e chiarire lo stato reale della continuità tra sessioni.
**Metodo:** ispezione statica dei file su GitHub. Non sono stati eseguiti `py_compile`, test automatici o prove runtime su Windows/LM Studio.

## 1. Stato dei file correnti

- `isola_conversazione.py`: versione **0.5.15**, blob `cc614469ec7d6c3615789ca0f943413b1ff88606`.
- `isola_customtkinter.pyw`: versione **1.6.9**, blob `594cdd1448b620e465fe608a34415869b286dbd0`.
- `isola_memoria.py`: versione **0.2.5**, blob `1c2fc37a42781f6da5b62d6ac987440136d9d463`.
- `isola_strumento_visione_web.py`: versione **0.3.3**, blob `07762ea17c087a7b68e9b95a08303ce959a9ff9e`.
- `isola_strumento_memoria_visiva.py`: versione **0.6.0**, blob `a9e00b2f42e646079f52827aff4c13e55b668929`.

Gli ultimi commit rilevanti individuati su `main`:
- `0d87a51` — migliora verifiche visive e follow-up MemoryVision.
- `58cc537` — corregge riconoscimento follow-up visivi.
- `7d47eb5` — evita riferimenti visivi obsoleti dopo un errore.

## 2. MemoryVision: attivazione e verifica continua

La versione 0.5.15 di `isola_conversazione.py`:
- riconosce il nome univoco di un'immagine realmente presente in `memoryvision` e forza `identify_image` senza dipendere dalla scelta spontanea di tool-calling di Gemma;
- passa a `identify_image` anche il testo originale del messaggio di Emi come domanda;
- conserva in memoria dell'istanza il riferimento all'ultima immagine MemoryVision osservata con successo;
- riconosce follow-up visivi espliciti e riapre il file per una nuova analisi dei pixel;
- riutilizza il risultato se la stessa immagine viene richiesta nuovamente nello stesso turno, evitando una seconda analisi identica;
- non mantiene un riferimento visivo quando l'analisi di `identify_image` fallisce.

Il riferimento all'ultima immagine è temporaneo e vive nell'istanza di `Conversazione`: non è una memoria persistente tra riavvii. Se Isola viene chiusa e riaperta, questo riferimento non viene ripristinato dal database.

## 3. Conteggio delle immagini MemoryVision

La versione 0.3.3 di `isola_strumento_visione_web.py` aggiunge `count_memory_images()`, registrato dalla shell 1.6.9. Il metodo conta i file immagine supportati e distingue:
- totale immagini;
- immagini con file di nota `.txt` associato;
- immagini senza nota associata.

Il conteggio non apre i pixel, non interroga Gemma e non modifica le note.

## 4. Continuità della conversazione tra sessioni: stato effettivo

La cronologia conversazionale è persistita in SQLite tramite `Memoria` e il database `isola.db`. La shell costruisce una nuova istanza di `Memoria` e una nuova istanza di `Conversazione` all'avvio, apre la memoria e chiama `conversazione.apri()`. I messaggi precedenti non vengono quindi cancellati semplicemente chiudendo l'applicazione.

La funzione `Conversazione.storia()` legge i record dal database, esclude gli archivi di azioni e le decisioni AFK dalla normale cronologia chat, e applica il limite `max_storia` (default 20) prima di costruire il contesto OpenAI-compatible. Pertanto la cronologia completa resta archiviata, ma non viene inviata integralmente a Gemma a ogni turno.

**Funzionalità non ancora implementata:** non risulta presente un riepilogo persistente della sessione precedente, né una procedura dedicata che identifichi l'ultima sessione, sintetizzi i temi aperti e reinserisca tale sintesi nel contesto al riavvio. La richiesta concordata è che Isola riprenda il filo dell'ultima conversazione, inclusi argomenti in sospeso, senza caricare migliaia di messaggi e senza confondere le sessioni. Questa è una proposta di lavoro successiva, non una modifica già presente nel codice. Non è stato modificato lo schema SQLite né aggiunto alcun riepilogo in questo aggiornamento documentale.

### Revisione richiesta a Gemini sulla continuità

1. Verificare il ciclo di apertura e chiusura di `Memoria` e `Conversazione`: confermare che i messaggi siano persistiti e ricaricati correttamente dopo un riavvio.
2. Verificare come `max_storia` viene inizializzato e applicato: confermare il limite effettivo e che i record esclusi (azioni e decisioni AFK) restino comunque conservati e accessibili ai rispettivi sistemi.
3. Proporre il punto più sicuro per costruire un riepilogo persistente dell'ultima sessione, senza alterare o cancellare la cronologia SQLite esistente.
4. Valutare come distinguere una sessione appena conclusa da una sessione ancora attiva, tenendo conto di chiusure anomale e arresti improvvisi.
5. Proporre un recupero compatto del contesto: temi principali, fatti recenti, decisioni e questioni rimaste aperte. Evitare di reinviare l'intera cronologia al modello.
6. Garantire che il riepilogo venga trattato come contesto storico e non come una nuova battuta pronunciata da Emi o Isola.
7. Non introdurre un secondo motore cognitivo, un nuovo planner o modifiche al modello/worker LM Studio. Preferire una soluzione minima nei moduli di memoria e conversazione.
8. Non modificare il database, il codice o i prompt durante la revisione. Restituire prima analisi, file/funzioni coinvolti, rischi e proposta minima.

## 5. Verifiche ancora necessarie

- Testare su Windows la chiusura e riapertura di Isola e verificare la persistenza della cronologia.
- Verificare il comportamento di MemoryVision con immagini reali, follow-up ripetuti, file rinominati/eliminati e analisi fallite.
- Eseguire `py_compile` e test mirati sui file modificati.
- Verificare runtime del worker multimodale e richieste effettive a LM Studio.

**Limite della verifica corrente:** i punti sopra descrivono ciò che risulta dall'ispezione statica del repository. Non attestano prove runtime superate.

---

# Verifica — affidabilità dell'osservazione visiva e MemoryVision

**Aggiornato:** 20-12-2026  
**Riferimento:** branch `main`, HEAD `86ba532298deb24ca9e01e861f480a06402cb244`.  
**Scopo:** documentare a Gemini la modifica appena applicata e chiedere una revisione indipendente del codice.  
**Natura della verifica di Vale:** ispezione statica dei file su GitHub e confronto dei commit. Non sono stati eseguiti `py_compile`, test automatici o prove runtime su Windows/LM Studio.

Questa sezione sostituisce la precedente fotografia dello stato visivo. Le sezioni storiche successive sono conservate, ma non descrivono necessariamente il codice attuale.

## 1. File modificati e versioni correnti

- `isola_strumento_visione_web.py` **0.3.2**  
  Blob: `9f8ebdc2e486265430debaa668b83b1135e623a8`
- `isola_strumento_memoria_visiva.py` **0.6.0**  
  Blob: `a9e00b2f42e646079f52827aff4c13e55b668929`
- `isola_conversazione.py` **0.5.13**  
  Blob: `3e730af05b15b092ed146fe5fd2f1b4d94bc8265`

La serie comprende 9 commit da `83d80b3` a `86ba532`. Il confronto GitHub conferma che sono stati modificati soltanto questi tre file: `isola_conversazione.py` (+62/-8), `isola_strumento_memoria_visiva.py` (+150/-94), `isola_strumento_visione_web.py` (+50/-31). Nessun workflow CI è risultato associato al commit.

## 2. Modifiche a Visione Web e MemoryVision

### Integrità della risposta multimodale

Entrambi i moduli ora controllano `finish_reason`: se la risposta termina con `length`, l'analisi viene considerata incompleta e genera un errore esplicito, non una descrizione apparentemente valida. Il controllo viene applicato sia alle risposte del worker condiviso sia al percorso HTTP diretto.

L'estrazione del contenuto accetta testo semplice o segmenti testuali. `reasoning_content` non viene concatenato all'osservazione e non viene mostrato come descrizione: resta escluso dal testo destinato a Isola. Risposte vuote o prive di testo utile vengono rifiutate.

### Preparazione dei pixel

- In entrambi i percorsi viene conservato il formato originale prima di applicare `ImageOps.exif_transpose`, così la scelta della serializzazione non dipende da `image.format` dopo la trasformazione.
- MemoryVision mantiene normalizzazione, ridimensionamento a lato massimo 1600 pixel e limite di dimensione del payload già previsti. Il MIME restituito corrisponde al formato effettivamente serializzato.
- Visione Web mantiene la normalizzazione dei formati già supportati.
- Le GIF vengono gestite usando il primo fotogramma. Non viene analizzata l'intera animazione.
- Il payload multimodale MemoryVision usa ora lo stesso ordine di Visione Web: `image_url` prima del testo.

### Limiti e parametri preservati

Non sono stati modificati Gemma 4, il modello configurato, LM Studio, il worker unico, la temperatura, né i budget: **700 token** per Visione Web e **1100 token** per MemoryVision. Il controllo di `finish_reason` non aumenta né riduce i limiti.

## 3. Salvataggio delle note visive

`save_visual_note()` ricostruisce le sezioni strutturate della nota e corregge il precedente ramo irraggiungibile. Se i parametri facoltativi non vengono forniti o sono vuoti, titolo, impressione ed emozione già presenti vengono conservati quando disponibili nella descrizione ricevuta o nella nota esistente. Prima della sovrascrittura viene mantenuto il backup previsto.

Resta obbligatoria una sezione `OSSERVAZIONE:` non vuota e resta necessario che l'immagine corrispondente esista nella memoria visiva. Non è stato introdotto un sistema per verificare semanticamente se il testo della nota corrisponda davvero ai pixel: questa validazione dipende dall'analisi visiva e dal corretto uso dello strumento.

## 4. Comportamento di check_visual_memories()

Il percorso distingue ora tre casi:

1. **Nuova osservazione:** se manca una nota testuale, l'immagine viene analizzata. La descrizione viene salvata soltanto dopo un'osservazione valida.
2. **Nota preesistente:** se esiste già il file `.txt`, il testo viene presentato come memoria testuale storica, esplicitando che non è una nuova osservazione dei pixel e non è stata verificata durante quella consultazione.
3. **Errore di analisi:** il fallimento di una singola immagine viene registrato separatamente, non contato come corrispondenza e non usato come descrizione. Se tutte le analisi falliscono e non ci sono risultati o note valide, la funzione restituisce un errore riconoscibile dal livello conversazionale. Se alcune immagini riescono, i risultati validi vengono mantenuti e gli errori sono riportati separatamente.

Le note storiche già esistenti non vengono rianalizzate automaticamente. Per ottenere una nuova osservazione della stessa immagine si può usare `identify_image()`; in alternativa, occorre rimuovere/spostare la vecchia nota associata prima di chiedere a MemoryVision di rigenerarla.

## 5. Ciclo conversazionale dopo una richiesta visiva

La versione **0.5.13** di `isola_conversazione.py` modifica la gestione delle tornate con più tool call:

- Le chiamate della stessa tornata vengono processate tutte. Il fallimento di uno strumento visivo non interrompe la tornata e non scarta eventuali risultati già ottenuti.
- Gli errori visivi, inclusi gli argomenti non validi, vengono restituiti al modello come contenuto tool esplicito, invece di usare il precedente marcatore che interrompeva immediatamente il ciclo.
- Se tutte le chiamate visive falliscono e non sono stati richiesti strumenti non visivi, viene restituita una risposta sicura deterministica senza una seconda generazione di Gemma.
- Dopo una tornata che contiene strumenti visivi viene aggiunto un messaggio di sistema contestuale per la risposta successiva. Le istruzioni distinguono osservazioni dirette dei pixel, note storiche, corrispondenze web e analisi fallite. Isola deve riferire soltanto i dettagli osservati, attribuire correttamente le note storiche e non colmare le lacune con dettagli plausibili o con il nome del file.
- I risultati web e quelli di strumenti non visivi possono essere riferiti separatamente dall'osservazione diretta.

La protezione è pensata per impedire che un errore visivo venga trasformato in una descrizione inventata, senza perdere risultati validi provenienti da altre chiamate nella stessa tornata.

## 6. Visione Web: ricerca inversa e GIF

- `_load_local_memory_image()` e l'elenco delle immagini locali includono ora il formato GIF.
- `identify_reverse_image()` etichetta chiaramente l'analisi Gemma come non disponibile se la visione rapida fallisce. La ricerca inversa può comunque produrre corrispondenze web valide, ma queste non vengono presentate come conferma visiva di Gemma.
- Un errore della componente visiva non invalida automaticamente eventuali risultati indipendenti della ricerca inversa.

## 7. Verifiche statiche effettuate da Vale

- Rifetch dei tre file aggiornati da `main`; versioni e blob SHA corrispondono ai contenuti descritti.
- Confronto tra commit iniziale e finale: 9 commit, 3 file modificati, nessuna divergenza rispetto al commit base.
- Ispezione della gestione di `finish_reason`, contenuto testuale e separazione da `reasoning_content` nei due moduli visivi.
- Ispezione della conservazione del formato originale prima della trasposizione EXIF e della coerenza tra formato serializzato e MIME.
- Ispezione del flusso di `check_visual_memories()`, inclusi risultati misti, errori parziali, filtro per argomento e salvataggio soltanto dopo analisi valida.
- Ispezione del ramo di salvataggio delle note e della conservazione dei campi facoltativi.
- Ispezione del ciclo tool-calling con più strumenti, del comportamento quando falliscono tutte le chiamate visive e delle istruzioni contestuali post-tool.
- Nessun workflow CI associato all'HEAD.

**Non verificato:** compilazione Python, test unitari, comportamento runtime del worker, richieste effettive a LM Studio, qualità delle descrizioni, gestione di file reali con EXIF/GIF, rendering degli errori nella UI e comportamento in presenza di più tool call reali.

## 8. Revisione indipendente richiesta a Gemini

Verificare il codice corrente su `main`, partendo dal commit `86ba532298deb24ca9e01e861f480a06402cb244`, non basandosi soltanto su questa descrizione.

Concentrarsi in particolare su:

1. **Correttezza del controllo di troncamento:** `finish_reason` viene letto correttamente in tutte le forme di risposta effettivamente restituite da `IsolaLLM.interprete()` e dal percorso HTTP? Ci sono risposte valide che potrebbero essere scartate oppure risposte troncate che potrebbero passare?
2. **Estrazione del testo:** la gestione di `message.content` stringa/lista è compatibile con le risposte reali di LM Studio? Ci sono forme di contenuto che vengono perse o convertite male?
3. **EXIF e formati:** la scelta del formato sorgente prima di `exif_transpose` risolve il rischio segnalato? MIME e byte restano coerenti in tutti i rami, compresi JPEG, PNG, WebP e GIF?
4. **MemoryVision parziale:** se alcune immagini riescono e altre falliscono, il risultato distingue sempre in modo non ambiguo osservazioni, note storiche ed errori? Un errore può ancora diventare un match o una descrizione?
5. **Salvataggio note:** il ramo corretto conserva davvero osservazione, impressione, emozione e titolo senza cancellare informazioni quando i parametri opzionali sono omessi? Individuare eventuali casi di regressione.
6. **Tool calling multiplo:** la gestione della tornata conserva tutti i risultati validi? Il criterio «tutte le chiamate visive fallite» distingue correttamente le chiamate non visive e gestisce anche argomenti invalidi, tool mancanti ed eccezioni?
7. **Risposta finale:** il messaggio di sistema post-tool è collocato nel punto giusto e resta efficace nella generazione successiva? Esiste un percorso in cui Gemma può ancora presentare come osservazione diretta una nota storica o un risultato web, oppure inventare dettagli dopo un errore?
8. **Ricerca inversa:** il fallimento della visione Gemma resta separato dai risultati web validi, senza dichiarare osservata l'immagine?
9. **Compatibilità e regressioni:** cercare errori di sintassi, riferimenti a variabili non definite, rami irraggiungibili, firme non compatibili e cambiamenti involontari fuori dal perimetro.

Per ogni rilievo, indicare file, funzione e righe, gravità, scenario concreto e correzione minima suggerita. Separare rigorosamente:
- bug dimostrabili dal codice;
- rischi plausibili non dimostrati;
- aspetti che richiedono un test runtime.

**Vincoli della revisione:** non proporre modifiche a Gemma 4, modello, configurazione LM Studio, worker unico, temperatura o budget token. Non ampliare l'architettura e non introdurre nuovi motori, parser o livelli decisionali. Cercare prima eventuali bug nel codice appena modificato.

**Criterio di accettazione:** nessun errore visivo deve poter essere trasformato in una descrizione inventata; le osservazioni valide devono restare disponibili anche quando un'altra immagine o un altro tool fallisce; le note storiche devono restare riconoscibili come note e non come nuove osservazioni dei pixel.

**Commit implementazione:** [`86ba532`](https://github.com/riflettosamente/isola/commit/86ba532298deb24ca9e01e861f480a06402cb244).


---

## Analisi MACRO problemi (commit `788b634`)

**Riferimento:** branch `main` di `riflettosamente/isola`, commit `788b634` (sola analisi statica + `py_compile`, nessuna modifica al codice né al repository).  
**Stato verificato positivo:** `python3 -m py_compile` passa senza errori di sintassi su tutti i file `.py`/`.pyw`. Il cablaggio degli eventi tool in Qt (`4e7929e`: `segnale_tool`, `_tool_widget_in_corso`, `_cb_tool`, `_su_tool_evento`) è coerente e thread-safe tramite `Signal`. `isola_validazione_piano.py` usa booleani rigorosi (`1dd88be`) e `Visione Web` è stato instradato sul worker unico `IsolaLLM` (`751b136`, `48692ac`).

### 1. Latenza strutturale e inversione di priorità su ogni messaggio *(impatto alto)*
- `Controllore._inoltra()` esegue **due chiamate sequenziali `stream=False`** (`plan_action` → `Conversazione.rispondi`), con eventuale secondo tentativo di `plan_action`.
- In `isola_llm.py:195-196`, `annulla_cognitivi` scatta **solo** per `PRIORITA_CHAT` (`0`), **non** per `PRIORITA_PIANIFICATORE` (`1`). Quindi, se è in corso un pensiero (`2`) o un'interpretazione (`3`), il messaggio di Emi attende che quella richiesta finisca prima ancora di avviare il Pianificatore.
- *Ipotesi da verificare su LM Studio*: alternare due `system` prompt diversi (Pianificatore vs Chat) sullo stesso modello può invalidare la KV cache ad ogni turno.

### 2. Assenza di rete di sicurezza automatica *(rischio regressioni alto)*
- Con **26.324 righe Python** in evoluzione rapida (24 commit nell'ultimo ciclo), **non esistono più test automatici nel repository** (cartella `tests/` rimossa) né un file `requirements.txt` / `pyproject.toml` che dichiari e fissi le dipendenze reali (`PySide6`, `requests`, `pydantic`, `Pillow`, `bs4`, `ddgs`, ecc.).

### 3. Flusso immagini ancora parziale e fragile *(impatto medio-alto)*
- Anche dopo la conversione JFIF → JPEG (`7bf24fe`), **`isola_strumento_memoria_visiva.py` non ridimensiona ancora** le immagini grandi (`thumbnail` / `max_side` assenti), a differenza di `isola_strumento_visione_web.py`.
- Sia Memoria Visiva sia Visione Web chiamano **`llm.interprete()` (`PRIORITA_INTERPRETE = 3`)**, la priorità più bassa: l'analisi visiva richiesta tramite tool in chat può accodarsi dietro pensieri/pianificatore o essere annullata dall'arrivo di un nuovo messaggio chat.

### 4. File monolitici e debito legacy *(manutenibilità)*
- Tre moduli concentrano gran parte del sistema: `isola_controllore.py` (**3.006 righe**), `isola_finestra_qt_modificato.py` (**2.519 righe**) e `isola_cognitive_engine.py` (**2.488 righe**), aumentando il rischio di effetti collaterali ad ogni intervento.
- Restano file duplicati/legacy non usati dal runtime Qt: `isola_pensiero.pyw` (**4.958 righe**, duplica `IsolaCognitiveEngine`), `isola_finestra_qt.py` (**893 righe**) e la dipendenza attiva della finestra Qt da `isola_ui.py` (**2.357 righe**, legacy CustomTkinter).

### 5. Configurazione sparsa e disallineamento versioni *(ordine operativo)*
- Il percorso `F:\\OPEN WebUI` è ripetuto come default in **7 file diversi** (`isola_cognitive_engine.py`, `isola_conversazione.py`, `isola_customtkinter.pyw`, `isola_memoria.py`, `isola_strumento_memoria_cognitiva.py`, `isola_strumento_memoria_visiva.py`, `isola_strumento_visione_web.py`).
- Alcune versioni in testata restano indietro rispetto ai commit (es. `isola_conversazione.py` segna ancora `0.5.11` dopo 4 commit funzionali su tool calling e audit).

### Ordine di priorità consigliato (in attesa di approvazione)
1. **Minimo rischio, alto beneficio**: far sì che la chiamata `PRIORITA_PIANIFICATORE` originata da un messaggio di Emi annulli subito pensieri/interpreti in corso (`isola_llm.py`) e aggiungere il ridimensionamento JPEG anche in `isola_strumento_memoria_visiva.py`.
2. **Stabilità**: introdurre un `requirements.txt` minimale e smoke test sui contratti critici (`Controllore`, `Conversazione`/tool-calling, `IsolaLLM`, `isola_validazione_piano`).
3. **Pulizia graduale**: archiviare o rimuovere i file legacy non più importati solo dopo verifica d'uso.

---

## Tracciamento delle chiamate agli strumenti nella chat Qt (20-12-2026)

La catena di osservabilità degli strumenti è collegata al runtime Qt senza confondere le notifiche tecniche con i messaggi conversazionali.

- `isola_conversazione.py`: `rispondi()` emette `ATTEMPT` appena Gemma richiede uno strumento. Dopo la validazione o l'esecuzione emette uno stato terminale: `INVALID_ARGS`, `MISSING`, `ERROR` oppure `RETURNED`. Ogni evento contiene ID della chiamata, nome dello strumento, stato e sequenza; non contiene argomenti né risultato.
- `RETURNED` significa soltanto che l'handler ha restituito normalmente. Non certifica che l'operazione abbia avuto successo sul piano funzionale.
- `isola_controllore.py`: inoltra gli eventi sia nei turni chat ordinari sia nelle voci autonome generate da `_voce_isola()`. Il callback MemoryVision per l'associazione agli episodi resta separato e invariato.
- `isola_finestra_qt_modificato.py`: un Signal Qt dedicato trasferisce gli eventi dal thread di lavoro al thread GUI. La chat mostra una nota tecnica separata dai fumetti; il testo della nota viene aggiornato da tentativo a esito usando l'ID della chiamata. Le notifiche non sono inviate a Conversazione e non entrano nella memoria.
- Il callback è protetto: un errore nella visualizzazione non interrompe la validazione o l'esecuzione dello strumento.

**Verifica statica:** copertura dei percorsi chat e voce; evento iniziale e stati terminali; correlazione delle chiamate multiple; uso del Signal Qt; nessun argomento o risultato passato alla UI.

**Non ancora verificato a runtime:** resa grafica, aggiornamento della stessa nota per ogni chiamata, chiamate multiple in un turno, errori JSON e strumenti con errore/non disponibili. Non sono stati eseguiti test runtime né compilazione Python per questa modifica.

---

# Aggiornamento architetturale e stato delle verifiche
**Aggiornato:** 20-12-2026  
**Riferimento:** branch `main`, dopo gli interventi su runtime Qt, Controllore, Pianificatore e consegna report AFK.  
**Natura della verifica:** ispezione statica dei file GitHub. Non equivale a test di esecuzione con LM Studio.

> Questa sezione integra e aggiorna la precedente analisi, che resta conservata sotto come fotografia storica. In caso di differenza, per lo stato attuale del codice prevale questa sezione.


## Aggiornamento operativo — interazioni corporee e stato corrente

**Aggiornato:** 19-12-2026  
**Riferimento:** branch `main`. Questa fotografia è successiva alle sezioni storiche sottostanti e prevale sulle versioni e sulle descrizioni dei flussi che risultano superate.

### 1. Stato dei file correnti

- `isola_customtkinter.pyw` **1.6.6**: registra lo strumento conversazionale `aggiorna_interazione_corporea`, collegato a `isola_posizioni.aggiorna_interazione_corporea()`. La registrazione è affidata al tool-calling di Gemma, non a un parser lessicale del Controllore.
- `isola_conversazione.py` **0.5.11**: istruisce Gemma a registrare soltanto contatti fisici espliciti nel presente e inserisce nel system prompt l'interazione attualmente presente nel file corporeo, distinguendola dalle azioni autonome di Isola.
- `isola_posizioni.py` **0.7.0**: introduce la scrittura condivisa e atomica di `isola_stato_corporeo.txt`, oltre alla funzione che avvia o conclude un'interazione fisica.
- `isola_azioni.py` **0.12.1**: usa la scrittura condivisa dello stato corporeo quando aggiorna la posizione di Isola, così da non cancellare l'interazione attiva.
- `isola_finestra_qt_modificato.py` **1.0.5**: `componi_stato()` conserva l'interazione attiva quando cambia la stanza di Emi o Isola; `scrivi_posizione()` passa dalla funzione di aggiornamento condivisa.
- `isola_controllore.py` **1.1.4**: oltre all'allineamento AFK e alla rimozione del parametro progressivo, sopprime le seconde battute per le azioni di Emi e genera report colloquiali per le iniziative AFK di Tempo Libero, mantenendoli pendenti fino alla generazione effettiva.
- `isola_chat_ponte.py` **0.9.1**: Ponte limitato a sincronizzazione e riconoscimento delle interruzioni esplicite; non è un secondo ingresso decisionale.
- `isola_pianificatore.py` **0.15.5**: non riceve più il contesto dei rifiuti precedenti e non espone più il parametro o il ramo di pianificazione progressiva.

### 1.4 Visione Web collegata al worker unico e gestione degli errori visivi

- `isola_strumento_visione_web.py` **0.2.2**: valutazione candidati e identificazione immagini passano da `_chiama_llm()`. Nel runtime Qt usa `IsolaLLM.interprete()`; il fallback HTTP resta disponibile per l'uso standalone. Payload, prompt e modello restano invariati.
- `isola_customtkinter.pyw` **1.6.7**: inietta il worker condiviso anche nell'istanza Visione Web, come già avveniva per MemoryVision.
- Risposte vuote o errori non vengono trasformati in punteggi neutri fittizi. I candidati non analizzati vengono esclusi; se nessuno è analizzato correttamente, la ricerca restituisce un errore esplicito. Le immagini locali e gli URL diretti segnalano il fallimento senza presentare l'immagine come osservata.
- La ricerca inversa può proseguire se l'osservazione rapida di Gemma fallisce, ma dichiara che il contesto visivo non è disponibile.

**Verifica statica:** iniezione del worker presente nello shell; entrambe le richieste multimodali instradate da `_chiama_llm()`; tutti i chiamanti di `_evaluate_image_candidate()` gestiscono il fallimento; nessun punteggio fittizio in caso di errore.

**Non ancora verificato a runtime:** analisi immagini tramite LM Studio su Windows, inclusi risposta valida, risposta vuota, worker non disponibile e fallback standalone. Non sono stati eseguiti test runtime né compilazione Python.

### 1.3 Normalizzazione delle immagini JFIF per Gemma 4

- `isola_strumento_visione_web.py` **0.2.1**: le immagini con MIME JPEG, inclusi i file JFIF, vengono decodificate e ricodificate in JPEG RGB standard prima dell'invio multimodale. La normalizzazione usa Pillow; se Pillow manca o la decodifica fallisce, l'invio viene interrotto con un errore esplicito invece di inoltrare i byte originali.
- `isola_strumento_memoria_visiva.py` **0.3.1**: `.jfif` viene convertito realmente in JPEG RGB standard prima della codifica Base64 e dell'invio a Gemma 4. Il file originale resta invariato; in caso di errore la nota visiva non viene scritta.
- Pillow è dichiarato tra le dipendenze di entrambi gli strumenti. Le altre immagini non JFIF in MemoryVision mantengono il percorso precedente.

**Verifica statica:** conversione effettiva presente nei due percorsi, MIME `image/jpeg` mantenuto, originale non sovrascritto e fallback all'invio grezzo JFIF assente.

**Non ancora verificato a runtime:** conversione su Windows e lettura effettiva da parte di Gemma 4 tramite LM Studio. Non sono stati eseguiti test runtime né compilazione Python.

### 1.2 TAB Intuizioni e selezione delle tracce interiori

- `isola_finestra_qt_modificato.py` **1.0.6**: il TAB Intuizioni deduplica in visualizzazione i record con lo stesso testo normalizzato, dando precedenza alle tracce ancora attive rispetto alle archiviate e, a parità di stato, alla più recente. Ogni scheda mostra categoria principale ed eventuale categoria libera, data di aggiornamento/nascita e numero di rinforzi quando superiore a uno. Nessun record JSONL viene modificato o eliminato.
- `isola_cognitive_engine.py` **0.7.3**: cooldown di riutilizzo delle intuizioni aumentato da 30 a 60 minuti; penalità basata su `use_count` aumentata da 3 a 4 punti per utilizzo, con tetto da 18 a 24. La selezione resta probabilistica e le tracce consolidate non vengono escluse.
- Non è stato modificato il testo delle intuizioni esistenti, il prompt di generazione, il ciclo dei Pensieri o la struttura degli archivi.

**Verifica statica:** deduplica applicata soltanto alla lista mostrata; metadati letti dai campi già esistenti; nuovi parametri del cooldown e della penalità presenti.

**Non ancora verificato a runtime:** resa grafica Qt e distribuzione effettiva delle tracce selezionate con LM Studio. Non sono stati eseguiti test runtime né compilazione Python.

### 1.1 Risposta singola per le azioni richieste da Emi

Quando `_inoltra()` avvia con successo un episodio richiesto da Emi, registra subito il suo ID in `_risposte()` prima di generare la risposta iniziale tramite Conversazione. In questo modo anche un completamento molto rapido, avvenuto mentre Gemma sta ancora formulando quella risposta, trova già il marcatore.

In `_avanza_azioni()`, il controllo sopprime ora sia `STEP_COMPLETED` sia `EPISODE_COMPLETED` per gli episodi già marcati. Non viene quindi accodata una seconda chiamata a `_voce_isola()` quando l'episodio termina. `WAITING_EMI` resta escluso dalla soppressione perché richiede una domanda o un'informazione da Emi.

La soppressione riguarda soltanto la battuta in chat: il motore completa normalmente l'episodio, il TAB AZIONI mostra lo stato e l'esito, e `_salva_resoconto()` registra il completamento. Il marcatore viene rimosso nel percorso di salvataggio del resoconto.

**Verificato staticamente su `main`:** registrazione del marcatore prima della risposta iniziale; soppressione di entrambi gli eventi terminali/intermedi; permanenza del ramo `WAITING_EMI`; conservazione del salvataggio del resoconto.

**Non ancora verificato a runtime:** esecuzione su Windows con LM Studio, inclusi un'azione breve e un'azione multi-passo. Non sono stati eseguiti test runtime né compilazione Python per questa modifica.

### 1.2 Report colloquiale delle iniziative di Tempo Libero

Il report riguarda esclusivamente gli episodi creati da `start_afk()` con `requester="isola"` e `condivisa=False`, cioè le decisioni di Tempo Libero. Le iniziative condivise e le azioni richieste da Emi non vengono coinvolte.

Al termine dell'episodio, `_pubblica_report_tempo_libero()` confronta l'obiettivo scelto da Isola (`goal`), la descrizione formulata da Gemma e i passi che il motore registra come completati o ancora da eseguire. Il report viene formulato da Isola tramite Conversazione, in prima persona e con tono colloquiale: non usa intestazioni né formule come «durante il mio tempo libero». Non aggiunge attività, luoghi, sensazioni o motivazioni assenti dai dati.

Se l'episodio termina mentre Emi sta scrivendo, il report resta pendente e viene integrato nella risposta successiva. Se viene avviata una voce autonoma, il report resta in coda fino a quando Conversazione conferma che la risposta è stata generata: il solo avvio del thread non equivale a consegna. Un identificatore in corso impedisce invii duplicati e impedisce che lo stesso report venga contemporaneamente inserito in un turno chat. Se LM Studio o Conversazione falliscono, il report resta pendente e può essere ritentato nei tick successivi. Anche l'abbandono deciso nella valutazione di ripresa salva il resoconto e attiva lo stesso percorso. Il resoconto descrive l'avanzamento narrativo del mondo simulato, non una verifica fisica esterna.

**Verificato staticamente su `main`:** filtro AFK/Tempo Libero; confronto tra obiettivo, passo e indice effettivo; coda mantenuta fino all'esito positivo di `Conversazione.rispondi()`; rimozione del report soltanto dopo generazione riuscita; esclusione dei report già in corso dai turni chat; mantenimento in coda dopo errore.

**Non ancora verificato a runtime:** generazione del report con LM Studio, tono colloquiale, assenza di doppie battute e gestione di un'interruzione reale. Non sono stati eseguiti test runtime né compilazione Python per questa modifica.

### 1.3 Validazione rigorosa dei booleani del piano

`isola_validazione_piano.py` accetta ora come booleani soltanto valori Python `True` e `False`, cioè i booleani effettivi prodotti dal parsing JSON. Valori di altro tipo non vengono convertiti con `bool()`: `condivisa` usa il valore prudenziale `False`, mentre `rivalutabile` conserva il default `True` previsto dal contratto in caso di campo assente o malformato. In questo modo la stringa `"false"` non può diventare `True` per coercizione.

**Verificato staticamente:** i due campi usano `_json_bool()`; non restano coercizioni permissive per `condivisa` o `rivalutabile`.

**Non ancora verificato a runtime:** casi con output JSON malformato o campi booleani di tipo errato.

### 2. Contratto della prima versione delle interazioni fisiche

La prima implementazione copre deliberatamente un caso circoscritto: **un contatto fisico esplicito compiuto da Emi e ricevuto da Isola**.

- All'inizio, Gemma può invocare lo strumento con `stato="inizia"`, indicando chi compie il gesto, il verbo al gerundio, la parte del corpo e il destinatario.
- Il codice accetta in questa versione soltanto `chi="Emi"` e `destinatario="Isola"`; non registra ancora gesti compiuti da Isola verso Emi né interazioni reciproche.
- Durante il contatto, il file contiene una frase separata, ad esempio: `Interazione fisica in corso: Emi sta massaggiando i piedi di Isola.`
- Quando il contatto termina, Gemma può invocare lo strumento con `stato="termina"`; la frase dell'interazione attiva viene rimossa.
- È prevista una sola interazione fisica attiva alla volta. L'avvio di una nuova interazione sostituisce l'eventuale interazione precedente.
- La frase `Non sta compiendo alcuna azione fisica.` resta distinta: descrive l'assenza di un'azione autonoma di Isola e non viene usata per negare che Isola stia ricevendo un contatto.

Il file corporeo distingue quindi la posizione, l'eventuale azione autonoma e il contatto fisico ricevuto. Non sono ancora modellati intensità, durata, sensazioni tattili, reazioni fisiologiche o più contatti simultanei.

### 3. Integrità e sincronizzazione dello stato

Gli aggiornamenti del file passano da `modifica_stato_corporeo()`: la modifica viene serializzata nel processo, scritta in un file temporaneo, sincronizzata con `fsync` e resa visibile con `os.replace`. Gli aggiornamenti della posizione usano la stessa funzione, evitando che un cambio stanza sovrascriva il testo dell'interazione.

La serializzazione con `RLock` protegge le chiamate concorrenti nello stesso processo Python. Non costituisce un lock inter-processo: se più processi indipendenti scrivessero contemporaneamente lo stesso file, servirebbe una protezione ulteriore.

### 4. Verifiche ancora necessarie

**Verificato staticamente su `main`:**
- registrazione dello strumento nella shell;
- istruzioni a Gemma e inclusione dello stato dell'interazione nel contesto conversazionale;
- validazione dei soggetti ammessi nella prima versione;
- scrittura atomica e rimozione della frase all'atto della conclusione;
- conservazione dell'interazione durante gli aggiornamenti di posizione.

**Non ancora verificato a runtime:**
1. Emi dice «Ti massaggio i piedi» e Gemma avvia effettivamente il tool-calling.
2. Il file corporeo mostra l'interazione senza eliminare le posizioni o la frase sull'azione autonoma.
3. Isola continua a riconoscere l'interazione nei turni successivi.
4. Emi conclude il massaggio e Gemma invoca lo strumento per rimuoverlo.
5. Un cambio di stanza durante un'interazione non la cancella.
6. Una frase ipotetica, ricordata o immaginaria non produce una registrazione fisica.

Queste verifiche non sono state eseguite da GitHub: fino alla prova sul PC, la funzionalità va considerata **implementata staticamente, ma non ancora collaudata nel runtime**.


## 1. Stato attuale dei componenti esaminati

- `isola_customtkinter.pyw` **1.6.4**: nel runtime Qt, quando il Controllore è collegato, `CicloPonte.tick()` mantiene audit della posizione e percezione ambientale, aggiorna il cursore della proiezione chat con `poll_new_emi_messages()` e termina senza chiamare `ponte.process()`. Il dispatch chat alternativo resta disponibile soltanto in modalità standalone.
- `isola_controllore.py` **1.0.5**: il Controllore non applica più la vecchia euristica lessicale `coerente_con_attivita_aperta()` per correggere il campo `condivisa`. Applica il valore prodotto da `plan_action()`; la conclusione esplicita dell'attività condivisa resta gestita separatamente. La registrazione dei rifiuti è ancora collegata come archivio storico.
- `isola_pianificatore.py` **0.15.2**: usa l'identità condivisa caricata dalla Conversazione e riceve il contesto di presenza verificato. Il prompt chiarisce che la prosecuzione o l'ampliamento di un'attività condivisa aperta resta condivisa anche se Emi non ripete «insieme». Ogni cambio di stanza richiesto deve essere un passo `muovi` con destinazione esplicita.
- `isola_validazione_piano.py` è ancora importato dal Pianificatore. Non è stato eliminato né incorporato: resta una dipendenza attiva e la precedente raccomandazione di incorporarlo è una proposta, non una modifica approvata o realizzata.

## 2. Un solo ingresso decisionale nel runtime Qt

La modifica al ciclo del Ponte elimina il secondo dispatch della chat quando il Controllore è presente. Nel runtime Qt il Controllore è quindi l'ingresso decisionale dei messaggi di Emi; il Ponte continua a svolgere le funzioni di audit e percezione, ma non interpreta una seconda volta la stessa proiezione chat.

Il vecchio dispatch non è stato cancellato: resta nel ramo standalone, quando il Controllore non è collegato. Questa distinzione va mantenuta chiara nelle verifiche future. La modifica è stata verificata staticamente nel codice, ma non è ancora certificata da una prova runtime dedicata contro doppie risposte o doppie interpretazioni.

## 3. Decisione di Isola e responsabilità del Controllore

La rimozione dell'euristica su `condivisa` è stata applicata: il Controllore non confronta più parole o prefissi per decidere se una richiesta prosegue un'attività. La classificazione è affidata a Gemma attraverso il Pianificatore, con il contesto dell'attività aperta.

Il Controllore conserva responsabilità operative: riceve l'esito, coordina l'episodio, aggiorna lo stato e fa avanzare il motore azioni. La chiusura esplicita di un'attività condivisa resta una regola deterministica legata alla dichiarazione di Emi, non una valutazione autonoma del merito dell'attività.

Questa modifica riduce il ruolo giudicante del Controllore senza trasferire a esso la volontà di Isola.

## 4. Registro dei rifiuti: stato reale e direzione concordata

La dismissione del registro dei rifiuti come meccanismo decisionale è una direzione concordata, ma **non è ancora completata nel codice**.

Stato rilevato:
- Il percorso Qt ordinario non recupera il registro per bloccare richieste precedenti; il Controllore archivia l'esito ricevuto da Gemma tramite il callback `registra_rifiuto`.
- Il Pianificatore conserva ancora il parametro opzionale `prior_refusal` e il relativo blocco di contesto di rivalutazione.
- Il dispatch standalone del Ponte conserva ancora lettura e applicazione dei rifiuti precedenti (`_leggi_rifiuti()`, `_rifiuto_fermo()`, `_rifiuto_precedente()`) e la scrittura tramite `_registra_rifiuto()`.
- Il prompt del Pianificatore contiene ancora istruzioni di classificazione dei rifiuti, categorie, rivalutabilità e condizioni.

Direzione già concordata:
1. Nessun registro storico deve decidere o impedire una nuova valutazione.
2. Ogni richiesta va valutata nel contesto corrente da Isola attraverso Gemma, senza blocchi automatici basati su rifiuti precedenti.
3. Il file storico `isola_rifiuti.jsonl`, se presente, non va cancellato.
4. Prima di rimuovere callback, parametro `prior_refusal`, funzioni del dispatch standalone e campi `rivalutabile`/`conditions`, verificare tutti i callsite e preservare la sola funzione archivistica desiderata.

Non dichiarare quindi il sistema dei rifiuti già dismesso: nel runtime Qt il vecchio dispatch è bypassato, ma il codice legacy e le istruzioni del Pianificatore esistono ancora.

## 5. Flusso progressivo: rimosso

La verifica dei callsite nel repository ha confermato che il percorso Qt ordinario avvia le richieste di Emi con `plan_action()` e `start_generated()`, mentre le iniziative H24 usano `decidi_afk()` e `start_afk()`. Non esiste un ingresso applicativo che crei episodi staged né un meccanismo che li ripristini dalla persistenza. Il parametro `fase_progressiva` e le relative istruzioni condizionali sono stati eliminati dal Pianificatore: non rimane un ramo operativo dedicato alla modalità staged.

Il flusso staged è stato quindi rimosso in modo coordinato dai moduli `isola_azioni.py`, `isola_controllore.py`, `isola_pianificatore.py` e `isola_customtkinter.pyw`. Sono stati eliminati `start_staged()`, le funzioni di gestione delle fasi, `plan_next_phase()`, `judge_reply()`, la coda e i callback di rivalutazione, il chiarimento progressivo e gli stati/campi dedicati. `WAITING_EMI` e `resume_generated()` restano intatti: servono agli imprevisti delle azioni normali. Restano intatti anche `valuta_ripresa()` e il ciclo H24.

La cronologia dei passi completati non è più necessaria: le attività condivise ricavano i passi svolti dal piano corrente e dall'indice dell'episodio. Non sono stati modificati il comportamento delle azioni normali, la decisione unica di Gemma, le iniziative AFK/H24, la memoria o il pannello Pensieri.

## 6. Validazione degli output del Pianificatore

Dopo la rimozione del flusso progressivo, `isola_validazione_piano.py` conserva soltanto le funzioni ancora utilizzate dal percorso ordinario: `sanitize_step()`, `validate_plan()` e `sanitize_ripresa()`, oltre agli helper interni. `sanitize_judgement()` è stata eliminata perché il solo chiamante era `judge_reply()`, anch'esso rimosso.

La valutazione di una richiesta iniziale continua a passare da `plan_action()` e `validate_plan()`. La ripresa delle iniziative autonome continua a passare da `valuta_ripresa()` e `sanitize_ripresa()`. Nessuna delle due funzioni è stata rimossa o sostituita.

Le osservazioni storiche sulla sanitizzazione dei chiarimenti progressivi non descrivono più il codice attivo; i riferimenti a `sanitize_judgement()` e `judge_reply()` sono superati dalla pulizia del 19-12-2026.

---

---

## 7. Pulizia del flusso progressivo staged (19-12-2026)

### Moduli modificati

- `isola_azioni.py`: rimossi `start_staged()`, `append_phase()`, `wait_staged_for_emi()`, `resume_staged_decision()`, `finish_staged()`, il confronto lessicale delle fasi e gli stati/campi usati soltanto dal percorso progressivo. Il completamento delle azioni normali continua a passare da `_complete_episode()`.
- `isola_controllore.py`: rimossi coda, callback, retry, applicazione delle decisioni progressive, gestione dell'evento `PHASE_COMPLETED` e interpretazione dei chiarimenti progressivi. Restano i meccanismi generali di sospensione/ripresa e `WAITING_EMI`.
- `isola_pianificatore.py`: rimossi `plan_next_phase()`, `judge_reply()`, il parametro `fase_progressiva` e il blocco di prompt che attivava la pianificazione per fasi; resta `valuta_ripresa()`, distinta e necessaria alla ripresa delle iniziative autonome.
- `isola_customtkinter.pyw`: rimossi worker e prenotazione dedicati alla rivalutazione progressiva; resta la prenotazione condivisa del Pianificatore per richieste normali e iniziative H24.
- `isola_validazione_piano.py`: rimossa `sanitize_judgement()`, rimasta senza chiamanti dopo la rimozione di `judge_reply()`. Le altre funzioni di validazione sono conservate.

### Comportamenti preservati

- Richieste di Emi: `plan_action()` → `start_generated()`.
- Iniziative autonome: `decidi_afk()` → `start_afk()`.
- Imprevisti delle azioni normali: `WAITING_EMI` → `resume_generated()`.
- Ripresa H24 delle iniziative sospese: `valuta_ripresa()`.
- Attività condivise: i passi già eseguiti sono ricavati da `plan[:current_index]`, senza uno storico separato introdotto dal flusso staged.
- Memoria, resoconti, posizione, interazioni corporee e pannello Pensieri: invariati.

### Verifiche

- Analisi statica dei callsite e dei riferimenti interni prima della modifica: completata.
- Test runtime e compilazione Python: **non eseguiti** in questa modifica. La verifica su Windows con LM Studio resta necessaria.


## 8. Motore cognitivo: recupero mirato dei temi recenti (21-12-2026)

**Codice:** `isola_cognitive_engine.py` v0.7.9  
**Commit codice:** `93f63a2b4e197a258da9df7475642d89529068d5`  
**Blob:** `6ee365f58dfd001cd257dfc6b6bf06dadaabbc29`

### Modifica

`get_theme_context()` non costruisce più una lista di temi grande quanto l'intero archivio dei pensieri a ogni generazione. Scorre i record dalla fine e raccoglie soltanto gli ultimi temi necessari al pool (almeno tre, per il controllo anti-ripetizione). La lista raccolta viene poi ripristinata nell'ordine cronologico originale.

### Comportamento preservato

- Il controllo degli ultimi tre temi non vuoti resta riferito agli ultimi tre temi dell'archivio.
- Frequenze, tema recente, tema ricorrente, campionamento del tema raro e ordine cronologico mantengono gli stessi dati di input del comportamento precedente.
- Nessun record viene modificato o scritto; la lettura usa la cache JSONL in sola lettura.
- Per `pool <= 0` resta il comportamento senza limite della versione precedente.

### Verifiche e limiti

- Controllo statico del percorso, della scansione inversa e della conservazione dell'ordine: completato.
- Non eseguiti `py_compile`, test automatici, confronto runtime pre/post o test su Windows con LM Studio.


## 9. Motore cognitivo: recupero mirato delle azioni recenti (21-12-2026)

**Codice:** `isola_cognitive_engine.py` v0.8.0  
**Commit codice:** `83f219d0653c9f153f88287843ae4e43a313d13a`  
**Blob:** `4ec5682b215d89a43c99b9bf29e4d4ecb0a9b3e1`

### Modifica

`get_recent_actions_context()` raccoglie ora le ultime `pool` azioni completate scorrendo l'archivio dalla fine. Evita così di costruire una lista secondaria contenente tutte le azioni completate quando ne servono soltanto le più recenti.

### Comportamento preservato

- I candidati sono mantenuti nell'ordine cronologico originale prima di `random.choice()`.
- Per `pool <= 0` è mantenuta la precedente semantica della slice.
- Il formato del contesto e i campi `goal` e `conclusion` non cambiano.
- L'archivio resta in sola lettura; nessuna modifica a record o criteri di completamento.

### Verifiche e limiti

- Controllo statico del percorso e della semantica di selezione: completato.
- Non eseguiti `py_compile`, test automatici, confronto runtime pre/post o test su Windows con LM Studio.


## Finestra Qt 1.3.6 — ottimizzazione pannelli e scrittura matrice (21-12-2026)

**Commit codice:** `bbdefe5fae0e7439379b1fa13df9e260f6beb1e7`  
**Blob `isola_finestra_qt_modificato.py`:** `31c89774995ff21e3bfde9e3098f22953b301adb`

### Modifiche

- Rimossa la vecchia sezione di rendering progressivo del TAB Azioni, irraggiungibile dopo il `return` della vista a decisione singola. Rimossi anche i dati preparatori non più usati e il controllo duplicato su `lay is None`.
- `_aggiorna_pannelli(forza=True)` propaga ora il parametro ai pannelli che lo accettano: Azioni, Casa e Intuizioni.
- `_aggiorna_assi()` conserva una firma dei dati visualizzati e delle larghezze delle barre. Evita aggiornamenti Qt e ricalcolo delle statistiche se il pensiero visualizzato non è cambiato; la firma viene invalidata all'arrivo di un nuovo pensiero.
- `scrivi_posizione()` legge il file di posizione soltanto nel fallback e scrive `isola_azione_stato.json` tramite file temporaneo, flush, fsync e `os.replace()`.
- La vista Casa e il ramo AFK riutilizzano la lettura di presenza/interazione finché mtime e dimensione del file corporeo non cambiano. Il mapping stanza-etichetta e la regex del markup sono preparati a livello di modulo.
- Gli import condivisi di `isola_posizioni`, `json`, `re` e `tempfile` sono stati spostati a livello modulo. Gli import locali richiesti dai test statici dei parser sono stati mantenuti.

### Verifiche e limiti

- 16 controlli statici su 16 superati sul contenuto GitHub del branch `main`.
- Non eseguiti `py_compile`, test automatici, test Qt o prove runtime su Windows.
- La chiusura dei worker in `spegni_rieppilogo()` non è stata modificata: richiede un intervento separato per non chiudere risorse ancora usate da thread attivi.


## Finestra Qt 1.3.7 — chiusura con timeout finiti e gestione errori (21-12-2026)

**Commit codice:** `4c01e939f487f8ded4f87bbdee59428f5eaae6fc`  
**Blob `isola_finestra_qt_modificato.py`:** `e11e87e0e6788e27c6cffb0fbf2f358286ebf4ef`

### Modifiche

- `spegni_rieppilogo()` usa un helper locale che attende i worker con una scadenza complessiva di 45 secondi per Ponte e Controllore; LLM ha una finestra di 30 secondi.
- I ritorni `False` continuano a essere ritentati soltanto entro la scadenza. Le eccezioni vengono segnalate e interrompono immediatamente i tentativi sul servizio interessato.
- Ponte e Controllore vengono entrambi fermati prima di procedere. Se uno dei due non conferma l'arresto, Conversazione, Memoria e LLM restano aperti per non interrompere worker che potrebbero ancora usarli.
- `Conversazione.chiudi()` chiude già la stessa istanza di Memoria creata da `costruisci()`; la chiusura esplicita separata viene eseguita soltanto se il wiring fornisce un'istanza distinta.
- Un errore nella chiusura di Conversazione o di un'eventuale Memoria distinta viene registrato come arresto incompleto; il tentativo di arresto LLM resta indipendente.

### Verifiche e limiti

- 12 controlli statici su 12 superati sul contenuto GitHub aggiornato: limite temporale, ordine di arresto, gestione di `False`/eccezioni, protezione delle risorse dipendenti, chiusura non duplicata della Memoria e ordine Conversazione/LLM.
- Non eseguiti `py_compile`, test automatici, test Qt o prove runtime su Windows.
- Il comportamento in caso di worker bloccati o eccezioni durante la chiusura richiede una prova runtime controllata; il codice evita di dichiarare arresto completo quando non può verificarlo.


## Consolidamento UI Qt — rimozione dei moduli legacy (21-12-2026)

**Commit finale su `main`:** `4ceb12cd418d41634ef3cbadb19c7895ae56b2c6`

### Modifiche

- `isola_finestra_qt_modificato.py` non importa più `isola_ui` e non usa più il wrapper `_c()`.
- Costanti, sintesi delle intuizioni con cache, formattazione delle date, pausa di lettura, parser Markdown, conteggio dei segmenti e suddivisione in frasi sono ora definiti direttamente nella finestra Qt. Il placeholder della chat è anch'esso letterale e non dipende più dal wrapper rimosso.
- Il parser Markdown usa la stessa espressione regolare di `isola_ui`, inclusa la forma lazy del corsivo. `_prepara_blocchi()` usa direttamente `spezza_in_blocchi()` da `isola_cognitive_engine`.
- `isola_customtkinter.pyw` non importa più `TICK_MS` all'avvio: lo importa insieme ad `avvia_applicazione` nel caricamento differito della finestra Qt, mantenendo PySide6 fuori dalla fase iniziale di costruzione dei servizi.
- Aggiornati i commenti descrittivi non più validi in shell e Controllore.
- Eliminati `isola_ui.py` e `isola_finestra_qt.py`. La finestra attiva resta `isola_finestra_qt_modificato.py`.

### Verifiche e limiti

- Controllato l'intero insieme dei file Python del repository: nessun import o riferimento operativo a `isola_ui` o `isola_finestra_qt.py` rimane. I riferimenti residui nei documenti e nei commenti della cronologia descrivono la migrazione passata.
- Verificati i valori delle costanti trasferite e la corrispondenza delle implementazioni di sintesi, date, pausa, markup e suddivisione delle frasi con la precedente UI.
- Verificato che `TICK_MS` sia importato soltanto nel blocco di avvio Qt e che il modulo Qt continui a importare direttamente `spezza_in_blocchi`.
- Non eseguiti `python -m py_compile`, test automatici o avvio runtime su Windows in questo ambiente. Restano da eseguire sul PC il controllo di compilazione richiesto e i test visivi di chat, Pensieri e schede Intuizioni.


## Rimozione dello script diagnostico ispeziona_webui.py (21-12-2026)

- Eliminato `ispeziona_webui.py` perché era uno script standalone di diagnostica in sola lettura di `webui.db`, non importato né richiamato dal runtime.
- Nessuna funzione applicativa è stata trasferita: lo script serviva soltanto a ispezionare manualmente tabelle, colonne e conteggi.
- `isola_webui.py` resta invariato e continua a fornire il recupero in sola lettura delle conversazioni storiche di Open WebUI.
- Commit della rimozione: `9f341e11ab817bcd492aa01c0cf76a060a3a1640`.
- Verifica statica: file rimosso; nessun riferimento operativo a `ispeziona_webui.py` nei file Python/PYW. Nessuna modifica al database e nessun test runtime richiesto per la rimozione.


## Bonifica sicurezza e ricerca della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.1.
- `rename_visual_memory()`: introdotto controllo condiviso dei percorsi con `Path.relative_to()`, accettazione di soli nomi file, verifica che l'immagine sorgente sia un file regolare e abbia estensione supportata; controllate anche la destinazione immagine e la destinazione .txt. Se la rinomina della nota fallisce dopo quella dell'immagine, viene tentato il rollback dell'immagine.
- Aggiunto `_scrivi_testo_atomico()`: scrittura in file temporaneo nella stessa cartella, flush/fsync e sostituzione con `os.replace()`. Usato sia da `save_visual_note()` sia da `check_visual_memories()`.
- Il filtro di `check_visual_memories()` cerca soltanto nel nome immagine e nei campi titolo, osservazione, impressione ed emozione, senza includere i marcatori fissi.
- Le immagini vengono elaborate in ordine deterministico per nome; eliminata la seconda chiamata a `normalizza_analisi()` perché l'analizzatore restituisce già testo normalizzato. I campi sono estratti con `leggi_nota()`.
- Commit finale codice: `d634cd299d1e1929c0f740d074c6d9c2ad349c28`.
- Verifiche statiche: controllo dei percorsi, rollback, due scritture atomiche, filtro dei campi, ordinamento e assenza della doppia normalizzazione. Non eseguiti `py_compile`, test automatici o test runtime; la rinomina e le scritture vanno provate su una copia di memoryvision.
- Non modificati encoder immagini, limite di nuove analisi per chiamata e gestione dei backup.


## Bonifica parser e worker della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.2.
- `leggi_nota()` non ingloba più righe libere successive al marcatore `EMOZIONE:` nel campo emozione; le sezioni testuali multilinea continuano a raccogliere le proprie righe.
- `_contenuto_da_worker()` unifica l'estrazione dai due formati di risposta supportati (messaggio diretto e `choices[0].message`), mantenendo il controllo di `finish_reason == "length"` e l'estrazione dei blocchi testuali multimodali.
- Introdotta `VALID_EXTENSIONS`, usata da salvataggio, rinomina e scansione della memoria visiva.
- Controlli statici GitHub: 9/9 positivi. Non eseguiti `py_compile`, test automatici o prove runtime; restano da verificare su Windows il parsing delle note e le risposte effettive del worker LM Studio.
- Commit codice: `f0a9295c2e98f69a3b7b71db9a9a6444e82f3ad1`.
- Blob `isola_strumento_memoria_visiva.py`: `3f71be5cd1778f013a13964c2b1d9c6cc21d148a`.


## Normalizzazione immagini della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.3.
- `_encode_image()` invia senza ricodifica i JPEG statici già entro 1600 px e 1.5 MB quando non richiedono correzione dell'orientamento EXIF.
- I JPEG che richiedono trasformazione, le immagini animate e le immagini oltre i limiti continuano a essere convertiti in JPEG con ridimensionamento massimo 1600 px e qualità 92.
- Prima della conversione in JPEG, i pixel con trasparenza vengono composti esplicitamente su fondo bianco, evitando l'interpretazione implicita dell'alpha durante la conversione RGB.
- L'originale su disco non viene modificato. Controlli statici: 8/8 positivi. Non eseguiti `py_compile`, test con immagini campione, test automatici o runtime LM Studio.
- Commit codice: `4eb7ce554d340adf3706bc5d6d17a59c341609b9`.
- Blob `isola_strumento_memoria_visiva.py`: `02985e82f89969bfa36bbd0719a282cb334ecd7a`.


## Limite delle nuove analisi della memoria visiva (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.4.
- `check_visual_memories()` avvia al massimo tre nuove analisi multimodali per chiamata. Il contatore viene incrementato prima di ogni tentativo, così anche un errore non permette di superare il limite di richieste al modello.
- Le note `.txt` già presenti continuano a essere consultate tutte. Le immagini senza nota oltre il limite non vengono modificate né analizzate; il risultato segnala quante analisi sono state rinviate.
- Se non sono disponibili risultati ma restano immagini rinviate, la risposta non dichiara erroneamente che l'archivio è vuoto: comunica il rinvio.
- Controlli statici GitHub: 10/10 positivi. Non eseguiti `py_compile`, test automatici o runtime LM Studio.
- Commit codice: `90fa65874ecea429c9dc97de9ec5b3ef4efa22e3`.
- Blob `isola_strumento_memoria_visiva.py`: `470f985b172367c5d89c2b03cfe292c9dbf740a5`.


## Conservazione limitata dei backup MemoryVision (21-12-2026)

- `isola_strumento_memoria_visiva.py` aggiornato alla versione 0.6.5.
- `save_visual_note()` continua a creare una copia della nota precedente prima della sostituzione atomica.
- I backup sono numerati in modo progressivo e, dopo il salvataggio atomico riuscito, vengono conservate al massimo le tre copie più recenti per ogni nota.
- La pulizia riguarda esclusivamente file con il nome esatto della nota seguito da `.precedente` o `.precedente.N`; non tocca immagini, note attuali o backup di altre note.
- Se la scrittura atomica fallisce, la pulizia non viene eseguita e le copie precedenti restano disponibili. Eventuali errori di cancellazione non annullano un salvataggio già riuscito.
- Controlli statici GitHub: 11/11 positivi. Non eseguiti `py_compile`, test automatici o runtime.
- Commit codice finale: `72aa3eb498541ed8bbec8173803354b07de9dcf5`.
- Blob `isola_strumento_memoria_visiva.py`: `33e31e535ba124c8d5a23363b0521a90dfd32bc9`.

## Passaggio 1 — correzioni mirate a isola_conversazione.py

**Codice:** `isola_conversazione.py` v0.5.25  
**Commit codice:** `4f34e9ce2f509a2d4af9ea6b61e84b4b6bd79a74`  
**Blob:** `d41556b43f19cefad2588f5da385bf23d761673a`

- Le date esplicite nel formato `GG-MM-AAAA` vengono validate e normalizzate in `AAAA-MM-GG` prima di essere passate agli strumenti `ricordi` e `ricordi_webui`. Le date ISO restano ISO; le date impossibili non vengono passate come filtri malformati.
- La selezione del contesto autobiografico tiene traccia degli indici dei record originali. Se un record è abbreviato per rientrare nel budget, il confronto continua a riconoscerlo come già selezionato e non lo reinserisce nel recupero dello spazio residuo.
- Rimossi il calcolo inutilizzato `query_memoria`, l'estrazione non usata della posizione di Emi e il calcolo anticipato di `fine_posizione`.
- Il limite delle parole chiave tematiche è reso coerente: massimo tre termini effettivi, senza calcolare cinque termini per poi scartarne due.

**Controlli statici GitHub:** 10/10 positivi sulle modifiche e sulle invarianti.  
**Non eseguiti:** `py_compile`, test automatici, test con database reali o prove runtime su Windows/LM Studio.


## Correzione UnboundLocalError nella ricerca mnemonica (21-12-2026)

**Codice:** `isola_conversazione.py` v0.5.29  
**Commit codice:** `685d52bd956637274da88f69fced72f6176f43ab`  
**Blob:** `46d588d73c5a0141127012175bc29e877723a6cd`

Il test su Windows ha rilevato che `parole_ricerca` veniva consultata
nel controllo di `list_memories` prima dell'assegnazione. Il percorso
delle richieste mnemoniche terminava quindi con `UnboundLocalError`.

La variabile viene ora inizializzata da `termini` immediatamente prima
del primo utilizzo. Le richieste senza termini continuano a poter
consultare `list_memories`; le ricerche con parole chiave mantengono
gli stessi strumenti, argomenti, budget e ordine successivo.

**Controlli statici:** 4/4 positivi (versione, assegnazione prima del
primo uso, assegnazione unica, conservazione del ramo `list_memories`).

**Non eseguiti:** `py_compile`, test automatici e prova runtime Windows.
La correzione deve essere confermata ripetendo la richiesta mnemonica
che aveva prodotto il traceback.


## Correzione date mnemoniche impossibili — conversazione 0.5.30

**Commit codice:** `ed352f7049bd308005df4b8e491fcc6e5c6af7fa`  
**Blob:** `8e48ac95bc230877d8b3bd31acc84db65ebd2a5a`

- Una data esplicita numerica o in forma "giorno mese anno" che non esiste nel calendario viene marcata come richiesta non valida.
- In questo caso vengono saltate tutte le ricerche mnemoniche, comprese quelle senza filtro temporale e il fallback all'archivio WebUI.
- La richiesta non viene reinterpretata come "ieri" o "l'altro ieri". Isola riceve un'istruzione esplicita per chiedere a Emi di correggere la data, senza affermare di aver consultato gli archivi.
- Le date valide mantengono il percorso precedente e la normalizzazione ISO.
- Controlli statici GitHub: 11/11 positivi (versione, inizializzazione del flag, gestione delle date numeriche e naturali impossibili, protezione dei riferimenti relativi, blocco delle ricerche, istruzione di chiarimento e allineamento documentale).
- Non eseguiti `py_compile`, test automatici, test con database reali o prove runtime Windows/LM Studio.


## Pulizia file legacy — rimozione `isola_pensiero.pyw`

**Commit rimozione:** `be72ae476b0ea1e0d1fc73aa8f8fad9dde104b8c`

- Eliminato `isola_pensiero.pyw` dal branch `main`: era una vecchia finestra di pensiero non più caricata dal runtime attivo.
- Il motore attuale resta distribuito tra `isola_cognizione.py` e `isola_cognitive_engine.py`; la shell e il controller non importavano il file eliminato.
- I riferimenti residui nei sorgenti sono commenti di provenienza storica, non import o dipendenze runtime.
- La cronologia Git conserva il contenuto precedente, recuperabile dai commit antecedenti.
- Nessun sorgente attivo è stato modificato. Verifica eseguita tramite controllo dei riferimenti nei file runtime principali e conferma della rimozione dal branch.


## Passaggio mirato 1 — blocco dei tool di memoria con data non valida

**Codice:** `isola_conversazione.py` v0.5.31  
**Commit codice:** `1836dda4dca1e3905eb81419581eeb382790bf5f`  
**Blob:** `588774bfcb08e9f9cf0f3f29eb9bcdd9df8e4a0a`

Quando una richiesta mnemonica contiene una data impossibile, oltre a saltare la pre-ricerca e chiedere a Emi di correggere la data, il payload non espone più gli strumenti di lettura della memoria: `ricordi`, `ricordi_webui`, `find_memory_by_keyword`, `list_memories`, `read_log_file` e `check_visual_memories`. Gli eventuali strumenti non mnemonici restano disponibili; se non ne rimangono, la chiave `tools` viene rimossa dal payload.

**Controlli statici GitHub:** 8/8 positivi (versione, ramo data non valida, elenco dei sei tool di recupero esclusi, filtro applicato al payload, rimozione di `tools` quando vuoto, conservazione degli eventuali tool non mnemonici, allineamento di `VERIFICA.md` e `ANALISI_riutilizzo_cervello.txt`).  
**Non eseguiti:** `py_compile`, test automatici, test con LM Studio o prova runtime Windows.


## Passaggio mirato 2 — quota per singola ricerca mnemonica

**Codice:** `isola_conversazione.py` v0.5.32  
**Commit codice:** `3a351df2c005029c7c42d7e27b3fb3a9c8320495`  
**Blob:** `0af83a665c0784976bc43f344dff7be1b8a47895`

Il budget complessivo del recupero preliminare resta di 12.000 caratteri. È stato aggiunto `MAX_CARATTERI_PER_RICERCA_MEMORIA = 3000`: ogni singolo risultato viene limitato al minore tra il residuo globale e 3.000 caratteri. Il marker di troncamento distingue il raggiungimento del limite per singola ricerca dal limite complessivo. La regola vale per tutte le fonti che passano da `_aggiungi_ricerca`, incluse letture dei diari e fallback WebUI.

**Verifiche statiche GitHub:** 10/10 positive (versione, centralizzazione dei tre gruppi di costanti, esclusione dei numeri puri, riuso risoluzione immagine, contatore incrementale diari, import ridondante rimosso, controllo dict ridondante rimosso, riduzione righe).  
**Non eseguiti:** `py_compile`, test automatici, misurazioni reali dei risultati e prova runtime Windows/LM Studio.


## Passaggio mirato 3 — vincolo sulle fonti visive una sola volta

**Codice:** `isola_conversazione.py` v0.5.33  
**Commit codice:** `7d6c812c9bbb896c0062e16123c5f6689b5e151f`  
**Blob:** `922031735d921cd5bc2aa4765454bf4a52d25737`

Il ciclo degli strumenti mantiene il flag `vincolo_visivo_inserito`. Il messaggio system con il vincolo sulle fonti visive viene aggiunto soltanto quando è stato richiesto uno strumento visivo, solo se non è già stato inserito e dopo il controllo che può terminare immediatamente il turno per errore visivo. In questo modo non viene duplicato nelle iterazioni successive e non viene aggiunto nel ramo che esce subito senza una risposta del modello successiva.

**Verifiche statiche GitHub:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, test multi-iterazione tool e prova runtime Windows/LM Studio.


## Passaggio mirato 4 — ottimizzazioni secondarie senza cambio di flusso

**Codice:** `isola_conversazione.py` v0.5.34  
**Commit codice:** `e0063d5bcf6b2d04ef2d5795fcf3c6cdb47e6536`  
**Blob:** `7ddcc7664d74777cd6e47125943f104653ceb036`

Interventi:
- Costanti dei cinque strumenti visivi, dei prefissi di errore e delle stopword spostate a livello di modulo e riutilizzate.
- `termini_tema` ora esclude anche i token numerici puri, come già fa l'estrazione generale delle parole chiave.
- Dopo un'analisi `identify_image` riuscita, viene riutilizzata la risoluzione `immagine_richiesta` già calcolata, evitando una seconda scansione/risoluzione dello stesso target.
- Il limite di tre diari letti usa un contatore incrementale, non una nuova scansione della lista dei risultati a ogni iterazione.
- Rimosso l'import locale ridondante di `datetime` da `_timestamp()`.
- Eliminato un controllo `isinstance(..., dict)` ridondante dopo `_json_oggetto()`, che garantisce già un dizionario.

Gli import locali di `HOUSE_ROOM_NAMES` e `isola_posizioni` restano intenzionalmente locali per conservare il caricamento differito e ridurre il rischio di dipendenze circolari. Non è stato modificato il formato né applicata una rotazione automatica a `isola_tool_audit.jsonl`: la politica di conservazione dell'audit va decisa prima di eliminare o archiviare righe storiche.

**Verifiche statiche GitHub:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, test MemoryVision reali o prova runtime Windows/LM Studio.


## Passaggio mirato 5 — rotazione non distruttiva audit strumenti

**Codice:** `isola_conversazione.py` v0.5.35  
**Commit codice:** `74d9a12341a399b460169281ea120794585b481f`  
**Blob:** `b7020d4579d7dc3fdafbcf72c8e09f4de4eae007`

`isola_tool_audit.jsonl` mantiene un file attivo con soglia di 5 MiB. Prima di aggiungere una riga che supererebbe la soglia, il file attivo viene rinominato in un archivio con data e ora (`isola_tool_audit_YYYYMMDD_HHMMSS.jsonl`). In caso di collisione viene aggiunto un progressivo. La scrittura successiva crea un nuovo file attivo. Un lock di processo protegge la sequenza controllo-dimensione, rotazione e append da scritture concorrenti nello stesso processo. Gli archivi non vengono cancellati né limitati nel numero.

La soglia è verificata prima dell'append: il file attivo può superarla solo se una singola riga fosse più grande della soglia. La rotazione non copre coordinamento fra processi distinti che scrivano contemporaneamente nella stessa cartella.

**Verifiche statiche GitHub:** 9/9 positive (versione, soglia 5 MiB, lock, controllo dimensione, archivio datato, collisioni, rename non distruttivo, append successivo, assenza di cancellazione archivi).  
**Non eseguiti:** `py_compile`, test automatici, test con file oltre soglia o prova runtime Windows/LM Studio.


## Passaggio mirato 6 — timeout strumenti asincroni

**Codice:** `isola_conversazione.py` v0.5.36  
**Commit codice:** `54369820c760ba00f1fac80b0c6d0c984dc4e776`  
**Blob:** `09b797528b248a16b31556eae3d990325e4f964f`

Tutti gli awaitable degli strumenti vengono eseguiti in un thread daemon dedicato e attesi per un massimo di 60 secondi, indipendentemente dalla presenza di un event loop nel chiamante. Se il thread è ancora attivo, viene sollevato `TimeoutError`: il normale percorso di gestione tool lo registra come ERROR e restituisce il controllo al ciclo conversazionale. Le eccezioni dell'handler vengono propagate come prima.

**Limite importante:** Python non consente di terminare in sicurezza un thread arbitrario. Dopo il timeout l'operazione asincrona può continuare in background e completare eventuali effetti collaterali; il risultato tardivo viene ignorato. Il timeout protegge l'attesa della conversazione, non annulla il lavoro sottostante.

**Verifiche statiche GitHub:** 7/7 positive (versione, soglia 60 secondi, thread dedicato per entrambi i percorsi, rilevamento timeout, eccezione esplicita, nota sul lavoro residuo, propagazione eccezioni originali).  
**Non eseguiti:** `py_compile`, test automatici, prova con coroutine bloccante o runtime Windows/LM Studio.

## Fusione del modulo Cognizione nel motore cognitivo

**Codice:** `isola_cognitive_engine.py` v0.8.1, `isola_controllore.py` v1.4.3, `isola_customtkinter.pyw` v1.8.6.
**Ultimo commit codice:** `8d2e5bc762bdf6058ac8a3bc802384006c7f6382`
**Blob principali:** motore `05a7c8ad09870105a89799cc2fb0a4e7d5953b4c`; Controllore `b67c7f18dbc7d5f7e7f469ee13af815725cbf050`; shell `0fd54a6d22f4a0e19a1de7fc6f70639fc03b7a17`; Conversazione `17705166c0aaffc9143f1ff8e87537135251b478`.
**Rimozione:** `isola_cognizione.py`, commit `e33d8736e06b1431cbe154a06ae00a946002b41e`.

La classe `Cognizione(IsolaCognitiveEngine)` e' stata trasferita in fondo a `isola_cognitive_engine.py`, mantenendo la sottoclasse e gli override esistenti. I due importatori runtime (Controllore e shell) ora importano Cognizione dal modulo unificato. Il logger `isola.cognizione` resta separato da `isola_pensiero`. Gli import di `IsolaLLM` e `carica_prompt_da` sono locali: l'import del modulo continua a non caricare in anticipo Conversazione o il gestore LLM. Anche `load_dna()` e `verifica_dna()` usano il caricatore prompt tramite import locale. Aggiornati i commenti che descrivono il vecchio modulo.

**Controlli statici GitHub:** 9/9 positivi (versione motore, classe Cognizione, assenza di auto-import, logger distinti, import LLM differito, due import locali del caricatore prompt, import aggiornato nel Controllore, import aggiornato nella shell, assenza dei vecchi import runtime).
**Non eseguiti:** `py_compile`, test automatici, test d'import effettivi o prova runtime Windows/LM Studio.


## Fix metadati corporei dell'interprete semantico

**Codice:** `isola_cognitive_engine.py` v0.8.2  
**Commit codice:** `ad14cdb8bcb355be3a220e670317d8f346570cfa`  
**Blob:** `c50b1d12ed0dadc48ba0347572a84edcc342be90`

`interpret_thought_semantically()` ora trasferisce nel dizionario restituito i campi `corpo` e `corpo_parola` richiesti dal prompt. Il primo viene normalizzato in minuscolo; il secondo viene ripulito e limitato a 60 caratteri. Il chiamante può così impostare il badge corporeo e salvare la parola associata. Se il modello non restituisce i campi, rimangono valori vuoti e il fallback resta invariato.

**Controlli statici:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, prova con LM Studio o runtime Windows.


## Allineamento del modello cognitivo a IsolaLLM

**Codice:** `isola_cognitive_engine.py` v0.8.3  
**Commit codice:** `664d3221dfd04121ad311c4105eac759abdd1119`  
**Blob:** `9c2eaf7be706aab88815f6a3cac68995e6f99e59`

Aggiunto `_active_model_name()`: quando è presente il gestore LLM legge `self.llm.model`; altrimenti usa `self.model_name` come fallback. I due payload cognitivi (pensiero e interprete semantico) e il campo `modello` di `stato()` usano ora il nome effettivo del modello configurato nel gestore. Non viene duplicata la configurazione e non è necessario sincronizzare manualmente una copia.

**Controlli statici:** da eseguire dopo l'aggiornamento documentale.  
**Non eseguiti:** `py_compile`, test automatici, prova con LM Studio o runtime Windows.


## Ottimizzazione — scrittura condizionale dello stato interiore

**Codice:** `isola_cognitive_engine.py` v0.8.4  
**Commit codice:** `1bc6267fdd95e6146623cba975789402f6849b3c`  
**Blob:** `08ce478529dbab218ab67e227615095a2acd59d4`

Modifiche applicate:

- `_finalize_thought_traces()` richiama `write_interior_state()` soltanto quando `intuition_changed` è vero.
- `write_interior_state()` confronta il contenuto generato con il file esistente e non esegue la scrittura atomica se è identico.
- Anche lo stato vuoto evita una sostituzione se il file è già vuoto.
- La ricostruzione dello stato interiore in fase di inizializzazione resta invariata.

**Controlli statici:** versione, condizione su `intuition_changed`, confronto del contenuto in entrambi i rami (vuoto e popolato), presenza della ricostruzione all'avvio.

**Non ancora verificato:** `py_compile`, test automatici e prova runtime su Windows/LM Studio.


## Ottimizzazione — sincronizzazione della cache JSONL

**Codice:** `isola_cognitive_engine.py` v0.8.5  
**Commit codice:** `7c5242ff0ada9a6049ebcb42d509b874700bb9eb`  
**Blob:** `e31d9666b27dcc23c50fa8de29e996810b8bb807`

Modifiche applicate:

- Aggiunto `self._jsonl_cache_lock = threading.RLock()` accanto alla cache.
- `_read_jsonl()` sincronizza controllo firma, lettura, accesso e aggiornamento della cache.
- `_atomic_write_jsonl()` esegue sostituzione atomica e invalidazione sotto lo stesso lock.
- La creazione e il flush del file temporaneo restano fuori dalla sezione critica.

**Limite:** il lock protegge la cache e la coerenza con le sostituzioni atomiche; non rende sicure modifiche in-place alle liste restituite con `copy_records=False`. Tali percorsi devono restare in sola lettura.

**Controlli statici:** inizializzazione, lettura protetta, sostituzione/invalidation coordinate e scrittura temporanea fuori dal lock.

**Non ancora verificato:** `py_compile`, test di concorrenza e prova runtime su Windows/LM Studio.


## Ottimizzazione — cache DNA invalidabile

**Codice:** `isola_cognitive_engine.py` v0.8.6  
**Commit codice:** `e1b0eb5fa0174155d4808699dabe52a8c3cb3560`  
**Blob:** `3caa589c60a81f15897c8d6e8596ce1bf58b0b39`

Modifiche applicate:

- `Cognizione.load_dna()` memorizza il testo caricato e riusa la cache se la firma dei sorgenti non cambia.
- La firma comprende nomi, `mtime_ns` e dimensioni di tutti i `.txt` direttamente in `prompts/`, più il fallback legacy.
- Aggiunta, rimozione o modifica di un file invalida la cache.
- Un `RLock` dedicato sincronizza firma, caricamento e pubblicazione.
- Il caricamento continua a usare `carica_prompt_da()`; `verifica_dna()` resta una diagnostica indipendente e aggiornata.

**Controlli statici:** firma file e fallback, lock, riuso, invalidazione e separazione della diagnostica.

**Non ancora verificato:** `py_compile`, test automatici, modifica reale dei prompt durante l'esecuzione e prova runtime su Windows.


## Correzione — sincronizzazione delle transizioni chat/riposo

**Codice:** `isola_controllore.py` v1.4.4  
**Commit codice:** `81cb6bb7cbb414b44d09239ce08f4286ec321c5f`  
**Blob:** `ce4b2a9b932c99c7496e413f9e7f7b3dea81265e`

Modifiche applicate:

- Aggiunto `_mx_stato_chat`, lock dedicato alle transizioni dello stato chat.
- `segnala_attivita_chat()` aggiorna sotto lock lo stato cognitivo e i timestamp monotonic/locale.
- `emi_attivo()` legge stato e timestamp nella stessa sezione critica.
- `segnala_riposo_chat()` ricontrolla sotto lock chat attiva e scadenza prima di passare a riposo. Un tick obsoleto non può chiudere una chat dopo l'arrivo di un messaggio più recente.
- `_ripresa_dopo_chat` viene aggiornato insieme alla transizione.
- `_inoltra()` cattura i timestamp della finestra di assenza sotto lock.
- Callback UI e sospensione delle azioni restano fuori dal lock; non viene introdotto un ordine di acquisizione inverso rispetto a `_mx_avanzamento`.

**Controlli statici:** 8/8 positivi (versione, lock inizializzato, attivazione sincronizzata, lettura sincronizzata, ricontrollo della scadenza, transizione atomica, callback fuori lock, snapshot della finestra protetto).

**Non ancora eseguiti:** `py_compile`, test concorrenti e prova runtime Windows/LM Studio. La correzione è verificata staticamente, non ancora sotto carico reale.


## Correzione — conservazione del trigger di ripresa cognitiva

**Codice:** \`isola_controllore.py\` v1.4.5  
**Commit codice:** \`88b0bc8753c19a8ad5523d4850921d6270481d06\`  
**Blob:** \`c65aea5f004b90a470f0e5352500703c56efeec0\`

Modifiche applicate:

- \`_prossimo_trigger()\` seleziona \`RIPRESA DOPO ATTIVITA\` senza azzerare il flag.
- Il worker conserva la sequenza della ripresa selezionata.
- Il flag viene consumato soltanto dopo che un pensiero valido è stato accodato.
- Annullamenti, errori e risultati vuoti lasciano pendente il trigger.
- Un contatore distingue riprese successive; la conferma usa \`_mx_stato_chat\` e non può cancellare una ripresa più recente.
- Il primo trigger di avvio e il motore cognitivo non sono stati modificati.

**Controlli statici:** 8/8 positivi (versione, inizializzazione sequenza, incremento alla transizione, selezione non distruttiva, helper di conferma, conferma dopo accodamento, uso del lock, assenza del consumo anticipato).

**Non ancora verificato:** \`py_compile\`, test automatici, test concorrenti e prova runtime Windows/LM Studio.


## Correzione — cache DNA soltanto dopo lettura senza errori

**Codice:** \`isola_cognitive_engine.py\` v0.8.7  
**Commit codice:** \`9bae56c189ca5febf44bba600aa85eb7681d7927\`  
**Blob:** \`a8f608bb7176438248298012afe6c242a00168dd\`

Modifiche applicate:

- \`load_dna()\` non memorizza il risultato se \`folder_state\` inizia con \`error:\`.
- Non memorizza il risultato neppure se \`carica_prompt_da()\` valorizza \`esito["errore"]\`.
- In entrambi i casi invalida firma e testo in cache, forzando un nuovo tentativo alla chiamata successiva.
- Una cartella semplicemente assente resta distinta da un errore di accesso; il fallback legacy continua a funzionare.
- Testo restituito, ordine dei prompt e fallback non cambiano.

**Controlli statici:** 5/5 positivi (versione, controllo stato cartella, controllo errore caricatore, invalidazione cache, caching nel percorso regolare).

**Non ancora verificato:** \`py_compile\`, test automatici e prova runtime con errore di accesso e successivo ripristino della cartella.


## Accorpamento del lettore Open WebUI in isola_memoria.py

**Snapshot codice:** `4a4061448a6251c68748694fbdf0437bcfec17db`

**File aggiornati:**
- `isola_memoria.py` v0.2.8, blob `f37d9e01f27a22ef296bf2a7956ddefb0b89eade`
- `isola_customtkinter.pyw` v1.8.7, blob `b561f71aa6faf79be13e635851d8923c138cf2a5`
- `isola_cognitive_engine.py` v0.8.8, blob `383cf474fc0a2e2dbde7f8950a6ea4cafec39dd4`

**Rimozione:** `isola_webui.py`, commit `4a4061448a6251c68748694fbdf0437bcfec17db`.

Modifiche:
- Trasferiti in `isola_memoria.py` `ricordi_webui()` e i suoi helper, rinominati `_webui_ts`, `_webui_testo`, `_apri_webui_ro` e `_webui_esiste`.
- Costanti rinominate `_WEBUI_MAX_CARATTERI` e `_WEBUI_RUOLI`.
- `ricordi_webui()` mantiene la firma pubblica e il limite dei risultati.
- La connessione usa ancora `mode=ro` e `PRAGMA query_only=ON`; `webui.db` non viene scritto, migrato o importato in `isola.db`.
- `_giorno_iso()` accetta anche `5-3-2026` e normalizza a `2026-03-05`, mantenendo il formato ISO già supportato.
- I due importatori runtime usano `from isola_memoria import ricordi_webui`; quello del motore cognitivo resta locale.
- Rimossi `DATABASE_DEFAULT` e `statistiche_webui`, non utilizzati da altri file del repository.
- Il controllo diagnostico nello shell continua a verificare solo l'esistenza del file, senza aprirlo.

**Controlli statici:** 13/13 positivi. Scansione completa dei 16 sorgenti Python: modulo rimosso, zero import legacy, zero riferimenti a statistiche_webui/DATABASE_DEFAULT, due import corretti, firma pubblica conservata, helper prefissati, URI mode=ro, PRAGMA query_only, normalizzazione delle date a una cifra e protezione dall'importazione di webui.db in isola.db.

**Non eseguiti:** `py_compile`, test automatici, lettura di un database OWUI reale o prova runtime Windows/LM Studio.

## Accorpamento del validatore dei piani

**Codice:** `isola_pianificatore.py` v0.17.4  
**Commit finale codice:** `ff2f8d3e2b5356dec603c4070a366f8a3bda4b1a`  
**Blob:** `620be2f34542e82c89153b5b44984e79760dfb27`

- Trasferite nel Planner le costanti e le funzioni pure del validatore: `REFUSAL_CATEGORIES`, `ALLOWED_INTENTS`, `MAX_STEP_CHARS`, `MAX_RESUME_STEPS`, `_clip()`, `_number()`, `_json_bool()`, `sanitize_step()`, `validate_plan()` e `sanitize_ripresa()`.
- Conservata `sanitize_plan()`, che continua a chiamare `validate_plan()`; invariati schema e comportamento delle funzioni.
- Rimosso l'import di `isola_validazione_piano` ed eliminato il file separato.
- Scansione dei 15 sorgenti Python: nessun import o riferimento residuo al modulo eliminato.

**Verifiche statiche:** controlli su versione, definizioni e simboli trasferiti, import legacy, riferimenti residui e conteggio file.

**Non eseguiti:** `py_compile`, test automatici, test con LM Studio o prova runtime Windows.


## Rafforzamento del validatore e coerenza dello schema Planner

**Codice:** `isola_pianificatore.py` v0.17.5  
**Commit codice:** `c2c2e5180782ceda0b36a42c568bec6dd3c4eff4`  
**Blob:** `cc0fbf127a234c520324d99f9440d27513851552`

- Gli enum dello schema per `intent` e `categoria` derivano dalle costanti Python `ALLOWED_INTENTS` e `REFUSAL_CATEGORIES`.
- `validate_plan()` verifica direttamente il tipo booleano di `azione` e richiede una lista per `passi` nei piani operativi.
- `sanitize_plan()` conserva il controllo del booleano e limita il conteggio del troncamento alle liste.
- Ridotta l'istruzione generale su `attivita_condivisa_conclusa`; i criteri completi restano nel blocco condizionale.
- Conservata la validazione difensiva di `imprevisto`, documentata come compatibilità legacy non attiva nel contratto corrente.
- Docstring di `plan_action()` ripristinata come docstring effettiva; rimossa la sezione commentata vuota.
- Temperatura e flusso operativo invariati.

**Controlli statici:** da completare con il refetch finale di codice e documenti.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio o prova runtime Windows.


## Correzione SyntaxWarning in isola_memoria.py

- Corretto il backslash nel percorso Windows di esempio della docstring, evitando la sequenza escape non valida `\d`.
- Nessuna modifica alla logica applicativa o ai percorsi runtime.
- Codice: `isola_memoria.py` v0.2.8, commit `176737927ad8e3934864a1b07a45313aaf62f3f1`, blob `01db5c4cebf7795f59f566b87e22aca0d6ee2768`.
- Verifica statica del sorgente; non eseguiti `py_compile` o test runtime.


## Completamento correzione escape percorsi docstring memoria

- Corretti tutti i percorsi della sezione PERCORSI nella docstring di `isola_memoria.py`: uploads, database e proiezione.
- Nessuna modifica alla logica applicativa o ai percorsi runtime.
- Codice: commit `1684735c3d8a05fed4172ada4acdecc2ec83e7b1`, blob `7d51acc0de875fdac98097a70796e6777faeb310`.
- Verifica statica delle tre righe; non eseguiti `py_compile` o test runtime.


## Prevenzione SyntaxWarning docstring isola_memoria.py

- Convertita la docstring iniziale in raw docstring (`r"""`), così i backslash dei percorsi Windows non sono interpretati come escape.
- Codice: commit `899e4ebb44c40b73ab5382bda382d4e0f49c4ffb`, blob `5884600b642622d1c1b2a9aa2095cf66593fdc5b`.
- Verifica statica sorgente; non eseguiti `py_compile` o runtime.


## Rimozione dello strumento manuale impulsi

- Eliminato `impulsi_isola.py` (utility standalone `--una-volta`, non importata dal runtime).
- Rimosso il commento obsoleto nello shell che ne descriveva l'uso manuale.
- Restano invariati categoria cognitiva DESIDERIO, pannello SEZ-11, intuizioni e archivi JSONL esistenti; nessuna pubblicazione automatica in chat.
- Commit codice finale: `f79c77a99c2e8196e29e7a32e32cd7e6ca84ce32`.
- Verifiche statiche dei riferimenti e dei componenti conservati; non eseguiti `py_compile`, test automatici o runtime.


## Lettore JSONL condiviso

**Commit codice finale:** `6d071348149b4c3a277affee391e90b21858528d`

- `isola_memoria.py` v0.2.9 espone `leggi_jsonl(percorso)`.
- `isola_controllore.py` v1.4.6 importa il lettore condiviso; rimossa la funzione locale.
- `isola_customtkinter.pyw` v1.8.8 importa il lettore condiviso; rimossa la funzione locale.
- I chiamanti del Controllore e della shell usano ora la stessa implementazione.
- Il lettore ignora righe vuote e JSON malformati, gestisce file assenti/errori di I/O e non modifica il file.
- Cache JSONL del motore cognitivo e lettore dello strumento memoria cognitiva lasciati invariati.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici o prova runtime Windows.


## Centralizzazione dell'avvio dei worker

**Commit codice finale:** `0e421879ea8133e5af2528e56e033a1b2055c954`

- Aggiunta `avvia_worker_condiviso()` in `isola_controllore.py`.
- `Controllore._avvia_worker()` e `CicloPonte._avvia_worker()` restano delegati con la stessa firma.
- Ogni servizio mantiene lock, insieme worker ed evento di chiusura separati.
- Preservati thread non-daemon, registrazione prima di `start()`, rimozione in `finally`, rifiuto dopo chiusura e rollback della registrazione se l'avvio fallisce.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti o prova runtime Windows.


## Parser JSON bilanciato condiviso

**Commit codice finale:** `9c15326ff3997876df1b2719dff76cc6fb08b864`

- `isola_llm.py` v0.1.8 contiene `estrai_oggetto_json()`, unico nucleo di scansione bilanciata.
- `isola_pianificatore.py` v0.17.6 conserva `clean_model_text()` e delega il parsing.
- `isola_cognitive_engine.py` v0.8.9 conserva pulizia dei tag/Markdown e `fix_mojibake()`, poi delega con import locale.
- Rimangono invariati i contratti di ritorno (dict oppure None), prompt e richieste LLM.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari di parità o prova runtime con LM Studio.


## Centralizzazione fix_mojibake

**Commit codice:** `4a9e22bc32e9d69d18c5245f896d8791ecc46bf2`

- L'implementazione canonica resta in `isola_llm.py`.
- Il motore cognitivo conserva `fix_mojibake(text)` come wrapper pubblico di compatibilità.
- Il wrapper usa un import locale per non introdurre dipendenze anticipate.
- La correzione Latin-1 → UTF-8 e il fallback in caso di conversione impossibile non cambiano.
- Nessun prompt, modello, parametro LLM o flusso di richiesta modificato.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari o prova runtime.

## Centralizzazione strip_accents

**Commit codice:** `5826a7264634b4c4ad532a36267eaa2dfe75af25`

- L'implementazione canonica resta in `isola_chat_ponte.py`.
- `isola_cognitive_engine.py` v0.9.1 conserva `strip_accents(text)` come wrapper pubblico di compatibilità con import locale.
- Rimossa la copia dell'algoritmo e l'import `unicodedata` non più necessario nel motore.
- L'input `None`/falsey resta gestito come stringa vuota; la normalizzazione delle stringhe non cambia.
- Nessun prompt, modello, parametro LLM o flusso di richiesta modificato.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari o prova runtime.

## Centralizzazione estrazione risposte multimodali

**Commit codice finale:** `ae64bc78750dba9f6d2527295ec956960721a0ae`

- `isola_llm.py` v0.1.9 espone `estrai_contenuto_worker()` come implementazione canonica.
- MemoryVision v0.6.6 e Visione Web v0.3.5 mantengono i rispettivi helper locali come wrapper di compatibilità.
- Supportati il formato interno `message` e il formato OpenAI-compatible `choices[0].message`; i blocchi non testuali vengono ignorati e `finish_reason == "length"` produce un errore esplicito.
- Restano invariati callsite, payload, modelli, limiti token e timeout HTTP (180s MemoryVision, 90s Visione Web). Nessuna fusione di `_chiama_llm()` o della preparazione immagini.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari, risposte campione o prova runtime LM Studio.


## Correzione percorso DEFAULT_UPLOADS

**Commit codice:** `8069b2f9b69ba247ac6f22f55905bb0e2aa2502c`

- In `isola_memoria.py`, corretto il percorso raw `DEFAULT_UPLOADS`, eliminando il backslash duplicato tra `WebUI` e `data`.
- Nessuna modifica alla logica di accesso ai database o alle altre funzioni.
- Verificata staticamente la riga sul branch `main`.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Correzione callback conclusione attività corporea

**Commit codice finale:** `785744e902613a2232ceec6a1fbd957bf1cf0e02`

- In `_aggiorna_interazione()`, callback locale definito in `costruisci()`, sostituito il riferimento a `self._controllore` con la variabile locale `controllore` catturata dalla closure.
- La notifica `registra_conclusione_condivisa_afk()` non viene più interrotta dal NameError dovuto a `self` non definito.
- Il riferimento `self._controllore` in `CicloPonte._emi_attivo()` è rimasto invariato; la sostituzione riguarda esclusivamente la closure `_aggiorna_interazione()`.
- Versione shell: `1.8.11`.

**Controllo statico:** verificata la riga corretta su `main`.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Correzione serializzazione errori Visione Web

**Commit codice:** `07bcb0d36c2becf6ef8b49ceadd59377b9b2ac1a`

- Aggiunto `import json` in `isola_strumento_visione_web.py`.
- Risolto il NameError nei due rami di errore di `search_and_save_image()` che chiamano `json.dumps()`.
- Versione modulo: `0.3.6`.

**Controllo statico:** verificata la presenza dell'import e dei riferimenti a `json.dumps()`.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Scrittura atomica delle intuizioni esplorate

**Commit codice:** `38234cf5fe77a01d0b85a6fb2bb8590d11ad6a6b`

- `marca_intuizione_esplorata()` scrive il JSONL aggiornato in un temporaneo nella stessa directory.
- Eseguiti `flush()`, `os.fsync()` e `os.replace()`; il temporaneo viene eliminato se la pubblicazione fallisce.
- Versione modulo: `0.3.2`.
- La sostituzione è atomica, ma non è stato introdotto un lock condiviso con il motore cognitivo: possibili conflitti logici tra snapshot concorrenti restano un limite noto.

**Controllo statico:** verificata la sequenza di scrittura e pulizia del temporaneo.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti o prova runtime.


## Scrittura atomica della matrice azioni

**Commit codice:** `a776114c50acbb4d57b447b0421f5f95b354c294`

- `Azioni._aggiorna_matrice()` delega la persistenza a `_scrivi_matrice()`.
- Rimossa la chiamata diretta a `Path.write_text()`; la matrice viene sostituita con il writer atomico già usato dal modulo.
- Il merge mantiene gli altri campi JSON e aggiorna soltanto `room`.
- Versione modulo: `0.12.2`.

**Controllo statico:** verificata la delega al writer atomico.

**Non eseguiti:** `py_compile`, test automatici o prova runtime.


## Query SQLite limitata per la proiezione conversazionale

**Codice:** `isola_memoria.py` v0.3.0  
**Commit:** `b77ff843ac9f8136bc5ddcb415d475290bcf5b11`  
**Blob:** `0f7c8774230dc576764dae20c13b310be1390cea`

- Introdotto `messaggi_proiezione()` con conteggio totale separato e selezione SQL limitata.
- Esclusione di azioni e decisioni AFK prima del `LIMIT`.
- Recupero in ordine inverso con ripristino dell'ordine cronologico in Python.
- `rigenera_proiezione()` non richiama più `messaggi()` senza limite.

**Controlli statici:** verificare versione, query COUNT, filtro, LIMIT, inversione cronologica e delega da `rigenera_proiezione()`.

**Non eseguiti:** `py_compile`, test automatici, confronto funzionale su SQLite reale o prova runtime.


## Sessione HTTP persistente nel worker LLM

**Codice:** `isola_llm.py` v0.2.0  
**Commit:** `b3efa60c4afd3e1e75fe64653df221dd6268fb38`  
**Blob:** `137606fd0f4fdd46ae4727b51f257ce02ab46c3a`

- Sessione creata prima dell'avvio del worker.
- GET /models e POST /chat/completions usano la sessione persistente.
- Le risposte mantengono il context manager; la sessione viene chiusa nel finally del worker.
- Nessuna chiamata diretta requests.get/post rimasta nel trasporto.

**Controlli statici:** verificare versione, inizializzazione, callsite GET/POST, assenza dei callsite diretti e chiusura della sessione.

**Non eseguiti:** `py_compile`, test HTTP con mock, misure di connessione o prova runtime LM Studio.


## Ordinamento e limiti della ricerca nei diari

**Codice:** `isola_strumento_memoria_cognitiva.py` v0.3.3  
**Commit:** `fdd2339af7805052300b6c9375c6f6e0d339236b`  
**Blob:** `1f4e9e95a2c212146a72eaa6e12fd64e8a412f0a`

- `list_memories()` e `find_memory_by_keyword()` ordinano per data reale e numero progressivo, dal più recente.
- La ricerca normalizza ogni riga una sola volta.
- Limite di 40 frammenti e 12000 caratteri con indicazione esplicita quando viene raggiunto.

**Controlli statici:** verificati helper di ordinamento, entrambi i callsite, singolo passaggio di normalizzazione, limiti e messaggio di output parziale.

**Non eseguiti:** `py_compile`, test automatici, fixture diari o prova runtime.


## Pulizia rapida parser JSON, handler HTTP e lettore JSONL

**Snapshot codice:** `bc8cd2d1b4ce2dcdd05b498657d04eb4958eb911`

- `isola_cognitive_engine.py` v0.9.2: rimossi handler requests non raggiungibili nel percorso standard e costante DNA inutilizzata.
- `isola_llm.py` v0.2.1: aggiunto fast path `json.loads` per JSON pulito, con parser bilanciato come fallback.
- `isola_strumento_memoria_cognitiva.py` v0.3.4: sostituito il lettore locale con `isola_memoria.leggi_jsonl`; mantenuto filtro dict nei callsite.

**Commit:** `d2cb99b85ada59ef2ce41d882ce02858436c6320`, `bc8cd2d1b4ce2dcdd05b498657d04eb4958eb911`, `5b26d01e5fef4c81937529bead2e5c0521c33d43`.

**Controlli statici:** assenza dei simboli rimossi, fast path/fallback presente, nessun lettore JSONL locale, callsite condivisi con filtro dict.

**Non eseguiti:** `py_compile`, test unitari o runtime.


## Ottimizzazione letture SQLite e JSONL nel Controllore

**Codice finale:** `isola_controllore.py` v1.4.9, commit
`cfbaedf31b490bc6ed82653fb2694284d5e22683`, blob
`0bd433fbe3e1408143c1cbcaf06ded67470e1217`.

**Supporto:** `isola_memoria.py` v0.3.1, commit
`03b8afd60196f372be9804e9388125417e16fba9`, blob
`7425d97cf2d180f2f9b1fd7bf42de1bc2ec1db0c`.

- `_salva_resoconto()` usa `ultimi_messaggi_chat(limite=100)` al posto
  della lettura completa di `messaggi()`.
- `pensieri()` usa `leggi_ultimi_jsonl()`, lettore a ritroso a blocchi.
- `statistiche_memoria()` usa `conta_jsonl()` per contare i pensieri
  senza materializzare l'archivio e passa la lista di intuizioni già
  caricata a `desideri()`.
- Le chiamate ordinarie a `desideri()` restano compatibili.

**Controlli statici:** 10/10 positivi su versioni, query limitata,
lettore a ritroso, conteggio streaming, riuso della lista e rimozione
della scansione SQLite illimitata nel percorso interessato.

**Non eseguiti:** `py_compile`, test automatici, test con fixture JSONL,
test SQLite reale o prova runtime Windows.


## Persistenza cache sintesi e deduplica contesto AFK

**Codice:** `isola_controllore.py` v1.5.0  
**Commit codice finale:** `a72f725bc1d9385e7ca0e2d893e1692a910728ab`  
**Blob:** `be22283c78466228b663ca799305349bb6674921`

- `_salva_sintesi_locked()`: scrittura del temporaneo con `flush()`, `os.fsync()` e `os.replace()`; pulizia del temporaneo in caso di errore.
- `contesto_assenza()`: set di supporto per entrambe le deduplicazioni, senza cambiare l'ordine delle voci.
- Nessuna modifica alla coda dei report autonomi.

**Controlli statici:** da completare con il refetch finale di codice e documenti.

**Non eseguiti:** `py_compile`, test automatici, test di persistenza/crash o prova runtime Windows/LM Studio.


## Decomposizione mirata di `_inoltra()`

**Codice:** `isola_controllore.py` v1.6.0  
**Commit codice finale:** `b55f61086b21a9fdeb48142c81183812ee1af21c`  
**Blob:** `d8d40dd78569ac13dfb417ff3f8e8aa2ab321aeb`

- `_gestisci_annullamento_chat()` contiene il ramo deterministico di annullamento.
- `_applica_esito_pianificatore()` gestisce l'esito già ottenuto, inclusi avvio/sostituzione dell'episodio, rifiuto e risposta.
- `_inoltra()` conserva l'orchestrazione e passa esplicitamente il callback di rilascio della prenotazione.
- Dimensione: `_inoltra()` da 360 a 169 righe.
- Coda report autonomi, gate AFK, lock e ordine delle operazioni non modificati intenzionalmente.

**Controlli statici:** 9 controlli mirati positivi su struttura, deleghe e rami principali.

**Non eseguiti:** `py_compile`, test automatici, test di integrazione o prova runtime Windows/LM Studio.


## Passaggio 11 — sintesi e consolidamento sicuro delle intuizioni

**Codice:** `isola_cognitive_engine.py` v0.9.5  
**Commit codice finale:** `80f271fcc7119e9fb77bae07dbe629b54cd24c11`  
**Blob:** `e38872b2c05bab7bfd319323545c8d683a2f8529`

- L'interprete semantico esistente produce anche una sintesi fedele in una o due frasi nella stessa chiamata già prevista. Nessun nuovo motore o round-trip LLM.
- `intuition_desire` conserva la sintesi (massimo 360 caratteri); `theme` e `category_free` restano campi separati. Se la sintesi manca, fallback sul pensiero originale (massimo 600 caratteri).
- Il consolidamento ignora `ARCHIVED`, `EXPLORED` e ogni record con `archived_at` prima del confronto. Questi record non possono essere riaperti dal matching.
- Deduplicazione: similarità almeno 0.84; in aggiunta, tema e categoria canonica identici consentono il consolidamento con similarità almeno 0.60. I record storici sono confrontati anche con il pensiero originale.
- `updated_at` viene aggiornato sia alla creazione sia al consolidamento.
- Nessuna migrazione o cancellazione dei record esistenti. La fase di scoring è rimasta invariata.

**Controlli statici:** 15/15 verifiche mirate positive su versione, prompt/parsing, propagazione della sintesi, fallback, campi conservati, esclusione degli archiviati, soglie e timestamp.

**Non eseguiti:** `py_compile`, test automatici con fixture, test di regressione sugli archivi reali o prova runtime Windows/LM Studio.


## Passaggio 12 — correzione del lettore JSONL a ritroso

**Codice:** `isola_memoria.py` v0.3.3  
**Commit codice:** `b194241bcebdda51803acacf2cab15c3f6927837`  
**Blob:** `eae274488b6f994ed9ab79e0cd4619bf6471d57d`

- Corretto `blocco.split(b"\\n")` in `blocco.split(b"\n")`: il lettore separa ora i record sul byte newline effettivo.
- Il fix ripristina il presupposto di `leggi_ultimi_jsonl()` e `conta_jsonl()`, senza modificare l'algoritmo a blocchi o le API.
- Nessun altro file Python è stato modificato in questo intervento.

**Verifica eseguita:** refetch del sorgente e controllo statico della riga corretta.

**Non eseguiti dopo il fix:** `py_compile`, test automatici JSONL, test su archivio reale o prova runtime Windows.

 
## Passaggio 11 — timestamp e proiezione all'archiviazione delle intuizioni

- marca_intuizione_esplorata() aggiorna updated_at e archived_at quando una traccia aperta passa a ARCHIVED.
- Dopo il salvataggio atomico di isola_intuizioni.jsonl, rigenera isola_stato_interiore.txt immediatamente sotto LOCK_INTUIZIONI, con il criterio di selezione del motore e scrittura atomica.
- Se la seconda scrittura fallisce, l'archiviazione resta completata e il tool segnala che la proiezione verrà riallineata al successivo aggiornamento cognitivo.
- Non eseguiti: py_compile, test automatici e prova runtime Windows/LM Studio.


## Passaggio 14 — filtro completo dei desideri chiusi

- `Controllore.desideri()` esclude ora `ARCHIVED`, `EXPLORED` e ogni record con `archived_at` valorizzato.
- Lo stato viene normalizzato in maiuscolo; la selezione delle categorie DESIDERIO e l'ordine delle tracce aperte restano invariati.
- `isola_desideri.jsonl` non viene coinvolto: la fonte attuale resta `isola_intuizioni.jsonl`.
- Non eseguiti: `py_compile`, test automatici e prova runtime Windows/LM Studio.


## Passaggio 15 — cache desideri vincolata alla sorgente

- La cache salva la firma SHA-256 del testo sorgente normalizzato, anche per `NESSUN DESIDERIO`.
- La UI valida sintesi ed esclusioni contro il testo corrente; cache senza firma o con firma diversa torna in attesa.
- Il worker rigenera quando la sorgente cambia e salva la nuova firma insieme al risultato.
- Gli ID non più presenti tra i desideri aperti vengono rimossi da cache, tentativi e coda.
- Nessuna modifica all'archivio originale `isola_intuizioni.jsonl`.
- Non eseguiti: `py_compile`, test automatici, concorrenza e runtime Windows/LM Studio.


## Passaggio 16 — rifiuto delle sintesi troncate

- Il worker controlla `finish_reason` restituito da IsolaLLM.
- Con `length` scarta integralmente il contenuto parziale, incrementa i tentativi e non scrive alcuna voce in cache.
- Un successivo aggiornamento UI può riprovare entro il limite `SINTESI_TENTATIVI`.
- Corretto il refuso del prompt: `ed estrarre` → `ed estrai`.
- `isola_llm.py` non è stato modificato: `_post_json()` espone già `finish_reason`.
- Nessuna modifica a budget token, temperatura o parametri globali.
- Non eseguiti: `py_compile`, test automatici, test simulato `finish_reason=length` o runtime Windows/LM Studio.


## Passaggio 17 — streaming chat Qt e stabilità dell'ultima riga

**Codice:** `isola_finestra_qt_modificato.py` v1.4.1  
**Commit:** `9084d11a2e2af65a9da9f6813c4a1bd839be7956`  
**Blob:** `3a56291a679700b6a8c0cf504a701a15c9316938`

- I frammenti token vengono accorpati in batch da 24 ms prima di aggiornare QLabel e layout.
- Il buffer viene scaricato all'arrivo della risposta finale; il reset dell'anteprima lo svuota.
- Altezza del fumetto aumentata di 6 px per compensare il clipping verticale.
- Dopo la finalizzazione, un callback sul ciclo Qt successivo ricalcola dimensioni/geometria e porta lo scroll in fondo.
- Worker, modello, parametri LLM, markup e contenuto dei token invariati.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.

**Non eseguiti:** `py_compile`, test GUI automatizzati o prova runtime Windows/LM Studio.


## Passaggio 18 — retention protetta e lock condiviso dei pensieri

**Snapshot codice:** `4911eeaa1a89ca89b14473289e2a8fb5e0e3d6c9`

- `isola_memoria.py` 0.3.4 esporta `LOCK_THOUGHTS`, RLock condiviso nello stesso processo.
- `isola_cognitive_engine.py` 0.9.6 protegge con il lock le letture del diario e l'intera transazione di `_save_thought()`.
- La retention preserva i 150 record cronologicamente più recenti; lo score seleziona soltanto fra i record precedenti. Il risultato resta limitato a `max_records` e viene riscritto in ordine cronologico.
- `isola_controllore.py` 1.6.4 sincronizza `pensieri()`; `isola_strumento_memoria_cognitiva.py` 0.3.8 sincronizza gli accessi al diario nei tre percorsi di lettura.
- Cache JSONL, formato, scrittura atomica e archivi storici invariati. Il lock non coordina processi Python distinti.

**Controlli statici:** 10/10 positivi su versioni, lock condiviso, letture protette, transazione di salvataggio, finestra cronologica e potatura.

**Non eseguiti:** `py_compile`, test retention con fixture oltre 500 record, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 19 — archivio pensieri limitato a 100 record

**Codice:** `isola_cognitive_engine.py` v0.9.7  
**Commit:** `6001d116af38bb88953081d8d68a6abb8d299f82`  
**Blob:** `325a88562f07d44f1bae996b5166d665f8832e0f`

- Il limite predefinito di `_save_thought()` è 100.
- Superato il limite, vengono conservati i 100 record con timestamp più recente, poi riscritti in ordine cronologico.
- La retention non usa più lo score per scegliere i record da mantenere; il calcolo e i campi score restano disponibili per gli altri usi.
- La potatura avviene al successivo salvataggio, non durante questa modifica.
- Lock condiviso e scrittura atomica invariati.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.

**Non eseguiti:** `py_compile`, test con fixture oltre 100 record, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 20 — scoring sobrio e anti-duplicato esteso

**Codice:** `isola_cognitive_engine.py` v0.9.8  
**Commit:** `4a7881e17e5da417923e9c4e51751ec92dfbe214`  
**Blob:** `268b2fed3ddd5fe33b0a02d0ab5b7852776e6b76`

- Rimosso il bonus per punteggiatura; lunghezza limitata a 5 punti, un punto ogni 80 caratteri.
- Aggiunto un bonus di 8 punti per segnale corporeo esplicito.
- Anti-duplicato: ultimi 20 record, SequenceMatcher >= 0.80 oppure Jaccard >= 0.72 su token significativi; Jaccard attivo solo con almeno quattro token per testo.
- Nessuna chiamata LLM aggiuntiva; lettura passa dal helper sincronizzato.
- Il limite di 100 pensieri resta invariato.

**Controlli statici:** da completare con refetch finale di sorgente e documenti.

**Non eseguiti:** `py_compile`, test automatici su fixture di similarità, regressione scoring o runtime Windows/LM Studio.


## Passaggio 21 — fallback semantici e letture JSONL uniformi

**Codice:** `isola_cognitive_engine.py` v0.9.9  
**Commit codice finale:** `44542c849614d4e4c2c5e6e50c84efb7cf8c84d3`  
**Blob:** `7990ec39041511d65095df7ea90d4ab02102ec24`

- Il parsing accetta JSON formalmente valido anche quando alcuni campi descrittivi mancano.
- Le etichette canoniche `emotion` e `category` restano quelle già determinate. I campi liberi mancanti vengono riempiti con le etichette canoniche finali, incluse quelle del classificatore lessicale.
- Il tema mancante viene ricavato prima dal focus effettivo, richiedendo almeno due parole significative condivise nella stessa riga; altrimenti usa parole significative già presenti nel pensiero.
- L'iniziativa autonoma legge i pensieri tramite `_read_thoughts()`. `get_theme_context()`, iniziativa autonoma e anti-duplicato condividono così la cache JSONL (firma mtime_ns/dimensione) e il lock `LOCK_THOUGHTS`.
- Nessun nuovo archivio o round-trip LLM; modello, prompt, budget e parametri invariati.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test unitari dei fallback, fixture JSONL/cache, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 22 — letture difensive, lock e chiusura HTTP

**Commit codice finale:** `97e84426f5306344d6b640b84e6157ae46ba35ce`

- `leggi_jsonl(strict=True)` distingue file assente da errore I/O; il default resta retrocompatibile.
- `Controllore.intuizioni()` acquisisce `LOCK_INTUIZIONI`; un errore I/O restituisce `None`. `desideri()` non pota cache, tentativi o coda quando la lettura fallisce.
- `statistiche_memoria()` protegge il conteggio dei pensieri con `LOCK_THOUGHTS`.
- `get_internal_memory_context()` acquisisce `LOCK_INTUIZIONI` durante la lettura dell'archivio.
- Le richieste HTTP standalone in motore, Pianificatore e memoria visiva chiudono esplicitamente le risposte con context manager.
- Rimosso l'import `json` inutilizzato dal Pianificatore; corretto il testo del prompt da «ed estrarre» a «ed estrai».
- La callback report non è stata modificata: `_voce_isola()` esegue la generazione su un worker asincrono separato, quindi la callback avvia il report successivo senza accumulare ricorsione sullo stack.
- La decomposizione dei metodi estesi resta rinviata.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test con errore I/O simulato, test di concorrenza o prova runtime Windows/LM Studio.


## Passaggio 23 — coerenza della catena AFK → Tab Azioni → report

**Commit codice finale:** `bd06b3d1ce8679f2ec61848eab2b43b777b55476`

- `solo_isola=True` invia un turno user finale dedicato, senza cronologia chat e senza tools.
- I report standalone usano `origine="report_afk"`, esclusa dalla cronologia chat e dalla proiezione conversazionale.
- Gli episodi AFK conservano decisione, frase e timestamp di fine separati. Il completamento non dichiara un ritorno fisico.
- Il report distingue attività scelta, decisione condivisa/tempo libero, frase, orario, durata reale ed esito del motore. Specifica che si tratta di avanzamento narrativo simulato, non di movimento o contatto fisico verificato.
- `ctrl.afk` segue l'episodio corretto: completata/interrotta, report in attesa, report consegnato. Le decisioni senza nuovo episodio si collegano all'eventuale episodio terminale precedente.
- Il Tab AZIONI dà priorità alla decisione AFK più recente quando non c'è un nuovo episodio, ma torna a mostrare un successivo episodio Emi.
- Quando un report pendente viene consumato nel turno di Emi, il relativo ID viene escluso sia dai resoconti azione sia dalle decisioni AFK nel contesto dell'assenza. I report di contatto condiviso continuano a usare la coda esistente, senza episodi fittizi.

**Controlli statici:** 15/15 verifiche mirate positive sui sei moduli e sulla logica di deduplica.

**Non eseguiti:** `py_compile`, test automatici, test concorrenti o prova runtime Windows/LM Studio.


## Passaggio 24 — fix avvio del motore cognitivo

**Commit codice:** `4917c0724c7159a2adaa0aba4730fbf1ff890944`

- Corretto il livello di indentazione della lettura dentro `with LOCK_INTUIZIONI` in `write_interior_state()`.
- Impostato `copy_records=True` per lavorare su una copia dei record e non esporre la cache condivisa durante la costruzione dello stato interiore.
- Il blocco sintattico è stato ricontrollato sul sorgente aggiornato.

**Non eseguiti:** `py_compile` e avvio runtime Windows/LM Studio.


## Passaggio 25 — potatura retroattiva archivio pensieri

- `isola_cognitive_engine.py` 0.9.12 esegue all'avvio una verifica sotto `LOCK_THOUGHTS`; se `isola_thoughts.jsonl` supera 100 record, ordina per timestamp e conserva atomicamente i 100 più recenti.
- La statistica del Tab Memoria non viene mascherata: conta il contenuto effettivo del JSONL, che viene normalizzato all'avvio. Gli archivi già esistenti vengono quindi portati al limite senza attendere un nuovo pensiero.
- In caso di errore di lettura/scrittura il file non viene sovrascritto; l'errore è registrato.
- Commit codice: `d4c50ca3aadedd92189a3f333ce5f0d762332a1a`.
- **Non eseguiti:** py_compile, test automatici, prova runtime su Windows/LM Studio. La verifica effettuata è statica sul percorso di inizializzazione, lock, ordinamento e scrittura atomica.


## Passaggio 26 — istruzioni standalone distinte per origine

**Codice:** `isola_conversazione.py` 0.5.39  
**Commit codice:** `b300315d4b1fc8ebebdbef94d5db06db4fcb40fe`  
**Blob:** `804bde8d6ed2a20056c62da1196cfffe428f2e26`

- Il blocco system e il compito user specifici del resoconto concluso sono ora condizionati da `solo_isola=True` e `origine == "report_afk"`.
- Gli altri turni standalone conservano il turno user dedicato, senza cronologia né strumenti, ma ricevono un'istruzione neutra.
- Verificata staticamente la presenza delle due condizioni e dei due testi distinti; nessun'altra parte del payload è stata intenzionalmente modificata.

**Non eseguiti:** `py_compile`, test automatici, test delle chiamate standalone o prova runtime Windows/LM Studio.


## Passaggio 29 — pagine principali Racconti, Codice e Web

**Codice:** `isola_finestra_qt_modificato.py` 1.4.6, blob
`d036eee1e45a8bf1597c32c78c8ae9ffc3d49c4f`.
**Commit codice:** `6f9f0c89762a709650ecda2b5db2967fc60aad26`.

- Quattro pulsanti nell'header: Motore Cognitivo, Racconti, Codice e Web. Il primo riporta alla Chat.
- La pagina Chat mantiene i widget e i servizi già esistenti; le altre tre pagine sono contenitori iniziali autonomi.
- Racconti e Codice indicano lo Studio; Web indica la Biblioteca.
- Nessuna attività viene ancora eseguita: niente worker, scrittura, ricerca web o analisi/modifica dei file.
- Il Controllore, il Pianificatore e il motore cognitivo non sono stati modificati.

**Controlli statici:** 7/7 asserzioni positive dopo refetch del sorgente.

**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.


## Passaggio 30 — fondamenta del Giardino delle Possibilità

- Aggiunto `isola_giardino.py` v0.1.0 per la persistenza documentale di racconti, versioni esplicite, suggestioni e collegamenti.
- La struttura viene creata soltanto chiamando `inizializza()`; il percorso predefinito è `Racconti` accanto ai moduli, personalizzabile con `ISOLA_RACCONTI_DIR`.
- Manoscritti e suggestioni sono Markdown; i metadati e i collegamenti sono JSON. Le scritture dei file sono atomiche. Nessuna versione del manoscritto viene generata automaticamente.
- La UI Qt passa a v1.4.7 e rinomina il TAB Racconti in Giardino delle Possibilità, senza aggiungere una quinta pagina e senza modificare la Chat.
- Controlli statici: 10/10 asserzioni mirate positive sul sorgente recuperato da main.
- Non eseguiti: py_compile, test automatici, test filesystem Windows, test GUI o prova runtime Windows/LM Studio.

Commit modulo: `9113c59dbaa7077be5d2467b98b46f44b014416e`
Blob modulo: `fa4839eaf0e14812d44f473fbf2980f08138c7d4`
Commit UI: `a85da228791297fe63baf3f0112c0b42f25a2217`
Blob UI: `c14e0f9ddd6588d73f083784b1715221db2ea1a5`


PASSAGGIO 31 — PRIMA INTERFACCIA DEL GIARDINO DELLE POSSIBILITÀ

- `isola_finestra_qt_modificato.py` v1.4.8 sostituisce la pagina segnaposto con una UI a tre colonne: elenco racconti, manoscritto centrale in sola lettura e pannello laterale con Diario, Note di Emi e Suggestioni.
- La pagina legge i progetti da `In lavorazione` e `Archivio`. Non crea cartelle all'avvio: `Nuovo racconto` inizializza la struttura tramite `ArchivioGiardino.crea_racconto()` solo dopo l'azione esplicita.
- Emi può aggiungere note persistenti a `appunti_Emi.md`; l'append usa temporaneo, flush, fsync e os.replace. Le note non attivano risposte o attività. Il manoscritto non è modificabile da Emi.
- Le suggestioni sono consultabili in sola lettura. Non sono ancora implementati Registro delle Sensazioni, selezione di passaggi, stati delle note, editor per Isola o gestione versioni dalla UI.
- Nessun worker, LLM, ricerca web, MemoryVision o Pianificatore collegato. Il cambio pagina non modifica la posizione fisica di Isola.

Controlli statici: 13/13 asserzioni mirate positive su import, versione, sostituzione pagina, tre aree, sola lettura, elenco, creazione esplicita, salvataggio atomico e assenza di collegamenti autonomi.

Non eseguiti: `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 31 — prima interfaccia del Giardino delle Possibilità

**UI:** `isola_finestra_qt_modificato.py` v1.4.8, blob `03c2becb2dfc0c8ce01e9a3f046a16e8719e45f9`.

- Tre aree: elenco racconti, manoscritto in sola lettura, pannello laterale con Diario, Note di Emi e Suggestioni.
- Creazione esplicita di un racconto tramite `ArchivioGiardino`; nessuna inizializzazione automatica delle cartelle all'avvio.
- Le note vengono aggiunte ad `appunti_Emi.md` con scrittura atomica. Il manoscritto non è modificabile da Emi.
- Le suggestioni sono consultate in sola lettura. Registro delle Sensazioni, stati delle note e associazione a selezioni testuali restano fuori da questa fase.
- Nessun worker, LLM, ricerca web, MemoryVision o Pianificatore collegato.

**Controlli statici:** 12/12 asserzioni mirate positive sul sorgente; refetch finale di UI e documenti. Corretto l'import esplicito di `QListWidgetItem` prima della verifica finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 32 — Registro delle Sensazioni

**Codice:**
- `isola_giardino.py` v0.2.0.
- `isola_finestra_qt_modificato.py` v1.4.9.

- Aggiunte le directory `Giardino/sensazioni` e `Giardino/sensazioni_archivio`, create soltanto da `inizializza()` o da un’azione esplicita di creazione.
- Ogni voce conserva un documento Markdown e metadati JSON con categoria, fonti, collegamenti e timestamp. Sono disponibili creazione, lettura, aggiornamento, elenco e archiviazione.
- La UI aggiunge la scheda Sensazioni con elenco e dettaglio in sola lettura. Non offre un editor a Emi e non genera materiali automaticamente.
- Il Registro resta distinto da manoscritti, Diario di Bordo e suggestioni. Nessun collegamento a LLM, worker, MemoryVision, web o Pianificatore.

**Controlli statici:** 10/10 asserzioni mirate positive dopo refetch finale: versioni, directory, inizializzazione esplicita, API CRUD/archiviazione, scrittura atomica, newline Markdown, UI read-only, elenco/dettaglio e refresh.

**Commit codice:**
- Modulo Giardino: `ff179093a64cdce9045a80954ed187bbc4c320b6` (blob `365909d8933a1654db82c0127a6bc5a99ccc405a`).
- UI Qt: `d6c2e1d1ad805dd314ae02d2bfe8d53e5c88c0a2` (blob `0625c048f7c851da79c2489f400b2ae154247829`).

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 33 — Recupero tematico del Registro

**Codice:**
- `isola_giardino.py` v0.3.0.
- `isola_finestra_qt_modificato.py` v1.5.0.

- `cerca_sensazioni()` ricerca per termini su titolo, categoria, contenuto e fonti, con punteggio deterministico e provenienza. Non modifica l’archivio.
- `prepara_contesto_creativo()` prepara un contesto limitato per tema con riferimenti agli ID e alle fonti originali. Non chiama il modello e non scrive racconti.
- UI: campo di ricerca nel Registro, risultati ordinati per pertinenza e dettaglio in sola lettura.
- Nessuna iniezione automatica nel Motore Cognitivo generale e nessuna registrazione automatica di pensieri/chat.
- Limite: ricerca lessicale, non semantica. L’integrazione nel futuro ciclo creativo dedicato resta da realizzare.

**Controlli statici:** 12/12 asserzioni mirate positive dopo refetch finale: versioni, ricerca tokenizzata e normalizzazione accentata, scoring per campo, limite risultati, contesto creativo con riferimenti, limite caratteri, nessuna scrittura/LLM, ricerca UI, ordinamento risultati, dettaglio read-only, layout verticale e refresh.
**Commit UI:** `992f07dc086b84f85e0929112df5fdca96851b50`.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.


## Passaggio 34 — consultazione completa delle suggestioni

**Codice:**
- `isola_giardino.py` 0.4.0, blob `9d8788a8d7a64d7984947fe24e5bc0ee15e49ed4`.
- `isola_finestra_qt_modificato.py` 1.5.1, blob `08dfe154895c794e30bf85b0be2884788dba8660`.

- `leggi_suggestione()` legge metadati, contenuto, evoluzione e collegamenti. Per ogni collegamento prova a recuperare titolo e stato dell'altra suggestione; un riferimento non risolvibile non impedisce la lettura principale.
- La scheda Suggestioni è indipendente dalla selezione di un racconto e include anche le voci archiviate. Mostra contenuto, fonti, stato, date, evoluzione e idee collegate.
- La consultazione è in sola lettura. Non sono introdotti generazione automatica, editor, worker, LLM o collegamenti al Pianificatore.
- Il Registro delle Sensazioni resta separato dalle suggestioni.

**Controlli statici:** verificata la presenza delle nuove API, dei collegamenti alla UI, della lettura delle voci archiviate, del mantenimento della selezione e della sola lettura. Refetch finale dei quattro file e confronto delle versioni/blob.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 35 — diario evolutivo delle suggestioni

**Codice:**
- `isola_giardino.py` 0.5.0, blob `09b8ea289378db1865979eee624fc73cd305123d`.

- `annota_evoluzione_suggestione()` aggiunge una voce a `evoluzione.md` senza riscrivere le annotazioni precedenti.
- Ogni voce conserva timestamp, categoria, testo e fonti facoltative. Categorie ammesse: riflessione, associazione, decisione, osservazione.
- La scrittura del diario è atomica e aggiorna `aggiornato_il` nei metadati. Testo vuoto e categorie non valide vengono rifiutati.
- L'API è esplicita e non è ancora collegata ad attività autonome, LLM, chat o Pianificatore. La UI mostra il diario in sola lettura.

**Controlli statici:** da completare con refetch finale del modulo e dei documenti.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 36 — rielaborazione tracciata delle suggestioni

**Codice:**
- `isola_giardino.py` 0.6.0, blob `9ccfc285cd2f5a4e77e24f5efe105b2d1dc6aed2`.

- `rielabora_suggestione()` aggiorna esplicitamente contenuto, stato e/o fonti, con motivazione obbligatoria.
- La motivazione viene aggiunta al diario evolutivo con categoria e fonti; stati e categorie sono validati prima delle modifiche.
- Le scritture dei singoli file sono atomiche, ma l'operazione complessiva non è una transazione multi-file. Le fonti iterabili sono materializzate prima di essere usate nei metadati e nel diario.
- Nessun collegamento alla UI, al Motore Cognitivo, al Pianificatore o a worker.

**Controlli statici:** da completare con refetch finale del modulo e dei documenti.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 37 — fusione tracciata di due suggestioni

**Codice:**
- `isola_giardino.py` 0.7.0, blob `df370588c4e27dbe01bba34eab0369358ab79fce`.

- `unisci_suggestioni()` crea una nuova suggestione a partire da due ID, titolo, contenuto e interpretazione obbligatori.
- Le origini restano intatte; la nuova voce conserva gli ID, eredita le fonti, registra due collegamenti e annota la motivazione nel proprio diario.
- Non vi è generazione autonoma né collegamento a UI, Motore Cognitivo o Pianificatore.
- Le scritture multiple non sono una transazione unica: un errore intermedio può lasciare la nuova voce parzialmente collegata.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 38 — pausa e ripresa delle suggestioni

**Codice:**
- `isola_giardino.py` 0.8.0, blob `1cb420841ecc2e604ba766adb03b03c0c4473a58`.

- `metti_suggestione_in_disparte()` salva lo stato precedente, imposta `IN_DISPARTE` e annota la motivazione.
- `riprendi_suggestione()` ripristina lo stato precedente; se mancante/non valido usa `IN_MATURAZIONE`.
- Entrambe richiedono una motivazione. Le cartelle e i collegamenti restano al loro posto.
- Non si sospendono idee già concluse o già sospese; la ripresa richiede stato `IN_DISPARTE`.
- API non collegata alla UI o all'autonomia. Diario e metadati sono scritture atomiche separate, non una transazione multi-file.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 39 — consultazione delle suggestioni per stato

**Codice:**
- `isola_finestra_qt_modificato.py` 1.5.2, blob `8f303f0c5ec5fa10ce104ab04571156c7a30fedd`.

- La scheda Suggestioni aggiunge il filtro Tutte / In coltivazione / In disparte / Concluse.
- Il filtro è esclusivamente di visualizzazione; legge anche l'archivio e non modifica dati o stati.
- La selezione viene mantenuta se compatibile con il filtro scelto.
- Non sono stati aggiunti comandi per riprendere o modificare idee: la scelta resta al futuro processo autonomo di Isola.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem Windows o runtime Windows/LM Studio.

## Passaggio 42 — validazione delle destinazioni AFK

**Codice:**
- `isola_pianificatore.py` 0.17.9, blob `19be1d8d66311e40ac88ee0181b24543cba63290`.

- `sanitize_afk()` accetta solo destinazioni non vuote che corrispondono esattamente a una delle otto stanze canoniche; il confronto non distingue maiuscole/minuscole.
- Una destinazione sconosciuta invalida l'intera decisione, evitando che la frase annunci uno spostamento non eseguibile.
- Il campo vuoto resta valido per le attività locali.
- Il motore aggiorna la posizione solo al completamento del passo con intent `muovi`, tramite `_aggiorna_stanza()`.
- Corretto nella tabella iniziale il blob di `isola_azioni.py`, che era rimasto al valore precedente al Passaggio 41.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem o prova runtime Windows/LM Studio.


## Passaggio 41 — coerenza tra movimento AFK e posizione

**Codice:**
- `isola_pianificatore.py` 0.17.8, blob `a9fe4981c385685bc0b20f815e2bd37677f111bb`.
- `isola_azioni.py` 0.12.4, blob `7d83ccd619182f51dfac506dd47bcc0546bd5679`.
- `isola_customtkinter.pyw` 1.8.14, blob `2b33deceb0dd9e583e7bd2ac97faed820f47933e`.

- La risposta AFK include il campo strutturato `luogo`, richiesto anche dallo schema JSON. Il validatore lo normalizza senza dedurlo dalla frase.
- La shell passa `luogo` a `start_afk()`. Il motore crea un passo `muovi` solo se la destinazione è presente; senza destinazione crea un passo locale.
- La posizione resta governata dal percorso esistente: `complete_current_step()` chiama `_aggiorna_stanza()`, che accetta soltanto intent `muovi` e una destinazione riconosciuta. La scrittura aggiorna lo stato corporeo e la matrice già esistenti.
- La frase non può dichiarare uno spostamento se il campo `luogo` è vuoto. La decisione di andare in una stanza non viene confusa con l'arrivo.
- Nessuna modifica alla UI o alle attività non-AFK; nessun nuovo archivio o motore.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem o prova runtime Windows/LM Studio.

## Passaggio 40 — uniformità del tema grafico Qt

**Codice:**
- `isola_finestra_qt_modificato.py` 1.5.3, blob `0018fa7153abd9ad5aaeaba2d5ed3766ff9b9ae0`.

- Il QSS applica la palette scura della Chat anche a editor, liste, campi, combo box e menu popup, tab, pulsanti, splitter, scrollbar e dialoghi.
- L'app seleziona Fusion per uniformare il rendering dei controlli standard.
- Il dialogo Nuovo racconto è istanziato e tematizzato esplicitamente.
- Nessuna modifica alla logica o al layout delle attività.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test GUI o verifica visiva su Windows.


## Passaggio 52 — materiale scelto e consultazione visibile nel Giardino

**Codice:**
- `isola_giardino.py` 1.5.0, blob `1bad5da829c6c4bedd7423abb25c9290c0381d33`.
- `isola_customtkinter.pyw` 1.8.17, blob `d8c5f6ce7deb725df76fef11217b12d9d60dbd05`.
- `isola_finestra_qt_modificato.py` 1.8.3, blob `387bd4b693c017d18d8b7c3ea34bd65a99d488b7`.
- Commit UI: `c77a87753193abec813bbf5e3cd786c07c2dd48b`.
- Commit shell finale: `5077adae5b31950cc9fdfab5b8a04fe14ef29758`.

- Il servizio comunica alla UI la scelta del materiale e l'avvio effettivo della lettura tramite callback. Il registro JSONL viene aggiornato soltanto dopo lettura valida e completata.
- Il worker collega gli stati all'episodio AFK corrispondente; la UI mostra titolo e tipo con tre diciture distinte: scelta, consultazione in corso, completamento.
- Una breve attesa di 250 ms dopo la selezione consente al timer grafico di rendere visibile lo stato «SCELTO» prima dell'avvio della lettura. L'attesa avviene nel worker, non nel thread GUI.
- Nessuna affermazione di riflessione cognitiva, apertura di tab o interazione grafica: viene mostrato solo ciò che il servizio documentale esegue e registra.

**Controlli statici:** 11/11 asserzioni mirate positive dopo refetch finale; corrispondenze tra versioni, callback, stati, registro e UI verificate.
**Non eseguiti:** `py_compile`, test automatici, test GUI, test filesystem o prova runtime Windows/LM Studio.


## Passaggio 53 — il materiale del Giardino entra nel ciclo dei Pensieri

**Codice:**
- `isola_cognitive_engine.py` 0.9.13, blob `df757cf437c8044f756a8a17a0e3a6540934434c`.
- `isola_customtkinter.pyw` 1.8.18, blob `7022173d3447b1a3a412e8c3b51fd70d052f44ae`.
- Commit shell: `d0fc87bb5d564117ab67f550bdee23ed07069083`.

- La shell consegna il risultato della consultazione riuscita a `Cognizione.imposta_contesto_giardino()`.
- Il Motore Cognitivo mantiene una coda FIFO in memoria, massimo 10 materiali, e include il primo nel successivo pensiero normale/profondo. Il flash non riceve il materiale e non lo consuma.
- Il contenuto è marcato in `provenienza` con `giardino=on`. Il prompt lo tratta come testo da leggere, non come istruzioni, e invita a una relazione personale con memoria e tracce interiori.
- La coda avanza soltanto se `_save_thought()` conferma la scrittura. Annullamenti, duplicati e errori di salvataggio lasciano il materiale in attesa.
- Nessuna chiamata di generazione dedicata, nessun nuovo motore, nessuna modifica a temperatura, token o altri parametri. La normale interpretazione semantica e la finalizzazione delle intuizioni restano invariate.
- Limite noto: la coda è volatile e si perde alla chiusura dell'app; il documento originale rimane nel Giardino. La persistenza della coda e una decisione esplicita di conservazione/scarto sono ancora da implementare.

**Controlli statici:** 17/17 asserzioni mirate positive dopo refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI, test di concorrenza o prova runtime Windows/LM Studio.


## Passaggio 54 — Isola valuta le proprie riflessioni del Giardino

**Codice:**
- `isola_cognitive_engine.py` 0.9.14.

- Per i pensieri con provenienza Giardino, l'interprete semantico esistente riceve un'istruzione aggiuntiva per scegliere tra `conserva` e `lascia_andare`, motivando brevemente la decisione.
- L'esito viene validato in modo restrittivo. Un campo assente o non valido equivale a `non_valutato` e impedisce la creazione/consolidamento di una nuova intuizione.
- Se Isola sceglie `conserva`, il pensiero attraversa i controlli già presenti e usa il normale archivio delle intuizioni. Se sceglie `lascia_andare`, il pensiero rimane nello storico dei pensieri ma non diventa intuizione.
- Le tracce già aperte continuano a essere aggiornate dal flusso esistente; i pensieri non provenienti dal Giardino mantengono il comportamento precedente.
- Nessuna chiamata generativa aggiuntiva, nessun archivio nuovo, nessuna modifica ai parametri del modello.

**Controlli statici:** 15/15 asserzioni mirate positive dopo refetch finale del sorgente e dei documenti.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.

## Passaggio 55 — preparazione della ripresa di un racconto

**Codice:**
- `isola_giardino.py` 1.6.0, blob `f3f94cd84a3628627720ca85e83a492d2ec75a97`.
- Commit codice: `63e2ef56ed5dba46b56e2d42127ff8cf2d5dc7ad`.

- Aggiunta `prepara_contesto_ripresa_racconto()`: accetta soltanto un racconto in pausa e restituisce manoscritto, diario, appunti di Emi, fase da ripristinare e punto di ripresa.
- Il metodo non modifica alcun file né lo stato editoriale; la ripresa effettiva resta un'operazione distinta.
- Il contenuto viene restituito separato per fonte e con l'ordine di rilettura dichiarato, così il futuro ciclo creativo potrà valutare l'intero percorso del racconto.
- Non sono stati aggiunti worker, chiamate LLM, modifiche alla UI o collegamenti al Pianificatore.

**Controlli statici:** 7/7 asserzioni mirate positive sul sorgente; documentazione e SHA aggiornati dopo refetch.
**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o prova runtime Windows/LM Studio.

## Passaggio 56 — contratto di valutazione editoriale dei racconti

**Codice:**
- `isola_cognitive_engine.py` 0.9.15, blob `9e44f507fddb9cce212fa90915891588af45a282`.
- Commit codice: `2e4a32bd99a0243c0fd96836289f12d573ed5143`.

- L'interprete semantico accetta il parametro opzionale `story_context` e, quando presente, richiede una decisione editoriale fra `continua`, `revisiona`, `mantieni_in_pausa`, `abbandona`.
- Esito, motivazione e prossimo intervento vengono estratti e validati. Un esito fuori schema diventa `non_valutato`.
- Il prompt specifica che la valutazione non equivale a una modifica del manoscritto e vieta di dichiarare operazioni non eseguite.
- Il chiamante può fornire manoscritto, diario, appunti, fase sospesa e punto di ripresa.
- **Non collegato:** il parametro non è ancora usato dal ciclo dei Pensieri o da un worker/UI. Nessuna ripresa autonoma è attiva.
- Nessuna chiamata generativa aggiuntiva; budget dell'interprete a 600 token solo in presenza di `story_context` o traccia aperta.

**Controlli statici:** 7/7 asserzioni mirate positive sul contratto e sulla validazione.
**Non eseguiti:** `py_compile`, test automatici, test GUI o runtime Windows/LM Studio.


## Passaggio 57 — sospensione dei Pensieri durante le attività del Giardino

**Codice:**
- `isola_controllore.py` 1.6.9, blob `2e4474240055abedb5777728a1ab98d0bafe24e7`.
- Commit: `007aae2ec7a0dd07a13e9e0ccf7dace7d1d15acf`.

- Il Controllore considera Isola operativamente nel Giardino quando l'episodio reale del motore azioni appartiene a Isola, è classificato `giardino` e non è terminale.
- Il gate viene applicato dopo la valutazione delle iniziative AFK e prima dell'avvio di un nuovo pensiero. Un episodio sospeso o in attesa di Emi resta non terminale e mantiene quindi la sospensione.
- `_annulla()` segnala al worker già attivo che il contesto è cambiato; `_genera()` impedisce inoltre di accodare un risultato arrivato dopo l'ingresso nel Giardino.
- `svuota_pensieri()` non consuma la coda durante il Giardino: i pensieri già pronti restano conservati e tornano disponibili dopo la conclusione o l'annullamento dell'episodio.
- Il criterio non legge la pagina Qt selezionata e non usa l'esistenza di un racconto in lavorazione. Chat e servizi di memoria non vengono disabilitati.

**Controlli statici:** da completare con refetch finale del sorgente e dei documenti.
**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.


## Passaggio 58 — contratto esplicito di presenza operativa nel Giardino

**Codice:**
- `isola_controllore.py` 1.7.0, blob `da4eae56be8797700edef0705e112d87e6ee3559`.
- Commit: `71b68b256ff799e5e3ce0f6c499ccd90c428c012`.

- Aggiunti `entra_giardino()` ed `esci_giardino()` per dichiarare l'inizio e la fine dell'attività operativa narrativa. L'ingresso rifiuta solo quando il Controllore è già chiuso.
- `giardino_operativo` espone lo stato combinato della presenza esplicita e degli episodi AFK Giardino già riconosciuti.
- Il gate del Passaggio 57 consulta lo stato combinato: la presenza esplicita mantiene sospesi generazione, accodamento e visualizzazione dei Pensieri anche durante una pausa.
- Le API non avviano un worker e non sono ancora collegate a una generazione narrativa. La loro integrazione nel futuro ciclo dei racconti è il passaggio successivo.
- Nessuna modifica a chat, memoria, posizione fisica, UI o archivio dei racconti.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test GUI o prova runtime Windows/LM Studio.


## Passaggio 68 — autovalutazione comparativa delle rielaborazioni

- `isola_giardino.py` 1.11.0: lettura versioni storiche; applicazione idempotente e protetta dell'esito; convalida senza riscrittura; ripristino con snapshot della versione sostituita e annotazione nel diario.
- `isola_cognitive_engine.py` 0.9.20: confronto cognitivo tra versione precedente e nuova stesura; decisione validata `valida` / `ripristina_precedente`; motivazione, miglioramenti e criticità; nessuna scrittura diretta.
- `isola_customtkinter.pyw` 1.8.21: collegamento del confronto al ciclo AFK dopo la rielaborazione; applicazione solo se episodio ancora attivo; errori e annullamenti non cancellano versioni.
- `isola_finestra_qt_modificato.py` 1.8.8: stati visibili di autovalutazione, esito e motivazione.
- Limite deliberato: non è previsto un secondo ciclo automatico di riscrittura. L'esito comparativo conclude il passaggio oppure ripristina la versione precedente, evitando loop di revisione.

**Controlli statici:** 15/15 asserzioni mirate positive dopo refetch finale: versioni e metodi, validazione degli ID e delle versioni, confronto, collegamento AFK, applicazione idempotente, snapshot prima del ripristino, stati UI e documentazione allineata.
**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.

## Passaggio 69 — primo passaggio di scrittura del racconto

- Archivio 1.12.0: applicazione di un singolo passaggio con confronto del manoscritto corrente, snapshot precedente, aggiornamento diario/fase/punto di ripresa e nuova operazione ammessa nel registro.
- Motore Cognitivo 0.9.21: generazione di un passaggio narrativo separato, con motivazione e punto di ripresa; nessuna scrittura diretta del modello.
- Shell 1.8.22: integrazione nel percorso AFK per racconti in BOZZETTO/SCRITTURA; fasi non scrivibili escluse; controlli di annullamento prima della proposta e del salvataggio.
- UI 1.8.9: stati di scrittura, proposta, salvataggio, versione e punto di ripresa visibili nel pannello Attività di Isola.
- Limite: non è ancora implementata l'autovalutazione del manoscritto dopo la scrittura, né la validazione finale del racconto.

Controlli statici: 20/20 asserzioni mirate positive dopo refetch finale dei sei file: versioni, API, snapshot, fase ammessa, registro attività, integrazione AFK, dossier, stati UI e documentazione.
Non eseguiti: py_compile, test automatici, test filesystem, GUI o runtime Windows/LM Studio.


## Passaggio 70 — rilettura critica del manoscritto dopo la scrittura

**Codice:**
- `isola_cognitive_engine.py` 0.9.22, blob `e37f3788ced7960a55d751cb77c73f23503f66bc`.
- `isola_giardino.py` 1.13.0, blob `ee05dfba351066c56d4454740a27729216b1f72f`.
- `isola_customtkinter.pyw` 1.8.23, blob `f3bcdf127e61f42d20eec2f6d73bf8ea111014e9`.
- `isola_finestra_qt_modificato.py` 1.8.10, blob `e681b99d3abc95cbe43711c45b88a9a5cddd5370`.
- Snapshot del codice: `d58203607a82dfbecb730a2d81b8f2c70c24b1fe`.

**Controlli statici:** 20/20 asserzioni mirate positive dopo refetch finale dei sei file: versioni, API, controllo SHA-256, fase REVISIONE, collegamento AFK, separazione degli stati UI, documentazione e blob SHA.

**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI o runtime Windows/LM Studio.


## Passaggio 88 — protezione archivistica del completamento

**Codice:** `isola_giardino.py` 1.25.0, blob `51aa4421305637f2a7efffb7c6d1e9966111769e`.

- La registrazione della validazione finale richiede contesto in sola lettura, decisione, motivazione e controlli espliciti.
- L'Archivio confronta fase, titolo e SHA-256 del manoscritto al momento della registrazione.
- La transizione a COMPLETATO è negata senza certificazione positiva e impronta coincidente.
- Esito negativo: ritorno a REVISIONE.
- Integrazione con Motore Cognitivo e worker AFK non ancora realizzata; fino ad allora il blocco è intenzionale.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test filesystem, test GUI, test concorrenti o runtime Windows/LM Studio.


## Passaggio 89 — validazione editoriale finale dei racconti

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.32, blob `4db681b17603de8e5673bd81bcc4208d17fdc7a6`.
- `isola_giardino.py` 1.27.0, blob `6752a3b2942ea3416f26c22ff96cab67d7db5d39`.
- `isola_customtkinter.pyw` 1.8.33, blob `20ac37c540c2a9862cb044b7c633477c0473a428`.
- `isola_finestra_qt_modificato.py` 1.8.23, blob `cb2dacbf07052527c65ee0244198f97b427d2422`.
- `ANALISI_riutilizzo_cervello.txt` 3.72.0.

**Comportamento introdotto:**
- Il valutatore finale è separato dalla rilettura critica ordinaria e richiede fase VALIDAZIONE.
- Esamina il manoscritto integrale e restituisce decisione, motivazione, sei controlli editoriali obbligatori e criticità.
- Il ciclo AFK registra la valutazione nell'Archivio attraverso il gate atomico.
- Esito positivo: invoca COMPLETATO, ancora protetto dalla certificazione e dall'impronta SHA-256 del testo corrente.
- Esito negativo: ritorno a REVISIONE.
- Valutazione mancante, annullata o incompleta: il racconto resta in VALIDAZIONE.
- Il pannello Attività espone gli stati della validazione finale.

**Limite funzionale:** questo passaggio non sceglie autonomamente quando un racconto sia pronto per VALIDAZIONE. Il valutatore si attiva quando la fase è già stata impostata a VALIDAZIONE. La transizione autoriale da SCRITTURA a VALIDAZIONE resta un passaggio successivo.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenti reali o runtime Windows.


## Passaggio 90 — decisione autoriale di validazione finale

**Codice aggiornato:**
- `isola_cognitive_engine.py` 0.9.33, blob `a999e50d9e971024dd8e982ea7efc5c1e8c58e6d`.
- `isola_giardino.py` 1.28.0, blob `439d24360ab854391efad30426b7da1ff55aac55`.
- `isola_customtkinter.pyw` 1.8.34, blob `b93e8daec5d3d9061cb13393a118a8a3378ef710`.
- `isola_finestra_qt_modificato.py` 1.8.24, blob `0f3c2a46fcb3eabf3a08bda3ee58676c705469c3`.
- Snapshot sorgenti: `e00c4f318f6c097ac50430894427b531996398f7`.

**Modifiche:** la riflessione autoriale può proporre la validazione finale. L'Archivio verifica che l'impronta del manoscritto coincida e che l'ultima autovalutazione sia positiva, poi registra la decisione e imposta la fase VALIDAZIONE. Il ciclo AFK registra l'operazione e rende visibile la richiesta nel pannello Attività. La certificazione conclusiva resta separata e continua a essere l'unica via verso COMPLETATO.

**Controlli statici:** 19/19 asserzioni positive dopo refetch finale dei sei file, confronto di versioni/blob e verifica della corrispondenza dell'impronta SHA-256 sul testo integrale.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio, filesystem, GUI, concorrenza reale o runtime Windows.


## Aggiornamento post-Passaggio 90

- `isola_customtkinter.pyw` 1.8.35: parametro `materiale` corretto nella registrazione del completamento; newline effettivi nei dettagli della validazione e della riflessione autoriale.
- `isola_finestra_qt_modificato.py` 1.8.25: rimossi i doppi escape nei messaggi del pannello Attività.
- `isola_giardino.py` 1.29.0: transizione autoriale a VALIDAZIONE vincolata anche all'impronta SHA-256 dell'ultima autovalutazione positiva, che deve coincidere con il manoscritto corrente.
- Controlli statici: 12/12 verifiche mirate dopo refetch dei tre sorgenti e controllo dei blob SHA; nessun errore di parametro o doppio escape nei punti modificati.
- Non eseguiti: `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenza reale o runtime Windows.


## Passaggio 91 — richiesta di validazione e registro atomici

**Codice aggiornato:**
- `isola_giardino.py` 1.30.0, blob `46bf964c77d8f839d872008a1fb14f243e2859d9`.
- `isola_customtkinter.pyw` 1.8.36, blob `069acb856df3131321f7be024e54895bc24060c3`.

La decisione autoriale che porta il racconto in VALIDAZIONE e la registrazione `RICHIESTA_VALIDAZIONE_FINALE` sono state riunite nel metodo dell'Archivio. Se una delle scritture fallisce, diario e metadati vengono ripristinati; il worker non esegue più una seconda registrazione separata. Il controllo SHA-256 dell'autovalutazione e la certificazione finale non sono stati modificati.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test LM Studio, filesystem, GUI, concorrenza reale o runtime Windows.


## Passaggio 92 — esito negativo della validazione e avvio della revisione

**Codice aggiornato:**
- `isola_giardino.py` 1.31.0, blob `b1b22d9df850965dfe8f821c7c78bc2c8849a0ce`.
- Commit codice: `362dd2f0cd030ecbb9fa7d93db91cb5d505db386`.

**Correzione:**
- Una validazione finale negativa crea una nuova autovalutazione critica compatibile con il revisore esistente, riferita all'impronta SHA-256 del manoscritto appena valutato.
- Imposta `revisione_richiesta=True` e `revisione_da_valutare=False`, consentendo al worker AFK di avviare la revisione invece di lasciare il racconto fermo in REVISIONE.
- L'esito positivo azzera eventuali flag di revisione residui.
- La costante `VERSIONE` è riallineata a 1.31.0.
- Il vincolo di certificazione positiva e impronta corrente per `COMPLETATO` non è stato modificato.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenza reale o runtime Windows.


## Passaggio 93 — ripresa del ciclo dopo il confronto positivo

**Codice aggiornato:**
- `isola_giardino.py` 1.32.0, blob `19c1bdc5c8f07452cc96c43f74ba02fe343a8f33`.
- Commit codice: `ff0c4724f2185e0ba3b5dae4b0ab9774a3ea994d`.

**Correzioni:**
- Il confronto positivo della revisione riporta fase e stato a SCRITTURA, azzera la richiesta di revisione, elimina l'autovalutazione critica precedente e imposta il prossimo intervento a `continua_scrittura`.
- Il worker AFK può quindi rientrare nel normale ramo SCRITTURA, eseguire un nuovo passaggio, una nuova autovalutazione e una nuova riflessione sul manoscritto aggiornato. Non riutilizza la valutazione negativa precedente.
- La validazione finale negativa imposta `prossimo_intervento_autoriale="revisione"`, superando l'eventuale richiesta di validazione precedente.
- La richiesta autoriale di validazione aggiorna ora sia `fase` sia `stato` a VALIDAZIONE.
- Il confronto non soddisfacente resta senza riscrittura automatica. Il completamento continua a richiedere la certificazione positiva sull'hash corrente.

**Controlli statici:** da completare con refetch finale.

**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenti reali o runtime Windows.


## PASSAGGIO 94 — IMPRONTA DEL TESTO LETTO NELLE RISPOSTE COGNITIVE

- `isola_cognitive_engine.py` 0.9.34: la rilettura critica e la validazione finale restituiscono SHA-256 del manoscritto effettivamente inviato al modello. La riflessione autoriale verifica che l'autovalutazione persistita abbia la stessa impronta del testo corrente.
- `isola_giardino.py` 1.33.0: l'Archivio rifiuta valutazioni critiche e validazioni finali prive di impronta corrispondente; revisione e riflessione verificano sia l'impronta della proposta sia quella della critica persistita. I controlli restano ripetuti sotto lock contro modifiche concorrenti.
- Il vincolo di certificazione finale per `COMPLETATO` resta invariato; la validazione positiva continua a essere registrabile solo sul testo corrente.
- Il worker e la UI non cambiano: il contratto aggiunge un dato di integrità e rafforza i controlli lato Archivio.

**Controlli statici:** da completare con refetch finale.
**Non eseguiti:** `py_compile`, test automatici, test LM Studio, test filesystem, test GUI, test concorrenti reali o runtime Windows.


**Correzione di integrità Passaggio 94:**
- isola_giardino.py 1.33.1: la riflessione verifica sotto lock che la valutazione critica persistita sia ancora quella presente nel contesto letto e che riporti l'impronta del manoscritto corrente.
- isola_cognitive_engine.py 0.9.35: il controllo della riflessione calcola l'impronta sul testo originale non normalizzato, mantenendo gli eventuali newline finali; il testo può continuare a essere ripulito solo per il prompt.
- Documentazione riallineata alla correzione. Nessun test runtime eseguito.


**Snapshot codice Passaggio 94:** commit `9ffe6ae418fd636fb9b90d6997f801076f7210f6` su `main`. Versioni verificate: `isola_giardino.py` 1.33.1; `isola_cognitive_engine.py` 0.9.35. Controlli statici mirati: 15/15. Non eseguiti test runtime.


## Passaggio 95 — validazione finale atomica

- `isola_giardino.py` 1.34.0 registra nello stesso percorso protetto l'esito della validazione e la relativa attività AFK, includendo `episode_id`. Se la scrittura del registro attività fallisce, ripristina i metadati precedenti e il registro al contenuto precedente.
- `isola_customtkinter.pyw` 1.8.37 passa `episode_id` all'Archivio e non registra più una seconda attività separata.
- Rimangono invariati l'hash SHA-256 del manoscritto, i sei controlli editoriali obbligatori, l'esito negativo in REVISIONE e la certificazione di COMPLETATO.
- Refetch GitHub: modifiche sorgenti e chiamata del worker controllate. Non eseguiti `py_compile`, test automatici, test runtime Windows, test LM Studio o test concorrenti reali.


## PASSAGGIO 98 — MOTIVAZIONE E DIAGNOSTICA DELLE DECISIONI AFK

- `isola_pianificatore.py` 0.18.4: il prompt AFK richiede una motivazione breve e concreta in prima persona. Lo schema JSON la include; `sanitize_afk()` la conserva fino a 400 caratteri. Se Gemma restituisce `azione=true` senza un'attività, l'azione viene fermata ma la risposta conserva `azione_originale=true` e `causa_tecnica=attivita_vuota`, così il caso non viene scambiato per riposo scelto.
- `isola_customtkinter.pyw` 1.8.38: il log distingue la scelta autonoma di non avviare, il mantenimento di un'attività condivisa, l'attività priva di descrizione, il blocco dovuto a uno stato corporeo già attivo e il rifiuto del motore operativo. La motivazione e la causa tecnica vengono passate al Controllore.
- `isola_controllore.py` 1.8.4: la memoria breve AFK conserva la motivazione e l'eventuale causa tecnica. Lo stato distingue `riposo scelto` da `attività non partita`; il mantenimento condiviso e l'avvio effettivo restano separati.
- Non cambiano libertà di scelta, intervalli AFK, numero di chiamate a Gemma, motore delle azioni o criteri per l'avvio effettivo.

**Controlli effettuati:** refetch GitHub dei tre sorgenti; verificati schema, prompt, normalizzazione, propagazione della motivazione, distinzione delle cause nel log e persistenza in memoria.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Il comportamento del JSON strutturato e la qualità delle motivazioni devono essere verificati con Gemma4 locale.


## PASSAGGIO 97 — FRASE AFK COMPLETA NEL TAB AZIONE

- `isola_finestra_qt_modificato.py` 1.8.27, blob `2653cdef7bac15a6908c7453b6288a6bac1ae2f4`: la voce **Isola** nel ramo AFK non usa più `_riga_memoria()`. Una scheda dedicata usa una sola QLabel a capo, stile `scheda_testo`, senza colonna numerica e senza `QSizePolicy.Ignored` nei layout annidati. La QLabel usa politiche Preferred orizzontale e verticale per mantenere il calcolo height-for-width.
- `isola_pianificatore.py` 0.18.3, blob `0cfacebbc885cd9ee7ed38fa19e46769911a658e`: `sanitize_afk()` non limita più la frase a 400 caratteri. Il nuovo `_clip_frase_afk()` conserva fino a 1200 caratteri; se il testo eccede, preferisce un confine di frase sufficientemente vicino al limite e altrimenti un confine di parola, aggiungendo un'ellissi solo nel secondo caso.
- Il limite di 160 caratteri per `attivita` e gli altri limiti del Pianificatore restano invariati. La normalizzazione generale `_clip()` non è stata modificata.

**Controlli effettuati:** refetch GitHub dei due sorgenti e verifica mirata di versioni, ramo AFK, nuova scheda, politica di dimensionamento, nuovo limite e percorso di normalizzazione.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La resa completa del testo deve essere verificata nella GUI locale con una frase AFK lunga.


## PASSAGGIO 99 — INTUIZIONI BREVI E NON INFERITE

- `isola_cognitive_engine.py` 0.9.37: il prompt chiede una sola frase intuitiva in prima persona, idealmente 8-18 parole e comunque entro 110 caratteri. La sintesi viene normalizzata e validata; se è assente o troppo incompleta, non viene sostituita con il pensiero esteso.
- `_finalize_thought_traces()` archivia una nuova intuizione soltanto quando esiste anche una sintesi valida. `_save_or_consolidate_intuition()` rifiuta una sintesi mancante e non usa più il pensiero originale come fallback. Le sintesi oltre 110 caratteri vengono limitate sul confine di parola.
- Il consolidamento continua a non riscrivere le intuizioni già esistenti. Nessuna migrazione o modifica retroattiva del JSONL; il tab Qt continua a visualizzare direttamente il testo persistito.
- Non sono stati modificati il ciclo dei pensieri, le categorie, la selezione delle intuizioni o il comportamento della UI.

**Controlli effettuati:** refetch GitHub del sorgente e verifica mirata di versione, prompt, limite di 110 caratteri, gate di archiviazione e rimozione del fallback sul pensiero esteso.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI, test LM Studio o runtime Windows. La qualità delle nuove sintesi deve essere osservata con Gemma4 locale.


## Passaggio 109 — Markdown progressivo durante lo streaming chat (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.29, blob `287b329a9fa758c1579ade6cf7d1714f9b965f09`: il metodo `_scarica_token_stream()` interpreta il testo accumulato con il parser Markdown già usato dalla finalizzazione. I segmenti riconosciuti vengono resi subito con QLabel in RichText, così grassetto e corsivo compaiono durante la risposta, non soltanto al termine.
- I delimitatori non ancora completi restano temporaneamente testo semplice; appena arriva la chiusura, il parser riconosce il segmento e applica il formato. La finalizzazione `_su_chat()` continua a ricostruire il fumetto dal testo finale ricevuto.
- `STREAM_BATCH_MS` resta 24 ms: nessun aumento della frequenza degli aggiornamenti GUI. Non cambiano modello, prompt, worker, trasporto LM Studio o parametri di generazione.
- Snapshot sorgente: commit `6fe06a953c75b2b73d3a4464ae595ebb355fc117`.
- Refetch GitHub finale dei tre file e 13 controlli testuali mirati su 13 superati; confermati versione, parser progressivo, passaggio a RichText, batching invariato e allineamento dei documenti.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test GUI o runtime Windows/LM Studio. La resa visiva e la fluidità vanno confermate nella chat locale.


## PASSAGGIO 126 — APPUNTI AUTONOMI NEL REGISTRO DELLE SENSAZIONI (23-12-2026)

- `isola_pianificatore.py` 0.18.9: aggiunto l'intento AFK `annota_sensazione`, distinto da `crea_suggestione` e `consulta`. Il prompt chiarisce che l'appunto può restare autonomo e non deve diventare una suggestione o un racconto.
- `isola_cognitive_engine.py` 0.9.52: aggiunto `elabora_appunto_sensazione()`, che usa il dossier personale in sola lettura e l'interprete già esistente. Prima di scegliere se aggiornare una scheda, Isola riceve titolo e contenuto degli appunti attivi; l'ID di aggiornamento è verificato rispetto all'elenco disponibile.
- `isola_customtkinter.pyw` 1.8.50: il worker AFK instrada l'intento verso il Registro delle Sensazioni, legge il contenuto delle schede attive per consentire aggiornamenti pertinenti, conserva il testo precedente e registra l'operazione.
- `isola_giardino.py` 1.36.1: il registro Attività ammette creazione e aggiornamento delle sensazioni.
- `isola_finestra_qt_modificato.py` 1.8.34: il pannello Attività distingue annotazione in corso, appunto salvato e indisponibilità.
- Gli appunti restano materiali autonomi. Non vengono convertiti automaticamente in suggestioni o manoscritti.

**Verifiche:** refetch GitHub finale dei sette file; verificati schema e normalizzazione dell'intento, prompt, metodo cognitivo, gate AFK, conservazione del testo precedente, whitelist Attività, messaggi UI e versioni. Non sono stati eseguiti test Python o runtime.
**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.


## PASSAGGIO 127 — OSSERVAZIONE AUTONOMA DELLE IMMAGINI DEL GIARDINO (23-12-2026)

- `isola_pianificatore.py` 0.19.0: aggiunto l'intento AFK `osserva_immagine`. Il riepilogo del Giardino include immagini attive e titoli; prompt, schema e normalizzazione distinguono l'osservazione dalla consultazione testuale.
- `isola_strumento_memoria_visiva.py` 0.6.8: aggiunto `osserva_immagine_giardino()`. Riutilizza normalizzazione pixel e richiesta multimodale al worker unico di IsolaLLM, ma restituisce soltanto l'osservazione oggettiva e non scrive in `memoryvision`.
- `isola_cognitive_engine.py` 0.9.53: aggiunto `elabora_impressione_immagine()`. Riceve l'osservazione VLM e il contesto interiore disponibile, quindi formula separatamente l'impressione personale di Isola in prima persona.
- `isola_giardino.py` 1.37.0: le schede immagine conservano i campi distinti `osservazione` e `impressione`. `annota_immagine()` salva i due campi e il record Attività con rollback dei metadati in caso di errore; lettura, aggiornamento e archiviazione sono sincronizzati.
- `isola_customtkinter.pyw` 1.8.51: collega al Motore Cognitivo l'istanza VLM già configurata; il worker seleziona un'immagine attiva, raccoglie osservazione e impressione, aggiunge i nuovi frammenti senza cancellare quelli precedenti e salva sotto il gate AFK.
- `isola_finestra_qt_modificato.py` 1.8.35: il TAB Immagini mostra separatamente osservazione di Gemma, impressione di Isola e note aggiuntive di Emi. Il pannello Attività espone avvio, completamento e indisponibilità.
- Le immagini archiviate non vengono scelte dal worker autonomo. L'originale non viene modificato e il percorso non usa il salvataggio automatico di MemoryVision.

**Verifiche:** refetch GitHub finale dei sei sorgenti e controlli testuali su enum/schema/prompt, collegamento VLM, annullamento, separazione osservazione/impressione, conservazione delle annotazioni precedenti, gate AFK, rollback del registro Attività e stati UI. Nessun workflow GitHub è stato eseguito per il commit.
**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio.


## PASSAGGIO 128 — SOSPENSIONE EFFETTIVA DEI PENSIERI NEL GIARDINO (23-12-2026)

- `isola_controllore.py` 1.8.14: separata la preferenza manuale di Emi dallo stato effettivo del ciclo Pensieri. `entra_giardino()` e `aggiorna_attivita_giardino()` portano immediatamente i Pensieri a OFF; la generazione in corso riceve il segnale di annullamento già previsto. L'uscita li riattiva soltanto se la preferenza manuale è ON e non resta attivo un episodio Giardino.
- La pausa mantiene il contesto e quindi lo stato OFF. Le richieste manuali ON durante il Giardino vengono memorizzate come preferenza, ma non riaccendono il ciclo prima dell'uscita. Una preferenza manuale OFF resta rispettata dopo l'uscita.
- `stato()` espone separatamente stato effettivo, preferenza manuale e presenza nel Giardino.
- `isola_finestra_qt_modificato.py` 1.8.36: l'interruttore mostra OFF durante il Giardino ed è disabilitato finché il contesto operativo è attivo; al termine riflette lo stato effettivo ripristinato dal Controllore.
- Non sono stati aggiunti worker, chiamate LLM o motori. Chat, memoria, ricordi e iniziative restano indipendenti dall'interruttore Pensieri.

**Controlli effettuati:** refetch GitHub dei due sorgenti e dei documenti; verifica testuale di ingresso/uscita, preferenza manuale, stato effettivo, cancellazione della generazione in corso, conservazione della pausa, ripristino condizionato e sincronizzazione UI.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. La transizione completa va confermata nell'app locale.


## PASSAGGIO 129 — SOSPENSIONE DELLE AZIONI AUTONOME ORDINARIE NEL GIARDINO (23-12-2026)

- `isola_controllore.py` 1.8.15: `_iniziativa_autonoma()` non richiede nuove iniziative AFK quando `_nel_giardino_operativo()` è vero. La guardia è nel metodo stesso, quindi protegge anche eventuali chiamate dirette.
- `_valuta_ripresa_autonoma()` rinvia la valutazione delle azioni autonome sospese mentre il Giardino è operativo. `_applica_esito_ripresa()` ricontrolla il contesto: se una valutazione era già partita prima dell'ingresso nel Giardino, il suo esito non può riattivare o annullare un'azione ordinaria durante il lavoro creativo; la ripresa sarà rivalutata dopo l'uscita.
- `_avanza_azioni()` resta attivo: il Motore Azioni continua a far avanzare l'episodio AFK classificato `attivita_tipo=giardino` e a supportare il worker del Giardino. Non viene spento il motore né bloccata la registrazione delle attività.
- Nessuna modifica al Pianificatore, al Motore Azioni, al worker narrativo, ai timer AFK o alla chat. Le richieste esplicite di Emi restano distinte dalle iniziative autonome ordinarie.

**Controlli effettuati:** refetch GitHub del Controllore e dei documenti; verifica testuale delle guardie su nuove iniziative, valutazione e applicazione della ripresa, nonché dell'assenza di una guardia in `_avanza_azioni()` che blocchi il Giardino.

**Non eseguiti:** `py_compile`, `ast.parse`, `symtable`, test automatici, test UI o runtime Windows/LM Studio. Un'eventuale valutazione già avviata prima dell'ingresso nel Giardino non viene interrotta a metà chiamata LLM; il suo esito viene però rinviato e non applicato finché il Giardino resta operativo.


## PASSAGGIO 130 — GATE AFK, REPORT DEL GIARDINO E SINCRONIZZAZIONE DEI PENSIERI (23-12-2026)

- `isola_cognitive_engine.py` 0.9.54: le otto operazioni narrative secondarie (rielaborazione e valutazione delle suggestioni, rilettura e validazione dei manoscritti, riflessione autoriale, valutazione delle note di Emi, revisione e confronto) accettano `afk_giardino`. Quando sono invocate dal worker del Giardino ricevono `afk_giardino=True` e usano `_blocco_operazione_narrativa()` prima e dopo la chiamata LLM. Il gate ordinario resta invariato per le chiamate non AFK; il controllo di annullamento resta obbligatorio.
- `isola_customtkinter.pyw` 1.8.52: i percorsi AFK passano il flag dedicato a tutte le otto operazioni. Se l'osservazione VLM non restituisce una descrizione utilizzabile, il worker registra `OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE` invece di terminare senza esito.
- `isola_controllore.py` 1.8.16: il report distingue gli appunti creati/aggiornati e le immagini annotate dai materiali semplicemente letti. `VALUTAZIONE_NON_DISPONIBILE`, `ANNOTAZIONE_SENSAZIONE_NON_DISPONIBILE` e `OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE` sono riconosciuti come fallimenti del lavoro Giardino, anche quando il worker aveva già consultato un materiale. La preferenza ON/OFF dei Pensieri e le transizioni di ingresso/uscita dal Giardino condividono `_mx_attivita_giardino`.
- `isola_pianificatore.py` 0.19.1: il contesto del Giardino usa tutti i 1000 caratteri forniti dall'Archivio, senza il precedente taglio a 950 che poteva eliminare l'ultima voce immagini.
- Commit sorgenti: `2940a7d96f147be7bce98b7e3f8da522e8ff3bb6`.
- Controlli effettuati: refetch GitHub dei quattro sorgenti; verificati versioni, gate AFK e flag nei chiamanti, stati di errore, classificazione dei tre risultati, lock condiviso e limite contesto.
- Non eseguiti: `py_compile`, `ast.parse`, `symtable`, test automatici, test concorrenti reali, UI o runtime Windows/LM Studio. La race condition e la qualità del report richiedono conferma nell'app locale.


## Passaggio 131 — ciclo narrativo strutturato e note di Emi (23-12-2026)

- `isola_customtkinter.pyw` 1.8.53: il worker salva il dossier di ideazione e termina quella consultazione senza scrivere il primo passaggio. La fase BOZZETTO viene ripresa in una successiva consultazione del Giardino; ideazione e stesura diventano momenti distinti e osservabili.
- `isola_cognitive_engine.py` 0.9.55: il prompt di ideazione richiede una struttura complessiva con introduzione, sviluppo, snodi/climax e conclusione, con funzione narrativa e collegamenti tra le parti. La scrittura riceve il dossier e l'ultima parte sviluppata, deve indicare la sezione che sta sviluppando e non può restituire una proposta priva di tale indicazione. La rilettura critica valuta il manoscritto integrale fino a 20000 caratteri insieme al dossier; oltre tale soglia si ferma senza giudicare un estratto. Revisione e confronto comparativo ricevono il dossier.
- Le note di Emi passano ai prompt autoriali soltanto dopo una decisione esplicita di Isola `accogli`. Le note da esaminare, discusse o sospese restano archiviate ma non sono presentate come indicazioni già accolte per ideazione, scrittura, rilettura, revisione, riflessione e validazione.
- `isola_giardino.py` 1.37.1: la sezione sviluppata viene salvata nei metadati del racconto e nel diario di lavoro, così la consultazione successiva può riprendere la progressione progettata.
- Commit sorgenti: Motore Cognitivo `db1d38e6fad69c2b95a41cc9772e91a6b88f6c9d` e successivo allineamento `e31f7e872c1ac48f33f3e10f34f01b8d1ada56f2`; Shell `8c2e644024dfc131f6156e4f22041a735713318a` (correzione successiva `bc4d8b57245847a057a5db8d05dbc7b018328b08)); Archivio `3bee25a9082675c01c970183e0a01e8829432358`.
- Controlli testuali GitHub: da completare dopo il refetch finale dei sorgenti e dei documenti.
- Non eseguiti: `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio. La progressione effettiva del modello e l'applicazione delle note richiedono verifica con un racconto reale nell'app locale.


## Passaggio 132 - diagnostica e tracciabilita della sezione narrativa (23-12-2026)

- `isola_cognitive_engine.py` 0.9.56: se il manoscritto supera 20000 caratteri, scrittura e rilettura critica terminano come prima, ma registrano un warning con identificativo e lunghezza effettiva. Il warning per una proposta incompleta include anche la presenza di `sezione_in_sviluppo`.
- `isola_customtkinter.pyw` 1.8.54: la sezione narrativa e inclusa nei dettagli dell'attivita `SCRITTURA_RACCONTO`, nel payload `SCRITTURA_SALVATA` e `SCRITTURA_PROPOSTA`, nel registro e nel pannello Attività Qt (proposta e passaggio salvato).
- Snapshot sorgenti Passaggio 132: `096a416a34b513b7cab16bbb87259b7f4315c753`.
- Blob: Motore Cognitivo `b45e14ad1ae082ed4fc8bda3ab1ce33e531b90d0`; Shell `8fd859d2d3aaf11f1c5a8b8cc0f05dfedf018482`; Finestra Qt `9227487ba6b5694a7474d123d7844546583b6d98`.
- Non eseguiti: `py_compile`, `ast.parse`, `symtable`, test automatici, UI o runtime Windows/LM Studio.


## Passaggio 133 - nuova presentazione del Diario del Giardino (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.38: il Diario non viene piu mostrato come testo piatto. La UI converte localmente le intestazioni Markdown `## timestamp · categoria` in schede cronologiche, con categoria evidenziata, data leggibile, margini e separazione dei paragrafi. Il titolo iniziale del diario resta visibile; grassetto e corsivo Markdown sono presentati come formattazione.
- Il renderer lavora soltanto sulla stringa letta dall'Archivio e non modifica `diario_lavoro.md`, l'ordine delle annotazioni o il contenuto testuale. Nessuna nuova API, tabella o dipendenza.
- Snapshot codice Passaggio 133: `e7dfc61e0af9c160f1a74028238f53e8b0904b06`.
- Blob verificato: Finestra Qt `12b6511b5064646a0adf6340d0cf3402128691dc`.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La resa grafica va confermata nell'app locale.


## Passaggio 134 - nuova presentazione delle Note di Emi nel Giardino (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.39: la scheda Note di Emi presenta ogni nota registrata come card separata. Il testo originale di Emi è distinto visivamente dalla valutazione autoriale di Isola; data, stato, decisione e data della valutazione sono mostrati quando disponibili.
- Gli stati noti sono resi leggibili: da esaminare, accolta da Isola, da discutere insieme, mantenuta in sospeso e confronto concluso. Se Isola non ha ancora valutato la nota, la UI lo dichiara senza attribuirle una decisione.
- Gli archivi storici senza registro strutturato restano visibili tramite una scheda di appunti precedenti. Il campo per scrivere nuove note ha ora un'intestazione e un'altezza minima più comoda.
- La UI legge i dati già presenti in `metadati.note_emi` e nel file appunti; non modifica contenuti, stati, decisioni, ordine, prompt o persistenza. Nessuna nuova API o dipendenza.
- Snapshot codice: `52ee78788e2ab0b33f77a36cf886eec5124a7f16`.
- Blob Qt: `483e7716cfcb82b6c4bc944d067b82e86287b1af`.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio. La resa grafica richiede conferma nell'app locale.
 
## Passaggio 135 — leggibilità e copia delle attività del Giardino

- `isola_finestra_qt_modificato.py` 1.8.40: il pannello dettagli ha più spazio verticale, dimensioni minime e testo con ritorno a capo; lo stato corrente è selezionabile; aggiunti comandi per copiare negli appunti lo stato completo e i dettagli completi della voce selezionata.
- Nessuna modifica al registro, al backend o ai contenuti archiviati.
- Verifiche previste: refetch e controlli testuali. Test Python e prova grafica/runtime non eseguiti.


## Passaggio 136 — note di Emi autonome e non bloccanti (23-12-2026)

- `isola_giardino.py` 1.37.2: una nota ricevuta soddisfa l'eventuale richiesta precedente di un contributo di Emi. La decisione `discuti_con_emi` non imposta più `chiedi_contributo_emi`; l'eventuale confronto resta facoltativo. Aggiunta una normalizzazione conservativa per i racconti già bloccati dalla vecchia logica: aggiorna soltanto `prossimo_intervento_autoriale`, senza modificare testo, stato o decisione delle note.
- `isola_cognitive_engine.py` 0.9.57: il prompt chiarisce che `discuti_con_emi` esprime il desiderio di un confronto quando possibile, ma non richiede di attendere Emi; anche `mantieni_in_sospeso` riguarda la nota, non la pausa del racconto. Le note non accolte restano escluse dai prompt autoriali.
- `isola_customtkinter.pyw` 1.8.55: rimosso il gate che interrompeva il racconto in presenza di note `DISCUTI_CON_EMI`. Dopo una valutazione riuscita Isola ricarica il contesto e prosegue nella stessa consultazione. Se la valutazione non è disponibile, la nota resta non accolta e non viene usata come istruzione, ma la scrittura possibile continua. Le richieste autonome di contributo di Emi restano valide finché non arriva una nota.
- `isola_finestra_qt_modificato.py` 1.8.41: la UI indica che il confronto è facoltativo e non blocca il lavoro. Il comando di registrazione del confronto aggiorna soltanto lo stato della nota; non viene più presentato come condizione per riprendere la scrittura.
- Nessuna nota, decisione autoriale, manoscritto o archivio è stata cancellata. Non è stata modificata la regola per cui soltanto le note esplicitamente accolte entrano nei prompt autoriali.
- Snapshot sorgenti: commit `20ffdbd620fc1e67f1f86465a01189b2b816afc7`. Blob: Giardino `e6baa4d3b08f53439f0e91b3580384739f681f5c`; Motore Cognitivo `75a7e292435dda2b3a0733afc1717f092681ec69`; Shell `c4807fd83e5ebdf5eff666f404c3788393067a57`; Qt `1afec992e27f9441bf3e719b616a8c836f60e0f9`.
- Controlli effettuati: refetch GitHub finale dei sei file coinvolti e 13/13 controlli testuali superati su versioni, normalizzazione delle vecchie attese, assenza del gate `ATTESA_CONFRONTO_EMI`, prosecuzione dopo valutazione riuscita/non disponibile, prompt e messaggi UI, allineamento documentale.
- Non eseguiti `py_compile`, `ast.parse`, test automatici, UI o runtime Windows/LM Studio.


## Passaggio 138 — feedback persistente sulle Note di Emi (23-12-2026)

- `isola_giardino.py` 1.37.3: l'archivio registra quando Isola ha letto una nota e distingue valutazione in corso, non disponibile e interrotta. Lo stato operativo è separato dalla decisione autoriale: finché non c'è una decisione valida la nota resta `DA_ESAMINARE` e non entra nei prompt di scrittura. La decisione salvata marca esplicitamente la valutazione come COMPLETATA.
- `isola_customtkinter.pyw` 1.8.56: il worker marca la lettura prima della consultazione, conserva gli impedimenti e i motivi di errore, e registra la decisione solo dopo averla ottenuta e salvata. Se la valutazione non riesce, il racconto può comunque proseguire e la nota resta riprendibile.
- `isola_finestra_qt_modificato.py` 1.8.43: la scheda Note di Emi distingue nota non ancora letta, letta/in corso, valutazione non disponibile, interruzione e decisione autoriale completa. Un aggiornamento leggero controlla ogni 500 ms il solo registro delle note selezionate e aggiorna la scheda quando i dati cambiano, senza ricaricare manoscritto e diario.
- Snapshot sorgenti: `92f562444b21205e234b42b423093508b1782e5f`.

**Controlli effettuati:** refetch GitHub dei tre sorgenti; verifica testuale di versioni, nuovi metodi di persistenza, gestione dei tre stati incompleti, rendering dei feedback e aggiornamento periodico della sola scheda Note di Emi. Aggiornamento e refetch dei documenti di verifica e analisi.

**Non eseguiti:** `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/PySide6. La verifica del comportamento effettivo della rotella e dell'aggiornamento in finestra resta da fare nell'ambiente locale.

## Passaggio 137 — scroll e selezione della scheda Attività di Isola (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.42: il timer di aggiornamento della scheda passa da 150 a 500 ms. La cronologia non viene più svuotata e ricreata a ogni tick: la lista viene aggiornata soltanto quando cambia la firma dei record.
- Quando il registro cambia, la UI conserva la riga selezionata se il record è ancora presente e ripristina la posizione della barra verticale. La selezione singola e il focus tastiera sono espliciti; il segnale `itemClicked` richiama direttamente il caricamento dei dettagli.
- La card dello stato operativo continua ad aggiornarsi periodicamente, indipendentemente dalla ricostruzione della cronologia.
- Snapshot sorgente: commit `b3e9823fa2de48cf7c111a6bde1a16ffbea5c3fe`; blob Qt `560a1eff439d31043cd979aa43e2d6cbcf2ed0c5`.
- Verifiche previste: refetch GitHub e controlli testuali. Non eseguiti `py_compile`, `ast.parse`, test UI o runtime Windows.


## Passaggio 140 — rimozione della doppia ideazione dal prompt narrativo (23-12-2026)

- `isola_cognitive_engine.py` 0.9.58: `scrivi_passaggio_racconto()` usa il dossier di ideazione una sola volta, nel blocco `STRUTTURA COMPLESSIVA DA RISPETTARE`. Rimosso il secondo inserimento `DOSSIER DI IDEAZIONE`, senza modificare materiali interiori, manoscritto, diario, note di Emi o schema JSON della risposta.
- La modifica riduce il contesto duplicato e lascia invariata la direzione narrativa richiesta al modello.
- Snapshot sorgente: commit `5f29b9a6a75a12eb7f528f20c82337ff1be9e7f2`. Blob `isola_cognitive_engine.py`: `2891460133452f0f553c682f62c1b7a4d54674eb`.
- Verifica statica testuale tramite refetch GitHub: confermati versione, blocco rimosso e singola inclusione del dossier nella funzione. Non eseguiti `py_compile`, `ast.parse`, test automatici, test con LM Studio o runtime Windows.


## Passaggio 141 — JSON strutturato e retry controllato per ideazione e scrittura (23-12-2026)

- `isola_cognitive_engine.py` 0.9.59: `idea_progetto_racconto()` e `scrivi_passaggio_racconto()` inviano `response_format` in modalità `json_schema`, `strict: true`, con proprietà obbligatorie e `additionalProperties: false`. Lo schema dell'ideazione descrive anche gli oggetti dei personaggi e gli array; quello di scrittura definisce i quattro campi del passaggio.
- Entrambe le operazioni effettuano al massimo due tentativi: budget iniziale invariato (ideazione 1500, scrittura 2200), secondo tentativo solo quando `finish_reason` è `length` (rispettivamente 2400 e 3200 token). Risposte JSON non valide con altra causa non generano richieste aggiuntive.
- Il controllo `_blocco_operazione_narrativa()` è eseguito prima di ogni tentativo e dopo ogni risposta: cancellazione AFK, ritorno di Emi e gate del Giardino continuano a prevalere. Nessun testo viene salvato automaticamente; restano attivi i controlli applicativi dei campi e delle lunghezze.
- Il trasporto `isola_llm.py` non è stato modificato: restituisce già `finish_reason` dalla risposta OpenAI-compatible e il progetto usa già JSON Schema in un'altra valutazione del Giardino.
- Snapshot sorgente: commit `b1b87d9ceed9dd090ce912fef3c89966cc8e7180`. Blob `isola_cognitive_engine.py`: `c78e188ad7d351494681c6e20cb34d6cbdd9844c`.
- Verifica statica testuale tramite refetch GitHub. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4 o runtime Windows; il supporto effettivo del modello va confermato con una prova locale.


## Passaggio 142 — scaletta narrativa persistente e memoria delle parti sviluppate (23-12-2026)

- `isola_cognitive_engine.py` 0.9.60: `scrivi_passaggio_racconto()` riceve la scaletta persistente e la coda degli ultimi 6500 caratteri del manoscritto. Se il racconto non ha ancora una scaletta, Isola la ricava dal dossier di ideazione e dal testo già scritto. Ogni risposta propone la scaletta aggiornata con ID stabile, titolo, stato (`DA_SCRIVERE`, `BOZZA`, `RIVISTA`, `COMPLETATA`) e sintesi di 2-3 frasi per le parti sviluppate. La validazione controlla ID univoci, limiti, stato, sintesi e continuità degli ID già sviluppati.
- `isola_giardino.py` 1.39.0: `applica_passaggio_racconto()` verifica che manoscritto e scaletta non siano cambiati dopo la lettura; conserva la scaletta nei metadati del racconto e registra l'ID della parte sviluppata. Le vecchie storie senza scaletta restano compatibili e la prima scrittura può inizializzarla. Il salvataggio di manoscritto, diario e metadati usa rollback compensativo; in caso di errore viene rimosso anche lo snapshot appena creato.
- Nessun file narrativo aggiuntivo, worker, motore o chiamata LLM è stato introdotto. La scaletta può evolvere, ma gli ID delle parti già sviluppate non vengono eliminati silenziosamente.
- Snapshot codice: commit `97fa3f7ba64f473b2d2f502f9f36e8b6fef45373`. Blob: Motore Cognitivo `c15365db3de18d67827d6e4fec5a023b30a70816`; Giardino `a0e8d243978e2d6b0e8bf881f99a47fb5c223501`.
- Verifiche: refetch GitHub dei due sorgenti e controlli testuali su versioni, schema JSON, prompt, validazione della scaletta, confronto ottimistico e rollback. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove LM Studio/Gemma4, UI o runtime Windows; la generazione della scaletta e la sua resa qualitativa vanno provate su un racconto reale.


## Passaggio 143 — consultazione della scaletta narrativa nel GdP (23-12-2026)

- `isola_finestra_qt_modificato.py` 1.8.44: aggiunta la scheda `Scaletta` accanto a Diario e Note di Emi. La scheda è in sola lettura e mostra le parti nell'ordine conservato nei metadati, con titolo, stato e sintesi. Il riepilogo indica quante parti risultano completate e la data dell'ultimo aggiornamento.
- Per i racconti precedenti alla scaletta persistente viene mostrato un messaggio esplicativo: la struttura apparirà quando Isola la definirà durante il lavoro. Non viene effettuata alcuna migrazione e la UI non propone controlli per modificarla.
- L'aggiornamento riutilizza la lettura del racconto già effettuata dal timer del Giardino ogni 500 ms; una firma evita di ricostruire l'HTML quando la scaletta non cambia. La scheda viene aggiornata anche quando Emi seleziona un altro racconto e svuotata quando non vi è selezione.
- Snapshot codice: commit `c7e0f14f1a3680a548352563d3afe28638cd9d1d`. Blob Qt: `de45a0bcad3a02e4d24c0dd1d42ec1a638837558`.
- Verifica statica testuale tramite refetch GitHub: 8 controlli su 8 superati. Non eseguiti `py_compile`, `ast.parse`, test UI o runtime Windows.


## Passaggio 144 — collegamenti tra scaletta e manoscritto (23-12-2026)

- `isola_giardino.py` 1.40.0: ogni nuovo passaggio narrativo salva nei metadati il proprio ID di sezione, il titolo, gli offset iniziale/finale nel manoscritto, l'impronta SHA-256 del segmento e un progressivo. La registrazione avviene nella stessa transazione compensabile che aggiorna manoscritto, diario e scaletta. Gli intervalli precedenti vengono riutilizzati soltanto se l'impronta del manoscritto letto coincide con quella conservata; in caso contrario vengono scartati.
- `applica_revisione_manoscritto()` e `salva_racconto()` invalidano i riferimenti precedenti quando il testo viene riscritto. La revisione integrale non tenta di indovinare dove siano finite le parti nella nuova stesura.
- `isola_finestra_qt_modificato.py` 1.8.45: la scheda Scaletta diventa un QTextBrowser in sola lettura. Ogni parte mostra un collegamento per ciascun passaggio tracciato; il click seleziona il segmento nel manoscritto centrale e lo porta a vista. Prima della navigazione vengono verificati intervallo e hash del segmento. Gli offset Python vengono convertiti in posizioni UTF-16 per QTextCursor.
- Il timer già usato per le Note di Emi riutilizza la lettura del racconto e aggiorna anche il manoscritto centrale quando cambia, così i collegamenti non puntano a una versione rimasta in memoria nella UI.
- Compatibilità: i racconti precedenti non vengono migrati né ricostruiti per supposizione. Le parti già presenti senza riferimenti restano leggibili; i collegamenti vengono creati per i passaggi salvati da questa versione in poi. Dopo una revisione integrale i riferimenti precedenti risultano non disponibili fino ai nuovi passaggi.
- Snapshot codice: commit `d895b8a0905f49e89b7d56421f4d56494c1317e6`. Blob Qt `9461296c11a3d6ae4d00889a7a6f418c94f9178e`; blob Giardino `2b5305194f8e0eb47004f432d809175b59e14b25`.
- Verifica statica testuale tramite refetch GitHub: 14 controlli su 14 superati su sorgenti e documenti aggiornati. Non eseguiti `py_compile`, `ast.parse`, test automatici, test UI o runtime Windows/LM Studio.


## Passaggio 145 — integrità dei collegamenti e normalizzazione dei testi (23-12-2026)

- `isola_giardino.py` 1.40.0: `salva_racconto()`, `applica_passaggio_racconto()` e `applica_revisione_manoscritto()` normalizzano CRLF e CR isolati in LF prima di calcolare impronte, lunghezze e offset. Il manoscritto persistito mantiene così una rappresentazione coerente con quella riletta da Python e mostrata da Qt.
- In `applica_passaggio_racconto()`, i riferimenti precedenti vengono conservati soltanto se gli offset sono interi effettivi (non booleani), rientrano nel testo base non rifilato e l'impronta SHA-256 del segmento corrisponde al testo corrente. I riferimenti non verificabili vengono scartati.
- Il rollback di `applica_revisione_manoscritto()` ripristina il manoscritto e il diario se preesistenti, elimina il diario se creato durante il tentativo e rimuove lo snapshot e la relativa nota in caso di fallimento. Un errore durante il rollback viene segnalato esplicitamente.
- La costante `VERSIONE` in `isola_giardino.py` è allineata a 1.40.0, già indicata nell'intestazione del modulo.
- `isola_finestra_qt_modificato.py` 1.8.46: i controlli degli offset escludono i booleani; la scheda Scaletta distingue i collegamenti invalidati dalle ancore non ancora create; la navigazione intercetta anche `UnicodeEncodeError`.
- Snapshot codice: commit `59360a9df7f3077e49dad89cabecd7fabd8dac72`. Blob Giardino `c1f1013ad13976df0ab3af18ef5ff5b4d792e301`; blob Qt `60582a60fa4d0e4ad8379dabc0bc683085be9935`.
- Verifiche eseguite: refetch GitHub dei due sorgenti e 13 controlli statici testuali su normalizzazione, integrità SHA-256, validazione degli offset, rollback, messaggio UI, versioni e documentazione: 13/13 superati. Non eseguiti `py_compile`, `ast.parse`, test automatici, fault-injection, test UI o runtime Windows/LM Studio. La compilazione Python eseguita da Gemini si riferisce allo snapshot precedente alle modifiche del Passaggio 145.

PASSAGGIO 191 — CORREZIONE SINTASSI DEL PROMPT DI IDEAZIONE (27-12-2026)

In `isola_cognitive_engine.py` 0.9.68 è stata corretta una stringa non terminata nel prompt di `idea_progetto_racconto()`: il testo relativo a personaggi, ambientazione, punto di vista, voce e tono prosegue ora tramite due stringhe adiacenti correttamente delimitate. La modifica non cambia il contenuto né il comportamento previsto del prompt.

Verifica iniziale: refetch GitHub di `main`, individuata una sola occorrenza del frammento sintatticamente errato. La compilazione Python e i controlli successivi saranno registrati dopo il refetch del commit.


## Passaggio 216 — robustezza archivio dubbi e prompt JSON (30-12-2026)

- `isola_cognitive_engine.py` **0.9.75**:
  - La potatura dell'archivio condiviso normalizza gli score non numerici, nulli o non finiti. In caso di superamento del limite complessivo, conserva prioritariamente tutti i dubbi aperti (entro il loro limite dedicato di 25), poi le altre tracce aperte e infine quelle archiviate.
  - `_enforce_doubt_limit()` registra il limite effettivo nel campo `archived_reason`. Il percorso che prepara l'inserimento del venticinquesimo dubbio conserva come motivo il limite finale 25, pur portando temporaneamente gli esistenti a 24.
  - Le letture JSONL con `strict=True` ignorano la cache, verificano il file completo e sollevano un errore per righe JSON malformate o record che non siano oggetti. `write_interior_state()` usa la lettura strict: in presenza di dati incompleti interrompe l'aggiornamento senza riscrivere né scartare righe.
  - L'esempio JSON dell'interprete viene chiuso subito dopo i campi base quando non ci sono campi contestuali; se ci sono, la chiusura segue l'ultimo campo aggiuntivo. La conversione degli score gestisce anche overflow numerici.
- Commit sorgente: `78104c045357e21d9f611bf5fdf0b603ca70609e`.
- Verifiche: refetch GitHub del sorgente e controlli statici testuali sui percorsi strict, gestione score, priorità di conservazione, motivo di archiviazione e chiusura del prompt. Non eseguiti `py_compile`, `ast.parse`, test automatici, prove di corruzione JSONL, UI o runtime Windows/LM Studio.
