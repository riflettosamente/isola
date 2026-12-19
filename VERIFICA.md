# Aggiornamento architetturale e stato delle verifiche
**Aggiornato:** 19-12-2026  
**Riferimento:** branch `main`, dopo gli interventi su runtime Qt, Controllore e Pianificatore.  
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
- `isola_controllore.py` **1.0.8**: nessuna modifica per questa funzionalità.
- `isola_chat_ponte.py` **0.9.1**: Ponte limitato a sincronizzazione e riconoscimento delle interruzioni esplicite; non è un secondo ingresso decisionale.
- `isola_pianificatore.py` **0.15.4**: non riceve più il contesto dei rifiuti precedenti come vincolo per le nuove richieste.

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

La verifica dei callsite nel repository ha confermato che il percorso Qt ordinario avvia le richieste di Emi con `plan_action(..., fase_progressiva=False)` e `start_generated()`, mentre le iniziative H24 usano `decidi_afk()` e `start_afk()`. Non esiste un ingresso applicativo che crei episodi staged né un meccanismo che li ripristini dalla persistenza.

Il flusso staged è stato quindi rimosso in modo coordinato dai moduli `isola_azioni.py`, `isola_controllore.py`, `isola_pianificatore.py` e `isola_customtkinter.pyw`. Sono stati eliminati `start_staged()`, le funzioni di gestione delle fasi, `plan_next_phase()`, `judge_reply()`, la coda e i callback di rivalutazione, il chiarimento progressivo e gli stati/campi dedicati. `WAITING_EMI` e `resume_generated()` restano intatti: servono agli imprevisti delle azioni normali. Restano intatti anche `valuta_ripresa()` e il ciclo H24.

La cronologia dei passi completati non è più necessaria: le attività condivise ricavano i passi svolti dal piano corrente e dall'indice dell'episodio. Non sono stati modificati il comportamento delle azioni normali, la decisione unica di Gemma, le iniziative AFK/H24, la memoria o il pannello Pensieri.

## 6. Verifiche runtime ancora necessarie

Le seguenti modifiche sono state controllate nel contenuto di `main`, non eseguite da questa verifica:
- assenza di doppia interpretazione o doppia risposta tra Controllore e Ponte;
- prosecuzione di un'attività condivisa senza ripetere «insieme»;
- cambio effettivo di attività senza chiusura involontaria di quella precedente;
- percezione di rumori e audit della posizione mentre il Ponte non esegue il dispatch chat;
- comportamento AFK indipendente dai gate specifici dei Pensieri;
- funzionamento dei tool/function calling di Gemma4 dopo il ripristino del runtime.

Le prove già riferite da Emi restano: avvio, chat, TAB Pensieri, TAB Azioni e spostamenti tra stanze funzionanti; inoltre, dopo le correzioni di sincronizzazione, Isola ha riferito la stessa stanza mostrata da Posizione e Azioni. Non estendere queste conferme a funzioni non testate.

## 7. Prossimo ordine di lavoro

1. Prima completare sul PC le verifiche runtime dei file aggiornati, senza aggiungere altre modifiche architetturali nel frattempo.
2. Se i test confermano il comportamento, rimuovere in modo circoscritto il dispatch decisionale legacy del Ponte oppure mantenerlo solo se serve davvero la modalità standalone.
3. Completare la dismissione del sistema di rifiuti come meccanismo decisionale, preservando l'archivio storico.
4. Solo dopo, decidere se incorporare `isola_validazione_piano.py` nel Pianificatore e se eliminare i residui progressivi.

**Vincolo architetturale:** Gemma, con l'identità e il contesto di Isola, deve formulare le decisioni. Il Controllore deve occuparsi di stato, tempo, coordinamento ed esecuzione, non diventare un secondo giudice o un decisore sostitutivo.

---

# Analisi architetturale di isola_validazione_piano.py

**Repository:** `riflettosamente/isola` (branch `main`, commit `2e35350`)  
**File analizzati:** `isola_validazione_piano.py` (149 righe) e `isola_pianificatore.py` (863 righe, `PLANNER_VERSION = "v0.14.2-validazione-estratta"`)  
**Stato:** sola analisi, nessuna modifica al codice né al repository.

---

## 1. Ruolo effettivo di `isola_validazione_piano.py`

È un modulo di **validazione e normalizzazione strutturale pura**, privo di effetti collaterali: non chiama LM Studio, non esegue I/O su file e non modifica lo stato del Controllore o del motore azioni.

- **Unico importatore verificato**: in tutto il repository è importato esclusivamente da `isola_pianificatore.py` (righe 94–100), che importa `_clip` *(funzione privata)*, `sanitize_judgement`, `sanitize_ripresa`, `sanitize_step` e `validate_plan`.
- **Contenuto esportato**:
  - Costanti: `REFUSAL_CATEGORIES`, `ALLOWED_INTENTS`, `MAX_STEP_CHARS = 280`, `MAX_RESUME_STEPS = 6`.
  - Helper interni: `_clip()` (righe 24–25) e `_number()` (righe 28–33).
  - Funzioni pubbliche:
    - `sanitize_step()` (righe 36–51): normalizza un singolo passo (testo, durata, intent, oggetto, luogo).
    - `validate_plan()` (righe 54–129): normalizza un esito di `plan_action()` in piano eseguibile, risposta conversazionale/rifiuto oppure `None`.
    - `sanitize_judgement()` (righe 132–139): normalizza l'esito di `judge_reply()` (`risolto`, `annulla`, `non_correlato`).
    - `sanitize_ripresa()` (righe 142–149): normalizza l'esito di `valuta_ripresa()` (`riprendi`, `abbandona`).

---

## 2. Controlli puramente tecnici vs. regole con impatto decisionale/semantico

La maggior parte del modulo è **tecnica**, ma non è interamente neutra.

### Controlli puramente tecnici
- Verifica del tipo `dict` e scarto dell'output se malformato (`None`) — `sanitize_step:39`, `validate_plan:64`, `sanitize_judgement:133`, `sanitize_ripresa:144`.
- Compressione spazi e taglio lunghezza stringhe con `_clip()` (`MAX_STEP_CHARS`, limiti 60/80/160/300/400) e massimo numero di elementi (`passi[:max_steps]`, `condizioni[:3]`, `passi_dopo[:MAX_RESUME_STEPS]`).
- Conversione numerica sicura e clamping con `_number()` (`durata` in `[1.0, 30.0]`, `probabilita` in `[0.1, 0.6]`).
- Eliminazione dei passi con testo vuoto (`sanitize_step:42-43`) e verifica che `len(steps) >= min_steps` (`validate_plan:93-94`).

### Regole con effetto decisionale, semantico o di alterazione silenziosa
- **Valutazione booleana lassa (`truthiness`) su `azione`** (`validate_plan:66`): `if not raw.get("azione"):` accetta qualsiasi valore *truthy* (ad esempio una stringa `"false"` generata per errore dal modello verrebbe trattata come `True` e potrebbe avviare un'azione negata, se accompagnata da `passi`). In `isola_pianificatore.py:230-232`, `sanitize_afk()` applica invece un controllo stretto `isinstance(azione, bool)`.
- **Valutazione booleana lassa su `condivisa`** (`validate_plan:100`): `bool(raw.get("condivisa", False))` presenta la stessa asimmetria rispetto al controllo booleano stretto.
- **Sovrascrittura dei rifiuti di Isola** (`validate_plan:69-76`): se `raw.get("rifiuto")` è valorizzato, il testo originale del modello viene **sempre sostituito** dalla stringa fissa `"non_accettata"`; se `categoria` manca o non appartiene a `REFUSAL_CATEGORIES`, viene forzata a `"PRINCIPIO"`; se `rivalutabile` manca, viene assunto `True` di default. Si tratta di scelte di classificazione/politica implicite, non di pura sanitizzazione sintattica.
- **Fallback testuale su `obiettivo`** (`validate_plan:98`): se il modello lascia `obiettivo` vuoto, viene imposto `"Compiere l'azione"`.
- **Declassamento silenzioso di `intent`** (`sanitize_step:48`): ogni intent non presente in `ALLOWED_INTENTS` viene riscritto in `"altro"` senza segnalazione.
- **Azzeramento della nota in `sanitize_judgement()`** (`riga 138`): se `esito != "risolto"`, l'eventuale `nota` fornita dal modello viene scartata silenziosamente (`""`).
- **Scarto silenzioso verso fallback del chiamante in `sanitize_ripresa()`** (`righe 146-149`): qualunque valore fuori da `("riprendi", "abbandona")` restituisce `None`, e come documentato in `isola_pianificatore.py:826-828` il Controllore traduce `None` in `"riprendi"` (bias implicito verso la ripresa dell'attività).
- **Costruzione di `imprevisto` poi resa inerte** (`validate_plan:107-128`): il modulo valida e costruisce `plan["imprevisto"]` (con default `probabilita=0.3`, vincolo `1 <= after <= len(steps) - 1`), ma `isola_pianificatore.py:605` lo sovrascrive subito con `plan["imprevisto"] = None`.

---

## 3. Come condiziona il comportamento di `isola_pianificatore.py`

1. **`plan_action()` (`isola_pianificatore.py:598-621`) → `sanitize_plan()` (`346-366`) → `validate_plan()`**:
   - `sanitize_plan()` aggiunge soltanto il `LOGGER.warning` in caso di troncamento dei passi oltre `max_steps` e poi delega a `validate_plan()`.
   - Subito dopo (`riga 605`), `plan_action()` annulla comunque `plan["imprevisto"] = None`, rendendo inattiva la sezione `imprevisto` appena validata.
   - Se `validate_plan()` restituisce `None` (es. meno di `min_steps` validi), il Pianificatore logga `"piano scartato perché non valido"` e ritorna `None` (flusso che ricade su chat/nessuna azione nel Controllore).
2. **`plan_next_phase()` (`isola_pianificatore.py:762-785`)**:
   - Usa `sanitize_step()` (riga 775) e applica `[:3]` direttamente, **ma valida `esito` (`completato`, `chiarimento`, `continua`) inline dentro `isola_pianificatore.py`**.
3. **`judge_reply()` (`isola_pianificatore.py:808`)**:
   - Delega integralmente il risultato di `_ask_json()` a `sanitize_judgement()`.
4. **`valuta_ripresa()` (`isola_pianificatore.py:863`)**:
   - Delega integralmente il risultato a `sanitize_ripresa()`; eventuali errori o risposte non ammesse diventano `None` (interpretato come `"riprendi"` dal chiamante).
5. **Asimmetria con `decidi_afk()` (`isola_pianificatore.py:663`)**:
   - `decidi_afk()` non usa `isola_validazione_piano.py` ma chiama `sanitize_afk()` (`isola_pianificatore.py:211-242`), che applica controlli di tipo più rigorosi (`isinstance(azione, bool)` e rifiuto di `decisione` non valida).

Ne risulta una **validazione spaccata a metà tra due file**: parte in `isola_validazione_piano.py` e parte inline in `isola_pianificatore.py`, con standard di rigore disomogenei.

---

## 4. Mantenere separato o incorporare nel Pianificatore?

- **Pro del mantenimento separato**: assenza di dipendenze da `requests`/rete/logger e facilità di test unitari puri. **Limite verificato oggi**: la cartella `tests/` non è più nel repository (rimossa in `a6ab345`), esiste un solo importatore (`isola_pianificatore.py`), viene importata la funzione privata `_clip`, e la logica pura risulta comunque divisa tra i due file (`sanitize_afk` e `plan_next_phase` sono già rimasti nel Pianificatore).
- **Pro dell'incorporazione nel Pianificatore**: elimina un file con singolo consumatore, elimina l'import del simbolo privato `_clip`, ricompone in un unico punto tutta la validazione degli output di `IsolaPlanner` e rende più semplice uniformare i controlli (ad es. `isinstance(..., bool)` sia su `sanitize_afk` sia su `validate_plan`), mantenendo al 100% le stesse protezioni strutturali perché le funzioni restano comunque pure e senza effetti collaterali.

---

## 5. Coerenza con il principio «Isola unica entità decisionale»

- **Fatto verificato**: `isola_validazione_piano.py` **non è un secondo cervello**. Non formula intenzioni, non chiama LLM, non decide se parlare o agire e non si sostituisce al ragionamento di Gemma 4 / Isola.
- **Scostamenti limitati ma reali** rispetto alla massima trasparenza decisionale:
  - Le sovrascritture silenziose di `validate_plan()` (`rifiuto="non_accettata"`, `categoria="PRINCIPIO"`, `rivalutabile=True`, `obiettivo="Compiere l'azione"`) possono alterare o uniformare forzatamente ciò che il modello ha espresso.
  - La *truthiness* su `azione` (`validate_plan:66`) espone al rischio teorico che una risposta malformata avvii un'azione non voluta.
  - La regola di ripresa (`valuta_ripresa()` → `None` interpretato come `"riprendi"`) è un fallback operativo del contratto Pianificatore/Controllore, non di `isola_validazione_piano.py`.
- Il **vero punto architetturale da presidiare** rispetto al principio dell'unica entità decisionale non è `isola_validazione_piano.py`, bensì il confine tra `IsolaPlanner` (i suoi prompt di sistema e `self.charter`) e la Conversazione/Controllore (soprattutto nel passaggio dal tool-calling nativo alla pianificazione fisica).

---

## 6. Raccomandazione motivata

**Raccomandazione: incorporare `isola_validazione_piano.py` in `isola_pianificatore.py`** (in una futura modifica circoscritta, solo dopo approvazione).

**Motivazione basata sul codice:**
1. Oggi il modulo ha **149 righe**, **un solo importatore** (`isola_pianificatore.py`) e **nessuna suite di test separata** che lo importi autonomamente; tenerlo esterno aggiunge indirezione senza un reale riuso trasversale.
2. La separazione è già incompleta (`sanitize_afk()` e parte della validazione di `plan_next_phase()` vivono già in `isola_pianificatore.py`) e ha prodotto **incoerenze verificabili** (controllo booleano stretto in `sanitize_afk` vs. *truthiness* in `validate_plan`, import della funzione privata `_clip`, blocco `imprevisto` validato e subito azzerato).
3. Incorporandolo come sezione di funzioni pure interne al Pianificatore **si conservano tutte le protezioni tecniche** (clipping, clamping numerico, limiti passi, scarto di JSON invalidi) e, quando si approverà l'intervento, si potranno correggere in modo chirurgico e uniforme le piccole forzature silenziose (`azione` booleana stretta, preservazione del testo originale del rifiuto, rimozione del ramo `imprevisto` inerte).

*(Alternativa valida solo se si decide di ripristinare una suite di test unitari dedicati senza importare `requests`: mantenere il file separato, ma allora completare la separazione spostandovi anche `sanitize_afk()` e la validazione di `plan_next_phase()`, rendendo pubblico `clip`, e rimuovendo le regole di fallback silenziose.)*


---

## 7. Pulizia del flusso progressivo staged (19-12-2026)

### Moduli modificati

- `isola_azioni.py`: rimossi `start_staged()`, `append_phase()`, `wait_staged_for_emi()`, `resume_staged_decision()`, `finish_staged()`, il confronto lessicale delle fasi e gli stati/campi usati soltanto dal percorso progressivo. Il completamento delle azioni normali continua a passare da `_complete_episode()`.
- `isola_controllore.py`: rimossi coda, callback, retry, applicazione delle decisioni progressive, gestione dell'evento `PHASE_COMPLETED` e interpretazione dei chiarimenti progressivi. Restano i meccanismi generali di sospensione/ripresa e `WAITING_EMI`.
- `isola_pianificatore.py`: rimossi `plan_next_phase()` e `judge_reply()`; resta `valuta_ripresa()`, distinta e necessaria alla ripresa delle iniziative autonome.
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
