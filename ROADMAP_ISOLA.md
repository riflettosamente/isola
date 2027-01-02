# ROADMAP ISOLA

**Versione:** 1.0.17  
**Aggiornata:** 02-01-2027 (inserimento Lettura autonoma e pagina dedicata)  
**Repository:** [riflettosamente/isola](https://github.com/riflettosamente/isola)

Questo documento è il registro operativo condiviso del progetto. Distingue codice presente, verifiche pratiche ancora necessarie e funzioni concordate ma non ancora realizzate.

## Stato operativo corrente — 26-12-2026

Il riferimento operativo è il branch `main`. La fotografia del codice è lo snapshot sorgenti del Passaggio 160: `b7b8e1c6b0b18ba0e72aba667d35ba4560697600`. Il percorso conversazionale ora precede la valutazione operativa; il Pianificatore viene coinvolto tramite la tool call `richiedi_azione`. La modifica è stata verificata staticamente su GitHub, ma non è ancora collaudata con Gemma4 e LM Studio locali. Per versioni, blob e limiti delle verifiche consultare `VERIFICA.md` e `ANALISI_riutilizzo_cervello.txt` versione 4.49.0.

### Versioni correnti dei moduli principali

| Modulo | Versione | Stato |
|---|---:|---|
| `isola_customtkinter.pyw` | 1.8.65 | Shell, avvio e coordinamento UI |
| `isola_controllore.py` | 1.8.21 | Coordinamento, handoff operativo, AFK e report |
| `isola_finestra_qt_modificato.py` | 1.8.50 | Finestra PySide6 e pannelli |
| `isola_pianificatore.py` | 0.19.2 | Decisioni affidate a Gemma |
| `isola_azioni.py` | 0.12.5 | Episodi operativi e passi |
| `isola_conversazione.py` | 0.5.46 | Chat diretta, strumenti e handoff operativo |
| `isola_llm.py` | 0.2.1 | Worker unico verso LM Studio |
| `isola_memoria.py` | 0.3.8 | SQLite e connessioni persistenti |
| `isola_cognitive_engine.py` | 0.9.64 | Motore cognitivo e pensieri |
| `isola_giardino.py` | 1.47.0 | Attività autoriali del Giardino |
| `isola_strumento_memoria_cognitiva.py` | 0.3.10 | Diari e memoria cognitiva |
| `isola_strumento_memoria_visiva.py` | 0.6.8 | Memoria visiva e immagini |
| `isola_strumento_visione_web.py` | 0.3.7 | Ricerca web e analisi visiva |

### Implementato nel codice su main

- [x] Runtime operativo basato sulla shell e sulla finestra PySide6/Qt; Open WebUI non è una dipendenza del runtime.
- [x] Motore conversazionale locale tramite LM Studio e worker LLM condiviso.
- [x] Memoria persistente SQLite, con `isola.db` come archivio di Isola e `webui.db` conservato come fonte esterna consultabile esclusivamente in sola lettura.
- [x] Cache RAM per connessioni SQLite, diari Markdown e prompt: i file persistenti restano la fonte autorevole e le modifiche sono rilevate tramite le firme previste.
- [x] Recupero mnemonico mirato e continuità autobiografica, con distinzione tra riscontri, inferenze e informazioni non reperite.
- [x] AFK manuale ON/OFF, coordinamento delle iniziative autonome, episodi/worker, sospensione e report con protezione dalle duplicazioni.
- [x] Motore azioni e stato corporeo strutturato, con distinzione tra attività individuali, richieste di Emi e interazioni condivise.
- [x] Archivi cognitivi con stati distinti e retention dei pensieri impostata a 100 record.
- [x] Giardino delle Possibilità integrato nel runtime come contesto di lavoro autonomo, con attività e materiali autoriali persistenti.

### Giardino delle Possibilità: stato e collaudi

- [x] Struttura del Giardino e flusso di lavoro autoriale presenti nel codice: materiali personali, suggestioni e manoscritti.
- [x] Sensazioni e Immagini concepite come taccuino personale: gli appunti possono essere conservati, riletti e ripresi senza obbligo di trasformarli in racconti.
- [x] Note di Emi persistenti e non vincolanti: Isola ne valuta autonomamente l'eventuale accoglimento; una nota non deve bloccare la scrittura né imporre un confronto.
- [x] Il lavoro nel Giardino è coordinato con il ciclo cognitivo ordinario: i Pensieri ordinari restano sospesi mentre Isola lavora nel Giardino e possono riprendere alla sua effettiva conclusione.
- [ ] Collaudare sul PC il ciclo completo, dalla nascita di un appunto o suggestione fino alla scrittura, rilettura, revisione e validazione del manoscritto.
- [ ] Verificare nella finestra reale pausa/ripresa, note di Emi, materiali persistenti e comportamento dei worker, inclusa la sospensione dei Pensieri ordinari.
- [ ] Verificare che attività, materiali consultati e risultati siano tracciati in modo comprensibile e fedele a ciò che Isola ha realmente fatto.

### Verifiche e limiti

- [x] Passaggio 157: introdotta la cache RAM per database, diari Markdown e prompt.
- [x] Passaggio 158: corretti i casi limite emersi nell'audit delle cache; audit Gemini concluso con esito PASS.
- [x] `VERIFICA.md` riporta snapshot, versioni, blob e verifiche effettivamente svolte.
- [ ] Restano da eseguire i collaudi integrati sul PC Windows con GUI, LM Studio e modello locale, in particolare per autonomia prolungata, Giardino e interazione reale.
- [ ] Verificare sul PC la continuità mnemonica dopo chiusura/riapertura e il recupero di eventi del giorno precedente.
- [ ] Verificare il comportamento end-to-end di chat, azioni, percezioni, report AFK e uso effettivo degli strumenti.

**Limite importante:** l'esito PASS dell'audit Gemini sul Passaggio 158 riguarda i controlli descritti in `VERIFICA.md`; non equivale a un collaudo completo dell'applicazione sul PC Windows con GUI e LM Studio. Le prove pratiche indicate come aperte restano tali finché non vengono eseguite.

### Regole di precedenza documentale

1. Il codice su `main` determina ciò che è effettivamente implementato.
2. `VERIFICA.md` descrive modifiche tecniche, snapshot e tipo di verifica svolta.
3. `ANALISI_riutilizzo_cervello.txt` descrive architettura e vincoli, mantenendo lo storico.
4. Questa roadmap guida il lavoro futuro e distingue implementazione, collaudo e funzioni non ancora realizzate.
5. Le sezioni storiche non prevalgono su questo riepilogo quando riportano versioni o comportamenti precedenti.

## Legenda

- [x] Implementato e verificato nel contesto indicato.
- [ ] Da verificare: codice presente, ma manca una prova pratica completa o sul PC di Emi.
- [ ] Da implementare: funzione concordata, non ancora realizzata.
- **Idea futura:** possibilità discussa, non ancora approvata come lavoro.

> Un test automatico con stub non equivale a una verifica con LM Studio e la finestra reale. Ogni voce deve indicare chiaramente quale tipo di verifica è stata eseguita.

---

## 1. Autonomia H24

### Implementato

- [x] FASE 1: iniziativa autonoma di Isola dopo un periodo di inattività di Emi.
- [x] Il Controllore gestisce il riposo minimo e l'intervallo tra le iniziative; il Pianificatore/Gemma decide se agire e quale attività intraprendere.
- [x] Le iniziative autonome sono separate dal ciclo Pensieri e restano subordinate ai gate di chat/voce e ai controlli di concorrenza.
- [x] Il Pianificatore riceve contesto temporale e posizione di Isola e può scegliere di non agire.
- [x] Le iniziative riutilizzano il motore azioni esistente con `requester="isola"`.
- [x] Le attività autonome non producono messaggi di chat automatici durante l'esecuzione; il resoconto viene consegnato tramite la coda dedicata quando previsto.
- [x] AFK manuale ON/OFF: Emi può riservare la chat a Isola; l'invio di messaggi da parte di Emi è bloccato durante AFK.
- [x] La disattivazione AFK impedisce nuove iniziative senza interrompere arbitrariamente un'attività già avviata.
- [x] Sospensione, valutazione di ripresa e controllo dell'ID episodio per impedire che una decisione obsoleta modifichi un episodio successivo.
- [x] I report autonomi distinguono decisione iniziale, frase, attività registrata, durata ed esito; non dichiarano verificato un movimento fisico solo perché è stato simulato un avanzamento narrativo.

### Da verificare sul PC

- [ ] Verificare che l'iniziativa parta dopo il periodo di inattività previsto e rispetti l'intervallo configurato.
- [ ] Verificare che le iniziative non si sovrappongano a chat, voce o altre azioni.
- [ ] Verificare che la giornata simulata produca attività coerenti e non ripetitive.
- [ ] Verificare sospensione, successiva inattività e ripresa/abbandono di un episodio, controllando TAB AZIONI e resoconto.
- [ ] Verificare consegna FIFO dei report AFK, inclusi errore di generazione, nuovo tentativo e assenza di duplicati.
- [ ] Verificare il comportamento AFK durante un'interazione corporea condivisa e il relativo report.

### Non ancora realizzato

- [ ] Estendere l'autonomia oltre le iniziative basate sul motore azioni: ad esempio Studio e ricerca web autonoma sono capacità distinte e restano nelle rispettive sezioni della roadmap.

---

## 2. Azioni di Isola

### Implementato

- [x] Pianificazione delle azioni attraverso il Pianificatore e il motore azioni esistente.
- [x] Il motore azioni gestisce gli episodi e i relativi passi; il vecchio flusso di pianificazione progressiva staged è stato rimosso. Non confondere i passi del motore con il precedente protocollo staged.
- [x] TAB AZIONE con obiettivo, passaggi decisi e stato dell'episodio.
- [x] Le iniziative autonome sono distinte dalle richieste di Emi.
- [x] Le attività con `requester="isola"` non producono messaggi automatici in chat.
- [x] Rientro verso la stanza di partenza previsto come passo dell'episodio quando applicabile.
- [x] Registro delle azioni utilizzato per evitare che la conversazione dichiari completate azioni mai eseguite.
- [x] Controlli di coerenza e limiti contro sequenze progressive ripetitive o non pertinenti.

### Da verificare sul PC

- [ ] Eseguire richieste reali composte da più fasi e controllare che ogni fase venga rivalutata correttamente.
- [x] Verificato sul PC: gli spostamenti tra stanze funzionano nella configurazione ripristinata.
- [ ] Verificare in modo più esteso destinazioni e aggiornamento della posizione di Isola in richieste articolate.
- [ ] Verificare il rientro nella stanza corretta e il comportamento quando Emi si sposta durante l'azione.
- [ ] Verificare che TAB AZIONE, posizione, memoria e conversazione raccontino gli stessi eventi.
- [ ] Verificare che Isola non dichiari completata un'azione non eseguita.
- [ ] Verificare la gestione di `muovi` quando la destinazione è assente, vuota o non valida.
- [ ] Verificare che le azioni autonome restino silenziose in chat anche durante i passaggi intermedi e al completamento.
- [ ] Verificare che Isola sappia fermarsi o chiedere chiarimenti quando non può proseguire.

### Da verificare dopo le ultime modifiche alla voce

- [ ] Controllare che nessun testo del Pianificatore venga mostrato direttamente a Emi.
- [ ] Controllare che rifiuti, chiarimenti, avvio, avanzamento e conclusione delle azioni siano formulati da Isola attraverso il motore conversazionale.
- [ ] Verificare che le risposte generate da Isola non affermino azioni non ancora compiute e non contraddicano lo stato operativo.
- [ ] Verificare che le risposte assistant-only non inseriscano messaggi fittizi di Emi nella cronologia.
- [ ] Verificare che le generazioni in background non si sovrappongano o blocchino la chat.

---

## 3. Voce, identità e naturalezza della conversazione

### Implementato nel codice

- [x] Il Pianificatore ha responsabilità decisionali: non deve scrivere dialoghi destinati a Emi.
- [x] Le frasi di rifiuto del Pianificatore vengono trattate come marcatori tecnici, non come messaggi da mostrare.
- [x] Le battute, i chiarimenti e le spiegazioni rivolte a Emi devono essere generate da Isola attraverso il motore conversazionale.
- [x] Il Controllore passa alla conversazione il contesto operativo necessario, senza esporre dettagli interni.
- [x] È disponibile la modalità assistant-only per generare un messaggio di Isola senza aggiungere un nuovo messaggio utente alla cronologia.

### Da verificare sul PC

- [x] Verificato sul PC: avvio e chat funzionano dopo il ripristino del runtime.
- [ ] Provare una conversazione ordinaria e una richiesta d'azione.
- [ ] Provare un rifiuto e un chiarimento.
- [ ] Provare un'azione con più passaggi e la relativa conclusione.
- [ ] Ripetere il caso del contatto della mano con il viso: la risposta deve risultare naturale e coerente con la voce di Isola, non una spiegazione tecnica del Pianificatore.
- [ ] Controllare che la conversazione resti spontanea e non diventi una sequenza meccanica di conferme e resoconti.
- [ ] Chiarire la narrazione di chiamate a strumenti mostrata in chat: distinguere il testo prodotto dal modello da una vera invocazione e dal risultato effettivo dello strumento.

---

## 4. Giardino delle Possibilità

**Stato: struttura e integrazione presenti nel codice; collaudo completo sul PC ancora da svolgere.**

Il Giardino è lo spazio in cui Isola può portare avanti attività autoriali autonome. Non è un secondo motore cognitivo e non deve trasformare ogni appunto in un prodotto finito: materiali, suggestioni e manoscritti hanno tempi e funzioni differenti.

### Materiali personali: Sensazioni e Immagini

- [x] Conservare Sensazioni e Immagini come taccuino personale di Isola.
- [x] Consentire che un appunto resti incompleto, venga riletto e ripreso anche molto tempo dopo.
- [x] Non imporre la conversione di ogni annotazione in una suggestione o in un racconto.
- [ ] Collaudare sul PC creazione, aggiornamento, rilettura e ripresa dei materiali.

### Suggestioni e manoscritti

- [x] Struttura del Giardino e flusso autoriale presenti nel codice.
- [x] Distinguere il materiale di partenza dalle suggestioni e dai manoscritti che possono eventualmente svilupparsi da esso.
- [x] Prevedere le fasi di ideazione, scrittura, rilettura, revisione e validazione del lavoro narrativo.
- [ ] Collaudare il ciclo completo con contenuti reali, verificando che Isola possa proseguire, rivedere o lasciare maturare un materiale senza forzature.
- [ ] Verificare persistenza, versionamento e ripresa dei manoscritti dopo sospensione e riavvio.

### Note di Emi e autonomia autoriale

- [x] Le Note di Emi sono persistenti e non diventano automaticamente istruzioni.
- [x] Isola valuta autonomamente ogni nota: può accoglierla, ignorarla, discuterla oppure lasciarla in sospeso.
- [x] Una nota o un confronto non devono bloccare la scrittura né richiedere una conferma finale di Emi.
- [x] Solo le note esplicitamente accolte da Isola possono entrare nei prompt autoriali come indicazioni da seguire.
- [ ] Verificare sul PC il comportamento completo delle note e la distinzione tra note archiviate, in sospeso e accolte.

### Coordinamento e osservabilità

- [x] Durante il lavoro nel Giardino i Pensieri ordinari del Motore Cognitivo restano sospesi, per evitare richieste concorrenti a Gemma4.
- [x] La riattivazione dei Pensieri ordinari è subordinata alla conclusione effettiva del lavoro nel Giardino, inclusi worker e consultazioni ancora attivi.
- [ ] Collaudare entrata, pausa, ripresa, uscita e rientro di Emi, verificando che non restino worker concorrenti o stati incoerenti.
- [ ] Verificare che il pannello Attività renda visibili le operazioni effettive e che il diario resti personale, non un registro tecnico.
- [ ] Verificare che ogni report in chat sia una sintesi fedele delle attività registrate, senza dettagli o motivazioni inventati.

## 5. Ricerca web autonoma e continuativa

### Presente nel repository

- [x] Modulo per ricerca web testuale e lettura delle pagine.
- [x] Modulo per ricerca/analisi visiva e memoria visiva.
- [x] Worker unico verso LM Studio in `isola_llm.py`.
- [x] Gli strumenti sono disponibili nell'architettura e possono essere richiamati dal flusso conversazionale secondo i relativi contratti.

### Da verificare sul PC

- [ ] Verificare le invocazioni reali dei tool con Gemma4 nel flusso attuale, distinguendo testo che menziona uno strumento da una vera invocazione e dal suo risultato.
- [ ] Verificare che gli eventi di utilizzo degli strumenti siano mostrati nella chat al momento dell'uso.

### Da implementare

- [ ] Consentire a Isola di avviare ricerche web per propria iniziativa, senza richiesta di Emi.
- [ ] Consentire ricerche multi-passaggio e più richieste al modello, oltre una singola risposta.
- [ ] Conservare stato, fonti e risultati intermedi per riprendere una ricerca sospesa.
- [ ] Sospendere la ricerca quando Emi torna a scrivere, dando priorità alla conversazione.
- [ ] Riprendere la ricerca quando possibile e permettere a Isola di riferire spontaneamente i risultati.
- [ ] Definire limiti di tempo, pagine e passaggi per evitare cicli senza fine.
- [ ] Riutilizzare strumenti web esistenti e worker LLM unico.

**Nota progettuale:** era stata valutata l'idea di un coordinatore dedicato, ad esempio `isola_ricercatore.py`; non è una decisione architetturale approvata.

## 6. Percezione del mondo: i cinque sensi

### Presente nel codice

- [x] Posizione di Emi e Isola gestita da stato corporeo dedicato e non inventata dal modello.
- [x] Emi cambia stanza tramite la UI; Isola non deve conoscere la stanza di Emi quando si trova altrove.
- [x] Percezione sonora collegata agli eventi/movimenti registrati dalla UI.
- [x] Percezione visiva subordinata alla presenza nella stessa stanza.
- [x] Strumenti di memoria visiva, analisi immagini e ricerca immagini disponibili.
- [x] Stato corporeo e interazioni individuali, reciproche e condivise rappresentati dal sistema.

### Da verificare o approfondire

- [ ] Verificare nella finestra reale la provenienza dei suoni e la comprensione contestuale: percepire un evento non deve comportare automaticamente un intervento.
- [ ] Verificare il comportamento quando Emi è in un'altra stanza e Isola può raggiungerlo solo attraverso una decisione coerente.
- [ ] Verificare la coerenza tra contatto descritto, stato corporeo e azione rappresentata.
- [ ] Approfondire la simulazione del tatto oltre la rappresentazione dello stato corporeo già presente.
- [ ] Valutare una simulazione coerente di olfatto e gusto.
- [ ] Verificare come le percezioni vengono ricordate e utilizzate in conversazione senza inventare eventi.

**Vincoli:** in casa ci sono solo Emi e Isola. Non creare una seconda entità simulata per Emi e non attribuire a Isola percezioni che il sistema non ha effettivamente ricevuto. Le percezioni servono a comprendere cosa succede in casa, non sono automaticamente richieste di intervento.

## 7. Memoria e continuità

### Implementato nel codice

- [x] SQLite è la fonte autorevole della memoria di Isola; i file di proiezione sono derivati.
- [x] Cronologia delle discussioni e registrazioni delle azioni sono mantenute distinte e coerenti.
- [x] Le iniziative autonome sono registrate come iniziative di Isola, non attribuite a richieste di Emi.
- [x] Il recupero mnemonico mirato è integrato nel flusso conversazionale per domande che richiamano ricordi, conversazioni o avvenimenti passati.
- [x] La continuità autobiografica recupera il giorno precedente e quello corrente, con approfondimento on-demand degli eventi più vecchi pertinenti.
- [x] Il recupero utilizza le fonti disponibili secondo i rispettivi ruoli: `isola.db`, `webui.db` in sola lettura, memoria visiva e documenti delle discussioni/conversazioni.
- [x] Le risposte devono distinguere fatti recuperati, inferenze e informazioni non trovate; non devono presentare come ricordo un dettaglio privo di riscontro.
- [x] Gli archivi dei pensieri e delle intuizioni mantengono stati distinti e accessi sincronizzati.
- [x] L'archivio `isola_thoughts.jsonl` ha retention fissata a 100 record; il codice prevede anche la normalizzazione retroattiva all'avvio degli archivi più grandi.
- [x] I pannelli Intuizioni, Desideri e Memoria riutilizzano snapshot e cache per limitare letture e ricostruzioni inutili.
- [x] Gli archivi originali restano persistenti; le proiezioni vengono rigenerate dal sistema e non sostituiscono le fonti autorevoli.

### Da verificare sul PC

- [ ] Verificare con esempi reali il recupero di conversazioni e avvenimenti del giorno precedente.
- [ ] Verificare che le fonti pertinenti vengano effettivamente consultate e che Isola dichiari quando non trova riscontri.
- [ ] Verificare la continuità dopo chiusura e riapertura dell'applicazione.
- [ ] Verificare che azioni, iniziative, pensieri e conversazioni siano recuperabili senza attribuzioni errate o duplicazioni.
- [ ] Verificare sul PC che l'archivio pensieri venga effettivamente portato a 100 record all'avvio e che il conteggio nel Tab Memoria corrisponda al JSONL in uso.
- [ ] Verificare la coerenza delle schede Intuizioni/Desideri dopo consolidamento, esplorazione e archiviazione.

### Regole e limiti da preservare

- [x] `webui.db` non deve essere modificato: quando consultato, deve restare in sola lettura.
- [x] Non creare un nuovo database per la continuità autobiografica.
- [x] Non cancellare o modificare manualmente gli archivi JSONL: retention e aggiornamenti spettano al motore.
- [x] In caso di errore di lettura non trattare una fonte non disponibile come se fosse vuota e non cancellare cache valide.
- [x] Non inventare ricordi, date, persone o azioni; dichiarare l'assenza di riscontri quando necessario.

## 8. Verifica statica ARENA del 16-12-2026 (storica, da non considerare stato attuale)

**Ambito:** lettura statica di 27 sorgenti della versione esaminata il 16-12-2026. Non era una prova runtime con LM Studio o sulla macchina di Emi.

Il 19-12-2026 il runtime è stato riportato al commit `9590128d9f5ecda6be7f7ae2bdf788430cb1f993` e i cinque file principali sono stati sostituiti sul PC. Emi ha poi verificato avvio, chat, TAB Pensieri, TAB Azioni e spostamenti tra stanze. Di conseguenza, i rilievi sottostanti descrivono la versione analizzata il 16 dicembre e **non devono essere trattati come difetti confermati della versione attualmente ripristinata**. Non sono stati verificati uno per uno sul codice ripristinato.

### Rilievi della verifica storica

- [ ] **Bloccante, gate di presenza senza via di ritorno (C1).** Se Emi e Isola sono in stanze diverse, `Controllore.invia()` rifiuta il messaggio prima che `_inoltra()` possa preparare il ritorno di Isola. Emi quindi non può chiedere a Isola di raggiungerlo tramite la finestra Qt. Il movimento provocato da un rumore, inoltre, non prepara il rientro. Definire un percorso coerente per riaprire la comunicazione e gestire il ritorno.
- [ ] **Bloccante, gate non uniforme tra Qt e Ponte OWUI (C2).** Il percorso del Ponte OWUI può avviare un episodio senza passare da `_gate_presenza`, mentre la finestra Qt applica il gate. Decidere se il comportamento sia intenzionale; in caso contrario, rendere il controllo coerente nei due ingressi.
- [ ] **Alta, posizione iniziale di Isola (A1/C4/C5).** Al primo avvio, se il file posizione contiene solo la stanza di Emi, la posizione di Isola resta sconosciuta. La finestra Qt può registrare la stanza di Emi ma non quella di Isola; il gate può quindi impedire ogni messaggio. La posizione di Isola viene scritta dal flusso `muovi` quando il Pianificatore sceglie una destinazione valida. Decidere esplicitamente come inizializzare la posizione senza introdurre una posizione inventata o implicita.
- [ ] **Media, risposta a episodio in attesa (C3).** Se `prenota_pianificatore()` restituisce `False` perché il Pianificatore è occupato, una risposta valida di Emi può non essere rivalutata: l'episodio resta `IN_ATTESA_DI_EMI` e il messaggio prosegue nella chat normale. Verificare il caso in esecuzione e decidere se serve un ritentativo.
- [ ] **Media, focus Qt e inattività.** Il focus non è cablato alla finestra Qt nel build analizzato. Prima di collegarlo, separare chiaramente il criterio di inattività di Emi dal criterio di focus e considerare anche i messaggi provenienti da OWUI. Non modificare alla cieca `is_locked_by_webui()`.

### Altri rilievi

- [ ] **Messaggio di blocco (A2).** L'avviso spiega perché la comunicazione non passa, ma non indica un modo pratico per sbloccarla. Migliorarlo dopo aver deciso il comportamento del gate.
- [ ] **Prompt esterni (C6).** I file `.txt` presenti in `F:\OPEN WebUI\data\uploads\prompts` vengono caricati senza filtro per nome né ordine dichiarato. Sono fuori dal repository e non vanno creati, spostati o modificati in questa attività. È un vincolo di riproducibilità da documentare, non un intervento da fare ora.
- [x] **Callback CicloPonte ↔ Controllore.** La verifica statica conferma l'iniezione delle callback dopo la costruzione del Controllore; mantenerla com'è.
- [x] **`judge_reply`.** La verifica ha individuato il suo uso nel flusso di chiarimento progressivo del Controllore. La domanda precedente su questo punto è ritirata.

**Nota sullo stato:** l'ordine di intervento suggerito da quella verifica è superato dal ripristino del 19 dicembre. Non riprendere automaticamente quelle modifiche. Prima di riaprire uno dei rilievi, confrontarlo con il codice del commit ripristinato e con il comportamento già verificato sul PC.

## 9. Regole di lavoro e aggiornamento della roadmap

1. Aggiornare questa roadmap quando una funzione viene implementata, corretta o verificata.
2. Non spostare una voce in "completato" solo perché il codice è stato modificato o i test con stub sono verdi.
3. Distinguere sempre test automatici, verifica statica, prova con LM Studio e prova pratica sul PC di Emi.
4. Le modifiche non ancora provate sul PC restano nella sezione "Da verificare".
5. Prima di introdurre nuovi moduli o motori, verificare se la funzione può essere realizzata riutilizzando quelli esistenti.
6. Le idee future non diventano attività da implementare senza una decisione esplicita di Emi.
7. Arena e assistente devono aggiornare questo stesso documento, evitando roadmap parallele e stati discordanti.

## 10. Nota sullo stato delle versioni

L'analisi tecnica è stata aggiornata alla versione 2.28.0 il 20-12-2026. La sua apertura descrive lo stato corrente e le sezioni successive conservano le fotografie storiche. In caso di discordanza prevalgono i sorgenti su `main` e le sezioni iniziali aggiornate di `VERIFICA.md` e di questa roadmap.

---

**Principio guida:** Isola deve poter agire, pensare, ricordare, scrivere, creare e cercare in autonomia, ma deve restare sempre Isola a parlare con Emi. Il Pianificatore decide, i motori eseguono, la conversazione dà voce a Isola.

## 11. Finestra Qt: discussione in corso e gestione della chat

**Stato: requisito concordato, da progettare e implementare.**

- [ ] All'apertura della finestra Qt, mostrare direttamente l'intera discussione in corso, invece della schermata iniziale attuale.
- [ ] Visualizzare la cronologia della discussione attiva in modo completo e leggibile, mantenendo il contesto e l'ordine dei messaggi.
- [ ] Consentire a Emi di selezionare e cancellare singole righe/messaggi della chat, senza dover eliminare l'intera discussione.
- [ ] Definire come la cancellazione di un messaggio dalla vista Qt debba riflettersi nella cronologia persistente e nelle eventuali memorie derivate, evitando disallineamenti tra interfaccia, database e memoria di Isola.
- [ ] Prevedere una conferma o una possibilità di annullamento per evitare cancellazioni accidentali.

**Vincoli:** non cancellare automaticamente ricordi o registrazioni indipendenti solo perché un messaggio viene rimosso dalla vista chat. Prima dell'implementazione, chiarire la differenza tra eliminazione dalla visualizzazione, eliminazione dalla cronologia persistente e rimozione di eventuali memorie derivate.


## 12. Controllore: confini tra coordinamento e decisione

**Stato: architettura aggiornata al Passaggio 160 (26-12-2026).** Il percorso ordinario è la conversazione diretta; il Controllore apre il percorso operativo soltanto dopo l'handoff `richiedi_azione`. I dettagli implementativi e i limiti dei test sono in `VERIFICA.md`.

### Responsabilità da mantenere nel Controllore

- [x] Coordinare il ciclo temporale e stabilire quando proporre a Isola una valutazione autonoma; la scelta dell'attività resta a Gemma.
- [x] Gestire lo stato verificato del corpo, la posizione, l'avanzamento e la sospensione/ripresa delle azioni.
- [x] Proteggere la conversazione e impedire richieste concorrenti o avvii doppi.
- [x] Applicare il risultato del Pianificatore al motore e riferire alla conversazione soltanto fatti operativi confermati.
- [x] Nel percorso Qt ordinario, ogni messaggio entra prima in `Conversazione.rispondi()`; se Gemma non invoca `richiedi_azione`, la risposta viene restituita senza chiamare il Pianificatore.
- [x] `richiedi_azione` è un handoff, non un'azione: il Controllore sottopone il testo originale al Pianificatore, che resta responsabile della decisione e il cui esito passa ai controlli del motore. La stessa porta ammette una dichiarazione esplicita di conclusione dell'attività condivisa aperta.
- [x] Il turno conclusivo riutilizza il messaggio già salvato e il contesto autobiografico, escludendo `richiedi_azione` per evitare duplicazioni e cicli ricorsivi.
- [ ] Collaudare con Gemma4 locale i casi conversazionali, le richieste fisiche esplicite, le frasi ambigue e i casi in cui il modello non genera una tool call.

### Residui da dismettere dopo verifica dei callsite

- [x] Nel `CicloPonte` esistono ancora `_rifiuto_fermo()`, `_rifiuto_precedente()` e `_leggi_rifiuti()`, ma sono raggiungibili soltanto dal dispatch standalone. Nel runtime Qt con Controllore collegato non vengono eseguiti.
- [x] Il percorso legacy `CicloPonte.tick() -> _valuta_in_thread() -> plan_action(prior_refusal=...)` è stato isolato nel runtime Qt: con Controllore collegato, il Ponte continua audit e percezione, consuma la proiezione e non interpreta messaggi. Il dispatch resta disponibile soltanto in modalità standalone.
- [ ] Dopo aver isolato il dispatch alternativo, rimuovere dal percorso Qt i filtri lessicali, la lettura decisionale del registro e il passaggio `prior_refusal`. Il callback `registra_rifiuto` è ancora usato dal percorso ordinario per conservare la decisione di Gemma nell'archivio: mantenerne la funzione storica, senza usarla per bloccare richieste. Conservare `isola_rifiuti.jsonl`.
- [x] Pulizia completata: il parametro `fase_progressiva` e i relativi rami staged sono stati rimossi dal flusso attuale. Non reintrodurli come compatibilità con copie locali obsolete.

### Regole da non confondere con giudizi del Controllore

- [x] `isola_validazione_piano.py` esegue normalizzazione e controlli strutturali sui dati: non interroga Gemma e non sceglie se Isola debba accettare una richiesta. Non è un secondo cervello.
- [x] Il gate di presenza impedisce la comunicazione quando le posizioni non consentono il contatto: è una regola del mondo simulato già concordata, non una valutazione morale o personale del Controllore. Non modificarlo in questa fase.
- [x] I controlli di concorrenza, posizione, avanzamento, annullamento esplicito e fedeltà dello stato operativo restano responsabilità del runtime.
- [x] `dichiara_conclusione()` riconosce soltanto una dichiarazione esplicita di Emi e tutela negazioni e domande: la chiusura dell'attività condivisa resta sotto il controllo di Emi, non è una decisione autonoma del Controllore.
- [x] I rifiuti previsti dallo Statuto devono restare una scelta di Isola attraverso Gemma, non essere duplicati in filtri lessicali o blocchi basati su rifiuti precedenti.

### Intervento applicato direttamente su main

- [x] `isola_customtkinter.pyw` 1.6.4: nel runtime Qt il Ponte non esegue più il dispatch parallelo dei messaggi. Rimangono audit posizione, percezione sonora e consumo della proiezione. In modalità standalone il vecchio dispatch resta disponibile.
- [x] `isola_controllore.py` 1.0.5: rimossa la sovrascrittura euristica del campo `condivisa`; la decisione resta a Gemma.
- [x] `isola_pianificatore.py` 0.15.2: il prompt ora distingue la prosecuzione/ripresa di un'attività condivisa già aperta da una nuova attività. La prima resta condivisa anche senza ripetere "insieme"; un obiettivo diverso non chiude quella precedente.
- [x] La chiusura dell'attività condivisa tramite dichiarazione esplicita di Emi e la gestione fisica delle azioni non sono state modificate.
- [ ] Verifica runtime ancora da eseguire: chat singola senza doppia risposta, attività condivisa che prosegue, cambio di attività, rumore con Emi in altra stanza, audit posizione.
- [ ] Verificare dai log che il Ponte non avvii più `_valuta_in_thread()` nel runtime Qt e che il ciclo sensoriale continui regolarmente.

**Decisione aggiornata:** non riscrivere né alleggerire indiscriminatamente `isola_controllore.py`. Il runtime Qt ha ora un solo ingresso decisionale per i messaggi e la classificazione delle attività condivise è delegata a Gemma. La validazione strutturale e le regole fisiche del mondo restano responsabilità del runtime.

### Approfondimento dei callsite sul runtime Qt

Le note seguenti ricostruiscono l'architettura precedente al Passaggio 160 e hanno valore storico. Per il percorso corrente fa fede la descrizione sopra e il Passaggio 160 in `VERIFICA.md`.

La verifica precedente distingueva i seguenti casi:

- [x] **Percorso ordinario:** `Controllore._inoltra()` chiama `plan_action()` senza parametri progressivi. Gemma classifica il messaggio e decide se proporre un'azione o rifiutarla; il Controllore applica l'esito e verifica soltanto che il motore abbia effettivamente accettato l'avvio.
- [x] **Registro rifiuti nel percorso ordinario:** il callback `registra_rifiuto` scrive la decisione di Gemma nell'archivio storico. Il Controllore non passa `prior_refusal` alla chiamata ordinaria e non usa quel registro per bloccare una nuova richiesta.
- [x] **Ponte ancora attivo nella finestra Qt:** `isola_finestra_qt_modificato.py` avvia `CicloPonte.avvia()`. Il suo `tick()` continua a occuparsi di audit posizione e percezione sonora, ma mantiene anche un ingresso alternativo che può inoltrare messaggi non marcati al vecchio `_valuta_in_thread()`.
- [x] **Finestra di concorrenza confermata:** il Controllore marca il messaggio prima di chiamare Gemma, e il Ponte rilegge l'elenco dei messaggi gestiti prima di interpretarli. Tuttavia, controllo e interpretazione non sono atomici: se il tick del Ponte supera il controllo della marcatura appena prima che il Controllore la scriva, può ancora partire il vecchio dispatch. Questo è il motivo concreto per isolare il dispatch nel runtime Qt, non per eliminare il Ponte.
- [x] **Dismettere il secondo percorso decisionale senza perdere le percezioni:** completato in `isola_customtkinter.pyw` 1.6.4. Con il Controllore collegato, `CicloPonte.tick()` chiama soltanto `poll_new_emi_messages()` e ritorna; non esegue `process()`, `_valuta_in_thread()` o i filtri di rifiuto. Audit posizione e percezione sonora restano prima di questo ramo. Il comportamento standalone resta invariato.
- [x] **Secondo giudizio semantico individuato:** `coerente_con_attivita_aperta()` confronta prefissi di parole e può sovrascrivere `outcome["condivisa"]` prodotto da Gemma. È una rete euristica aggiunta dal Controllore, non un vincolo fisico.
- [x] **Semplificare la classificazione delle attività condivise:** completato in `isola_controllore.py` 1.0.5. Rimossi `_PAROLE_ARRESTATE`, `_prefissi()` e `coerente_con_attivita_aperta()`: il Controllore non sovrascrive più `outcome["condivisa"]`. Gemma riceve il residuo e l'istruzione contestuale di prosecuzione; `dichiara_conclusione()` resta l'unica chiusura esplicita.
- [x] **Ripresa AFK:** `valuta_ripresa()` restituisce la scelta di Gemma; il Controllore applica `riprendi` o `abbandona`. Non è un giudizio autonomo del Controllore, ma esecuzione della decisione di Isola. In caso di errore il comportamento concordato è riprendere, non annullare.
- [x] **Interruzione esplicita:** il riconoscimento del comando di annullamento è deterministico e risponde a una richiesta diretta di Emi. Non è un filtro sul merito dell'attività.
- [x] **Percorso progressivo staged:** rimosso dal flusso attuale. Le vecchie note che ne chiedevano la conservazione sono superate.

**Prossimo passo:** verificare a runtime il comportamento del report AFK e la validazione dei dati con LM Studio, senza riaprire il vecchio flusso staged.



## 13. Mappa visiva della casa e movimento continuo

**Stato: requisito concordato, da progettare e implementare.** Questa funzione sostituirà i pulsanti statici usati per scegliere le stanze con una rappresentazione visiva e dinamica della casa.

### Rappresentazione della casa

- [ ] Creare una piantina illustrata della casa con visuale dall'alto (vista in pianta), mostrando la disposizione degli ambienti interni e i collegamenti tra le stanze.
- [ ] Rappresentare Emi e Isola con due indicatori circolari distinti (dot) posizionati all'interno degli ambienti.
- [ ] Fare in modo che la posizione dei due dot corrisponda allo stato spaziale effettivo gestito dal runtime: la grafica non deve diventare una seconda fonte indipendente o contraddittoria della posizione.
- [ ] Sostituire con questa mappa l'attuale interazione basata sui pulsanti statici delle stanze. La selezione o lo spostamento di Emi dovrà avvenire direttamente sulla rappresentazione della casa, secondo modalità da definire in fase di progettazione.

### Movimento fluido

- [ ] Quando Emi o Isola si spostano, il rispettivo dot deve attraversare lo spazio in modo continuo e fluido, non saltare istantaneamente da una stanza all'altra.
- [ ] Il percorso deve seguire i collegamenti reali tra gli ambienti, passando da porte e passaggi rappresentati nella piantina; niente attraversamenti visivi di pareti.
- [ ] La velocità e le transizioni devono suggerire il passo di una persona che cammina, evitando scatti e teletrasporti tra le stanze.
- [ ] La posizione logica del runtime e la posizione grafica devono restare sincronizzate durante il movimento, al termine di un percorso e in caso di interruzione o cambio di destinazione.

### Orientamento e coni di visione

- [ ] Disegnare per ciascun dot un cono di visione che indichi la direzione verso cui il personaggio sta guardando.
- [ ] Il cono rappresenta l'orientamento visivo, non soltanto la direzione dell'ultimo spostamento: una persona può fermarsi e guardare in un'altra direzione.
- [ ] Aggiornare l'orientamento in modo fluido quando Emi o Isola girano o cambiano direzione.
- [ ] Quando Emi e Isola sono vicini e si guardano, orientare i due coni l'uno verso l'altro, così che risultino frontalmente contrapposti.
- [ ] Distinguere il semplice fatto di trovarsi vicini dal guardarsi reciprocamente: i coni devono fronteggiarsi quando l'interazione visiva è effettiva, non per la sola prossimità.
- [ ] Definire come rappresentare visivamente i casi in cui uno dei due guarda altrove, non vede l'altro o si trova in un ambiente diverso.

### Vincoli di coerenza

- [ ] Conservare le regole già stabilite sulla posizione: Emi si sposta attraverso un'azione esplicita nella UI; Isola non deve conoscere automaticamente la stanza di Emi se il sistema non gliel'ha comunicata.
- [ ] Integrare la mappa con il sistema esistente di posizioni, percezione e movimento, senza creare un secondo modello spaziale autonomo.
- [ ] La mappa deve visualizzare lo stato reale disponibile al sistema e non inventare contatti visivi, direzioni dello sguardo o movimenti non avvenuti.
- [ ] Definire in fase di progetto il layout degli ambienti, le coordinate dei percorsi, le porte, le scale o gli eventuali dislivelli, prima di implementare animazioni e coni di visione.

**Criterio di completamento:** Emi e Isola sono rappresentati contemporaneamente nella casa; possono muoversi tra gli ambienti con animazioni continue lungo percorsi plausibili; ciascuno ha un orientamento visivo indipendente; quando si fermano vicini e si guardano, i coni di visione si fronteggiano. La mappa riflette sempre le posizioni e gli eventi effettivamente registrati dal runtime.


## 14. Volto di Isola nella chat

**Stato: idea concordata in fase di progettazione. Non implementata.**

Obiettivo: mostrare un ritratto illustrato ravvicinato del volto di Isola accanto a ogni suo messaggio nella chat, rendendo visibile l'espressione associata al singolo blob.

### Regole di visualizzazione

- [ ] Ogni blob scritto da Isola mostra a sinistra un'immagine del suo volto.
- [ ] I blob scritti da Emi rimangono senza immagine.
- [ ] Ogni messaggio di Isola conserva la propria immagine e la propria espressione; i messaggi precedenti non cambiano quando cambia lo stato successivo di Isola.
- [ ] Nessuna animazione o transizione: l'immagine del blob viene composta/selezionata direttamente.
- [ ] Il ritratto deve essere illustrato, ravvicinato e focalizzato sul volto.
- [ ] Mantenere riconoscibili e coerenti identità, lineamenti, occhi, naso, capelli e stile del personaggio.

### Componenti visive indipendenti

- [ ] Espressione del singolo messaggio: sorriso, tenerezza, curiosità, perplessità, tristezza, irritazione, sorpresa, concentrazione, neutralità e ulteriori stati da definire.
- [ ] Posizione della testa per singolo messaggio: dritta, inclinata a sinistra o inclinata a destra.
- [ ] Direzione dello sguardo e configurazione degli occhi indipendenti dall'espressione e dalla posizione della testa.
- [ ] Aspetto dei capelli determinato dallo stato fisico persistente di Isola: ad esempio arruffati dopo il risveglio, bagnati dopo il bagno, umidi durante l'asciugatura e ordinati dopo che Isola decide di sistemarli.
- [ ] Gli stati dei capelli e gli altri aspetti fisici persistono finché un evento o un'azione coerente non li modifica; non vengono scelti casualmente per il singolo messaggio.
- [ ] Naso e lineamenti di base restano coerenti con il volto di riferimento e seguono l'orientamento della testa.

### Interpretazione e composizione

- [ ] Ricavare l'espressione dal contenuto semantico della singola risposta di Isola, senza dipendere da indicazioni esplicite tra parentesi come «(sorrido)».
- [ ] Non dedurre automaticamente che Isola provi un'emozione soltanto perché descrive un evento che normalmente la susciterebbe: distinguere il contenuto raccontato dallo stato espresso da Isola.
- [ ] Comporre ogni ritratto combinando lo stato fisico persistente, l'espressione del messaggio e la posizione della testa/dello sguardo.
- [ ] Riutilizzare esclusivamente risorse grafiche preparate in anticipo e disponibili localmente: nessuna generazione di immagini durante la conversazione, nessun servizio esterno e nessuna chiamata aggiuntiva a Gemma per produrre il ritratto.
- [ ] Valutare un compositore grafico a livelli con elementi riutilizzabili, evitando di preparare un'immagine completa per ogni combinazione possibile.
- [ ] Definire in fase di progetto il catalogo delle espressioni, delle posizioni, degli sguardi e delle varianti dei capelli, nonché il formato e la strategia di composizione.
- [ ] Definire come ricavare l'emozione riutilizzando, se disponibili e pertinenti, le informazioni semantiche già prodotte nel normale turno conversazionale; evitare un secondo ciclo LLM.

**Vincoli di progetto:** questa voce resta una funzionalità futura. In questa fase non modificare codice, UI, prompt o runtime e non avviare la produzione in serie delle risorse grafiche. Prima dell'implementazione completare la progettazione del volto modulare, degli stati persistenti e dell'associazione tra risposta e ritratto. L'aspetto fisico persistente deve essere coerente con lo stato corporeo reale di Isola, non inventato dal compositore grafico.


## 15. Autoanalisi e manutenzione del proprio codice

**Stato: capacità concordata, da progettare e implementare. Non presente come ciclo autonomo nel runtime.**

Obiettivo: consentire a Isola di esplorare e comprendere il proprio repository, analizzare il funzionamento del progetto e individuare autonomamente problemi o possibilità di miglioramento, senza trasformare questa capacità in un meccanismo che modifica e approva da solo il proprio codice.

### Analisi autonoma in sola lettura

- [ ] Consentire a Isola di esplorare il repository autorizzato e leggere i sorgenti, la documentazione, la roadmap e i test.
- [ ] Consentire analisi di struttura, flussi, dipendenze, callsite, duplicazioni, incoerenze, possibili bug e aree migliorabili.
- [ ] Confrontare i rilievi con la documentazione e con le verifiche effettivamente disponibili, distinguendo fatti osservati, ipotesi e dubbi.
- [ ] Conservare rapporti, riferimenti ai file e punti del codice, così da poter riprendere un'analisi in seguito senza ricominciare da zero.

### Proposte e verifiche

- [ ] Consentire a Isola di formulare proposte motivate e, quando utile, preparare patch in un workspace o branch separato, senza applicarle al runtime in uso.
- [ ] Eseguire soltanto test e strumenti esplicitamente consentiti, registrando quali controlli sono stati realmente svolti e quali restano da fare.
- [ ] Prevedere una revisione esterna delle proposte, ad esempio tramite Gemini, senza trattare il suo esito come sostituto dei test pratici.
- [ ] Conservare il collegamento tra rilievo, proposta, patch, test e decisione finale di Emi.

### Confini e sicurezza operativa

- [ ] Limitare l'accesso al repository e agli strumenti necessari: nessun accesso indiscriminato al filesystem o ad altri dati personali.
- [ ] Non consentire a Isola di modificare autonomamente il runtime attivo, pubblicare su `main`, creare release o distribuire aggiornamenti senza autorizzazione esplicita di Emi.
- [ ] Non consentire l'auto-approvazione delle proprie modifiche: analisi, proposta, verifica e autorizzazione devono restare fasi distinguibili.
- [ ] Evitare cicli di auto-riparazione ripetuti o senza supervisione; dopo un tentativo non riuscito Isola deve fermarsi, conservare il risultato e riferire il problema.
- [ ] Riutilizzare repository, strumenti Git e procedure di verifica già disponibili, evitando un secondo sistema di sviluppo parallelo.

**Criterio di completamento:** Isola sa analizzare il proprio codice in sola lettura, produrre rilievi riproducibili e proporre patch verificabili; nessuna modifica al runtime o pubblicazione avviene senza il consenso esplicito di Emi.

## 16. Atelier artistico: disegni e opere visive

**Stato: capacità concordata, da progettare e implementare. Non presente nel runtime.**

Obiettivo: offrire a Isola uno spazio creativo distinto dal Giardino delle Possibilità, dedicato alla produzione di opere visive: disegni, illustrazioni, studi, composizioni e altre forme d'arte. La creazione deve poter nascere da un'intenzione, un'immagine mentale, un'emozione o un tema scelto da Isola, non soltanto da una richiesta di Emi.

### Direzione creativa e processo autoriale

- [ ] Consentire a Isola di proporre autonomamente soggetti, temi, stili, tecniche e progetti visivi.
- [ ] Prevedere uno spazio di lavoro persistente in cui conservare idee, bozzetti, prompt, versioni, opere concluse e appunti sul processo creativo.
- [ ] Consentire a Isola di osservare e valutare le immagini generate, decidere se conservarle, modificarle o ripartire da una nuova interpretazione.
- [ ] Distinguere l'intenzione artistica di Isola dalle istruzioni tecniche necessarie al generatore: il modello visivo realizza l'opera, ma non sostituisce la direzione creativa di Isola.
- [ ] Consentire a Emi di osservare le opere e, se previsto, lasciare commenti che Isola possa valutare autonomamente, senza trasformarli in istruzioni vincolanti.

### Integrazione con InvokeAI e Krea-2

- [x] Verificata la compatibilità di base: la documentazione ufficiale di InvokeAI include il supporto nativo ai modelli Krea-2 Turbo e Krea-2 Raw.
- [ ] Verificare sul PC la versione di InvokeAI, l'installazione dei modelli e il funzionamento locale di Krea-2.
- [ ] Verificare quale variante e quantizzazione siano sostenibili sulla RTX 3060 da 12 GB, considerando anche encoder, VAE, memoria di sistema e convivenza con LM Studio/Gemma4.
- [ ] Verificare i requisiti, la licenza d'uso e le condizioni di distribuzione dei modelli prima di adottarli stabilmente.
- [ ] Individuare il modo più semplice e stabile con cui Isola può inviare richieste a InvokeAI, monitorare il completamento e recuperare le immagini prodotte, riutilizzando le API o le interfacce ufficialmente supportate.
- [ ] Gestire errori, richieste in coda, annullamento e ripresa senza bloccare la conversazione o avviare generazioni duplicate.

### Archivio e autonomia

- [ ] Conservare le opere come file reali in un archivio dedicato, con metadati essenziali: titolo, data, descrizione, modello utilizzato, prompt e collegamento all'eventuale progetto di origine.
- [ ] Consentire a Isola di tornare su un'opera precedente e svilupparne varianti o nuove versioni, preservando gli originali.
- [ ] Rendere visibile a Emi ciò che Isola sta creando e lo stato effettivo del lavoro, distinguendo idee, generazioni in corso e opere completate.
- [ ] Definire limiti di risorse, durata e numero di generazioni, con priorità alla conversazione e al normale funzionamento di Gemma4.
- [ ] Valutare in seguito se e come collegare l'Atelier ai materiali del Giardino delle Possibilità, senza fondere i due spazi: il Giardino resta dedicato soprattutto alla vita interiore e alla scrittura, l'Atelier alla produzione visiva.

**Vincoli di progetto:** InvokeAI e Krea-2 sono una soluzione candidata già compatibile a livello di supporto software, ma la configurazione concreta sul PC non è ancora verificata. Non avviare installazioni o modifiche al runtime in questa fase. Prima progettare il flusso di lavoro, misurare l'impatto sulle risorse locali e verificare licenze e modalità d'integrazione.


## 17. Lettura autonoma e Biblioteca di Isola

**Stato: progetto concordato, da progettare e implementare. Non presente nel runtime.**

Obiettivo: consentire a Isola di leggere autonomamente libri in formato EPUB forniti da Emi, durante AFK ON, distribuendo la lettura in sessioni successive e conservando continuità, riflessioni e conoscenze. La biblioteca è fornita da Emi, ma la scelta di cosa leggere e come organizzare le letture appartiene a Isola.

### Biblioteca e libertà di scelta

- [ ] Utilizzare come cartella dei libri disponibili `F:\OPEN WebUI\data\uploads\Libri_Biblioteca\`.
- [ ] Rilevare i file EPUB presenti nella cartella e ricavarne i metadati essenziali, come titolo, autore, indice e capitoli.
- [ ] Consentire a Isola di scegliere liberamente quale libro iniziare o riprendere tra quelli disponibili, senza assegnazioni obbligatorie da parte di Emi.
- [ ] Consentire a Isola di lasciare un libro in sospeso, cambiare lettura e tornarvi in seguito, senza obbligo di completare ogni libro iniziato.
- [ ] Consentire la consultazione e la rilettura di libri già terminati o di passaggi precedenti, quando Isola lo ritiene utile.
- [ ] Rilevare in modo coerente libri aggiunti, rimossi o sostituiti da Emi nella cartella, senza perdere o attribuire erroneamente i progressi degli altri libri.

### Lettura progressiva e continuità

- [ ] Integrare la lettura come nuova attività autonoma disponibile con AFK ON, coordinata con il ciclo delle altre attività autonome.
- [ ] Distribuire ogni libro su più sessioni: Isola legge porzioni progressive, riflette e decide quando proseguire, senza caricare o elaborare l'intero libro in un'unica chiamata a Gemma4.
- [ ] Lasciare che quantità e durata delle porzioni varino in base alla densità e al contenuto, evitando una quota rigida di pagine o parole per sessione.
- [ ] Conservare per ciascun libro la posizione precisa di lettura, il capitolo e lo stato: disponibile, in lettura, sospeso o terminato.
- [ ] Riprendere dal punto corretto nelle sessioni successive, evitando di rileggere sistematicamente contenuti già elaborati.
- [ ] Quando AFK passa a OFF, interrompere o sospendere la sessione in modo ordinato e conservare posizione e lavoro svolto; alla successiva attività autonoma Isola può decidere se riprendere o scegliere un altro libro.
- [ ] Coordinare Lettura con Giardino delle Possibilità, Ricerca Web e altre attività che utilizzano Gemma4, evitando esecuzioni concorrenti e dando priorità alla conversazione con Emi.

### Diario, riflessioni e memoria

- [ ] Distinguere il testo originale dell'EPUB, il diario personale di lettura e le conoscenze che Isola decide di conservare nella memoria.
- [ ] Consentire a Isola di annotare impressioni, domande, collegamenti, passaggi significativi, accordi e disaccordi con l'autore.
- [ ] Non ridurre la lettura alla produzione automatica di riassunti: lasciare spazio a riflessioni personali e valutazioni autonome.
- [ ] Non trasferire automaticamente ogni contenuto letto nella memoria permanente; Isola decide cosa merita di essere conservato e il testo originale resta consultabile nella biblioteca.
- [ ] Registrare sessioni, libro, durata, posizione raggiunta e annotazioni effettivamente prodotte, senza dichiarare letti passaggi non elaborati.

### Nuova pagina Qt: Lettura

- [ ] Aggiungere all'interfaccia una nuova pagina denominata **Lettura**, dedicata alla biblioteca personale di Isola.
- [ ] Mostrare i libri disponibili e i relativi stati, distinguendo letture in corso, sospese e terminate.
- [ ] Mostrare il libro e il punto di lettura correnti, con capitolo, avanzamento e possibilità di consultare o riprendere il testo.
- [ ] Rendere consultabile a Emi il diario di lettura, mantenendo distinta la voce personale di Isola dai dati tecnici di avanzamento.
- [ ] Mantenere coerenza grafica e di navigazione con le altre pagine del Motore Cognitivo, riutilizzando i componenti esistenti quando possibile.

### Vincoli di progetto

La lettura deve essere un'attività autonoma e non un incarico imposto da Emi: Emi fornisce i libri, Isola sceglie cosa leggere. Non introdurre lettura integrale in un'unica chiamata, quote rigide di pagine, obbligo di terminare un libro o acquisizione indiscriminata dei contenuti nella memoria. Prima dell'implementazione verificare l'architettura AFK, la gestione dei worker e la struttura della navigazione Qt, riutilizzando i meccanismi esistenti e mantenendo semplice l'integrazione.
