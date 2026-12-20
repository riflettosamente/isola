# ROADMAP ISOLA

**Versione:** 1.0.7  
**Aggiornata:** 20-12-2026 (aggiunta roadmap per mappa laterale della casa e movimento continuo)  
**Repository:** [riflettosamente/isola](https://github.com/riflettosamente/isola)

Questo documento è il registro operativo condiviso del progetto. Distingue codice presente, verifiche pratiche ancora necessarie e funzioni concordate ma non ancora realizzate.

## Stato operativo corrente — 20-12-2026

Il riferimento operativo è il branch `main`. Le sezioni storiche più avanti nel documento conservano decisioni e verifiche precedenti: quando riportano versioni o comportamenti superati, prevale questo allineamento e, per i dettagli tecnici, `VERIFICA.md` e `ANALISI_riutilizzo_cervello.txt` versione 2.28.0.

### Versioni correnti dei moduli principali

| Modulo | Versione | Stato |
|---|---:|---|
| `isola_customtkinter.pyw` | 1.8.2 | Shell e CicloPonte, gestione worker |
| `isola_controllore.py` | 1.3.5 | AFK, ripresa, report, Pensieri e coordinamento |
| `isola_finestra_qt_modificato.py` | 1.3.2 | UI PySide6 e arresto coordinato |
| `isola_pianificatore.py` | 0.15.5 | Decisioni Gemma per richieste e iniziative |
| `isola_azioni.py` | 0.12.1 | Motore episodi e passi |
| `isola_conversazione.py` | 0.5.17 | Chat, prompt, strumenti e contesto corporeo |
| `isola_llm.py` | 0.1.4 | Worker unico verso LM Studio |
| `isola_memoria.py` | 0.2.6 | SQLite e proiezione |
| `isola_posizioni.py` | 0.8.0 | Presenza e stato corporeo |
| `isola_cognizione.py` | 0.3.1 | Ciclo cognitivo |
| `isola_cognitive_engine.py` | 0.7.3 | Nucleo cognitivo e tracce interiori |

### Implementato nel codice su main

- [x] Runtime applicativo di riferimento basato sulla shell e sulla finestra PySide6/Qt; OpenWebUI non è il percorso attivo.
- [x] AFK manuale ON/OFF: parte soltanto quando Emi lo abilita; è previsto un intervallo iniziale di 30 secondi e un intervallo di 240 secondi tra le iniziative.
- [x] Disattivare AFK impedisce nuove iniziative, senza interrompere automaticamente un'attività già avviata.
- [x] Le iniziative autonome sono decise da Gemma tramite il Pianificatore e utilizzano il motore azioni esistente.
- [x] La ripresa autonoma verifica l'identità dell'episodio prima di riprendere o abbandonare; una valutazione obsoleta non deve modificare un episodio successivo.
- [x] I report AFK restano in coda fino alla generazione riuscita; chat e voce condividono prenotazioni per evitare doppie consegne.
- [x] Cache delle sintesi dei Desideri sincronizzata, con prenotazione degli ID per evitare lavori duplicati.
- [x] Stato corporeo strutturato: attività individuali, contatti, interazioni reciproche e attività condivise.
- [x] Il Controllore e il CicloPonte registrano i worker gestiti e attendono la loro conclusione durante l'arresto.
- [x] Chiusura SQLite protetta dal lock del database; arresto coordinato dei servizi prima della chiusura del worker LLM.
- [x] Il flusso progressivo staged è stato rimosso dal percorso operativo: non reintrodurre `fase_progressiva`, `start_staged()`, `plan_next_phase()` o `judge_reply()` come compatibilità con versioni locali obsolete.

### Verifiche statiche e prove ancora necessarie

- [x] Revisione integrata delle fasi A-D: 17 controlli statici superati, documentati in `VERIFICA.md`.
- [x] `ANALISI_riutilizzo_cervello.txt` aggiornata alla versione 2.28.0 e riallineata alle versioni correnti.
- [ ] Eseguire `py_compile` o una verifica equivalente di compilazione sui moduli aggiornati.
- [ ] Sul PC Windows: verificare chiusura dell'app mentre Gemma sta generando una risposta.
- [ ] Sul PC: verificare chiusura con iniziativa AFK o sintesi di un Desiderio in corso.
- [ ] Sul PC: verificare report AFK, errore di generazione e successivo nuovo tentativo.
- [ ] Sul PC: verificare coerenza tra contatto corporeo, TAB AZIONI e report quando un'interazione condivisa continua durante AFK.
- [ ] Verificare che un worker bloccato oltre il timeout mantenga il comportamento di attesa previsto.

**Limite importante:** le 17 verifiche sono statiche. Non sono stati eseguiti `py_compile`, test automatici o prove runtime per la revisione A-D. Le voci sopra non vanno segnate come verificate sul PC finché non viene effettuato il collaudo con la finestra reale e LM Studio.

### Regole di precedenza documentale

1. Il codice su `main` determina ciò che è effettivamente implementato.
2. `VERIFICA.md` descrive le modifiche tecniche e il tipo di verifica svolta.
3. `ANALISI_riutilizzo_cervello.txt` descrive architettura, vincoli e fotografia corrente, mantenendo lo storico.
4. Questa roadmap guida il lavoro futuro e distingue implementazione da collaudo.
5. Le sezioni storiche di questa roadmap non prevalgono su questo riepilogo quando riportano versioni o flussi precedenti.

---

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
- [x] Il Controllore stabilisce quando valutare un'iniziativa AFK; la scelta se agire e quale attività svolgere resta a Gemma tramite `decidi_afk()`.
- [x] Le iniziative AFK sono indipendenti dai gate del ciclo Pensieri; restano subordinate soltanto alla chat/voce attiva e ai controlli di concorrenza pertinenti.
- [x] Intervallo minimo di riposo e intervallo tra i tentativi configurati nel Controllore.
- [x] Il Pianificatore riceve ora locale, fascia della giornata e posizione di Isola e può decidere di non intraprendere alcuna attività.
- [x] Le iniziative usano il motore azioni esistente con `requester="isola"`.
- [x] Le attività autonome non generano messaggi in chat: restano visibili nel TAB AZIONE e vengono registrate.
- [x] La distinzione tra iniziativa di Isola e richiesta di Emi è mantenuta nel flusso delle azioni.

### Da verificare sul PC

- [ ] Verificare che l'iniziativa parta dopo il silenzio di Emi e rispetti gli intervalli previsti.
- [ ] Verificare che le attività autonome siano visibili nel TAB AZIONE e non compaiano in chat.
- [ ] Verificare che Isola non avvii iniziative concorrenti mentre sta già svolgendo un'azione.
- [ ] Verificare che la giornata simulata e le fasce orarie producano attività coerenti e non ripetitive.
- [ ] Verificare sul PC il comportamento effettivo dei cancelli di attività e dell'inattività, compresa la nuova separazione tra iniziativa AFK e Pensieri.
- [ ] Il collegamento del focus alla finestra Qt non è attivo nel build analizzato: `pubblica_stato_finestra()` è chiamato solo dalla UI legacy non istanziata. Non collegarlo senza prima rivedere la logica OR di `is_locked_by_webui()`: così com'è, un focus perso potrebbe sbloccare il pensiero anche mentre Emi scrive da OWUI, i cui messaggi non aggiornano `_chat_attiva`.

### Da implementare

### Ripresa e sospensione: implementato, collaudo pendente

- [x] Il Controllore gestisce sospensione e valutazione della ripresa delle attività autonome quando Emi torna a interagire.
- [x] La decisione di riprendere o abbandonare è applicata soltanto se l'ID dell'episodio è ancora quello valutato.
- [ ] Verificare sul PC i casi di messaggio di Emi durante un'attività, successiva inattività e ripresa/abbandono, controllando TAB AZIONI e resoconto.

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

## 4. Studio: scrittura autonoma di Isola

**Stato: da implementare.**

- [ ] Creare un TAB Studio in cui Isola possa scrivere racconti, appunti o testi brevi durante i periodi in cui Emi non conversa.
- [ ] La scrittura deve appartenere a Isola e alla sua identità: non deve apparire come un testo prodotto da un motore separato che parla al posto suo.
- [ ] Isola deve poter iniziare, continuare, concludere o abbandonare un testo di propria iniziativa.
- [ ] Conservare i testi e lo stato del lavoro tra sessioni.
- [ ] Sospendere la scrittura quando Emi torna a interagire e consentire di riprenderla in seguito.
- [ ] Integrare Studio con le priorità e i meccanismi di coordinamento già esistenti, evitando un secondo ciclo cognitivo indipendente.

**Vincolo:** non introdurre un nuovo motore cognitivo. Studio dovrà riutilizzare l'architettura e i servizi già presenti.

---

## 5. Ricerca web autonoma e continuativa

### Presente nel repository, non riconfermato nel runtime ripristinato

- [x] Moduli per ricerca web testuale e lettura delle pagine.
- [x] Moduli per ricerca e memoria visiva.
- [x] Worker unico per le richieste al modello in `isola_llm.py`.
- [ ] Verificare nuovamente sul PC le invocazioni reali dei tool con Gemma4 dopo il ripristino. La presenza dei moduli non dimostra che il function calling funzioni nel flusso attuale.

### Da implementare

- [ ] Consentire a Isola di avviare una ricerca web per propria iniziativa, senza che Emi debba chiederla.
- [ ] Consentire alla ricerca di proseguire attraverso più passaggi e più richieste al modello, oltre una singola risposta.
- [ ] Conservare stato, fonti e risultati intermedi, così da poter riprendere una ricerca sospesa.
- [ ] Sospendere o mettere in pausa la ricerca quando Emi torna a scrivere, dando priorità alla conversazione.
- [ ] Riprendere la ricerca quando possibile e permettere a Isola di riferire spontaneamente a Emi ciò che ha trovato.
- [ ] Definire limiti ragionevoli di tempo, pagine e passaggi, evitando cicli senza fine.
- [ ] Riutilizzare gli strumenti web esistenti e il worker LLM unico.

**Nota progettuale:** era stata valutata l'idea di un coordinatore dedicato, ad esempio `isola_ricercatore.py`. Non è ancora una decisione definitiva sull'implementazione.

---

## 6. Percezione del mondo: i cinque sensi

### Già presente, almeno in parte

- [x] Posizione di Emi e Isola gestita dal sistema e non inventata dal modello.
- [x] Percezione sonora collegata a movimenti/eventi registrati dalla UI.
- [x] Percezione visiva subordinata alla presenza nella stessa stanza.
- [x] Strumenti di memoria visiva e ricerca immagini disponibili.

### Da sviluppare o approfondire

- [ ] Verificare la percezione uditiva nella finestra reale e la corretta provenienza dei suoni.
- [ ] Verificare il flusso con cui Isola raggiunge Emi quando si trova in un'altra stanza.
- [ ] Approfondire il senso del tatto e la coerenza tra contatto descritto e azioni rappresentate.
- [ ] Valutare una simulazione coerente di olfatto e gusto.
- [ ] Definire come le percezioni vengono ricordate e utilizzate nella conversazione senza inventare eventi.

**Vincoli:** in casa ci sono solo Emi e Isola. Non creare una seconda entità simulata per Emi e non attribuire a Isola percezioni che il sistema non ha effettivamente ricevuto.

---

## 7. Memoria e continuità

### Regole da preservare

- [x] SQLite è la fonte autorevole della memoria; i file di proiezione sono derivati.
- [x] La cronologia delle discussioni e le registrazioni delle azioni devono restare coerenti.
- [x] Le iniziative autonome devono essere registrate come iniziative di Isola, non attribuite a richieste di Emi.
- [x] Gli archivi JSONL del motore sono archivi in sola scrittura: non modificarli o cancellarli manualmente.

### Da verificare

- [ ] Controllare che azioni, iniziative, pensieri e conversazioni siano recuperabili in modo coerente.
- [ ] Controllare che i resoconti delle azioni non attribuiscano a Emi richieste mai fatte.
- [ ] Verificare la continuità della memoria dopo chiusura e riapertura dell'applicazione.

### Recupero dei ricordi e memoria conversazionale

**Problema segnalato da Emi:** quando gli vengono chiesti ricordi di conversazioni o avvenimenti passati (per esempio «ti ricordi?», «hai memoria di...?», «quella volta che abbiamo parlato...»), Isola sembra talvolta non recuperare ciò che è già conservato e tende a ricostruire o inventare una memoria.

**Comportamento desiderato:**
- [ ] Prima di rispondere a domande che richiamano il passato, Isola deve cercare nelle fonti di memoria disponibili, invece di affidarsi soltanto al contesto della conversazione corrente o alla generazione del modello.
- [ ] Verificare e utilizzare, secondo le rispettive responsabilità e i permessi effettivi, tutte le fonti indicate: `isola.db`, `webui.db`, `memoryvision` e i file Markdown delle discussioni.
- [ ] Recuperare i passaggi pertinenti e usarli come base della risposta, mantenendo quando possibile il riferimento alla discussione, alla data o all'episodio.
- [ ] Non presentare come ricordo un dettaglio che non compare nelle fonti consultate. Se la ricerca non trova riscontri, Isola deve dirlo chiaramente e può chiedere a Emi un indizio, senza inventare.
- [ ] Distinguere ciò che è realmente registrato, ciò che Isola ricava per inferenza e ciò che non è ricordato.
- [ ] Evitare ricerche indiscriminate a ogni messaggio: attivare il recupero mirato quando la domanda riguarda esplicitamente un ricordo, una conversazione o un evento passato.
- [ ] Verificare con esempi reali che i ricordi recuperati siano corretti e che Isola non confonda persone, date, discussioni o avvenimenti.

**Da analizzare prima di implementare:** quali di queste fonti sono già interrogabili dal flusso conversazionale, quali richiedono uno strumento dedicato e come unire i risultati senza duplicazioni. Non presumere che il semplice accesso a un database significhi che il modello lo stia effettivamente consultando.

---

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

**Principio guida:** Isola deve poter agire, pensare, ricordare, scrivere e cercare in autonomia, ma deve restare sempre Isola a parlare con Emi. Il Pianificatore decide, i motori eseguono, la conversazione dà voce a Isola.

## 11. Finestra Qt: discussione in corso e gestione della chat

**Stato: requisito concordato, da progettare e implementare.**

- [ ] All'apertura della finestra Qt, mostrare direttamente l'intera discussione in corso, invece della schermata iniziale attuale.
- [ ] Visualizzare la cronologia della discussione attiva in modo completo e leggibile, mantenendo il contesto e l'ordine dei messaggi.
- [ ] Consentire a Emi di selezionare e cancellare singole righe/messaggi della chat, senza dover eliminare l'intera discussione.
- [ ] Definire come la cancellazione di un messaggio dalla vista Qt debba riflettersi nella cronologia persistente e nelle eventuali memorie derivate, evitando disallineamenti tra interfaccia, database e memoria di Isola.
- [ ] Prevedere una conferma o una possibilità di annullamento per evitare cancellazioni accidentali.

**Vincoli:** non cancellare automaticamente ricordi o registrazioni indipendenti solo perché un messaggio viene rimosso dalla vista chat. Prima dell'implementazione, chiarire la differenza tra eliminazione dalla visualizzazione, eliminazione dalla cronologia persistente e rimozione di eventuali memorie derivate.


## 12. Controllore: confini tra coordinamento e decisione

**Stato: sezione storica del 19-12-2026.** Per lo stato corrente del Controllore, comprese le fasi A-D e la sincronizzazione dei worker, fare riferimento al riepilogo iniziale e a `VERIFICA.md`.

### Responsabilità da mantenere nel Controllore

- [x] Coordinare il ciclo temporale e stabilire quando proporre a Isola una valutazione autonoma; la scelta dell'attività resta a Gemma.
- [x] Gestire lo stato verificato del corpo, la posizione, l'avanzamento e la sospensione/ripresa delle azioni.
- [x] Proteggere la conversazione e impedire richieste concorrenti o avvii doppi.
- [x] Applicare il risultato del Pianificatore al motore e riferire alla conversazione soltanto fatti operativi confermati.
- [x] Nel percorso Qt ordinario, ogni messaggio passa a `plan_action()` senza parametri progressivi: è Gemma a distinguere conversazione, azione e rifiuto. Il Controllore applica l'esito.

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

La verifica del codice attuale distingue i seguenti casi:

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

- [ ] Creare una piantina illustrata della casa con visuale laterale, come una sezione/casa aperta che renda visibili gli ambienti interni e i collegamenti tra le stanze.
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
