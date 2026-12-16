# ROADMAP ISOLA

**Aggiornata:** 16-12-2026  
**Repository:** [riflettosamente/isola](https://github.com/riflettosamente/isola)

Questo documento è il registro operativo condiviso del progetto. Serve a distinguere il codice presente, le verifiche pratiche ancora necessarie e le funzioni concordate ma non ancora realizzate.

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
- [x] Il Controllore decide quando tentare un'iniziativa, usando il proprio tick e i cancelli di attività esistenti.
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
- [ ] Verificare che la perdita di focus o la minimizzazione della finestra non attivino autonomamente il pensiero in modo indipendente dal silenzio di Emi. Il comportamento di `isola_cognizione.is_locked_by_webui()` va analizzato: attualmente il focus della finestra può influire sullo sblocco.

### Da implementare

- [ ] FASE 2: sospensione o interruzione ordinata dell'attività autonoma quando Emi torna a scrivere, e ripresa quando torna inattivo, senza perdere lo stato dell'attività.
- [ ] Definire e verificare la gestione delle attività autonome che restano in corso quando arriva un nuovo messaggio di Emi.

---

## 2. Azioni di Isola

### Implementato

- [x] Pianificazione delle azioni attraverso il Pianificatore e il motore azioni esistente.
- [x] Azioni progressive: obiettivo generale, prima fase e rivalutazione al termine di ogni fase.
- [x] TAB AZIONE con obiettivo, passaggi decisi e stato dell'episodio.
- [x] Le iniziative autonome sono distinte dalle richieste di Emi.
- [x] Le attività con `requester="isola"` non producono messaggi automatici in chat.
- [x] Rientro verso la stanza di partenza previsto come passo dell'episodio quando applicabile.
- [x] Registro delle azioni utilizzato per evitare che la conversazione dichiari completate azioni mai eseguite.
- [x] Controlli di coerenza e limiti contro sequenze progressive ripetitive o non pertinenti.

### Da verificare sul PC

- [ ] Eseguire richieste reali composte da più fasi e controllare che ogni fase venga rivalutata correttamente.
- [ ] Verificare spostamenti, destinazioni e aggiornamento della posizione di Isola.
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

- [ ] Provare una conversazione ordinaria e una richiesta d'azione.
- [ ] Provare un rifiuto e un chiarimento.
- [ ] Provare un'azione con più passaggi e la relativa conclusione.
- [ ] Ripetere il caso del contatto della mano con il viso: la risposta deve risultare naturale e coerente con la voce di Isola, non una spiegazione tecnica del Pianificatore.
- [ ] Controllare che la conversazione resti spontanea e non diventi una sequenza meccanica di conferme e resoconti.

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

### Già disponibile

- [x] Strumento di ricerca web testuale.
- [x] Strumento di lettura delle pagine web.
- [x] Strumenti per ricerca e memoria visiva.
- [x] Gestione delle richieste al modello tramite il worker unico di `isola_llm.py`.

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

---

## 8. Regole di lavoro e aggiornamento della roadmap

1. Aggiornare questa roadmap quando una funzione viene implementata, corretta o verificata.
2. Non spostare una voce in "completato" solo perché il codice è stato modificato o i test con stub sono verdi.
3. Distinguere sempre test automatici, verifica statica, prova con LM Studio e prova pratica sul PC di Emi.
4. Le modifiche non ancora provate sul PC restano nella sezione "Da verificare".
5. Prima di introdurre nuovi moduli o motori, verificare se la funzione può essere realizzata riutilizzando quelli esistenti.
6. Le idee future non diventano attività da implementare senza una decisione esplicita di Emi.
7. Arena e assistente devono aggiornare questo stesso documento, evitando roadmap parallele e stati discordanti.

## 9. Nota sullo stato delle versioni

La documentazione tecnica `ANALISI_riutilizzo_cervello.txt` presente nel repository riporta la versione 2.26.0 del 15-12-2026. Questa roadmap registra anche le modifiche successive discusse il 16-12-2026, in particolare la separazione tra decisioni del Pianificatore e voce conversazionale di Isola.

Prima di considerare allineata tutta la documentazione, verificare con Arena le versioni effettivamente presenti nei file e aggiornare l'analisi tecnica senza sovrascrivere informazioni ancora valide.

---

**Principio guida:** Isola deve poter agire, pensare, ricordare, scrivere e cercare in autonomia, ma deve restare sempre Isola a parlare con Emi. Il Pianificatore decide, i motori eseguono, la conversazione dà voce a Isola.
