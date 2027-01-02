"""
isola_customtkinter.pyw — Shell di avvio di Isola
version: 1.10.3

1.10.3 — DNA FONDATIVO ISOLATO PER IL PIANIFICATORE
  Il Pianificatore riusa la cache condivisa ma riceve soltanto i prompt
  fondativi, senza i moduli contestuali 03, 05 e 07.

1.10.2 — INTERRUZIONI WEB NON PIÙ REGISTRATE COME CONCLUSIONI
  Le chiusure imposte dal runtime usano RICERCA_INTERROTTA;
  soltanto la conclusione esplicita di Isola produce CONCLUSA.


1.10.1 — CONTINUITÀ E TITOLI DELLE RICERCHE WEB
  Richiede una consultazione recente dell'indice prima di avviare o riprendere;
  Gemma4 propone un titolo breve distinto dalla motivazione originale.

1.10.0 — CONTINUITÀ DELLE ATTIVITÀ NELLA CHAT
  Fornisce al Controllore l'ultima attività AFK/Giardino o Ricerca Web,
  scegliendo la più recente dagli archivi già esistenti in sola lettura.

1.9.9 — DEDUPLICAZIONE DELLE SENSAZIONI
  Il percorso AFK seleziona schede pertinenti sull'intero registro attivo;
  rimuove l'intestazione Markdown e non riaccoda paragrafi già presenti.

1.9.8 — PREFERITI CON METADATI MANUALI
  La tool dei metadati distingue il dominio raggiungibile con contenuto
  non leggibile: Isola può chiedere a Emi i campi mancanti e salvare il link.

1.9.7 — FASE E SOGGETTO DELL'AZIONE PER L'AVATAR
  La tool seleziona_ritratto richiede anche fase temporale e soggetto
  dell'azione, per evitare di rappresentare intenzioni come fatti.

1.9.6 — PARAMETRI CHAT NELLA SELEZIONE DEL RITRATTO
  La tool seleziona_ritratto riceve il file scelto e i cinque valori
  interpretati dalla chat, separati dai metadati dell'immagine.

1.9.5 — LETTORE DI CODA CONDIVISO
  CicloPonte usa _ultime_righe_file() da isola_memoria.py per la retention
  degli archivi evento, senza cambiare contenuto o limite.

1.9.4 — DIAGNOSTICA DEL CONSUMO DEGLI EVENTI AMBIENTALI
  Gli errori nel consumo degli eventi ambientali vengono registrati, mantenendo invariati i rami di ritorno e la precedenza delle attività in corso.

1.9.3 — INVENTARIO STRUTTURATO DEI PARAMETRI DEL VOLTO
  Passa a Conversazione l'inventario reale dei ritratti come contesto leggibile,
  senza inserire 225 nomi nell'enum dello schema tool.

1.9.2 — SELEZIONE DIRETTA DEL RITRATTO DA PARTE DI GEMMA4
  Esponeva i nomi reali dei file volto come scelte vincolate dello strumento.

1.9.1 — RICERCA TEMATICA MEMORYVISION
  Chiarisce la distinzione tra ricerca del contenuto delle immagini,
  conteggio dell'inventario e osservazione diretta di un file specifico.

1.9.0 — ELENCO COMPLETO DELLE RICERCHE CONCLUSE
  Registra uno strumento read-only dedicato, distinto dalla ricerca tematica,
  che restituisce tutte le ricerche con conclusioni persistite.

1.8.99 — COMPILAZIONE VERIFICABILE DEI METADATI PREFERITI
  Isola propone nome, categoria e descrizione tramite Gemma4 dopo aver letto
  il contenuto reale della pagina; il salvataggio resta esplicito.

1.8.98 — ARCHIVIO SITI WEB PREFERITI
  Collega l'archivio persistente dei preferiti alla UI e agli strumenti di Isola.

1.8.97 — CONSULTAZIONE STORICA WEB DALLA CHAT\n  Registra strumenti read-only per cercare le ricerche archiviate e leggerne\n  il dossier completo senza riprendere o alterare sessioni.\n\n1.8.96 — ORDINE DI DEFINIZIONE DEL TOOL DI LETTURA WEB
  Definisce il wrapper con memoria delle fonti prima di registrare gli strumenti,
  evitando UnboundLocalError durante la costruzione della shell.

1.8.95 — ESITO SPECIFICO DELLA RICERCA WEB AFK
  Mantiene la classificazione di ricerca senza conclusione esplicita anche
  quando il valore iniziale dello stato è già impostato come non completato.

1.8.93 — DECISIONI E RESOCONTI DELLE ATTIVITÀ DIGITALI AFK
  Registra anche le scelte senza iniziativa; assegna un ID episodio alle
  attività Web e MemoryVision e conserva l'esito digitale nello storico SQLite.

1.8.92 — CONTINUITÀ DELLA RICERCA WEB E RISPOSTE COMPATTE
  Gli strumenti restituiscono riepiloghi limitati, conservano l'obiettivo iniziale,
  consentono il recupero mirato di una pagina e registrano esito e nuove piste.

1.8.90 — CONTINUITÀ DEI RACCONTI NEL CICLO AFK
  La scelta di proseguire trasporta l'ID del progetto fino alla lettura mirata;
  le nuove proposte ricevono il contesto dei racconti già aperti.

1.8.89 — TRACCIAMENTO DEL MOTIVO E DELLA VALUTAZIONE DELLE PAGINE WEB
  Ogni apertura registra il motivo scelto da Isola; una valutazione successiva
  associa alla stessa pagina l'esito e l'informazione ritenuta valida.

1.8.88 — CONSEGNA DISTINTA DEI MATERIALI DEL GIARDINO
  Un progetto appena avviato senza testo consultato non viene trattato
  come materiale cognitivo rifiutato né come coda piena.

1.8.87 — RICERCA WEB AFK NEL CICLO CONVERSAZIONALE
  L'attività autonoma usa Conversazione senza cronologia o persistenza chat;
  la sessione e lo standby vengono aperti dal tool scelto da Isola, non dal wrapper.

1.8.86 — USCITA SICURA DAL CONTESTO RICERCA WEB
  Il Controllore rilascia sempre lo standby dei Pensieri anche se la
  persistenza della conclusione della ricerca fallisce; gli errori sono loggati.

1.8.85 — ESITI VERIFICATI DELLE CONSULTAZIONI MEMORYVISION AFK
  Registra l'avvio dopo i controlli preliminari, distingue l'assenza di
  risultati da una consultazione riuscita e salva i conteggi pixel/note.

1.8.84 — CONTESTO AUTOBIOGRAFICO E MOTIVAZIONI AFK RECENTI
  Le decisioni ricevono memoria recente in ordine inverso e le motivazioni
  delle scelte precedenti, senza trasformarle in vincoli.

1.8.83 — SCELTA AFK NON VINCOLATA DALLO STATO CORPOREO
  Confronta entrambe le posizioni corporee con la matrice secondaria,
  registra gli stati mancanti/non validi e tratta la frase in chat
  soltanto come segnale euristico, mai come prova della posizione.

1.8.81 — DISPATCH AFK DI WEB E MEMORYVISION
  Le decisioni AFK possono avviare Ricerca Web con arrivo in Biblioteca,
  sessione e consultazione di una pagina, oppure esplorare MemoryVision
  tramite inventario e VLM locale. La categoria accompagna l'episodio.

1.8.80 — REPORT AFK SOLO NEGLI ARCHIVI OPERATIVI
  Esegue un inventario all'avvio, informa Isola al primo turno e registra
  lo strumento dedicato al controllo esplicito richiesto da Emi.

1.8.78 — PENSIERI EVOLUTIVI E RIPRESA DELLA RICERCA WEB
  Aggiunti strumenti per aggiornare i pensieri autentici di Isola e
  recuperare il contesto compatto della sessione; la chiusura automatica
  al cambio stanza viene collegata al Controllore.

1.8.77 — STRUMENTI DEDICATI ALLA RICERCA WEB IN BIBLIOTECA
  Isola può aprire una sessione di ricerca motivata, cercare, leggere pagine,
  osservare immagini e concludere; ogni passaggio è registrato nell'archivio
  JSONL esistente e la sessione governa lo standby dei Pensieri.

1.8.76 — PIANI MULTI-PASSO PER LE ATTIVITÀ AFK GENERICHE
  La decisione AFK passa al motore la sequenza scelta da Gemma solo per
  le attività generiche; il Giardino mantiene il worker dedicato.

1.8.75 — STORICO OPERATIVO RECENTE NELLE DECISIONI AFK
  La decisione autonoma riceve gli ultimi esiti AFK strutturati da SQLite,
  così può riconoscere ciò che ha appena svolto e scegliere come proseguire.

1.8.74 — AUTONOMIA DEGLI STRUMENTI MEMORYVISION IN CHAT
  Le descrizioni degli strumenti visivi chiariscono che Isola può consultarli,
  osservare immagini e cercare/conservare nuovi riferimenti anche di propria
  iniziativa. Schemi, parametri e handler restano invariati.

1.8.73 — RICONCILIAZIONE DEI RACCONTI COMPLETATI CON LE ATTIVITÀ CONDIVISE
  Un residuo condiviso che nomina esattamente un racconto COMPLETATO nel
  Giardino viene conservato come storico interrotto, così non blocca nuove
  iniziative AFK. I progetti omonimi ancora attivi impediscono la riconciliazione.

1.8.72 — DESCRIZIONE ESSENZIALE DEL TOOL RITRATTO
  Allinea la descrizione dello strumento alla formulazione breve del probe
  LM Studio; schema, parametro obbligatorio e handler restano invariati.

1.8.70 — HANDOFF ANCHE PER LE INIZIATIVE FISICHE DI ISOLA
  La porta operativa distingue le richieste di Emi dalle intenzioni
  concrete e immediate che Isola sceglie durante la conversazione.

1.8.69 — STATO ATTIVITÀ ESPLICITO NEL CONTESTO AFK
  Il residuo interrotto viene etichettato come storico, non come attività aperta.

1.8.68 — STORICO DELLE ATTIVITÀ CONDIVISE INTERROTTE
  Il contesto AFK può vedere il residuo interrotto e il motivo del passaggio,
  senza proporlo come attività attualmente in corso.

1.8.67 — TIMESTAMP DELLE BATTUTE NEL CONTESTO AFK
  Le ultime battute includono il timestamp SQLite originale, senza
  aumentare il numero di messaggi o il limite di contesto.

1.8.66 — RICONCILIAZIONE DEGLI STATI CORPOREI E CONDIVISI
  AFK riceve stanza e timestamp degli stati; residui spazialmente
  incompatibili vengono interrotti prima di poter bloccare una nuova attività.

1.8.65 — SCHEMA DELLA PORTA OPERATIVA
  Le descrizioni dei campi includono sia i gesti fisici sia la conclusione
  esplicita di un'attività condivisa.


1.8.64 — CHIUSURA ESPLICITA DELLE ATTIVITÀ CONDIVISE
  La porta operativa comprende anche la dichiarazione esplicita di fine
  dell'attività condivisa attualmente aperta, senza rivalutare ogni chat.


1.8.63 — PORTA OPERATIVA DALLA CHAT
  Registra richiedi_azione soltanto quando Pianificatore e motore azioni
  sono disponibili. Lo strumento consegna una proposta, non esegue gesti.


1.8.62 — AVVIO AUTONOMO DI NUOVI RACCONTI
  Il worker AFK può iniziare un progetto narrativo direttamente dai materiali
  interiori, verificarne le fonti e proseguire subito con l’ideazione.

1.8.61 — PRECARICAMENTO RAM DI DIARI E PROMPT
  Avvio con precaricamento dei Markdown e dei prompt condivisi.

1.8.60 — COMMIT NARRATIVI E TRACCE POST-SALVATAGGIO
  Salvataggio del manoscritto e registrazione dell'attività condividono
  un'unica operazione AFK autorizzata; il risultato persistito resta
  tracciato anche se Emi interrompe subito dopo.

1.8.59 — REVISIONE MIRATA E FEEDBACK COERENTE
  Il messaggio operativo distingue la revisione mirata dalla revisione integrale.
  Registra la decisione dopo l'avvio confermato, libera il pianificatore
  prima della consultazione lunga e conserva l'interruzione del worker.

1.8.57 — REVISIONE MIRATA DEI RACCONTI
  Il worker applica la sostituzione locale quando Isola ha scelto un blocco verificato;
  la rilettura comparativa successiva continua a riguardare l'intero manoscritto.

1.8.56 — FEEDBACK PERSISTENTE SULLE NOTE DI EMI
  La lettura, la valutazione in corso e gli impedimenti sono registrati nell'archivio;
  un esito non disponibile resta spiegato e può essere ripreso senza bloccare il racconto.

1.8.55 — NOTE DI EMI NON BLOCCANTI
  Isola valuta le note e prosegue il lavoro senza attendere un eventuale confronto;
  anche le valutazioni non disponibili non fermano la scrittura già possibile.

1.8.54 — TRACCIABILITÀ DELLA SEZIONE NARRATIVA
  Registro Attività e pannello del Giardino mostrano la sezione sviluppata
  sia nella scrittura proposta sia dopo il salvataggio del passaggio.

1.8.53 — FASI NARRATIVE SEPARATE
  Dopo il salvataggio del dossier di ideazione il worker termina la consultazione;
  la scrittura del manoscritto avviene in una successiva attività del Giardino.

1.8.52 — REPORT E GATE DELLE OPERAZIONI DEL GIARDINO
  Il worker dichiara gli esiti non disponibili per appunti e immagini;
  le operazioni narrative secondarie ricevono il gate AFK dedicato.

1.8.51 — OSSERVAZIONE AUTONOMA DELLE IMMAGINI DEL GIARDINO
  Il worker usa il VLM già collegato a IsolaLLM per descrivere i pixel;
  il Motore Cognitivo formula separatamente l'impressione personale.
  Scheda immagine e registro Attività vengono salvati sotto il gate AFK.

1.8.50 — AGGIORNAMENTO INFORMATO DEGLI APPUNTI
  Prima di aggiungere un frammento, Isola riceve anche il contenuto
  delle schede esistenti, non soltanto i loro titoli.

1.8.49 — APPUNTI AUTONOMI NEL REGISTRO DELLE SENSAZIONI
  Il worker instrada annotazione, creazione e aggiornamento di appunti
  nel taccuino di Isola, senza convertirli in suggestioni o racconti.

1.8.48 — INTENTO DEL GIARDINO DICHIARATO DAL PIANIFICATORE
  Il worker instrada la creazione di una nuova suggestione usando il campo
  strutturato giardino_intento, senza cercare parole nella frase AFK.
  La consultazione e il ciclo di rielaborazione esistenti restano invariati.

1.8.47 — CREAZIONE AUTONOMA DI NUOVE SUGGESTIONI
  Le iniziative AFK esplicitamente orientate a creare una suggestione
  raccolgono un dossier, formulano una proposta e la salvano nel Giardino.
  L'assenza di fonti o di una proposta valida resta un esito non completato.

1.8.46 — AUTORIZZAZIONE TEMPORALE DEL LAVORO NARRATIVO AFK
  Il worker passa al Motore Cognitivo un'autorizzazione circoscritta al
  Giardino, sempre accompagnata dal controllo di annullamento dell'episodio.
  Gli esiti non disponibili di valutazione, ideazione e scrittura diventano
  visibili nel pannello Attività.

1.8.45 — RISULTATO NARRATIVO COMPLETO E USCITA PULITA
  La sessione AFK conserva nel risultato anche progetto, ideazione e
  primo passaggio effettivamente salvati; la cancellazione prima della
  creazione evita di trattare il ritorno di Emi come errore tecnico.

1.8.44 — CONTESTO AFK DEL GIARDINO E PRIMO PASSAGGIO NARRATIVO
  La decisione AFK riceve il riepilogo dei materiali creativi attivi.
  Dopo una scelta sviluppa, ideazione e primo passaggio possono essere
  completati nella stessa consultazione, con i controlli dell’Archivio.

1.8.43 — RETRY REPORT GIARDINO CON IDENTITÀ EPISODIO
  Il retry non dipende dal successo della registrazione in memoria:
  usa il fallback del Controllore e verifica che l'episodio corrente
  abbia ancora lo stesso ID restituito dall'avvio AFK.

1.8.42 — CONSEGNA REPORT DOPO LA CONSULTAZIONE DEL GIARDINO
  Dopo la registrazione dello snapshot AFK, riprova il report se il
  passo Qt era già terminato mentre il worker Giardino era ancora attivo.

1.8.41 — REPORT IN CHAT DEL RIPOSO AUTONOMO AFK
  Quando Isola sceglie davvero di non iniziare un'attività nel tempo libero,
  accoda alla voce AFK esistente un breve messaggio colloquiale in chat,
  usando frase e motivazione già mostrate nel TAB AZIONE.

1.8.40 — RETENTION DEGLI ARCHIVI EVENTO
  La shell conserva solo le ultime 500 righe dei log posizione e rifiuti,
  leggendo la coda del file senza caricare tutto lo storico.

1.8.38 — MOTIVAZIONE DELLE DECISIONI AFK
  Conserva la motivazione di Gemma nella memoria AFK e distingue nel log
  il riposo scelto, l'attività incompleta e il rifiuto del motore.

1.8.37 — VALIDAZIONE FINALE ATOMICA
  Archivio registra esito e attività insieme, propagando episode_id; rimossa la seconda scrittura dal worker.

1.8.36 — RICHIESTA DI VALIDAZIONE ATOMICA
  La riflessione, il cambio fase e il registro Attività vengono salvati come un'unica operazione compensabile.
  Corregge il parametro materiale nel completamento e i separatori testuali.
  La riflessione di Isola può chiedere all'Archivio l'ingresso in VALIDAZIONE.

1.8.33 — VALIDAZIONE FINALE DEI RACCONTI
  In fase VALIDAZIONE il ciclo AFK esegue il controllo editoriale completo,
  registra l'esito nell'Archivio e completa il racconto solo se positivo.

1.8.32 — AUTORIZZAZIONE ATOMICA DELLE SCRITTURE DEL GIARDINO
  Ogni modifica documentale, registrazione e consegna cognitiva passa
  dal Controllore; messaggi e scritture si serializzano su un gate breve,
  che non viene mantenuto durante letture o generazioni.

1.8.31 — SEPARAZIONE DEL CICLO CONSULTAZIONE/EPISODIO FISICO
  La consultazione mantiene il contesto operativo del Giardino anche se
  il passo fisico Qt termina prima. Il worker prosegue finché l'episodio
  non viene sostituito o annullato; il contesto viene rilasciato nel finally.

1.8.30 — INTERRUZIONE COERENTE DELLE CONSULTAZIONI AFK
  Il ritorno di Emi annulla l'episodio AFK Giardino sotto il lock del
  Controllore; AFK OFF non tronca attività già avviate. Gli esiti senza
  materiale leggibile e gli errori mantengono uno stato osservabile.

1.8.29 — VALUTAZIONE AFK DELLE NOTE DI EMI
  Il ciclo AFK valuta i contributi pendenti prima di ideazione o scrittura.

1.8.28 — CICLO AUTORIALE CONTINUATIVO
  Dopo la rilettura critica integra una riflessione persistente e il prossimo intervento.

1.8.27 — IDEAZIONE DEL PROGETTO NARRATIVO
  Il ciclo AFK sviluppa i progetti INNESCO/IDEAZIONE prima della scrittura.

1.8.26 — DALLA SUGGESTIONE AL PROGETTO NARRATIVO
  Quando Isola sceglie «sviluppa», crea un nuovo progetto INNESCO collegato
  alla suggestione originale, senza iniziare la stesura del racconto.

1.8.25 — RILETTURA COMPARATIVA DELLA REVISIONE
  Dopo il salvataggio, confronta nuova stesura, versione precedente e critica;
  registra l'esito una sola volta senza avviare una seconda riscrittura.

1.8.24 — REVISIONE AUTORIALE DEL MANOSCRITTO
  Una critica pendente in fase REVISIONE avvia una sola revisione integrale,
  con verifica di annullamento prima del salvataggio e snapshot precedente.

1.8.23 — RILETTURA CRITICA DOPO LA SCRITTURA
  Dopo aver salvato un passaggio, rilegge il manoscritto effettivo, registra
  l'esito e non avvia una seconda scrittura nella stessa iniziativa.

1.8.21 — AUTOVALUTAZIONE COMPARATIVA DELLE SUGGESTIONI
  Se Isola decide rielabora, prepara una nuova stesura, conserva la versione
  precedente e salva solo dopo i controlli di coerenza e cancellazione.

1.8.19 — VALUTAZIONE AUTONOMA DELLE SUGGESTIONI
  Dopo la lettura di una suggestione, Isola rilegge il dossier completo,
  formula una decisione con il Motore Cognitivo e la registra nell'archivio.
  Le fasi sono visibili nell'attività del Giardino e nel registro persistente.

1.8.18 — CONSEGNA DEL MATERIALE AL MOTORE COGNITIVO
  Dopo la lettura riuscita, il materiale viene affidato al normale ciclo
  dei Pensieri; non viene perso se il pensiero e' sospeso o non salvato.

1.8.17 — STATO DELLA CONSULTAZIONE NEL GIARDINO
  Comunica alla UI il materiale realmente selezionato e l'avvio della
  lettura; collega il risultato solo dopo la registrazione riuscita.

1.8.15 — CONSULTAZIONE REALE DEL GIARDINO DURANTE AFK
  Il Pianificatore classifica le esplorazioni e CicloPonte legge un
  materiale testuale reale, registrandolo solo dopo la consultazione.

1.8.14 — POSIZIONE DELLE ATTIVITÀ AUTONOME AFK
  Passa al motore la destinazione strutturata scelta da Isola; la
  posizione viene aggiornata solo dal passo muovi effettivamente eseguito.

1.8.13 — METADATI DELLA DECISIONE AFK
  Passa al motore il tipo di decisione e collega la decisione registrata
  all'ID episodio effettivamente avviato.

1.8.12 — SESSIONE HTTP VISIONE WEB
  Espone l'istanza Visione Web nel dizionario dei servizi, così il
  coordinatore Qt può chiuderne la sessione dopo l'arresto dei worker.

1.8.11 — FIX CONCLUSIONE ATTIVITÀ CORPOREA
  Il callback _aggiorna_interazione usa il Controllore catturato
  dalla funzione costruisci(), senza riferimenti a self inesistente.

1.8.9 — AVVIO WORKER CENTRALIZZATO
  CicloPonte delega l'avvio e la registrazione dei thread ad
  avvia_worker_condiviso() in isola_controllore.

1.8.8 — LETTORE JSONL CONDIVISO
  CicloPonte riutilizza leggi_jsonl() da isola_memoria; rimossa la copia locale.

1.8.7 — LETTORE WEBUI ACCORPATO ALLA MEMORIA
  Lo strumento ricordi_webui importa il lettore read-only da
  isola_memoria; rimosso il modulo autonomo isola_webui.py.

1.8.6 — MODULO COGNITIVO UNIFICATO
  Cognizione viene importata da isola_cognitive_engine insieme alle
  funzioni pure delle stanze; eliminata la dipendenza da isola_cognizione.

1.8.5 — CONTESTO CONVERSAZIONALE NELLE PERCEZIONI AMBIENTALI
  Il Pianificatore riceve le battute recenti di Emi e Isola quando valuta
  un rumore, così può riconoscere uno spostamento già annunciato senza
  trasformare automaticamente la percezione in un movimento.

1.8.4 — MEMORIA AUTOBIOGRAFICA NELLE INIZIATIVE AFK
  CicloPonte riutilizza il recupero autobiografico della Conversazione
  negli spunti AFK, mantenendo il contesto entro 600 caratteri.
  Nessun nuovo archivio o accesso SQLite duplicato.

1.8.3 — RESOCONTO DELLE ATTIVITÀ CONDIVISE AFK
  Lo strumento corporeo notifica il Controllore solo quando la conclusione
  dell’attività è stata effettivamente registrata, passando lo stato
  precedente per il resoconto. Nessun episodio artificiale viene creato.

1.8.2 — ARRESTO ORDINATO DEI WORKER
  CicloPonte registra polling, iniziative e percezioni sonore; chiudi()
  attende tutti i worker e segnala se il timeout viene superato.
  I worker non-daemon impediscono che il processo li interrompa all'uscita.

1.8.0 — ESTENSIONE DELLO STATO CORPOREO
  Lo strumento registra attività individuali, contatti in entrambe le
  direzioni, gesti reciproci e attività condivise. Il CicloPonte non
  avvia nuove iniziative AFK mentre è attiva un'interazione con Emi.

1.6.9 — CONTEGGIO MEMORYVISION
  Registra count_memory_images per ottenere totale immagini e note
  testuali associate, senza avviare analisi visive.

1.6.8 — SCHEMI VISIONE ALLINEATI
  visual_search espone le quattro modalità effettivamente supportate
  e chiarisce quando un'immagine viene salvata in memoria permanente.


1.6.7 — VISIONE WEB COLLEGATA AL WORKER UNICO
  Lo strumento Visione Web riceve lo stesso IsolaLLM usato da
  MemoryVision: le richieste multimodali passano da interprete().
  Nessuna modifica ai payload, ai prompt o alle richieste HTTP web.

1.6.6 — STATO CORPOREO DELLE INTERAZIONI
  Registra tramite uno strumento dedicato i contatti fisici espliciti
  tra Emi e Isola, mantenendo separata l'interazione ricevuta dalle
  azioni autonome di Isola.

1.6.3 — CONTESTO DI PRESENZA NELLE DECISIONI
  Richieste, iniziative H24, percezioni e rivalutazioni trasmettono a
  Gemma lo stato di presenza verificato, senza rivelare la stanza di Emi
  quando è diversa. Nessuna decisione viene spostata nel Controllore.

1.6.2 — IDENTITÀ CONDIVISA CON LE DECISIONI
  Il Pianificatore riceve il testo già caricato da Conversazione:
  nessuna seconda lettura dei prompt e nessuna duplicazione dello Statuto.
  Le istruzioni specifiche restano subordinate all'identità condivisa.

1.6.0 — EVENTI SONORI A CONSUMO SINGOLO
  La UI Qt registra il cambio stanza di Emi. Il rumore è associato
  alla stanza di arrivo, rivalidato dopo Gemma e consumato una volta.
  Un'attività già in corso assorbe lo stimolo: nessun secondo movimento.

1.5.1 — STATO DI AVVIO COERENTE COL MOTORE
  In _iniziativa() la memoria NON viene piu' scritta prima di
  start_afk(): prima si avvia, poi si registra con event.ok.
  Avvio rifiutato -> memoria e TAB dicono 'attivita' non partita'
  (riga Avvio: non partita (motivo)). La decisione resta SEMPRE
  registrata, anche quando Gemma non sceglie nulla. Doppia difesa:
  una risposta malformata (azione non booleana, decisione fuori
  campo) non avvia nulla e non viene registrata.
1.5.0 — RIORGANIZZAZIONE AUTONOMIA AFK
  _iniziativa(): UNA sola decisione con decidi_afk() che riceve le
  ultime battute reali (nuovo _ultime_battute()), l'eventuale
  attivita' condivisa aperta, orario/fascia e contesto cognitivo.
  Rimossi i due rifiuti automatici per attivita' condivisa: il
  residuo ora e' CONTESTO per Gemma, non un divieto. Avvio con
  start_afk(); registro della decisione in memoria (origine
  distinta); se Emi torna durante l'elaborazione NON parte nulla.
  richiedi_iniziativa() invariata nel resto (chat, episodio,
  pianificatore occupato).
1.4.2 — MEMORYVISION: SCHEMA save_visual_note ALLINEATO (test 1)
  Lo schema registrato per Gemma non esponeva `impressione` e
  descriveva `description` come «cosa si vede, cosa si prova»:
  il modello non aveva dove separare e il file restava nel
  formato vecchio (TITOLO/DESCRIZIONE/EMOZIONE). Ora lo schema
  ha i parametri ESATTI della funzione e le due description
  dicono OSSERVAZIONE = solo pixel, IMPRESSIONE = voce poetica.
  Nessun cambi a _PROMPT_ANALISI, alla logica del tool e ai
  vecchi ricordi.

1.4.1 — FASE 1 MEMORYVISION: iniezione del worker nel tool visivo
  _memoria_visiva.llm = llm: la richiesta multimodale passa da
  IsolaLLM.interprete() invece che da una chiamata HTTP diretta.
  Nessun altro cambi: Valves, registrazione degli strumenti,
  motore, H24 e UI invariati.

1.4.0 — H24 RISPETTOSA DI UN'ATTIVITA' CONDIVISA APERTA
  (docs/VERIFICA.md, sez. 2.3)
  - Nuovo CicloPonte._attivita_condivisa(): legge (sola lettura) la
    chiave "attivita_condivisa" di isola_azione_stato.json tramite
    isola_azioni.leggi_attivita_condivisa(). File mancante o corrotto ->
    {} -> comportamento IDENTICO a prima.
  - richiedi_iniziativa() (la porta unica): se un'attivita' condivisa
    con Emi e' ancora aperta, rifiuta l'iniziativa estranea. Le attivita'
    individuali e il rumore restano invariati.
  - _iniziativa(): stesso rifiuto PRIMA di plan_action (nessuno spreco
    di chiamata) e di nuovo DOPO, accanto al controllo su Emi.
  Non toccati: sospensione/riprresa, racconto d'assenza, motore azioni,
  resoconti, memoria, finestra Qt, prompt esterni.

1.3.4 — RECUPERO DEI RICORDI (H24, quattro fonti)
  ~ strumento 'ricordi': nuovo parametro query (ricerca per argomento
    su isola.db, finestra allargata a 300 righe quando c'e'); ogni
    riga riporta data e ruolo e marca i record [azione] per non farli
    passare per battute di chat.
  ~ strumento 'ricordi_webui': nuovo parametro query (testo, risposte
    e titolo della chat), sempre in sola lettura.
  Non toccati: cronologia, Pensieri, H24, Pianificatore, Azioni.

1.3.3 — H24 FASE 3, PASSO 6: spunto cognitivo per l'iniziativa
  CicloPonte._iniziativa() recupera il contesto da
  Cognizione.contesto_iniziativa_autonoma() e lo passa allo STESSO
  plan_action(), mantenendo origine="iniziativa" e la posizione di Isola.
  Nessun secondo motore decisionale: orario, fascia, posizione e spunti
  cognitivi arrivano tutti nello stesso prompt, e la scelta resta al
  Pianificatore (che puo' rispondere "azione": false).
  Se il contesto e' vuoto o il motore non e' disponibile, si usa il
  messaggio di prima: comportamento di fallback invariato.
  Invariati: ciclo dei pensieri, pannello PENSIERI, H24, sospensione/
  ripresa, racconto d'assenza, motore azioni, resoconti, memoria.

1.3.2 — PASSO 4: NESSUNA ATTIVITA' AUTONOMA DURANTE LA CONVERSAZIONE
  Nuovo CicloPonte._emi_attivo(): delega a Controllore.emi_attivo()
  (soglia 60 s, un solo calcolo), con fallback sul segnale locale
  quando il Controllore non c'e'.
  - richiedi_iniziativa(): la PORTA UNICA delle iniziative rifiuta se
    Emi e' attivo. Chiude la corsa fra il controllo di chat_attiva nel
    tick e questo punto.
  - _iniziativa(): secondo controllo PRIMA di start_generated, dopo
    plan_action (decine di secondi): se Emi ha scritto nel frattempo,
    nessun avvio.
  - _pianifica_rumore(): lo stimolo va RIVALIDATO prima di start_generated:
    fra l'invio e la risposta del pianificatore le posizioni possono
    essere tornate uguali, e allora il rumore non c'e' piu'. Questo
    NON temporizza nulla: il ricongiungimento resta invariato.
  Non toccati: percorsi di Emi (requester="emi"), motore azioni,
  Controllore, UI Qt, prompt, Fase 1, ricongiungimento.

1.3.1 — RICONGIUNGIMENTO E GATE (docs/VERIFICA.md, intervento approvato
        P1 + P2' + P3 + P4, backoff 60 s; A1 e P5 rimandati)
  P3  _percezione_e_movimento / _pianifica_rumore: un RIFIUTO del
      pianificatore non blocca piu' il ricongiungimento. Lo stesso
      stimolo viene riprovato dopo RIPROVA_RUMORE_S (60 s), finche' le
      stanze restano diverse. Restano i vincoli di prima: nessun
      pianificatore occupato, nessun episodio in corso, mai due
      tentativi paralleli.
  P4  rinnova_percipione(): un tentativo di Emi con il gate chiuso
      accorcia il backoff (RINNOVO_TENTATIVO_S). Non invia nulla, non
      chiama il pianificatore e non crea stimoli: lo stimolo esiste gia'
      quando le stanze sono diverse, e il gate resta dov'e'.
  P2' CicloPonte.tick(): con il gate chiuso i messaggi della proiezione
      vengono consumati ma NON interpretati (nessuna azione, nessun
      rifiuto, nessun output). Il percorso Qt non cambia.
  P1  Controllore.gate_presenza(), in isola_controllore.py 0.4.7.

Crea i servizi, li collega e avvia la finestra. Non contiene logica:
tutta la coordinazione vive in isola_controllore.Controllore.

UI
    La finestra e' isola_finestra_qt_modificato.FinestraQt (PySide6).
    Le costanti e gli helper della UI sono definiti direttamente nella
    finestra Qt; non esiste più una dipendenza da moduli UI legacy.

WIREFRAME
    IsolaLLM           -> isola_llm         (gestore unico Gemma)
    Memoria            -> isola_memoria     (SQLite, archivio)
    Conversazione      -> isola_conversazione (prompt + turni)
    Cognizione         -> isola_cognitive_engine (sottoclasse del motore)
    Controllore        -> isola_controllore  (gate, coda, chat)
    Finestra           -> isola_finestra_qt_modificato  (PySide6)

    Memoria e' UNA SOLA istanza condivisa da Conversazione e
    Cognizione: una sola connessione SQLite, nessun doppio accesso.
    costruisci() e' l'UNICO punto di creazione dei servizi: nessun
    modulo lancia una seconda copia di Controllore, memoria, LLM o
    ponte.

PROIEZIONE DELLA CRONOLOGIA
    La proiezione e' isola_conversazione_ctk.txt (NOME_PROIEZIONE_CTK):
    parte VUOTA e si riempie con le nuove conversazioni. Nessun import
    storico: e' una scelta di Emi.

USO
    python isola_customtkinter.pyw [base_dir]

Stato e decisioni del progetto: ANALISI_riutilizzo_cervello.txt.
"""

from __future__ import annotations

import json
import logging
import re
import sys
import threading
import time
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Optional

sys.dont_write_bytecode = True

from isola_cognitive_engine import (
    Cognizione,
    HOUSE_ROOM_NAMES,
    resolve_declared_room,
    room_chat_label,
)
from isola_conversazione import Conversazione
from isola_llm import IsolaLLM
from isola_memoria import Memoria, _ultime_righe_file
from isola_controllore import Controllore, avvia_worker_condiviso


# --- PROIEZIONE: il file di Isola ---
# Una sola costante, usata da Memoria e dal ponte: se cambia il nome,
# cambia in UN punto.
NOME_PROIEZIONE_CTK = "isola_conversazione_ctk.txt"

# --- componenti opzionali: se uno manca, la finestra degrada da sola ---
AZIONI_DISPONIBILE = False
PONTE_DISPONIBILE = False
PIANIFICATORE_DISPONIBILE = False
try:
    from isola_azioni import IsolaActionEngine
    AZIONI_DISPONIBILE = True
except ImportError:
    IsolaActionEngine = None  # type: ignore[assignment]
try:
    from isola_chat_ponte import IsolaChatBridge
    PONTE_DISPONIBILE = True
except ImportError:
    IsolaChatBridge = None  # type: ignore[assignment]
try:
    from isola_pianificatore import IsolaPlanner
    PIANIFICATORE_DISPONIBILE = True
except ImportError:
    IsolaPlanner = None  # type: ignore[assignment]

LOGGER = logging.getLogger("isola.shell")



# Il ponte viene interrogato con la stessa cadenza della finestra
# originale (_check_chat_commands: root.after(2500)).
INTERVALLO_PONTE_S = 2.5

# P3 — ritentativo del rumore: un rifiuto del pianificatore non deve
# lasciare il ricongiungimento bloccato. Scelto 60 s il 16-12-2026.
RIPROVA_RUMORE_S = 60.0
# P4 — accorciamento del backoff quando Emi tenta di scrivere con il
# gate chiuso: tiene il ritmo anche se scrive piu' volte, senza mai
# arrivare a un tentativo ogni tick.
RINNOVO_TENTATIVO_S = 15.0

# Retention degli archivi evento append-only gestiti dal CicloPonte.
LIMITE_RIGHE_ARCHIVI_EVENTI = 500


class CicloPonte:
    """Polling del ponte chat -> azioni. NESSUN widget, NESSUN Tkinter.

    Il ponte mantiene la sincronizzazione della proiezione, l'audit della
    posizione e la percezione ambientale. Le richieste di Emi vengono
    gestite esclusivamente dal Controllore.
    """

    def __init__(
        self,
        ponte: Any,
        azioni: Any,
        pianificatore: Optional[Any] = None,
        cognizione: Optional[Any] = None,
        autobiografia: Optional[Callable[[], str]] = None,
        *,
        intervallo_s: float = INTERVALLO_PONTE_S,
    ) -> None:
        self.ponte = ponte
        self.azioni = azioni
        self.pianificatore = pianificatore
        # La cognizione fornisce percorsi e contesto per la percezione.
        self.cognizione = cognizione
        self.autobiografia = autobiografia
        try:
            from isola_giardino import ArchivioGiardino
            self.archivio_giardino = ArchivioGiardino()
        except Exception:  # noqa: BLE001 — il Giardino resta facoltativo
            self.archivio_giardino = None
            LOGGER.exception("Archivio del Giardino non disponibile nel CicloPonte")
        self._intervallo = intervallo_s
        self._chiuso = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._mx_worker = threading.Lock()
        self._workers: set[threading.Thread] = set()
        # Un solo pianificatore alla volta (come la finestra originale:
        # _planner_busy). plan_action puo' richiedere decine di secondi.
        self._pianificatore_occupato = False
        self._lock_pianificatore = threading.Lock()
        self._thread_pianificatore: Optional[threading.Thread] = None
        self._controllore: Optional[Any] = None
        # FASE H24-1: una sola iniziativa autonoma per volta.
        self._iniziativa_in_corso = False
        # P3 — finestra del ricongiungimento: stimolo gia' sottomesso e
        # istante (monotono) prima del quale non si riprova.
        self._rumore_percepito = ""
        self._rumore_ripresa_da = 0.0
        # Serializza il read-modify-write dei due archivi evento.
        self._lock_archivi_eventi = threading.Lock()

    def _avvia_worker(
        self, target: Callable, *, args: tuple = (), name: str
    ) -> Optional[threading.Thread]:
        """Avvia un worker tramite il meccanismo condiviso."""
        return avvia_worker_condiviso(
            self._mx_worker, self._workers, self._chiuso,
            target, args=args, name=name,
        )

    def prenota_pianificatore(self) -> bool:
        """Riserva il planner per l'intero ciclo decisione e avvio."""
        with self._lock_pianificatore:
            if self._pianificatore_occupato or self._chiuso.is_set():
                return False
            self._pianificatore_occupato = True
            return True

    def rilascia_pianificatore(self) -> None:
        with self._lock_pianificatore:
            self._pianificatore_occupato = False

    def _append_jsonl_limitato(self, percorso: Path, record: dict) -> None:
        """Aggiunge un evento conservando al massimo le ultime 500 righe.

        Il lock protegge il read-modify-write tra i worker del CicloPonte;
        il file temporaneo evita di lasciare un archivio scritto a metà.
        Le righe storiche vengono conservate come testo, anche se una riga
        JSON fosse malformata: la retention non riscrive il loro contenuto.
        """
        limite = LIMITE_RIGHE_ARCHIVI_EVENTI
        if limite < 1:
            return
        nuova_riga = json.dumps(record, ensure_ascii=False)
        with self._lock_archivi_eventi:
            righe = _ultime_righe_file(percorso, limite - 1)
            righe = righe[-(limite - 1):] if limite > 1 else []
            righe.append(nuova_riga)
            testo = "\n".join(righe) + "\n"
            tmp = percorso.with_suffix(percorso.suffix + ".tmp")
            try:
                tmp.write_text(testo, encoding="utf-8")
                tmp.replace(percorso)
            except OSError:
                try:
                    tmp.unlink(missing_ok=True)
                except OSError:
                    pass
                raise
    def _audit_posizione(self) -> None:
        """Confronta lo stato corporeo autorevole con la matrice secondaria.

        Le frasi della chat sono conservate soltanto come segnale euristico:
        non dimostrano dove si trovi fisicamente Isola.
        """
        try:
            if self.cognizione is None:
                return
            uploads = Path(self.cognizione.uploads_dir)
            id_per_label = {
                str(label).strip().casefold(): room_id
                for room_id, label in HOUSE_ROOM_NAMES.items()
            }

            # 1) Fonte autorevole: entrambe le posizioni corporee.
            stato_file = "ok"
            try:
                content = (uploads / "isola_stato_corporeo.txt").read_text(
                    encoding="utf-8", errors="replace")
            except FileNotFoundError:
                content = ""
                stato_file = "assente"
            except OSError:
                content = ""
                stato_file = "illeggibile"

            m_isola = re.search(r"Isola si trova in ([^.]+)\.", content)
            m_emi = re.search(r"Emi si trova in ([^.]+)\.", content)
            isola_etichetta = m_isola.group(1).strip() if m_isola else ""
            emi_etichetta = m_emi.group(1).strip() if m_emi else ""
            isola_id = id_per_label.get(isola_etichetta.casefold())
            emi_id = id_per_label.get(emi_etichetta.casefold())

            motivi = []
            if stato_file != "ok":
                motivi.append(f"file corporeo {stato_file}")
            for nome, etichetta, room_id in (
                ("Isola", isola_etichetta, isola_id),
                ("Emi", emi_etichetta, emi_id),
            ):
                if not etichetta:
                    motivi.append(f"posizione {nome} assente")
                elif room_id is None:
                    motivi.append(f"posizione {nome} non valida")

            # 2) Matrice secondaria: assenza, errore e campi mancanti
            #    restano distinti; nessun errore viene interpretato come {}.
            stato_matrice = "ok"
            matrice = {}
            try:
                testo_matrice = (uploads / "isola_azione_stato.json").read_text(
                    encoding="utf-8")
            except FileNotFoundError:
                stato_matrice = "assente"
            except (OSError, UnicodeError):
                stato_matrice = "illeggibile"
            else:
                try:
                    matrice = json.loads(testo_matrice)
                except (ValueError, TypeError):
                    stato_matrice = "JSON non valido"
                if stato_matrice == "ok" and not isinstance(matrice, dict):
                    stato_matrice = "formato non valido"
                    matrice = {}

            json_room = str(matrice.get("room") or "").strip() if stato_matrice == "ok" else ""
            emi_room = str(matrice.get("emi_room") or "").strip() if stato_matrice == "ok" else ""
            if stato_matrice != "ok":
                motivi.append(f"matrice {stato_matrice}")
            else:
                for campo, valore, reale_id in (
                    ("room", json_room, isola_id),
                    ("emi_room", emi_room, emi_id),
                ):
                    if not valore:
                        motivi.append(f"matrice {campo} assente")
                    elif valore not in HOUSE_ROOM_NAMES:
                        motivi.append(f"matrice {campo} non valida")
                    elif reale_id and valore != reale_id:
                        motivi.append(f"matrice {campo} {valore}")

            # 3) La chat offre un indizio linguistico, non una misura fisica.
            dichiarata_id = ""
            risposta = ""
            firma_messaggio = ""
            try:
                ultimo = (self.ponte.latest_isola_message()
                          if self.ponte else None)
                if ultimo:
                    risposta = str(ultimo[0] or "")
                    firma_messaggio = str(ultimo[1] or "")
                    dichiarata_id = resolve_declared_room(risposta) or ""
            except Exception:  # noqa: BLE001
                dichiarata_id = ""

            esito = "COERENTE" if not motivi else "INCOERENZA"
            firma = (
                esito, stato_file, isola_etichetta, isola_id,
                emi_etichetta, emi_id, stato_matrice, json_room, emi_room,
                firma_messaggio, dichiarata_id,
            )
            if getattr(self, "_ultima_posizione", None) == firma:
                return
            self._ultima_posizione = firma

            riga = {
                "timestamp": datetime.now().isoformat(timespec="seconds"),
                "esito": esito,
                "stato_file_corporeo": stato_file,
                "posizione_reale": isola_etichetta or "—",
                "posizione_emi": emi_etichetta or "—",
                "stato_matrice": stato_matrice,
                "matrice_room": json_room or "—",
                "matrice_emi_room": emi_room or "—",
                "segnale_chat_euristico": (
                    room_chat_label(dichiarata_id)
                    if dichiarata_id in HOUSE_ROOM_NAMES else "—"
                ),
                "firma_messaggio": firma_messaggio,
                "risposta": " ".join(risposta.split())[:300],
                "motivo": ", ".join(motivi),
            }
            percorso = uploads / "isola_posizione_log.jsonl"
            self._append_jsonl_limitato(percorso, riga)
        except Exception:  # noqa: BLE001 — l'audit non deve fermare il ponte
            LOGGER.exception("Audit di posizione fallito")
    def tick(self) -> list:
        """Aggiorna audit e percezione; non prende decisioni sui messaggi."""
        self._audit_posizione()
        self._percezione_e_movimento()
        if self.ponte is None:
            return []
        # Il Controllore è l'unico ingresso decisionale. Il Ponte aggiorna
        # soltanto il cursore della proiezione per evitare accumuli e doppie
        # elaborazioni: non interpreta, non rifiuta e non produce risposte.
        try:
            self.ponte.poll_new_emi_messages()
        except Exception:  # noqa: BLE001 — mai fermare audit e sensi
            LOGGER.exception("Consumo proiezione chat fallito")
        return []

    def _registra_rifiuto(self, testo: str, rifiuto: str, motivo: str = "",
                          **kwargs) -> None:
        """Aggiunge una decisione di rifiuto all'archivio storico.

        L'archivio non viene consultato per bloccare o condizionare richieste
        future. Ogni decisione resta una registrazione indipendente.
        """
        if self.cognizione is None:
            return
        from datetime import datetime as _dt

        flat = " ".join((testo or "").split())
        if not flat or not rifiuto:
            return
        percorso = self.cognizione.uploads_dir / "isola_rifiuti.jsonl"
        record = {
            "timestamp": _dt.now().isoformat(),
            "text": flat[:300],
            "refusal": str(rifiuto)[:300],
            "reason": str(motivo)[:300],
            "category": str(kwargs.get("category") or "PRINCIPIO").upper(),
            "rivalutabile": bool(kwargs.get("rivalutabile", True)),
            "conditions": list(kwargs.get("conditions") or []),
        }
        try:
            self._append_jsonl_limitato(percorso, record)
        except OSError:
            LOGGER.exception("Registrazione del rifiuto fallita")

    # ------------------------------------------------------------------
    # FASE 3 — PERCEZIONE E MOVIMENTO VERSO IL RUMORE
    # (docs/VERIFICA.md sez.18)
    #
    # Vincoli rispettati:
    #  - Isola riceve un SUONO, mai la posizione di Emi
    #  - nessun segnale dal tentativo di Emi di scrivere in chat
    #  - nessun messaggio o contenuto di Emi prima dell'incontro
    #  - movimento con il pianificatore e il motore azioni ESISTENTI
    #  - nessuna esplorazione autonoma: si va solo verso il rumore
    # ------------------------------------------------------------------
    def _percezione_e_movimento(self) -> None:
        if not (self.pianificatore and self.azioni and self.cognizione):
            return
        ctrl = self._controllore
        if ctrl is not None and bool(getattr(ctrl, "giardino_operativo", False)):
            return
        try:
            from isola_posizioni import (
                percezione_sonora, ultimo_evento_ambientale,
                consuma_evento_ambientale,
            )

            # Un solo evento reale, associato al cambio stanza più recente.
            evento = ultimo_evento_ambientale()
            stimolo = percezione_sonora(
                self.cognizione.uploads_dir, evento=evento)
        except Exception:  # noqa: BLE001 — nessuna percezione, nessun danno
            return
        if not stimolo:
            # Evento superato (stessa stanza, posizione ignota o Emi già
            # altrove): consumarlo evita che riemerga dopo un altro movimento.
            if evento is not None:
                try:
                    consuma_evento_ambientale(evento)
                except Exception:  # noqa: BLE001
                    LOGGER.warning("Consumo dell'evento ambientale superato non riuscito", exc_info=True)
            self._rumore_percepito = ""
            self._rumore_ripresa_da = 0.0
            return
        # UNA volta per rumore distinto, mai in parallelo con un altro
        # lavoro del pianificatore (plan_action richiede decine di secondi).
        # P3: con lo stesso stimolo si riprova solo quando e' scaduto il
        # backoff — cosi' un rifiuto non blocca il sistema per sempre.
        # Un episodio in corso non viene disturbato: sta gia' muovendosi.
        if self._episodio_attivo():
            # Un'attività già in corso ha la precedenza: il rumore del
            # click non deve partire dopo e generare un secondo movimento.
            try:
                consuma_evento_ambientale(evento)
            except Exception:  # noqa: BLE001
                LOGGER.warning("Consumo dell'evento ambientale durante un episodio attivo non riuscito", exc_info=True)
            return
        if self._pianificatore_occupato:
            return
        with self._lock_pianificatore:
            if self._pianificatore_occupato:
                return
            if (stimolo == self._rumore_percepito
                    and time.monotonic() < self._rumore_ripresa_da):
                return
            self._pianificatore_occupato = True
            self._rumore_percepito = stimolo
            self._rumore_ripresa_da = time.monotonic() + RIPROVA_RUMORE_S
        try:
            if self._avvia_worker(
                self._pianifica_rumore, args=(stimolo, evento),
                name="isola-rumore",
            ) is None:
                with self._lock_pianificatore:
                    self._pianificatore_occupato = False
        except Exception:
            with self._lock_pianificatore:
                self._pianificatore_occupato = False
            LOGGER.exception("Avvio worker percezione sonora fallito")

    def _pianifica_rumore(self, stimolo: str, evento=None) -> None:
        """Thread: una decisione sul singolo movimento reale registrato."""
        try:
            from isola_posizioni import (
                leggi_presenza, percezione_sonora,
                contesto_presenza, consuma_evento_ambientale,
            )

            # La percezione resta distinta da una richiesta di Emi. Il
            # Pianificatore riceve anche le battute recenti: può collegare
            # il rumore a uno spostamento che Emi ha appena annunciato.
            presenza = leggi_presenza(self.cognizione.uploads_dir)
            pos = presenza.isola or ""
            conversazione = ""
            try:
                ctrl = self._controllore
                servizio = getattr(ctrl, "conversazione", None)
                if servizio is not None:
                    conversazione = "\n".join(
                        ("Emi: " if m.get("role") == "user" else "Isola: ")
                        + str(m.get("content") or "")
                        for m in servizio.storia()
                    )
            except Exception:  # noqa: BLE001 — la percezione resta valutabile
                LOGGER.debug(
                    "Contesto chat non disponibile per la percezione sonora",
                    exc_info=True,
                )
            outcome = self.pianificatore.plan_action(
                stimolo, origine="percezione ambientale", posizione=pos,
                positions=contesto_presenza(presenza),
                conversation=conversazione)

            # Un errore non consuma l'evento: può essere ritentato dopo il backoff.
            if outcome is None:
                LOGGER.info("rumore non valutato: nessuna risposta del Pianificatore")
                return
            if not outcome.get("azione"):
                consuma_evento_ambientale(evento)
                return

            # La decisione può richiedere tempo: lo stimolo deve essere ancora
            # attuale e riferirsi alla stanza in cui Emi si trova adesso.
            if not percezione_sonora(self.cognizione.uploads_dir, evento=evento):
                LOGGER.info("rumore non avviato: stimolo non più presente")
                consuma_evento_ambientale(evento)
                return

            # Un episodio già partito nel frattempo ha la precedenza.
            ctrl = self._controllore
            lock_avanzamento = getattr(ctrl, "_mx_avanzamento", None)
            if lock_avanzamento is None:
                if (ctrl is not None
                        and bool(getattr(ctrl, "giardino_operativo", False))):
                    consuma_evento_ambientale(evento)
                    return
                if self._episodio_attivo():
                    consuma_evento_ambientale(evento)
                    return
                event = self.azioni.start_generated(outcome, requester="isola")
            else:
                with lock_avanzamento:
                    if (bool(getattr(ctrl, "giardino_operativo", False))
                            or self._episodio_attivo()):
                        consuma_evento_ambientale(evento)
                        return
                    event = self.azioni.start_generated(outcome, requester="isola")
            consuma_evento_ambientale(evento)
            if not event.ok:
                LOGGER.info("rumore: azione non avviata (%s): %s",
                            event.reason, event.display)
                return
            # Il movimento autonomo resta nel TAB AZIONI, non nella chat.
            LOGGER.info("rumore: iniziativa avviata: %s", event.display)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Movimento verso il rumore fallito")
        finally:
            with self._lock_pianificatore:
                self._pianificatore_occupato = False

    # ------------------------------------------------------------------
    # P4 — RICONGIUNGIMENTO: il tentativo di Emi con il gate chiuso
    # ------------------------------------------------------------------
    def rinnova_percipione(self) -> None:
        """Un tentativo di Emi col gate chiuso riapre la finestra del rumore.

        CHIAMA CHI: Controllore._prova_ricongiungimento(), invocato da
        invia_in_thread() (il percorso della finestra Qt) e da invia(),
        solo quando il gate e' chiuso per stanze_diverse
        (isola_controllore.py 0.4.7).

        Cosa FA e cosa NO:
          - NON invia il messaggio: il gate resta dov'e', il testo di Emi
            non arriva a Gemma;
          - NON chiama il pianificatore: al prossimo tick decide come
            sempre _percezione_e_movimento, con i suoi vincoli;
          - NON crea stimoli: quando le stanze sono diverse
            percezione_sonora() lo produce gia' da sola;
          - accorcia solo il backoff a RINNOVO_TENTATIVO_S, e solo se e'
            attivo: se non c'e' nulla da accelerare non fa niente.

        Serve a non far aspettare Emi i 60 s completi di un rifiuto
        precedente, senza per questo permettere un tentativo ogni tick.
        """
        with self._lock_pianificatore:
            minimo = time.monotonic() + RINNOVO_TENTATIVO_S
            if self._rumore_ripresa_da > minimo:
                self._rumore_ripresa_da = minimo

    # ------------------------------------------------------------------
    # FASE H24-1 — INIZIATIVA AUTONOMA DI ISOLA (prima parte)
    #
    # Nessun secondo ciclo e nessun secondo worker di pianificazione:
    # il "quando" lo decide il Controllore nel suo tick, qui si usa lo
    # STESSO pianificatore, lo STESSO mutex (_pianificatore_occupato) e
    # lo STESSO motore azioni gia' in uso per Emi e per i rumori.
    # Le attivita' autonome NON scrivono nella chat di Emi: vivono nel
    # pannello AZIONE, che legge lo stato del motore.
    # ------------------------------------------------------------------
    def _episodio_attivo(self) -> bool:
        """True se il motore azioni ha gia' un episodio in corso."""
        try:
            stato = str((self.azioni.current_view() or {}).get("status") or "")
        except Exception:  # noqa: BLE001 — meglio non avviare che raddoppiare
            return True
        return stato not in ("", "NESSUNA_AZIONE", "COMPLETATO", "ANNULLATO")

    def _emi_attivo(self) -> bool:
        """Delega al Controllore: è lui a sapere quando Emi sta parlando.

        Nessun secondo calcolo della soglia qui (Passo 4): la regola
        sta in Controllore.emi_attivo(). Senza Controllore (uso
        standalone) vale il segnale locale, e in caso di dubbio si
        lascia il comportamento di prima.
        """
        ctrl = getattr(self, "_controllore", None)
        if ctrl is None:
            return bool(getattr(self.cognizione, "chat_attiva", False))
        try:
            return bool(ctrl.emi_attivo())
        except Exception:  # noqa: BLE001 — in dubbio, nessun blocco
            return False

    def _attivita_condivisa(self) -> dict:
        """Residuo dell'attivita' condivisa con Emi ancora aperta, o {}.

        1.4.0 — sola lettura di isola_azione_stato.json (il file e' gia'
        la matrice delle azioni). Un file assente o corrotto torna {} e
        l'H24 si comporta esattamente come prima della modifica.
        """
        try:
            from isola_azioni import leggi_attivita_condivisa
            return leggi_attivita_condivisa(
                getattr(self.cognizione, "uploads_dir", None))
        except Exception:  # noqa: BLE001 — il residuo e' opzionale
            LOGGER.debug("Attivita' condivisa non leggibile", exc_info=True)
            return {}

    def richiedi_iniziativa(self) -> bool:
        """Unica porta dell'iniziativa autonoma. True se la richiesta parte.

        Si rifiuta da sola se il pianificatore e' gia' impegnato (Emi o
        un rumore), se un'attivita' autonoma e' gia' in corso o se c'e'
        gia' un episodio attivo: mai due richieste concorrenti.
        """
        if not (self.pianificatore and self.azioni and self.cognizione):
            return False
        ctrl = getattr(self, "_controllore", None)
        if ctrl is None or not ctrl.afk_abilitato():
            return False
        # Lo stato corporeo è passato a Gemma: non bloccare la decisione
        # AFK quando esiste già un contatto da valutare.
        # 1.5.0 — L'ATTIVITA' CONDIVISA NON BLOCCA PIU' LA PORTA: e' Gemma
        # a valutarla, dentro la SUA unica decisione AFK (vedi _iniziativa).
        # Il residuo viene passato come contesto, non usato come divieto.
        # PASSO 4 — porta unica delle iniziative autonome: se Emi sta (o
        # ha appena finito di) scrivere, nessuna nuova iniziativa. Chiude
        # la corsa fra il controllo di chat_attiva nel tick e questo
        # punto. Il Controllore attende i 30 s dall'ON e questo gate
        # conserva la protezione dei 60 s dall'ultimo messaggio di Emi.
        if self._emi_attivo():
            return False
        if self._pianificatore_occupato or self._iniziativa_in_corso:
            return False
        if self._episodio_attivo():
            return False
        if self._chiuso.is_set():
            return False
        with self._lock_pianificatore:
            if self._pianificatore_occupato:
                return False
            self._iniziativa_in_corso = True
            self._pianificatore_occupato = True
        try:
            self._thread_pianificatore = self._avvia_worker(
                self._iniziativa, name="isola-pianificatore"
            )
        except Exception:
            with self._lock_pianificatore:
                self._pianificatore_occupato = False
                self._iniziativa_in_corso = False
            LOGGER.exception("Avvio worker Pianificatore fallito")
            return False
        if self._thread_pianificatore is None:
            with self._lock_pianificatore:
                self._pianificatore_occupato = False
                self._iniziativa_in_corso = False
            return False
        return True

    def _ultime_battute(self, limite: int = 6) -> str:
        """Ultime battute REALI della cronologia, per la decisione AFK.

        Le legge dalla conversazione (SQLite -> storia()), non da
        template ne' da riepiloghi: sono le parole scambiate.
        """
        ctrl = getattr(self, "_controllore", None)
        conv = getattr(ctrl, "conversazione", None) if ctrl is not None else None
        if conv is None:
            return ""
        try:
            righe = list(conv.storia() or [])[-limite:]
        except Exception:  # noqa: BLE001 — la cronologia e' opzionale
            LOGGER.debug("Cronologia non leggibile per l'AFK",
                         exc_info=True)
            return ""
        battute = []
        for m in righe:
            if not isinstance(m, dict):
                continue
            voce = "Emi" if str(m.get("role") or "") == "user" else "Isola"
            testo = str(m.get("content") or "").strip()
            if testo:
                timestamp = str(m.get("ts") or "").strip()
                prefisso = f"[{timestamp}] " if timestamp else ""
                battute.append(f"{prefisso}{voce}: {testo}")
        return "\n".join(battute)

    def _attivita_afk_recenti(self, limite: int = 4) -> str:
        """Restituisce decisioni ed esiti AFK recenti come contesto operativo.

        Le decisioni e i resoconti AFK sono esclusi dalla cronologia chat:
        vengono letti separatamente da SQLite, con query limitate. Aggiunge
        le ultime operazioni del Giardino per rendere visibili i progressi
        autoriali. Il testo resta descrittivo, non prescrittivo.
        """
        ctrl = getattr(self, "_controllore", None)
        memoria = getattr(ctrl, "memoria", None) if ctrl is not None else None
        leggi = getattr(memoria, "messaggi", None)
        if not callable(leggi):
            return ""
        try:
            massimo = max(1, min(int(limite), 8))
            decisioni = leggi(
                origine="decisione_afk", limite=massimo, recenti=True
            )
            resoconti = leggi(
                origine="azione", limite=massimo * 2, recenti=True,
                q="Origine: iniziativa autonoma di Isola",
            )
        except Exception:  # noqa: BLE001 — lo storico è un contesto facoltativo
            LOGGER.debug("Storico operativo AFK non disponibile", exc_info=True)
            decisioni, resoconti = [], []

        def righe_per_prefisso(testo: str) -> dict[str, str]:
            risultato = {}
            for riga in str(testo or "").splitlines():
                voce = riga.strip()
                if ":" not in voce:
                    continue
                chiave, valore = voce.split(":", 1)
                risultato[chiave.strip().casefold()] = valore.strip()
            return risultato

        esiti_per_id = {}
        for record in resoconti or []:
            campi = righe_per_prefisso(record.get("testo") or "")
            identificativo = campi.get("id episodio", "")
            if identificativo:
                esiti_per_id[identificativo] = campi

        voci = []
        for record in reversed(list(decisioni or [])[-massimo:]):
            campi = righe_per_prefisso(record.get("testo") or "")
            attivita = campi.get("attivita'", campi.get("attivita", ""))
            decisione = campi.get("decisione afk", "")
            motivazione = campi.get("motivazione", "")
            avvio = campi.get("avvio", "")
            identificativo = campi.get("id episodio", "")
            parti = []
            if decisione:
                parti.append(decisione)
            if attivita:
                parti.append("attività: " + attivita[:180])
            if motivazione:
                parti.append("motivazione: " + motivazione[:180])
            if avvio:
                parti.append("avvio: " + avvio[:100])
            esito = esiti_per_id.get(identificativo, {})
            verificato = esito.get("esito verificato dal motore", "")
            completati = next(
                (valore for chiave, valore in esito.items()
                 if chiave.startswith("passi completati")), ""
            )
            non_eseguiti = next(
                (valore for chiave, valore in esito.items()
                 if chiave.startswith("passi non eseguiti")), ""
            )
            if verificato:
                parti.append("esito: " + verificato[:180])
            if completati:
                parti.append("passi svolti: " + completati[:220])
            if non_eseguiti:
                parti.append("passi non svolti: " + non_eseguiti[:180])
            esito_digitale = esito.get("esito verificato dal servizio digitale", "")
            if esito_digitale:
                parti.append("esito: " + esito_digitale[:180])
            if not verificato and not esito_digitale and avvio.casefold() in {"si", "sì", "mantenuta"}:
                parti.append("esito operativo non ancora presente nello storico")
            if parti:
                timestamp = str(record.get("ts") or "").strip()
                prefisso = f"[{timestamp}] " if timestamp else ""
                voci.append((timestamp, prefisso + "AFK: " + "; ".join(parti)))

        archivio = getattr(self, "archivio_giardino", None)
        elenca = getattr(archivio, "elenca_attivita_isola", None)
        if callable(elenca):
            try:
                operazioni = elenca(limite=6)
            except Exception:  # noqa: BLE001 — il Giardino resta una fonte facoltativa
                LOGGER.debug("Storico del Giardino non disponibile per AFK", exc_info=True)
                operazioni = []
            for record in operazioni or []:
                if not isinstance(record, dict):
                    continue
                operazione = str(record.get("operazione") or "").strip()
                materiale = str(record.get("materiale") or "").strip()
                titolo = str(record.get("titolo") or "").strip()
                esito = str(record.get("esito") or "").strip()
                if not (operazione or titolo or esito):
                    continue
                parti = [x for x in (operazione, materiale, titolo, esito[:180]) if x]
                timestamp = str(record.get("timestamp") or "").strip()
                prefisso = f"[{timestamp}] " if timestamp else ""
                voci.append((timestamp, prefisso + "Giardino: " + " · ".join(parti)))

        if not voci:
            return ""
        voci.sort(key=lambda voce: voce[0], reverse=True)
        return "\n".join(testo for _, testo in voci)[:1800]

    def _stato_corporeo(self) -> dict:
        try:
            from isola_posizioni import leggi_interazione_corporea
            return leggi_interazione_corporea(self.cognizione.uploads_dir)
        except Exception:  # noqa: BLE001
            LOGGER.debug("Stato corporeo non leggibile per AFK", exc_info=True)
            return {"attiva": False, "tipo": "", "descrizione": ""}

    def _testo_stato_corporeo(self) -> str:
        stato = self._stato_corporeo()
        if not stato.get("attiva"):
            return ""
        partecipanti = ", ".join(stato.get("partecipanti") or [])
        parti = [
            f"Tipo: {stato.get('tipo') or 'non specificato'}",
            f"partecipanti: {partecipanti or 'non specificati'}",
            f"attività: {stato.get('descrizione') or ''}",
        ]
        if stato.get("stanza_inizio"):
            parti.append(f"stanza di inizio: {stato['stanza_inizio']}")
        if stato.get("aggiornata_il"):
            parti.append(f"registrata/aggiornata il: {stato['aggiornata_il']}")
        if stato.get("incoerente_spaziale"):
            parti.append(
                "INCOERENTE CON LA POSIZIONE ATTUALE: "
                f"Isola è ora in {stato.get('stanza_corrente') or 'una stanza diversa'}"
            )
        return "; ".join(parti).strip()

    def _interazione_corporea_condivisa_attiva(self) -> bool:
        """True se il file corporeo registra un contatto attivo con Emi."""
        try:
            from isola_posizioni import leggi_interazione_corporea
            stato = leggi_interazione_corporea(self.cognizione.uploads_dir)
            return bool(
                stato.get("attiva")
                and stato.get("tipo") in {"contatto", "reciproca", "condivisa"}
            )
        except Exception:  # noqa: BLE001 — in dubbio non bloccare il ponte
            LOGGER.debug("Stato corporeo non leggibile per AFK", exc_info=True)
            return False

    @staticmethod
    def _testo_attivita_condivisa(residuo: Any) -> str:
        """Riduce il residuo persistente a un blocco di contesto."""
        if not isinstance(residuo, dict) or not residuo:
            return ""
        parti = [
            f"Obiettivo: {str(residuo.get('obiettivo') or '').strip()}",
            "Stato: " + (
                "interrotta, non più attiva"
                if residuo.get("stato") == "interrotta"
                else "attiva"
            ),
        ]
        fatti = [str(x) for x in (residuo.get("passi_fatti") or [])
                 if str(x or "").strip()]
        if fatti:
            parti.append("Già fatto: " + "; ".join(fatti[-5:]))
        intenti = [str(x) for x in (residuo.get("intent") or [])
                   if str(x or "").strip()]
        if intenti:
            parti.append("Natura dell'attività: " + ", ".join(intenti))
        if residuo.get("inizio"):
            parti.append("Iniziata il: " + str(residuo.get("inizio")))
        if residuo.get("ultimo"):
            parti.append("Ultimo aggiornamento: " + str(residuo.get("ultimo")))
        passaggio = residuo.get("passaggio")
        if isinstance(passaggio, dict) and passaggio.get("nuova"):
            parti.append(
                "Passaggio successivo: " + str(passaggio.get("nuova"))
                + " (dal " + str(passaggio.get("dal") or "momento non indicato") + ")"
            )
        return "\n".join(parti)

    def _riconcilia_attivita_condivisa_completata(self, residuo: Any) -> dict:
        """Sposta nello storico un residuo che riguarda un racconto già completato.

        Il progetto narrativo e l'attività condivisa hanno persistenze distinte.
        La corrispondenza è intenzionalmente conservativa: titolo completo
        (senza articolo iniziale), almeno tre parole e contesto di scrittura.
        Un progetto omonimo ancora attivo impedisce la riconciliazione.
        """
        if not isinstance(residuo, dict) or not residuo:
            return {}
        if str(residuo.get("stato") or "").strip().casefold() == "interrotta":
            return residuo

        obiettivo = str(residuo.get("obiettivo") or "").strip()
        normalizza = lambda valore: " ".join(
            re.sub(r"[^\w]+", " ", str(valore or "").casefold()).split()
        )
        obiettivo_norm = normalizza(obiettivo)
        parole_obiettivo = set(obiettivo_norm.split())
        if not obiettivo_norm or not parole_obiettivo.intersection({
            "scrittura", "scrivere", "racconto", "raccontare",
            "manoscritto", "storia", "romanzo",
        }):
            return residuo

        archivio = getattr(self, "archivio_giardino", None)
        elenca = getattr(archivio, "elenca_racconti", None)
        if not callable(elenca):
            return residuo
        try:
            racconti = elenca(includi_archivio=True)
        except Exception:  # noqa: BLE001 — la riconciliazione non blocca AFK
            LOGGER.debug("Racconti del Giardino non leggibili per la riconciliazione AFK", exc_info=True)
            return residuo
        if not isinstance(racconti, list):
            return residuo

        def titolo_normalizzato(voce: Any) -> str:
            if not isinstance(voce, dict):
                return ""
            titolo = normalizza(voce.get("titolo") or "")
            return re.sub(
                r"^(?:il|lo|la|l|i|gli|le|un|uno|una)\s+",
                "", titolo,
            ).strip()

        titoli_completati = set()
        titoli_attivi = set()
        for voce in racconti:
            if not isinstance(voce, dict):
                continue
            titolo = titolo_normalizzato(voce)
            if len(titolo.split()) < 3:
                continue
            fase = str(voce.get("fase") or voce.get("stato") or "").strip().upper()
            if fase == "COMPLETATO":
                titoli_completati.add(titolo)
            elif not voce.get("archiviato"):
                titoli_attivi.add(titolo)

        for titolo in sorted(titoli_completati, key=len, reverse=True):
            if titolo in titoli_attivi:
                continue
            if f" {titolo} " not in f" {obiettivo_norm} ":
                continue
            motivo = f"Racconto già COMPLETATO nel Giardino: {titolo}"
            try:
                from isola_azioni import segna_passaggio_attivita
                if segna_passaggio_attivita(
                    getattr(self.cognizione, "uploads_dir", None), motivo
                ):
                    LOGGER.info(
                        "AFK: residuo condiviso superato dal racconto completato "
                        "nel Giardino; conservato come storico (%s)",
                        titolo,
                    )
                    return self._attivita_condivisa()
            except Exception:  # noqa: BLE001 — nessuna iniziativa va bloccata
                LOGGER.exception("Riconciliazione del residuo condiviso completato fallita")
            break
        return residuo

    def _consulta_giardino_afk(
        self, episode_id: str, *, attivita: str = "", frase: str = "",
        motivazione: str = "", giardino_intento: str = "consulta",
        giardino_racconto_id: str = "",
    ) -> None:
        """Esegue la consultazione o la creazione esplicitamente scelta nel Giardino."""
        archivio = getattr(self, "archivio_giardino", None)
        if archivio is None:
            LOGGER.warning("Esplorazione Giardino non eseguita: archivio assente")
            return
        ctrl = getattr(self, "_controllore", None)
        if ctrl is None:
            LOGGER.warning("Consultazione Giardino non avviata: Controllore assente")
            return
        try:
            if not ctrl.entra_giardino():
                LOGGER.warning("Consultazione Giardino non avviata: ingresso rifiutato")
                return
        except Exception:  # noqa: BLE001 — non iniziare senza presenza coordinata
            LOGGER.exception("Ingresso nel contesto operativo del Giardino fallito")
            return

        def esegui_operazione_giardino(funzione, *args, **kwargs):
            autorizzata, risultato_operazione = ctrl.esegui_operazione_giardino_afk(
                episode_id, lambda: funzione(*args, **kwargs)
            )
            if not autorizzata:
                raise RuntimeError(
                    "Operazione del Giardino interrotta prima della scrittura documentale."
                )
            return risultato_operazione

        def esegui_commit_narrativo(
            funzione, *args, operazione: str, esito: str, dettagli: str,
            stato: str, lavoro: str,
        ) -> dict:
            """Autorizza insieme il salvataggio narrativo e la sua contabilità."""
            def commit():
                salvato = funzione(*args)
                registro_ok = True
                try:
                    archivio.registra_attivita_isola(
                        operazione=operazione, materiale="RACCONTO",
                        identificativo=identificativo, titolo=titolo,
                        esito=esito(salvato) if callable(esito) else esito,
                        dettagli=dettagli(salvato) if callable(dettagli) else dettagli,
                        episode_id=episode_id,
                    )
                except Exception:
                    registro_ok = False
                    LOGGER.exception(
                        "Manoscritto salvato, ma registro Attività non aggiornato"
                    )
                episodio = getattr(self.azioni, "episode", None)
                if (
                    isinstance(episodio, dict)
                    and str(episodio.get("id") or "") == str(episode_id)
                ):
                    episodio["consultazione_giardino"] = {
                        "stato": stato, "materiale": "RACCONTO",
                        "titolo": titolo, "operazione": lavoro,
                        "registro_attivita_non_aggiornato": not registro_ok,
                    }
                    risultato = episodio.get("risultato_giardino")
                    if not isinstance(risultato, dict):
                        risultato = {}
                    precedente = str(risultato.get("lavoro_narrativo") or "").strip()
                    risultato.update({
                        "completata": True,
                        "tipo_risultato": "LAVORO_NARRATIVO",
                        "titolo": titolo,
                        "lavoro_narrativo": "\n".join(
                            parte for parte in (precedente, lavoro) if parte
                        )[:2000],
                    })
                    if not registro_ok:
                        risultato["registro_attivita_non_aggiornato"] = True
                    episodio["risultato_giardino"] = risultato
                return {"salvataggio": salvato, "registro_ok": registro_ok}

            autorizzata, risultato = ctrl.esegui_operazione_giardino_afk(
                episode_id, commit
            )
            if not autorizzata:
                raise RuntimeError(
                    "Operazione del Giardino interrotta prima del commit narrativo."
                )
            return risultato

        def episodio_corrente() -> bool:
            episodio = getattr(self.azioni, "episode", None)
            return (
                isinstance(episodio, dict)
                and str(episodio.get("id") or "") == str(episode_id)
                # COMPLETATO chiude il passo fisico, non la consultazione:
                # il worker può ancora stare valutando/applicando il materiale.
                and str(episodio.get("status") or "").upper() != "ANNULLATO"
            )

        def annullata() -> bool:
            if ctrl is None or not episodio_corrente():
                return True
            if self._emi_attivo():
                annulla = getattr(ctrl, "annulla_episodio_giardino_afk", None)
                if callable(annulla):
                    try:
                        annulla(
                            episode_id,
                            reason="Consultazione del Giardino interrotta: Emi è tornata.",
                        )
                    except Exception:  # noqa: BLE001 — l'interruzione resta comunque richiesta
                        LOGGER.exception("Chiusura episodio dopo il ritorno di Emi fallita")
                return True
            # AFK OFF impedisce nuove iniziative, ma non tronca un'attività
            # già avviata: la regola è coerente con il contratto del Controllore.
            return False

        def pubblica(stato: str, materiale: str, titolo: str, **dettagli) -> None:
            episodio = getattr(self.azioni, "episode", None)
            if not episodio_corrente() or not isinstance(episodio, dict):
                return
            record = {"stato": stato, "materiale": materiale, "titolo": titolo}
            record.update(dettagli)
            episodio["consultazione_giardino"] = record

        def aggiorna_risultato_giardino(lavoro: str) -> None:
            """Aggiunge al risultato AFK soltanto un avanzamento realmente salvato."""
            testo = str(lavoro or "").strip()
            if not testo:
                return

            def aggiorna():
                episodio = getattr(self.azioni, "episode", None)
                if not episodio_corrente() or not isinstance(episodio, dict):
                    return False
                corrente = episodio.get("risultato_giardino")
                if not isinstance(corrente, dict):
                    corrente = dict(risultato) if isinstance(risultato, dict) else {
                        "completata": True
                    }
                    episodio["risultato_giardino"] = corrente
                precedente = str(corrente.get("lavoro_narrativo") or "").strip()
                if testo not in precedente:
                    corrente["lavoro_narrativo"] = "\n".join(
                        parte for parte in (precedente, testo) if parte
                    )[:2000]
                return True

            esegui_operazione_giardino(aggiorna)

        def aggiorna_stato(stato: str, materiale: str, titolo: str) -> None:
            pubblica(stato, materiale, titolo)
            if stato == "SCELTO":
                # Lascia al timer Qt almeno un ciclo per rendere visibile la scelta.
                time.sleep(0.25)

        materiale_corrente = "ATTIVITA"
        titolo_corrente = "Consultazione del Giardino"
        try:

            if str(giardino_intento or "").strip().casefold() == "annota_sensazione":
                titolo_corrente = "Annotazione nel Registro delle Sensazioni"
                pubblica(
                    "ANNOTAZIONE_SENSAZIONE_IN_CORSO", "SENSAZIONE", titolo_corrente,
                    operazione="Isola sta raccogliendo un'impressione personale da conservare nel proprio taccuino.",
                )
                prepara_dossier = getattr(self.cognizione, "prepara_materiali_narrativi", None)
                elabora_appunto = getattr(self.cognizione, "elabora_appunto_sensazione", None)
                if not callable(prepara_dossier) or not callable(elabora_appunto):
                    pubblica(
                        "ANNOTAZIONE_SENSAZIONE_NON_DISPONIBILE", "SENSAZIONE", titolo_corrente,
                        dettaglio="Il percorso cognitivo per preparare o formulare l'appunto non è disponibile.",
                    )
                    return
                tema_dossier = " ".join(
                    str(x or "").strip() for x in (attivita, frase, motivazione)
                    if str(x or "").strip()
                )
                dossier = prepara_dossier(tema_dossier, fallback_ampio=True)
                if annullata():
                    return
                if not isinstance(dossier, dict) or not dossier.get("contesto") or not dossier.get("fonti"):
                    pubblica(
                        "ANNOTAZIONE_SENSAZIONE_NON_DISPONIBILE", "SENSAZIONE", titolo_corrente,
                        dettaglio="Non sono emersi materiali personali da cui formulare un appunto fedele.",
                    )
                    return
                esistenti = []
                # Cerca nell'intero registro attivo e passa al modello soltanto
                # i 30 candidati lessicalmente più pertinenti.
                candidati_sensazioni = archivio.cerca_sensazioni(
                    tema_dossier, limite=50
                )
                if not candidati_sensazioni:
                    candidati_sensazioni = archivio.elenca_sensazioni(
                        includi_archivio=False
                    )[:30]
                for voce in candidati_sensazioni[:30]:
                    sid = str(voce.get("id") or "").strip()
                    if not sid:
                        continue
                    try:
                        lettura = archivio.leggi_sensazione(sid)
                    except (OSError, ValueError, KeyError):
                        LOGGER.info("Sensazione non leggibile durante la preparazione degli appunti: %s", sid)
                        continue
                    esistenti.append({
                        **voce,
                        "contenuto": str(lettura.get("contenuto") or ""),
                    })
                proposta = elabora_appunto(
                    dossier, sensazioni_esistenti=esistenti,
                    cancel_check=annullata, afk_giardino=True,
                )
                if not proposta or annullata():
                    if not annullata():
                        pubblica(
                            "ANNOTAZIONE_SENSAZIONE_NON_DISPONIBILE", "SENSAZIONE", titolo_corrente,
                            dettaglio="Il Motore Cognitivo non ha prodotto un appunto completo; nessuna modifica è stata salvata.",
                        )
                    return

                def salva_appunto():
                    modalita = str(proposta.get("modalita") or "crea")
                    if modalita == "aggiorna":
                        sid = str(proposta.get("sensazione_id") or "")
                        precedente = archivio.leggi_sensazione(sid)
                        testo_precedente = str(precedente.get("contenuto") or "").strip()
                        aggiunta = str(proposta.get("contenuto") or "").strip()
                        if not testo_precedente or not aggiunta:
                            raise ValueError("Impossibile aggiornare la sensazione: contenuto precedente o nuovo appunto vuoto.")
                        righe_precedenti = testo_precedente.splitlines()
                        if righe_precedenti and righe_precedenti[0].lstrip().startswith("# "):
                            righe_precedenti = righe_precedenti[1:]
                        corpo_precedente = "\n".join(righe_precedenti).strip()
                        normalizza = archivio.normalizza_testo_sensazione
                        aggiunta_normalizzata = normalizza(aggiunta)
                        paragrafi_esistenti = {
                            normalizza(paragrafo)
                            for paragrafo in corpo_precedente.split("\n\n")
                            if normalizza(paragrafo)
                        }
                        if aggiunta_normalizzata and (
                            aggiunta_normalizzata == normalizza(corpo_precedente)
                            or aggiunta_normalizzata in paragrafi_esistenti
                        ):
                            return {
                                "id": sid,
                                "titolo": str((precedente.get("metadati") or {}).get("titolo") or proposta.get("titolo") or "Sensazione"),
                                "operazione": "DUPLICATO_SENSAZIONE_IGNORATO",
                            }
                        contenuto_finale = corpo_precedente.rstrip() + "\n\n---\n\n" + aggiunta
                        meta = precedente.get("metadati") or {}
                        archivio.aggiorna_sensazione(
                            sid, contenuto=contenuto_finale,
                            fonti=list(dict.fromkeys(
                                list(meta.get("fonti") or []) + list(proposta.get("fonti_utilizzate") or [])
                            )),
                        )
                        titolo_salvato = str(meta.get("titolo") or proposta.get("titolo") or "Sensazione")
                        operazione = "AGGIORNAMENTO_SENSAZIONE"
                    else:
                        creata = archivio.crea_sensazione(
                            str(proposta.get("titolo") or "Appunto di Isola"),
                            str(proposta.get("contenuto") or ""),
                            categoria=str(proposta.get("categoria") or ""),
                            fonti=proposta.get("fonti_utilizzate") or [],
                        )
                        sid = str(creata.get("id") or "")
                        titolo_salvato = str(creata.get("titolo") or "Appunto di Isola")
                        if creata.get("gia_esistente"):
                            return {
                                "id": sid, "titolo": titolo_salvato,
                                "operazione": "DUPLICATO_SENSAZIONE_IGNORATO",
                            }
                        operazione = "CREAZIONE_SENSAZIONE"
                    dettagli = str(proposta.get("contenuto") or "").strip()[:1500]
                    try:
                        archivio.registra_attivita_isola(
                            operazione=operazione, materiale="SENSAZIONE",
                            identificativo=sid, titolo=titolo_salvato,
                            esito="Appunto personale conservato nel Registro delle Sensazioni",
                            dettagli=dettagli, episode_id=episode_id,
                        )
                    except Exception:
                        LOGGER.exception("Appunto salvato, ma registro Attività non aggiornato")
                    lavoro = (
                        f"Appunto personale {'aggiunto a' if operazione == 'AGGIORNAMENTO_SENSAZIONE' else 'creato nel'} "
                        f"Registro delle Sensazioni: {titolo_salvato}.\n{dettagli}"
                    )[:2000]
                    episodio = getattr(self.azioni, "episode", None)
                    if episodio_corrente() and isinstance(episodio, dict):
                        episodio["risultato_giardino"] = {
                            "completata": True, "tipo_risultato": operazione,
                            "materiale": "SENSAZIONE", "id": sid,
                            "titolo": titolo_salvato, "dettagli": "Appunto salvato.",
                            "lavoro_narrativo": lavoro,
                        }
                    return {"id": sid, "titolo": titolo_salvato, "operazione": operazione}

                salvato = esegui_operazione_giardino(salva_appunto)
                titolo_corrente = str(salvato.get("titolo") or titolo_corrente)
                duplicato_ignorato = salvato.get("operazione") == "DUPLICATO_SENSAZIONE_IGNORATO"
                pubblica(
                    "SENSAZIONE_GIA_PRESENTE" if duplicato_ignorato else "SENSAZIONE_ANNOTATA",
                    "SENSAZIONE", titolo_corrente,
                    identificativo=salvato.get("id", ""),
                    operazione=(
                        "L'appunto era già presente: nessuna nuova scheda o aggiunta è stata salvata."
                        if duplicato_ignorato else
                        "Appunto personale conservato. Non è stata creata una suggestione né avviato un racconto."
                    ),
                )
                LOGGER.info("Esito appunto nel Registro delle Sensazioni: %s (%s)", titolo_corrente, salvato.get("operazione", ""))
                return

            if str(giardino_intento or "").strip().casefold() == "osserva_immagine":
                titolo_corrente = "Osservazione di un'immagine del Giardino"
                pubblica(
                    "OSSERVAZIONE_IMMAGINE_IN_CORSO", "IMMAGINE", titolo_corrente,
                    operazione="Gemma descrive i pixel; Isola prepara separatamente la propria impressione personale.",
                )
                immagini = archivio.elenca_immagini(includi_archivio=False)
                if not immagini:
                    pubblica(
                        "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                        dettaglio="Nel Giardino non ci sono immagini attive da osservare.",
                    )
                    return
                testo_scelta = " ".join(
                    str(x or "").strip() for x in (attivita, frase, motivazione)
                    if str(x or "").strip()
                ).casefold()
                scelta = next((
                    voce for voce in immagini
                    if str(voce.get("titolo") or "").strip()
                    and str(voce.get("titolo") or "").strip().casefold() in testo_scelta
                ), None)
                if scelta is None:
                    da_osservare = [
                        voce for voce in immagini
                        if not str(voce.get("osservazione") or "").strip()
                        or not str(voce.get("impressione") or "").strip()
                    ]
                    candidati = da_osservare or immagini
                    scelta = min(
                        candidati,
                        key=lambda voce: str(voce.get("aggiornato_il") or ""),
                    )
                identificativo = str(scelta.get("id") or "").strip()
                if not identificativo or annullata():
                    return
                lettura = archivio.leggi_immagine(identificativo)
                meta = lettura.get("metadati") or {}
                titolo_corrente = str(meta.get("titolo") or "Immagine del Giardino")
                pubblica(
                    "OSSERVAZIONE_IMMAGINE_IN_CORSO", "IMMAGINE", titolo_corrente,
                    identificativo=identificativo,
                    operazione="Gemma sta descrivendo i pixel dell'immagine selezionata.",
                )
                analizzatore = getattr(self.cognizione, "analizzatore_visivo", None)
                osserva = getattr(analizzatore, "osserva_immagine_giardino", None)
                elabora_impressione = getattr(
                    self.cognizione, "elabora_impressione_immagine", None
                )
                if not callable(osserva) or not callable(elabora_impressione):
                    pubblica(
                        "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                        dettaglio="Il componente visivo o il percorso cognitivo per l'impressione personale non è disponibile.",
                    )
                    return
                try:
                    osservazione = osserva(lettura.get("percorso"), cancel_check=annullata)
                except Exception as errore:
                    if not annullata():
                        LOGGER.exception("Osservazione VLM dell'immagine non riuscita")
                        pubblica(
                            "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                            dettaglio=f"Gemma non è riuscita a osservare l'immagine ({type(errore).__name__}).",
                        )
                    return
                if not osservazione or annullata():
                    if not annullata():
                        pubblica(
                            "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                            dettaglio="Gemma non ha restituito una descrizione utilizzabile dell'immagine; la scheda è rimasta invariata.",
                        )
                    return
                contesto_personale = ""
                try:
                    dossier_personale = self.cognizione.prepara_materiali_narrativi(
                        f"immagine {titolo_corrente} {attivita}", fallback_ampio=True
                    )
                    if isinstance(dossier_personale, dict):
                        contesto_personale = str(dossier_personale.get("contesto") or "")
                except Exception:
                    LOGGER.info("Contesto interiore non disponibile per l'impressione dell'immagine")
                try:
                    impressione = elabora_impressione(
                        titolo=titolo_corrente,
                        osservazione=osservazione,
                        contesto_personale=contesto_personale,
                        impressione_precedente=str(meta.get("impressione") or ""),
                        cancel_check=annullata,
                        afk_giardino=True,
                    )
                except Exception as errore:
                    if not annullata():
                        LOGGER.exception("Impressione personale dell'immagine non riuscita")
                        pubblica(
                            "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                            dettaglio=f"Gemma ha osservato l'immagine, ma l'impressione personale non è stata formulata ({type(errore).__name__}).",
                        )
                    return
                if not impressione or annullata():
                    if not annullata():
                        pubblica(
                            "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                            dettaglio="L'osservazione è riuscita, ma Isola non ha formulato un'impressione personale valida; la scheda è rimasta invariata.",
                        )
                    return
                impressione_testo = str(impressione.get("impressione") or "").strip()
                if not impressione_testo:
                    pubblica(
                        "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE", "IMMAGINE", titolo_corrente,
                        dettaglio="L'impressione personale è vuota; la scheda è rimasta invariata.",
                    )
                    return

                def aggiungi_frammento(precedente: str, nuovo: str, etichetta: str) -> str:
                    vecchio = str(precedente or "").strip()
                    aggiunta = str(nuovo or "").strip()
                    if not vecchio:
                        return aggiunta
                    if aggiunta.casefold() in vecchio.casefold():
                        return vecchio
                    return vecchio.rstrip() + "\n\n---\n\n" + etichetta + ":\n" + aggiunta

                def salva_annotazione_immagine():
                    corrente = archivio.leggi_immagine(identificativo)
                    meta_corrente = corrente.get("metadati") or {}
                    osservazioni_finali = aggiungi_frammento(
                        meta_corrente.get("osservazione"), osservazione,
                        "Nuova osservazione visiva di Gemma",
                    )
                    impressioni_finali = aggiungi_frammento(
                        meta_corrente.get("impressione"), impressione_testo,
                        "Nuova impressione personale di Isola",
                    )
                    salvata = archivio.annota_immagine(
                        identificativo,
                        osservazione=osservazioni_finali,
                        impressione=impressioni_finali,
                        episode_id=episode_id,
                    )
                    lavoro = (
                        f"Immagine osservata: {titolo_corrente}.\n"
                        f"Osservazione di Gemma: {osservazione[:650]}\n"
                        f"Impressione di Isola: {impressione_testo[:650]}"
                    )[:2000]
                    episodio = getattr(self.azioni, "episode", None)
                    if episodio_corrente() and isinstance(episodio, dict):
                        episodio["risultato_giardino"] = {
                            "completata": True,
                            "tipo_risultato": "IMMAGINE_ANNOTATA",
                            "materiale": "IMMAGINE",
                            "id": identificativo,
                            "titolo": titolo_corrente,
                            "dettagli": "Osservazione visiva e impressione personale conservate.",
                            "lavoro_narrativo": lavoro,
                        }
                    return salvata

                salvata = esegui_operazione_giardino(salva_annotazione_immagine)
                pubblica(
                    "IMMAGINE_ANNOTATA", "IMMAGINE", titolo_corrente,
                    identificativo=identificativo,
                    operazione="Osservazione di Gemma e impressione personale di Isola conservate nella scheda dell'immagine.",
                )
                LOGGER.info("Immagine del Giardino osservata e annotata: %s (%s)", titolo_corrente, identificativo)
                return

            crea_nuova_suggestione = (
                str(giardino_intento or "").strip().casefold()
                == "crea_suggestione"
            )
            if crea_nuova_suggestione:
                titolo_corrente = "Creazione di una nuova suggestione"
                pubblica(
                    "CREAZIONE_SUGGESTIONE_IN_CORSO", "SUGGESTIONE", titolo_corrente,
                    operazione="Isola raccoglie i propri pensieri, intuizioni e documenti pertinenti per formulare una nuova suggestione.",
                )
                prepara_dossier = getattr(self.cognizione, "prepara_materiali_narrativi", None)
                elabora_proposta = getattr(self.cognizione, "elabora_suggestione_narrativa", None)
                salva_proposta = getattr(archivio, "salva_proposta_narrativa", None)
                if not callable(prepara_dossier) or not callable(elabora_proposta) or not callable(salva_proposta):
                    if not annullata():
                        pubblica(
                            "CREAZIONE_SUGGESTIONE_NON_DISPONIBILE", "SUGGESTIONE", titolo_corrente,
                            dettaglio="Il percorso di preparazione, elaborazione o salvataggio della nuova suggestione non è disponibile.",
                        )
                    return

                tema_dossier = " ".join(
                    str(x or "").strip() for x in (attivita, frase, motivazione)
                    if str(x or "").strip()
                )
                dossier = prepara_dossier(tema_dossier, fallback_ampio=True)
                if annullata():
                    return
                fonti_dossier = dossier.get("fonti") if isinstance(dossier, dict) else None
                contesto_dossier = str(dossier.get("contesto") or "").strip() if isinstance(dossier, dict) else ""
                if not contesto_dossier or not isinstance(fonti_dossier, list) or not fonti_dossier:
                    pubblica(
                        "CREAZIONE_SUGGESTIONE_NON_DISPONIBILE", "SUGGESTIONE", titolo_corrente,
                        dettaglio="Non sono emersi pensieri, intuizioni o documenti pertinenti sufficienti per formulare una nuova suggestione.",
                    )
                    LOGGER.info("Creazione suggestione non completata: dossier privo di fonti pertinenti")
                    return

                proposta = elabora_proposta(
                    dossier, cancel_check=annullata, afk_giardino=True
                )
                if not proposta or annullata():
                    if not annullata():
                        pubblica(
                            "CREAZIONE_SUGGESTIONE_NON_DISPONIBILE", "SUGGESTIONE", titolo_corrente,
                            dettaglio="Il Motore Cognitivo non ha prodotto una proposta narrativa completa; nessuna suggestione è stata salvata.",
                        )
                        LOGGER.warning("Creazione suggestione non completata: proposta assente o incompleta")
                    return

                def salva_e_registra_proposta():
                    creata = salva_proposta(proposta)
                    titolo_creato = str(creata.get("titolo") or proposta.get("titolo") or "Nuova suggestione")
                    lavoro = (
                        f"Nuova suggestione «{titolo_creato}» creata e salvata nel Giardino.\n"
                        f"Idea: {str(proposta.get('idea') or '').strip()}\n"
                        f"Motivazione: {str(proposta.get('motivazione') or '').strip()}\n"
                        f"Direzione possibile: {str(proposta.get('direzione') or '').strip()}"
                    )[:2000]
                    try:
                        archivio.registra_attivita_isola(
                            operazione="CREAZIONE_SUGGESTIONE", materiale="SUGGESTIONE",
                            identificativo=str(creata.get("id") or ""), titolo=titolo_creato,
                            esito="Suggestione creata e salvata", dettagli=lavoro,
                            episode_id=episode_id,
                        )
                    except Exception:
                        LOGGER.exception(
                            "Suggestione salvata, ma registro Attività non aggiornato"
                        )
                    episodio = getattr(self.azioni, "episode", None)
                    if episodio_corrente() and isinstance(episodio, dict):
                        episodio["risultato_giardino"] = {
                            "completata": True,
                            "tipo_risultato": "SUGGESTIONE_CREATA",
                            "materiale": "SUGGESTIONE",
                            "id": str(creata.get("id") or ""),
                            "titolo": titolo_creato,
                            "dettagli": "Nuova suggestione salvata nel Giardino.",
                            "lavoro_narrativo": lavoro,
                        }
                    return creata

                creata = esegui_operazione_giardino(salva_e_registra_proposta)
                titolo_corrente = str(creata.get("titolo") or proposta.get("titolo") or titolo_corrente)
                pubblica(
                    "SUGGESTIONE_CREATA", "SUGGESTIONE", titolo_corrente,
                    identificativo=creata.get("id", ""),
                    operazione="La nuova suggestione è stata elaborata e salvata nel Giardino; non è stato avviato un racconto.",
                )
                LOGGER.info("Nuova suggestione creata nel Giardino: %s (%s)", titolo_corrente, str(creata.get("id") or "")[:12])
                return

            if str(giardino_intento or "").strip().casefold() == "crea_racconto":
                materiale_corrente = "RACCONTO"
                titolo_corrente = "Avvio di un nuovo racconto"
                pubblica(
                    "CREAZIONE_RACCONTO_IN_CORSO", "RACCONTO", titolo_corrente,
                    operazione="Isola raccoglie i propri materiali interiori e sceglie il nucleo di un nuovo progetto narrativo.",
                )
                prepara_dossier = getattr(self.cognizione, "prepara_materiali_narrativi", None)
                elabora_proposta = getattr(self.cognizione, "elabora_proposta_racconto", None)
                crea_da_proposta = getattr(archivio, "crea_racconto_da_proposta", None)
                if not all(callable(x) for x in (prepara_dossier, elabora_proposta, crea_da_proposta)):
                    if not annullata():
                        pubblica(
                            "CREAZIONE_RACCONTO_NON_DISPONIBILE", "RACCONTO", titolo_corrente,
                            dettaglio="Il percorso per preparare i materiali, formulare la proposta o creare il progetto non è disponibile.",
                        )
                    return

                tema_dossier = " ".join(
                    str(x or "").strip() for x in (attivita, frase, motivazione)
                    if str(x or "").strip()
                )
                dossier = prepara_dossier(tema_dossier, fallback_ampio=True)
                if annullata():
                    return
                if isinstance(dossier, dict):
                    try:
                        dossier["progetti_aperti"] = archivio.contesto_iniziativa_afk(
                            limite=5000
                        )
                    except Exception:
                        LOGGER.exception(
                            "Contesto dei racconti aperti non disponibile per la nuova proposta"
                        )
                fonti_dossier = dossier.get("fonti") if isinstance(dossier, dict) else None
                contesto_dossier = str(dossier.get("contesto") or "").strip() if isinstance(dossier, dict) else ""
                if not contesto_dossier or not isinstance(fonti_dossier, list) or not fonti_dossier:
                    pubblica(
                        "CREAZIONE_RACCONTO_NON_DISPONIBILE", "RACCONTO", titolo_corrente,
                        dettaglio="Non sono emersi materiali interiori o documenti pertinenti sufficienti. Nessun progetto è stato creato.",
                    )
                    LOGGER.info("Creazione racconto non completata: dossier privo di fonti pertinenti")
                    return

                proposta = elabora_proposta(
                    dossier, cancel_check=annullata, afk_giardino=True
                )
                if not proposta or annullata():
                    if not annullata():
                        pubblica(
                            "CREAZIONE_RACCONTO_NON_DISPONIBILE", "RACCONTO", titolo_corrente,
                            dettaglio="La proposta non contiene un nucleo narrativo completo o almeno una fonte verificata. Nessun progetto è stato creato.",
                        )
                    return

                def crea_e_registra_racconto():
                    avvio = crea_da_proposta(proposta, episode_id=episode_id)
                    try:
                        archivio.registra_attivita_isola(
                            operazione="AVVIO_RACCONTO", materiale="RACCONTO",
                            identificativo=str(avvio.get("id") or ""),
                            titolo=str(avvio.get("titolo") or proposta.get("titolo") or ""),
                            esito="Progetto narrativo autonomo creato nella fase INNESCO",
                            dettagli=(
                                "Origine: iniziativa_autonoma_giardino. "
                                "Nessuna suggestione preesistente richiesta. "
                                "Fonti verificate: "
                                + ", ".join(str(x) for x in proposta.get("fonti_utilizzate", []))
                            ),
                            episode_id=episode_id,
                        )
                    except Exception:
                        LOGGER.exception("Racconto creato, ma registro Attività non aggiornato")
                    return avvio

                avvio = esegui_operazione_giardino(crea_e_registra_racconto)
                materiale = "RACCONTO"
                identificativo = str(avvio.get("id") or "")
                titolo = str(avvio.get("titolo") or proposta.get("titolo") or titolo_corrente)
                materiale_corrente = materiale
                titolo_corrente = titolo
                risultato = {
                    "completata": True,
                    "tipo_risultato": "RACCONTO_AVVIATO",
                    "materiale": "RACCONTO",
                    "id": identificativo,
                    "titolo": titolo,
                    "dettagli": "Nuovo progetto narrativo creato direttamente dai materiali interiori di Isola.",
                    "lavoro_narrativo": f"Progetto narrativo «{titolo}» avviato nella fase INNESCO.",
                }
                pubblica(
                    "RACCONTO_AVVIATO", "RACCONTO", titolo,
                    racconto_id=identificativo,
                    fase=str(avvio.get("fase") or "INNESCO"),
                    origine="iniziativa_autonoma_giardino",
                    gia_creato=bool(avvio.get("gia_creato")),
                    operazione="Progetto narrativo creato senza una suggestione preesistente. Isola prosegue ora con l'ideazione nella stessa sessione.",
                )
                LOGGER.info("Nuovo racconto autonomo avviato: %s (%s)", titolo, identificativo)
            else:
                risultato = archivio.consulta_materiale_testuale(
                    episode_id=episode_id, racconto_id=giardino_racconto_id,
                    cancel_check=annullata,
                    stato_callback=aggiorna_stato,
                    write_guard=lambda callback: esegui_operazione_giardino(callback),
                )
            if not risultato:
                if not annullata():
                    pubblica(
                        "CONSULTAZIONE_NON_DISPONIBILE",
                        materiale_corrente, titolo_corrente,
                        dettaglio="Nessun materiale testuale disponibile o leggibile nel Giardino.",
                    )
                LOGGER.info("Esplorazione Giardino senza materiale consultabile o annullata")
                return

            materiale = str(risultato.get("materiale") or "").upper()
            identificativo = str(risultato.get("id") or "")
            titolo = str(risultato.get("titolo") or "Materiale del Giardino")
            materiale_corrente = materiale
            titolo_corrente = titolo
            # La pubblicazione del risultato e la consegna cognitiva sono
            # sincronizzate con il ritorno di Emi, come le scritture su disco.
            consegna = getattr(self.cognizione, "imposta_contesto_giardino", None)

            def registra_e_consegna_risultato():
                if episodio_corrente():
                    self.azioni.episode["risultato_giardino"] = risultato
                if (callable(consegna)
                        and str(risultato.get("contenuto") or "").strip()):
                    return consegna(risultato)
                return None

            esito_consegna = esegui_operazione_giardino(registra_e_consegna_risultato)
            pubblica("COMPLETATA", materiale, titolo)
            if callable(consegna):
                if not str(risultato.get("contenuto") or "").strip():
                    LOGGER.info(
                        "Esito del Giardino senza testo consultato: nessuna riflessione da accodare (%s)",
                        titolo,
                    )
                elif esito_consegna:
                    LOGGER.info("Materiale del Giardino accodato per la successiva riflessione: %s", titolo)
                else:
                    LOGGER.warning("Materiale letto ma non accodato: coda del Motore Cognitivo piena")

            if materiale == "SUGGESTIONE" and identificativo and not annullata():
                pubblica(
                    "RILETTURA_IN_CORSO", materiale, titolo,
                    operazione="Rilettura completa della suggestione e del suo diario evolutivo.",
                )
                contesto = archivio.leggi_suggestione(identificativo)
                contesto["sola_lettura"] = True
                if annullata():
                    return

                valutatore = getattr(self.cognizione, "valuta_suggestione_narrativa", None)
                if not callable(valutatore):
                    pubblica(
                        "VALUTAZIONE_NON_DISPONIBILE", materiale, titolo,
                        dettaglio="Il Motore Cognitivo non espone la valutazione delle suggestioni.",
                    )
                    return

                pubblica(
                    "VALUTAZIONE_IN_CORSO", materiale, titolo,
                    operazione="Isola valuta l'idea, le fonti e le riflessioni precedenti.",
                )
                valutazione = valutatore(
                    contesto, cancel_check=annullata, afk_giardino=True
                )
                if not valutazione or annullata():
                    dettaglio = (
                        "La valutazione è stata annullata perché Emi è tornato."
                        if annullata() else
                        "Il Motore Cognitivo non ha restituito una valutazione valida; controllare il log per la causa."
                    )
                    LOGGER.warning(
                        "Valutazione della suggestione non disponibile: %s; annullata=%s",
                        titolo, annullata(),
                    )
                    pubblica(
                        "VALUTAZIONE_NON_DISPONIBILE", materiale, titolo,
                        dettaglio=dettaglio,
                    )
                    return

                decisione = str(valutazione.get("decisione") or "").strip()
                motivazione = str(valutazione.get("motivazione") or "").strip()
                prossimo = str(valutazione.get("prossimo_passaggio") or "").strip()
                esegui_operazione_giardino(archivio.registra_attivita_isola, 
                    operazione="VALUTAZIONE_SUGGESTIONE", materiale="SUGGESTIONE",
                    identificativo=identificativo, titolo=titolo, esito=decisione,
                    dettagli=motivazione + ("\nProssimo passaggio: " + prossimo if prossimo else ""),
                    episode_id=episode_id,
                )
                pubblica(
                    "VALUTAZIONE_COMPLETATA", materiale, titolo,
                    decisione=decisione, motivazione=motivazione,
                    aspetto_da_ripensare=str(valutazione.get("aspetto_da_ripensare") or ""),
                    prossimo_passaggio=prossimo,
                    operazione="Valutazione completata; Isola sta applicando la propria decisione.",
                )
                if annullata():
                    return

                pubblica(
                    "APPLICAZIONE_IN_CORSO", materiale, titolo,
                    decisione=decisione,
                    operazione="Registrazione della decisione nel diario della suggestione.",
                )
                applicazione = esegui_operazione_giardino(archivio.applica_valutazione_suggestione, contesto, valutazione)
                if not applicazione.get("gia_applicata"):
                    dettagli = motivazione
                    aspetto = str(valutazione.get("aspetto_da_ripensare") or "").strip()
                    if decisione == "rielabora" and aspetto:
                        dettagli += "\nAspetto da ripensare: " + aspetto
                    if prossimo:
                        dettagli += "\nProssimo passaggio: " + prossimo
                    esegui_operazione_giardino(archivio.registra_attivita_isola, 
                        operazione="APPLICAZIONE_DECISIONE", materiale="SUGGESTIONE",
                        identificativo=identificativo, titolo=titolo,
                        esito=f"{decisione} · {applicazione.get('stato', '')}",
                        dettagli=dettagli, episode_id=episode_id,
                    )
                pubblica(
                    "DECISIONE_APPLICATA", materiale, titolo,
                    decisione=decisione, stato_finale=str(applicazione.get("stato") or ""),
                    motivazione=motivazione, prossimo_passaggio=prossimo,
                    operazione="Decisione registrata nel diario; il testo originale è rimasto invariato.",
                )
                LOGGER.info("Decisione %s applicata alla suggestione %s", decisione, titolo)
                if decisione == "sviluppa":
                    pubblica(
                        "AVVIO_RACCONTO_IN_CORSO", materiale, titolo,
                        decisione=decisione,
                        operazione="Isola sta trasformando la suggestione in un progetto narrativo nella fase INNESCO.",
                    )
                    if annullata():
                        return
                    try:
                        avvio = esegui_operazione_giardino(archivio.crea_racconto_da_suggestione, contesto, valutazione)
                        esegui_operazione_giardino(archivio.registra_attivita_isola, 
                            operazione="AVVIO_RACCONTO", materiale="RACCONTO",
                            identificativo=str(avvio.get("id") or ""),
                            titolo=str(avvio.get("titolo") or titolo),
                            esito="Progetto narrativo creato nella fase INNESCO",
                            dettagli=f"Suggestione di origine: {identificativo}. Il manoscritto non è ancora stato scritto.",
                            episode_id=episode_id,
                        )
                        aggiorna_risultato_giardino(
                            "Progetto narrativo creato: "
                            + str(avvio.get("titolo") or titolo)
                            + " (fase INNESCO)."
                        )
                        pubblica(
                            "RACCONTO_AVVIATO", "RACCONTO", str(avvio.get("titolo") or titolo),
                            racconto_id=str(avvio.get("id") or ""),
                            fase=str(avvio.get("fase") or "INNESCO"),
                            suggestione_id=identificativo,
                            gia_creato=bool(avvio.get("gia_creato")),
                            operazione="Progetto narrativo creato e collegato alla suggestione. Isola prosegue con l'ideazione nella stessa consultazione.",
                        )
                        # Prosegue nel ramo RACCONTO sottostante: il progetto
                        # appena creato non deve attendere un altro sorteggio AFK.
                        materiale = "RACCONTO"
                        identificativo = str(avvio.get("id") or "")
                        titolo = str(avvio.get("titolo") or titolo)
                        materiale_corrente = materiale
                        titolo_corrente = titolo
                    except Exception as exc:
                        if annullata():
                            LOGGER.info("Avvio del racconto interrotto per annullamento dell'episodio AFK")
                            return
                        LOGGER.exception("Avvio del racconto dalla suggestione non riuscito")
                        pubblica(
                            "AVVIO_RACCONTO_NON_RIUSCITO", materiale, titolo,
                            dettaglio=str(exc)[:800],
                            operazione="La decisione è stata registrata, ma il progetto narrativo non è stato creato.",
                        )
                        return
                if decisione == "rielabora" and not annullata():
                    rielaboratore = getattr(self.cognizione, "rielabora_suggestione_narrativa", None)
                    if callable(rielaboratore):
                        pubblica(
                            "RIELABORAZIONE_IN_CORSO", materiale, titolo,
                            decisione=decisione,
                            operazione="Isola sta rielaborando soltanto l'aspetto individuato, preservando il nucleo dell'idea.",
                        )
                        proposta = rielaboratore(contesto, valutazione, cancel_check=annullata, afk_giardino=True)
                        if proposta and not annullata():
                            pubblica(
                                "RIELABORAZIONE_COMPLETATA", materiale, titolo,
                                motivazione_rielaborazione=str(proposta.get("motivazione_rielaborazione") or ""),
                                nucleo_mantenuto=str(proposta.get("nucleo_mantenuto") or ""),
                                operazione="Nuova stesura pronta; Isola sta verificando la versione originale prima del salvataggio.",
                            )
                            if not annullata():
                                pubblica(
                                    "SALVATAGGIO_RIELABORAZIONE_IN_CORSO", materiale, titolo,
                                    operazione="Creazione della copia precedente e salvataggio della nuova stesura.",
                                )
                                salvataggio = esegui_operazione_giardino(archivio.applica_rielaborazione_suggestione, 
                                    contesto, valutazione, proposta
                                )
                                if not salvataggio.get("gia_applicata"):
                                    esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                        operazione="RIELABORAZIONE_SUGGESTIONE",
                                        materiale="SUGGESTIONE",
                                        identificativo=identificativo, titolo=titolo,
                                        esito=f"Versione {salvataggio.get('versione_precedente')} conservata; nuova stesura salvata",
                                        dettagli=(
                                            str(proposta.get("motivazione_rielaborazione") or "")
                                            + "\nNucleo mantenuto: "
                                            + str(proposta.get("nucleo_mantenuto") or "")
                                        ),
                                        episode_id=episode_id,
                                    )
                                pubblica(
                                    "RIELABORAZIONE_SALVATA", materiale, titolo,
                                    versione_precedente=str(salvataggio.get("versione_precedente") or ""),
                                    stato_finale=str(salvataggio.get("stato") or ""),
                                    motivazione_rielaborazione=str(proposta.get("motivazione_rielaborazione") or ""),
                                    nucleo_mantenuto=str(proposta.get("nucleo_mantenuto") or ""),
                                    operazione="Nuova stesura salvata; la versione precedente è conservata nell'archivio.",
                                )
                                if not annullata():
                                    numero_precedente = str(salvataggio.get("versione_precedente") or "")
                                    try:
                                        precedente = archivio.leggi_versione_suggestione(
                                            identificativo, numero_precedente
                                        )
                                        contesto_riletto = archivio.leggi_suggestione(identificativo)
                                        contesto_riletto["sola_lettura"] = True
                                        auto_valutatore = getattr(
                                            self.cognizione, "valuta_rielaborazione_suggestione", None
                                        )
                                        if callable(auto_valutatore) and not annullata():
                                            pubblica(
                                                "AUTOVALUTAZIONE_IN_CORSO", materiale, titolo,
                                                versione_precedente=numero_precedente,
                                                operazione="Isola confronta la nuova stesura con la versione precedente.",
                                            )
                                            autovalutazione = auto_valutatore(
                                                contesto_riletto, precedente, cancel_check=annullata,
                                                afk_giardino=True,
                                            )
                                            if autovalutazione and not annullata():
                                                applicazione_auto = esegui_operazione_giardino(archivio.applica_autovalutazione_rielaborazione, 
                                                    contesto_riletto, autovalutazione
                                                )
                                                if not applicazione_auto.get("gia_applicata"):
                                                    esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                                        operazione="RIELABORAZIONE_SUGGESTIONE",
                                                        materiale="SUGGESTIONE",
                                                        identificativo=identificativo, titolo=titolo,
                                                        esito=autovalutazione["decisione"],
                                                        dettagli=str(autovalutazione.get("motivazione") or ""),
                                                        episode_id=episode_id,
                                                    )
                                                pubblica(
                                                    "AUTOVALUTAZIONE_COMPLETATA", materiale, titolo,
                                                    decisione=autovalutazione["decisione"],
                                                    motivazione=autovalutazione.get("motivazione", ""),
                                                    miglioramenti=autovalutazione.get("miglioramenti", ""),
                                                    criticita_residue=autovalutazione.get("criticita_residue", ""),
                                                    versione_precedente=numero_precedente,
                                                    versione_sostituita=applicazione_auto.get("versione_sostituita", ""),
                                                    operazione=(
                                                        "Rielaborazione convalidata."
                                                        if autovalutazione["decisione"] == "valida"
                                                        else "Versione precedente ripristinata; la stesura sostituita è conservata."
                                                    ),
                                                )
                                            elif not annullata():
                                                pubblica(
                                                    "AUTOVALUTAZIONE_NON_DISPONIBILE", materiale, titolo,
                                                    dettaglio="Il confronto non ha prodotto una decisione valida; entrambe le versioni restano conservate.",
                                                )
                                        elif not annullata():
                                            pubblica(
                                                "AUTOVALUTAZIONE_NON_DISPONIBILE", materiale, titolo,
                                                dettaglio="Il Motore Cognitivo non espone l'autovalutazione comparativa.",
                                            )
                                    except Exception:
                                        LOGGER.exception("Autovalutazione comparativa della suggestione fallita")
                                        pubblica(
                                            "AUTOVALUTAZIONE_NON_DISPONIBILE", materiale, titolo,
                                            dettaglio="Confronto non completato; le due versioni restano conservate.",
                                        )
                        elif not annullata():
                            pubblica(
                                "RIELABORAZIONE_NON_VALIDATA", materiale, titolo,
                                dettaglio="La proposta non ha superato i controlli; il testo originale è rimasto invariato.",
                            )
                    else:
                        pubblica(
                            "RIELABORAZIONE_NON_DISPONIBILE", materiale, titolo,
                            dettaglio="Il Motore Cognitivo non espone il servizio di rielaborazione.",
                        )

            if materiale == "RACCONTO" and identificativo and not annullata():
                contesto_racconto = archivio.leggi_racconto(identificativo)
                contesto_racconto["sola_lettura"] = True
                metadati_racconto = contesto_racconto.get("metadati") or {}
                fase_racconto = str(metadati_racconto.get("fase") or "").upper()

                # Prima di ogni ideazione o scrittura, Isola esamina al massimo
                # una nuova nota. La ricezione non equivale all'accoglimento.
                note_registrate = archivio.elenca_note_emi(identificativo)
                # Compatibilità con i racconti già bloccati dalle vecchie note
                # DISCUTI_CON_EMI: il contributo è già arrivato, quindi l'eventuale
                # richiesta di Emi non deve più impedire a Isola di proseguire.
                if note_registrate:
                    normalizza_attesa = getattr(
                        archivio, "normalizza_attesa_contributo_dopo_note", None
                    )
                    if callable(normalizza_attesa):
                        esegui_operazione_giardino(normalizza_attesa, identificativo)
                        contesto_racconto = archivio.leggi_racconto(identificativo)
                        contesto_racconto["sola_lettura"] = True
                        metadati_racconto = contesto_racconto.get("metadati") or {}
                        fase_racconto = str(metadati_racconto.get("fase") or "").upper()
                note_pendenti = archivio.elenca_note_emi(identificativo, solo_pendenti=True)
                if note_pendenti and not annullata():
                    nota = note_pendenti[0]
                    nota_id = str(nota.get("id") or "")
                    pubblica(
                        "VALUTAZIONE_NOTA_EMI_IN_CORSO", materiale, titolo,
                        nota_id=nota_id,
                        operazione="Isola ha letto il contributo di Emi e lo sta confrontando con la direzione del racconto.",
                    )
                    esegui_operazione_giardino(
                        archivio.aggiorna_stato_valutazione_nota_emi,
                        identificativo, nota_id, stato="IN_CORSO",
                    )
                    valutatore_nota = getattr(self.cognizione, "valuta_nota_emi_racconto", None)
                    try:
                        proposta_nota = (
                            valutatore_nota(contesto_racconto, nota, cancel_check=annullata, afk_giardino=True)
                            if callable(valutatore_nota) and not annullata() else None
                        )
                    except Exception as errore:
                        LOGGER.exception("Valutazione della nota di Emi fallita")
                        proposta_nota = None
                        dettaglio_valutazione = f"Errore durante la valutazione: {errore}"
                    else:
                        dettaglio_valutazione = (
                            "Il Motore Cognitivo non ha restituito una decisione valida."
                            if not proposta_nota else ""
                        )
                    if annullata():
                        esegui_operazione_giardino(
                            archivio.aggiorna_stato_valutazione_nota_emi,
                            identificativo, nota_id, stato="INTERROTTA",
                            dettaglio="La consultazione è stata interrotta prima del completamento. Isola potrà riprendere la valutazione.",
                        )
                        return
                    if not proposta_nota:
                        esegui_operazione_giardino(
                            archivio.aggiorna_stato_valutazione_nota_emi,
                            identificativo, nota_id, stato="NON_DISPONIBILE",
                            dettaglio=dettaglio_valutazione,
                        )
                        pubblica(
                            "VALUTAZIONE_NOTA_EMI_NON_DISPONIBILE", materiale, titolo,
                            nota_id=nota_id,
                            dettaglio=(
                                dettaglio_valutazione + " La nota resta in attesa, non viene usata "
                                "come istruzione e Isola può comunque proseguire."
                            ),
                        )
                    else:
                        try:
                            esito_nota = esegui_operazione_giardino(
                                archivio.applica_valutazione_nota_emi, identificativo, proposta_nota
                            )
                        except Exception as errore:
                            LOGGER.exception("Salvataggio della valutazione della nota di Emi fallito")
                            dettaglio_valutazione = f"La decisione è stata formulata, ma non è stato possibile salvarla: {errore}"
                            esegui_operazione_giardino(
                                archivio.aggiorna_stato_valutazione_nota_emi,
                                identificativo, nota_id, stato="NON_DISPONIBILE",
                                dettaglio=dettaglio_valutazione,
                            )
                            pubblica(
                                "VALUTAZIONE_NOTA_EMI_NON_DISPONIBILE", materiale, titolo,
                                nota_id=nota_id, dettaglio=dettaglio_valutazione,
                            )
                        else:
                            esegui_operazione_giardino(archivio.registra_attivita_isola,
                                operazione="VALUTAZIONE_NOTA_EMI", materiale="RACCONTO",
                                identificativo=identificativo, titolo=titolo,
                                esito=esito_nota.get("decisione", ""),
                                dettagli=str(proposta_nota.get("motivazione") or ""),
                                episode_id=episode_id,
                            )
                            pubblica(
                                "VALUTAZIONE_NOTA_EMI_SALVATA", materiale, titolo,
                                nota_id=esito_nota.get("nota_id"),
                                decisione=esito_nota.get("decisione"),
                                motivazione=proposta_nota.get("motivazione", ""),
                                operazione=(
                                    "Valutazione conservata. Isola prosegue il proprio lavoro."
                                    if esito_nota.get("decisione") != "discuti_con_emi"
                                    else "Isola desidera eventualmente parlarne con Emi, ma non attende il confronto per continuare."
                                ),
                            )
                # La valutazione della nota non interrompe la consultazione:
                # Isola ricarica il contesto e prosegue con la propria decisione.
                contesto_racconto = archivio.leggi_racconto(identificativo)
                contesto_racconto["sola_lettura"] = True
                metadati_racconto = contesto_racconto.get("metadati") or {}
                fase_racconto = str(metadati_racconto.get("fase") or "").upper()
                if fase_racconto == "REVISIONE" and metadati_racconto.get("revisione_da_valutare") is True:
                    pubblica(
                        "RILETTURA_COMPARATIVA_RACCONTO_IN_CORSO", materiale, titolo,
                        operazione="Isola confronta la nuova stesura con la versione precedente e con la critica originaria.",
                    )
                    try:
                        revisione_pendente = metadati_racconto.get("ultima_revisione") or {}
                        numero_versione = str(revisione_pendente.get("versione_precedente") or "").strip()
                        contesto_comparativo = archivio.leggi_racconto(identificativo)
                        contesto_comparativo["sola_lettura"] = True
                        versione_precedente = archivio.leggi_versione_racconto(
                            identificativo, numero_versione
                        ) if numero_versione and not annullata() else None
                        comparatore = getattr(self.cognizione, "valuta_revisione_manoscritto", None)
                        valutazione_comparativa = (
                            comparatore(
                                contesto_comparativo, versione_precedente,
                                cancel_check=annullata,
                                afk_giardino=True,
                            )
                            if callable(comparatore) and versione_precedente and not annullata()
                            else None
                        )
                        if valutazione_comparativa and not annullata():
                            esito_comparativo = esegui_operazione_giardino(archivio.applica_valutazione_comparativa_manoscritto, 
                                contesto_comparativo, versione_precedente, valutazione_comparativa
                            )
                            try:
                                esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                    operazione="RILETTURA_COMPARATIVA_RACCONTO",
                                    materiale="RACCONTO", identificativo=identificativo,
                                    titolo=titolo,
                                    esito=str(esito_comparativo.get("decisione") or ""),
                                    dettagli=(
                                        str(esito_comparativo.get("motivazione") or "")
                                        + "\nMiglioramenti: " + str(esito_comparativo.get("miglioramenti") or "")
                                        + "\nCriticità residue: " + str(esito_comparativo.get("criticita_residue") or "")
                                    ),
                                    episode_id=episode_id,
                                )
                            except Exception:
                                LOGGER.exception("Confronto salvato, ma registro attività non aggiornato")
                            stato_comparativo = (
                                "RILETTURA_COMPARATIVA_RACCONTO_COMPLETATA"
                                if esito_comparativo.get("decisione") == "valida"
                                else "RILETTURA_COMPARATIVA_RACCONTO_NON_SODDISFACENTE"
                            )
                            pubblica(
                                stato_comparativo, materiale, titolo,
                                decisione=esito_comparativo.get("decisione", ""),
                                versione_precedente=esito_comparativo.get("versione_precedente", ""),
                                motivazione=esito_comparativo.get("motivazione", ""),
                                miglioramenti=esito_comparativo.get("miglioramenti", ""),
                                criticita_residue=esito_comparativo.get("criticita_residue", ""),
                                operazione=(
                                    "Confronto completato: la revisione ha risolto le criticità. "
                                    "La validazione finale resta un passaggio distinto."
                                    if esito_comparativo.get("decisione") == "valida"
                                    else "Confronto completato: restano criticità. Isola si ferma senza avviare un'altra riscrittura."
                                ),
                            )
                        elif not annullata():
                            pubblica(
                                "RILETTURA_COMPARATIVA_RACCONTO_NON_DISPONIBILE", materiale, titolo,
                                dettaglio="Il confronto non è stato completato; la rilettura comparativa resta in attesa.",
                            )
                    except Exception:
                        LOGGER.exception("Rilettura comparativa del manoscritto non completata")
                        if not annullata():
                            pubblica(
                                "RILETTURA_COMPARATIVA_RACCONTO_NON_DISPONIBILE", materiale, titolo,
                                dettaglio="Il confronto non è stato applicato; il manoscritto e la versione precedente restano invariati.",
                            )
                elif fase_racconto == "REVISIONE" and metadati_racconto.get("revisione_richiesta") is True:

                    valutazione_corrente = metadati_racconto.get("ultima_autovalutazione")
                    ambito_corrente = (
                        str(valutazione_corrente.get("ambito_intervento") or "").casefold()
                        if isinstance(valutazione_corrente, dict) else ""
                    )
                    pubblica(
                        "REVISIONE_MANOSCRITTO_IN_CORSO", materiale, titolo,
                        operazione=(
                            "Isola rilegge la propria valutazione critica e prepara una revisione mirata."
                            if ambito_corrente == "mirata"
                            else "Isola rilegge la propria valutazione critica e prepara una revisione integrale."
                        ),
                    )
                    salvataggio_revisione = None
                    try:
                        contesto_revisione = archivio.leggi_racconto(identificativo)
                        contesto_revisione["sola_lettura"] = True
                        revisore = getattr(self.cognizione, "revisiona_manoscritto_racconto", None)
                        proposta_revisione = (
                            revisore(contesto_revisione, cancel_check=annullata, afk_giardino=True)
                            if callable(revisore) and not annullata() else None
                        )
                        if proposta_revisione and not annullata():
                            pubblica(
                                "REVISIONE_MANOSCRITTO_PROPOSTA", materiale, titolo,
                                motivazione_revisione=proposta_revisione.get("motivazione_revisione", ""),
                                elementi_preservati=proposta_revisione.get("elementi_preservati", []),
                                operazione=(
                                    "Proposta di revisione mirata pronta; Isola verifica il blocco e il manoscritto prima del salvataggio."
                                    if proposta_revisione.get("stato") == "REVISIONE_MIRATA_NON_SALVATA"
                                    else "Nuova stesura completa pronta; Isola verifica manoscritto e valutazione prima del salvataggio."
                                ),
                            )
                            if not annullata():
                                pubblica(
                                    "SALVATAGGIO_REVISIONE_MANOSCRITTO_IN_CORSO", materiale, titolo,
                                    operazione="Isola conserva la versione precedente e applica la revisione.",
                                )
                                if proposta_revisione.get("stato") == "REVISIONE_MIRATA_NON_SALVATA":
                                    applicatore = getattr(archivio, "applica_revisione_mirata_manoscritto", None)
                                    if not callable(applicatore):
                                        raise RuntimeError("Applicatore della revisione mirata non disponibile.")
                                else:
                                    applicatore = archivio.applica_revisione_manoscritto
                                commit_revisione = esegui_commit_narrativo(
                                    applicatore, contesto_revisione, proposta_revisione,
                                    operazione="REVISIONE_RACCONTO",
                                    esito=lambda salvato: (
                                        "Revisione salvata; versione precedente "
                                        + str(salvato.get("versione_precedente") or "")
                                        + " conservata; rilettura comparativa in attesa."
                                    ),
                                    dettagli=(
                                        str(proposta_revisione.get("motivazione_revisione") or "")
                                        + "\nElementi preservati: "
                                        + "; ".join(proposta_revisione.get("elementi_preservati") or [])
                                    ),
                                    stato="REVISIONE_MANOSCRITTO_SALVATA",
                                    lavoro=(
                                        "Revisione mirata salvata: il resto del manoscritto è stato preservato."
                                        if proposta_revisione.get("stato") == "REVISIONE_MIRATA_NON_SALVATA"
                                        else "Revisione integrale salvata nel manoscritto."
                                    ),
                                )
                                salvataggio_revisione = commit_revisione["salvataggio"]
                                pubblica(
                                    "REVISIONE_MANOSCRITTO_SALVATA", materiale, titolo,
                                    versione_precedente=salvataggio_revisione.get("versione_precedente", ""),
                                    motivazione_revisione=proposta_revisione.get("motivazione_revisione", ""),
                                    elementi_preservati=proposta_revisione.get("elementi_preservati", []),
                                    registro_attivita_non_aggiornato=not commit_revisione["registro_ok"],
                                    operazione=(
                                        "Revisione mirata salvata: il resto del manoscritto è stato preservato. "
                                        "La versione precedente è conservata; attende la rilettura comparativa."
                                        if proposta_revisione.get("stato") == "REVISIONE_MIRATA_NON_SALVATA"
                                        else "Revisione integrale salvata. La versione precedente è conservata; il manoscritto attende la rilettura comparativa."
                                    ),
                                )
                        elif not annullata():
                            pubblica(
                                "REVISIONE_MANOSCRITTO_NON_DISPONIBILE", materiale, titolo,
                                dettaglio="La proposta di revisione non è stata completata; il manoscritto originale resta invariato.",
                            )
                    except Exception:
                        LOGGER.exception("Revisione autoriale del manoscritto non completata")
                        if not annullata() and salvataggio_revisione:
                            pubblica(
                                "REVISIONE_MANOSCRITTO_SALVATA", materiale, titolo,
                                versione_precedente=salvataggio_revisione.get("versione_precedente", ""),
                                motivazione_revisione=proposta_revisione.get("motivazione_revisione", ""),
                                elementi_preservati=proposta_revisione.get("elementi_preservati", []),
                                registro_attivita_non_aggiornato=not commit_revisione["registro_ok"],
                                operazione="Revisione salvata e versione precedente conservata; un aggiornamento secondario dell'attività non è riuscito.",
                            )
                        elif not annullata():
                            pubblica(
                                "REVISIONE_MANOSCRITTO_NON_DISPONIBILE", materiale, titolo,
                                dettaglio="La revisione non è stata applicata; il manoscritto e la valutazione restano conservati.",
                            )
                elif fase_racconto in {"INNESCO", "IDEAZIONE"}:
                    pubblica(
                        "IDEAZIONE_RACCONTO_IN_CORSO", materiale, titolo,
                        fase=fase_racconto,
                        operazione="Isola sviluppa il dossier di innesco in un progetto strutturato, senza scrivere capitoli.",
                    )
                    dossier_ideazione = None
                    prepara_materiali = getattr(self.cognizione, "prepara_materiali_narrativi", None)
                    if callable(prepara_materiali) and not annullata():
                        try:
                            dossier_ideazione = prepara_materiali(titolo)
                        except Exception:
                            LOGGER.exception("Materiali interiori per l'ideazione non disponibili")
                    ideatore = getattr(self.cognizione, "idea_progetto_racconto", None)
                    proposta_ideazione = (
                        ideatore(
                            contesto_racconto, dossier_ideazione,
                            cancel_check=annullata, afk_giardino=True,
                        )
                        if callable(ideatore) and not annullata() else None
                    )
                    if not proposta_ideazione and not annullata():
                        LOGGER.warning("Ideazione del racconto non disponibile: %s", titolo)
                        pubblica(
                            "IDEAZIONE_RACCONTO_NON_DISPONIBILE", materiale, titolo,
                            dettaglio="L'ideazione non ha prodotto un dossier valido; controllare il log per la causa.",
                        )
                    if proposta_ideazione and not annullata():
                        pubblica(
                            "IDEAZIONE_RACCONTO_PROPOSTA", materiale, titolo,
                            motivazione=proposta_ideazione.get("motivazione", ""),
                            prossimo_passaggio=proposta_ideazione.get("prossimo_passaggio", ""),
                            operazione="Dossier ideativo pronto; Isola verifica l'innesco prima di conservarlo.",
                        )
                        if not annullata():
                            applicazione_ideazione = esegui_operazione_giardino(archivio.applica_ideazione_racconto, 
                                contesto_racconto, proposta_ideazione
                            )
                            esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                operazione="IDEAZIONE_RACCONTO", materiale="RACCONTO",
                                identificativo=identificativo, titolo=titolo,
                                esito="Dossier ideativo salvato; fase BOZZETTO",
                                dettagli=(
                                    str(proposta_ideazione.get("motivazione") or "")
                                    + "\nProssimo passaggio: "
                                    + str(proposta_ideazione.get("prossimo_passaggio") or "")
                                ),
                                episode_id=episode_id,
                            )
                            aggiorna_risultato_giardino(
                                "Dossier di ideazione salvato per "
                                + titolo
                                + " (fase "
                                + str(applicazione_ideazione.get("fase") or "BOZZETTO")
                                + ")."
                            )
                            pubblica(
                                "IDEAZIONE_RACCONTO_SALVATA", materiale, titolo,
                                fase=applicazione_ideazione.get("fase", "BOZZETTO"),
                                gia_applicata=bool(applicazione_ideazione.get("gia_applicata")),
                                operazione="Dossier ideativo conservato in ideazione.md. La scrittura inizierà in una successiva consultazione, dopo una nuova rilettura del progetto.",
                            )
                            # L'ideazione è una fase autonoma: il manoscritto resta intatto.
                            # La scrittura inizierà in una successiva consultazione del Giardino.
                    elif not annullata():
                        pubblica(
                            "IDEAZIONE_RACCONTO_NON_DISPONIBILE", materiale, titolo,
                            dettaglio="L'ideazione non è stata completata; il progetto resta nella fase attuale e il manoscritto non è stato modificato.",
                        )
                elif fase_racconto == "VALIDAZIONE":
                    pubblica(
                        "VALIDAZIONE_FINALE_RACCONTO_IN_CORSO", materiale, titolo,
                        fase=fase_racconto,
                        operazione="Isola esamina integralmente il manoscritto prima di decidere se concluderlo.",
                    )
                    valutatore_finale = getattr(
                        self.cognizione, "valuta_validazione_finale_racconto", None
                    )
                    try:
                        valutazione_finale = (
                            valutatore_finale(contesto_racconto, cancel_check=annullata, afk_giardino=True)
                            if callable(valutatore_finale) and not annullata() else None
                        )
                        if valutazione_finale and not annullata():
                            registrazione = esegui_operazione_giardino(
                                archivio.registra_validazione_finale_racconto,
                                contesto_racconto, valutazione_finale,
                                episode_id=episode_id,
                            )
                            if registrazione.get("decisione") == "valida" and not annullata():
                                completamento = esegui_operazione_giardino(
                                    archivio.aggiorna_fase_racconto,
                                    identificativo, "COMPLETATO",
                                    nota="Validazione editoriale finale positiva sul manoscritto corrente.",
                                )
                                esegui_operazione_giardino(
                                    archivio.registra_attivita_isola,
                                    operazione="COMPLETAMENTO_RACCONTO", materiale="RACCONTO",
                                    identificativo=identificativo, titolo=titolo,
                                    esito="COMPLETATO",
                                    dettagli="Il manoscritto ha superato la validazione finale.",
                                    episode_id=episode_id,
                                )
                                pubblica(
                                    "RACCONTO_COMPLETATO", materiale, titolo,
                                    fase=completamento.get("fase", "COMPLETATO"),
                                    decisione="valida",
                                    motivazione=valutazione_finale.get("motivazione", ""),
                                    controlli=valutazione_finale.get("controlli", []),
                                    operazione="Validazione finale superata. Racconto completato e registrato nell'Archivio.",
                                )
                            elif registrazione.get("decisione") == "richiede_revisione":
                                pubblica(
                                    "VALIDAZIONE_FINALE_RICHIEDE_REVISIONE", materiale, titolo,
                                    fase="REVISIONE", decisione="richiede_revisione",
                                    motivazione=valutazione_finale.get("motivazione", ""),
                                    criticita=valutazione_finale.get("criticita", []),
                                    operazione="La validazione ha rilevato interventi necessari. Il racconto torna in REVISIONE.",
                                )
                        elif not annullata():
                            pubblica(
                                "VALIDAZIONE_FINALE_NON_DISPONIBILE", materiale, titolo,
                                fase="VALIDAZIONE",
                                dettaglio="Valutazione finale incompleta o non disponibile. Il racconto resta in VALIDAZIONE.",
                            )
                    except Exception:
                        LOGGER.exception("Validazione finale del racconto non completata")
                        if not annullata():
                            pubblica(
                                "VALIDAZIONE_FINALE_NON_DISPONIBILE", materiale, titolo,
                                fase="VALIDAZIONE",
                                dettaglio="La validazione finale non è stata registrata; il racconto resta in VALIDAZIONE.",
                            )
                elif metadati_racconto.get("prossimo_intervento_autoriale") == "mantieni_in_pausa":
                    pubblica(
                        "PAUSA_AUTORIALE_ATTIVA", materiale, titolo,
                        operazione="Isola mantiene il racconto in pausa per decisione autoriale; nessuna nuova scrittura viene avviata.",
                        dettaglio="Il punto di ripresa è conservato. La ripresa esplicita riattiverà il progetto.",
                    )
                elif metadati_racconto.get("prossimo_intervento_autoriale") == "chiedi_contributo_emi":
                    pubblica(
                        "ATTESA_CONTRIBUTO_EMI", materiale, titolo,
                        operazione="Isola ha chiesto un contributo a Emi e attende una sua nota prima di riprendere la scrittura.",
                        dettaglio="Il manoscritto resta invariato. Quando Emi aggiunge una nota, il prossimo intervento diventa approfondimento.",
                    )
                elif fase_racconto not in {"BOZZETTO", "SCRITTURA"}:
                    pubblica(
                        "SCRITTURA_NON_PRONTA", materiale, titolo,
                        fase=fase_racconto,
                        dettaglio=(
                            "La scrittura richiede la fase BOZZETTO o SCRITTURA. Fase attuale: "
                            + (fase_racconto or "non definita") + "."
                        ),
                    )
                else:
                    pubblica(
                        "SCRITTURA_IN_CORSO", materiale, titolo,
                        fase=fase_racconto,
                        operazione="Isola rilegge il manoscritto e prepara un nuovo passaggio narrativo.",
                    )
                    dossier = None
                    prepara_materiali = getattr(self.cognizione, "prepara_materiali_narrativi", None)
                    if callable(prepara_materiali) and not annullata():
                        try:
                            dossier = prepara_materiali(titolo)
                        except Exception:
                            LOGGER.exception("Materiali interiori per il racconto non disponibili")
                    scrittore = getattr(self.cognizione, "scrivi_passaggio_racconto", None)
                    proposta_scrittura = (
                         scrittore(
                            contesto_racconto, dossier,
                            cancel_check=annullata, afk_giardino=True,
                        )
                        if callable(scrittore) and not annullata() else None
                    )
                    if not proposta_scrittura and not annullata():
                        LOGGER.warning("Nuovo passaggio narrativo non disponibile: %s", titolo)
                        pubblica(
                            "PRIMO_PASSAGGIO_NON_DISPONIBILE", materiale, titolo,
                            dettaglio="La scrittura non ha prodotto un passaggio valido; controllare il log per la causa.",
                        )
                    if proposta_scrittura and not annullata():
                        pubblica(
                            "SCRITTURA_PROPOSTA", materiale, titolo,
                            motivazione=proposta_scrittura.get("motivazione", ""),
                            punto_ripresa=proposta_scrittura.get("punto_ripresa", ""),
                            sezione_in_sviluppo=proposta_scrittura.get("sezione_in_sviluppo", ""),
                            operazione="Nuovo passaggio pronto; sezione: "
                            + str(proposta_scrittura.get("sezione_in_sviluppo") or "non indicata")
                            + ". Isola verifica che il manoscritto sia ancora quello letto.",
                        )
                        if not annullata():
                            pubblica(
                                "SALVATAGGIO_SCRITTURA_IN_CORSO", materiale, titolo,
                                operazione="Isola conserva la versione precedente e aggiunge il nuovo passaggio.",
                            )
                            commit_scrittura = esegui_commit_narrativo(
                                archivio.applica_passaggio_racconto,
                                contesto_racconto, proposta_scrittura,
                                operazione="SCRITTURA_RACCONTO",
                                esito=lambda salvato: (
                                    "Nuovo passaggio aggiunto; versione precedente "
                                    + str(salvato.get("versione_precedente") or "")
                                    + " conservata."
                                ),
                                dettagli=(
                                    "Sezione in sviluppo: "
                                    + str(proposta_scrittura.get("sezione_in_sviluppo") or "non indicata")
                                    + "\n"
                                    + str(proposta_scrittura.get("motivazione") or "")
                                    + "\nPunto di ripresa: "
                                    + str(proposta_scrittura.get("punto_ripresa") or "")
                                ),
                                stato="SCRITTURA_SALVATA",
                                lavoro=(
                                    "Nuovo passaggio narrativo salvato; sezione: "
                                    + str(proposta_scrittura.get("sezione_in_sviluppo") or "non indicata")
                                    + "."
                                ),
                            )
                            salvataggio_scrittura = commit_scrittura["salvataggio"]
                            pubblica(
                                "SCRITTURA_SALVATA", materiale, titolo,
                                versione_precedente=salvataggio_scrittura.get("versione_precedente", ""),
                                fase=salvataggio_scrittura.get("fase", ""),
                                motivazione=proposta_scrittura.get("motivazione", ""),
                                punto_ripresa=proposta_scrittura.get("punto_ripresa", ""),
                                sezione_in_sviluppo=proposta_scrittura.get("sezione_in_sviluppo", ""),
                                registro_attivita_non_aggiornato=not commit_scrittura["registro_ok"],
                                operazione=(
                                    "Passaggio scritto e salvato nel manoscritto; "
                                    "sezione: "
                                    + str(proposta_scrittura.get("sezione_in_sviluppo") or "non indicata")
                                    + "; versione precedente conservata."
                                ),
                            )

                            # La rilettura avviene sul manoscritto appena salvato,
                            # riletto dall'archivio e non sul testo della proposta.
                            if not annullata():
                                pubblica(
                                    "AUTORILETTURA_RACCONTO_IN_CORSO", materiale, titolo,
                                    operazione="Isola rilegge criticamente il manoscritto appena aggiornato.",
                                )
                                try:
                                    contesto_rilettura = archivio.leggi_racconto(identificativo)
                                    contesto_rilettura["sola_lettura"] = True
                                    valutatore = getattr(
                                        self.cognizione, "valuta_manoscritto_racconto", None
                                    )
                                    valutazione = (
                                        valutatore(contesto_rilettura, cancel_check=annullata, afk_giardino=True)
                                        if callable(valutatore) and not annullata() else None
                                    )
                                    if valutazione and not annullata():
                                        applicazione_rilettura = esegui_operazione_giardino(archivio.applica_valutazione_manoscritto, 
                                            contesto_rilettura, valutazione
                                        )
                                        esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                            operazione="RILETTURA_RACCONTO",
                                            materiale="RACCONTO",
                                            identificativo=identificativo,
                                            titolo=titolo,
                                            esito=(
                                                "Rilettura completata: "
                                                + applicazione_rilettura["decisione"]
                                            ),
                                            dettagli=(
                                                str(applicazione_rilettura.get("motivazione") or "")
                                                + "\nCriticità: "
                                                + "; ".join(applicazione_rilettura.get("criticita") or [])
                                                + "\nIntervento: "
                                                + str(applicazione_rilettura.get("intervento_proposto") or "")
                                            ),
                                            episode_id=episode_id,
                                        )
                                        pubblica(
                                            "AUTORILETTURA_RACCONTO_COMPLETATA", materiale, titolo,
                                            decisione=applicazione_rilettura.get("decisione", ""),
                                            punti_riusciti=applicazione_rilettura.get("punti_riusciti", []),
                                            criticita=applicazione_rilettura.get("criticita", []),
                                            motivazione=valutazione.get("motivazione", ""),
                                            intervento_proposto=applicazione_rilettura.get("intervento_proposto", ""),
                                            operazione=(
                                                "Rilettura completata; nessuna modifica automatica al testo."
                                            ),
                                        )
                                        # La riflessione viene formulata sullo stato
                                        # effettivamente persistito dopo la rilettura.
                                        if not annullata():
                                            try:
                                                contesto_riflessione = archivio.leggi_racconto(identificativo)
                                                contesto_riflessione["sola_lettura"] = True
                                                pubblica(
                                                    "RIFLESSIONE_AUTORIALE_IN_CORSO", materiale, titolo,
                                                    operazione="Isola riflette sul lavoro appena scritto e sceglie il prossimo intervento.",
                                                )
                                                riflettore = getattr(
                                                    self.cognizione, "rifletti_sul_lavoro_racconto", None
                                                )
                                                proposta_riflessione = (
                                                    riflettore(contesto_riflessione, cancel_check=annullata, afk_giardino=True)
                                                    if callable(riflettore) and not annullata() else None
                                                )
                                                if proposta_riflessione and not annullata():
                                                    applicazione_riflessione = esegui_operazione_giardino(archivio.applica_riflessione_autoriale_racconto,
                                                        contesto_riflessione, proposta_riflessione,
                                                        episode_id=episode_id
                                                    )
                                                    if applicazione_riflessione.get("prossima_azione") == "mantieni_in_pausa":
                                                        pausa = esegui_operazione_giardino(archivio.metti_racconto_in_pausa, 
                                                            identificativo,
                                                            applicazione_riflessione.get("punto_ripresa", ""),
                                                            motivo="Pausa autoriale scelta da Isola dopo la rilettura e la riflessione.",
                                                        )
                                                        esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                                            operazione="PAUSA", materiale="RACCONTO",
                                                            identificativo=identificativo, titolo=titolo,
                                                            esito="Racconto messo in pausa su decisione autoriale.",
                                                            dettagli=str(pausa.get("punto_ripresa") or ""),
                                                            episode_id=episode_id,
                                                        )
                                                    esegui_operazione_giardino(archivio.registra_attivita_isola, 
                                                        operazione="RIFLESSIONE_RACCONTO",
                                                        materiale="RACCONTO",
                                                        identificativo=identificativo,
                                                        titolo=titolo,
                                                        esito="Riflessione autoriale conservata",
                                                        dettagli=(
                                                            str(proposta_riflessione.get("riflessione") or "")
                                                            + "\nProssima azione: "
                                                            + str(applicazione_riflessione.get("prossima_azione") or "")
                                                            + "\nPunto di ripresa: "
                                                            + str(applicazione_riflessione.get("punto_ripresa") or "")
                                                        ),
                                                        episode_id=episode_id,
                                                    )
                                                    pubblica(
                                                        "RICHIESTA_VALIDAZIONE_FINALE_SALVATA" if applicazione_riflessione.get("prossima_azione") == "richiedi_validazione_finale" else "RIFLESSIONE_AUTORIALE_SALVATA", materiale, titolo,
                                                        prossima_azione=applicazione_riflessione.get("prossima_azione", ""),
                                                        punto_ripresa=applicazione_riflessione.get("punto_ripresa", ""),
                                                        riflessione=proposta_riflessione.get("riflessione", ""),
                                                        motivazione=proposta_riflessione.get("motivazione", ""),
                                                        fase=("PAUSA" if applicazione_riflessione.get("prossima_azione") == "mantieni_in_pausa" else applicazione_riflessione.get("fase", "")),
                                                        operazione=(
                                                            "Isola ha richiesto la validazione finale; il racconto non è ancora completato."
                                                            if applicazione_riflessione.get("prossima_azione") == "richiedi_validazione_finale"
                                                            else "Riflessione conservata e racconto messo in pausa."
                                                            if applicazione_riflessione.get("prossima_azione") == "mantieni_in_pausa"
                                                            else "Riflessione aggiunta al diario e prossimo intervento conservato nei metadati. Nessuna modifica al manoscritto."
                                                        ),
                                                    )
                                                elif not annullata():
                                                    pubblica(
                                                        "RIFLESSIONE_AUTORIALE_NON_DISPONIBILE", materiale, titolo,
                                                        dettaglio="La riflessione non è stata completata; manoscritto e rilettura restano conservati.",
                                                    )
                                            except Exception:
                                                LOGGER.exception("Riflessione autoriale non completata")
                                                if not annullata():
                                                    pubblica(
                                                        "RIFLESSIONE_AUTORIALE_NON_DISPONIBILE", materiale, titolo,
                                                        dettaglio="La riflessione non è stata applicata; manoscritto e rilettura restano conservati.",
                                                    )
                                    elif not annullata():
                                        pubblica(
                                            "AUTORILETTURA_RACCONTO_NON_DISPONIBILE", materiale, titolo,
                                            dettaglio="La valutazione non è stata completata; il manoscritto salvato resta invariato.",
                                        )
                                except Exception:
                                    LOGGER.exception("Rilettura critica del manoscritto non completata")
                                    if not annullata():
                                        pubblica(
                                            "AUTORILETTURA_RACCONTO_NON_DISPONIBILE", materiale, titolo,
                                            dettaglio="La rilettura non è stata applicata; il manoscritto salvato resta invariato.",
                                        )
                    elif not annullata():
                        pubblica(
                            "SCRITTURA_NON_VALIDATA", materiale, titolo,
                            dettaglio="Il passaggio non ha superato i controlli; il manoscritto è rimasto invariato.",
                        )

            LOGGER.info("Giardino consultato realmente: %s (%s)", titolo, materiale)
        except Exception:  # noqa: BLE001 — non compromettere il ciclo AFK
            if annullata():
                return
            pubblica(
                "ERRORE_OPERAZIONE", materiale_corrente, titolo_corrente,
                dettaglio="Operazione non completata; consultare il log tecnico.",
            )
            LOGGER.exception("Consultazione/valutazione autonoma del Giardino fallita")
        finally:
            # Le categorie del Giardino si contano sul risultato documentale
            # realmente conservato, non sul solo completamento del passo Qt.
            episodio_finale = getattr(self.azioni, "episode", None)
            risultato_finale = (
                episodio_finale.get("risultato_giardino")
                if isinstance(episodio_finale, dict)
                and str(episodio_finale.get("id") or "") == str(episode_id or "")
                else None
            )
            if (
                isinstance(risultato_finale, dict)
                and risultato_finale.get("completata") is True
                and not episodio_finale.get("_categoria_afk_contata")
            ):
                categoria_giardino = {
                    "crea_suggestione": "creazione_suggestione",
                    "annota_sensazione": "annotazione_sensazione",
                    "osserva_immagine": "osservazione_immagine_gdp",
                    "crea_racconto": "creazione_racconto",
                    "consulta": "consultazione_gdp",
                }.get(str(giardino_intento or "").strip().casefold())
                if categoria_giardino:
                    ctrl.registra_categoria_afk(categoria_giardino)
                    episodio_finale["_categoria_afk_contata"] = True
            # La presenza nel Giardino copre anche il lavoro cognitivo che
            # può proseguire dopo il completamento del passo fisico Qt.
            try:
                ctrl.esci_giardino()
            except Exception:  # noqa: BLE001 — non lasciare errori nel worker
                LOGGER.exception("Uscita dal contesto operativo del Giardino fallita")

    def _iniziativa(self) -> None:
        """Thread: UNA decisione AFK di Gemma, poi avvio oppure riposo.

        1.5.0 — NUOVO FLUSSO: un solo passaggio decisionale che riceve
        (a) le ultime battute reali dalla cronologia, (b) l'eventuale
        attività condivisa ancora aperta, (c) orario e fascia, (d) il
        contesto cognitivo già disponibile. La frase che finisce nel
        TAB AZIONI è formulata da Gemma: nessuna seconda chiamata,
        nessun template. Nessuna pianificazione progressiva.
        """
        planner_rilasciato = False
        try:
            ctrl = getattr(self, "_controllore", None)
            if ctrl is None or not ctrl.afk_abilitato():
                return
            esito = None
            try:
                from isola_posizioni import contesto_presenza, leggi_presenza

                presenza = leggi_presenza(self.cognizione.uploads_dir)
                pos = presenza.isola or ""
                stato_presenza = contesto_presenza(presenza)
                spunto = ""
                try:
                    contesto = getattr(self.cognizione,
                                       "contesto_iniziativa_autonoma", None)
                    if callable(contesto):
                        spunto = str(contesto(max_caratteri=420) or "").strip()
                except Exception:  # noqa: BLE001 — una fonte che fallisce
                    LOGGER.debug("Contesto cognitivo non disponibile",
                                 exc_info=True)
                # Riusa il recupero autobiografico, selezionando i record più
                # recenti e presentandoli dal più nuovo al più vecchio.
                try:
                    recupera = self.autobiografia
                    autobiografia = str(recupera() or "").strip() if callable(recupera) else ""
                except Exception:  # noqa: BLE001 — fonte facoltativa
                    LOGGER.debug("Memoria autobiografica AFK non disponibile",
                                 exc_info=True)
                    autobiografia = ""
                if autobiografia:
                    spunto = (spunto[:420].rstrip() + "\n" + autobiografia[:500]).strip()
                else:
                    spunto = spunto[:420]
                contesto_giardino = ""
                try:
                    archivio = getattr(self, "archivio_giardino", None)
                    riepilogo = getattr(archivio, "contesto_iniziativa_afk", None)
                    if callable(riepilogo):
                        contesto_giardino = str(riepilogo() or "").strip()
                except Exception:  # noqa: BLE001 — il riepilogo non deve bloccare la decisione AFK
                    LOGGER.debug("Riepilogo Giardino non disponibile per AFK", exc_info=True)
                residuo_condiviso = self._riconcilia_attivita_condivisa_completata(
                    self._attivita_condivisa()
                )
                attivita_precedenti = self._attivita_afk_recenti()
                esito = self.pianificatore.decidi_afk(
                    conversation=self._ultime_battute(),
                    attivita_condivisa=self._testo_attivita_condivisa(
                        residuo_condiviso),
                    attivita_precedenti=attivita_precedenti,
                    spunto=spunto,
                    contesto_giardino=contesto_giardino,
                    posizione=pos,
                    positions=stato_presenza,
                    stato_corporeo=self._testo_stato_corporeo(),
                )
            except Exception:  # noqa: BLE001 — il thread non deve morire
                LOGGER.exception("Decisione AFK fallita")
                return

            if not esito:
                LOGGER.info("AFK: nessuna decisione utilizzabile")
                return
            # OFF durante la chiamata a Gemma: la decisione non viene
            # avviata né registrata come iniziativa eseguita.
            if ctrl is None or not ctrl.afk_abilitato():
                LOGGER.info("AFK: disattivato durante la decisione")
                return
            # Rilettura dopo la risposta. Se la stanza attuale contraddice
            # quella in cui l'attività era stata registrata, il runtime
            # segnala un'interruzione spaziale, non una conclusione.
            stato_corporeo_corrente = self._stato_corporeo()
            if stato_corporeo_corrente.get("incoerente_spaziale"):
                try:
                    from isola_posizioni import interrompi_interazione_corporea_per_spostamento
                    interrompi_interazione_corporea_per_spostamento(
                        self.cognizione.uploads_dir,
                        str(stato_corporeo_corrente.get("stanza_corrente") or ""),
                    )
                    stato_corporeo_corrente = self._stato_corporeo()
                except Exception:  # noqa: BLE001 — non bloccare l'avvio per una riconciliazione fallita
                    LOGGER.exception("Interruzione spaziale dello stato corporeo fallita")
            # RISPOSTA MALFORMATA: nessun avvio, nessuna registrazione.
            # (Doppia difesa rispetto a sanitize_afk: qui si controlla
            # anche il caso di un chiamante che bypassi il validatore.)
            if not isinstance(esito.get("azione"), bool):
                LOGGER.info("AFK: risposta malformata, nessun avvio")
                return
            # EMI È TORNATA DURANTE L'ELABORAZIONE: nessuna attività
            # autonoma parte, e la decisione NON viene registrata (era
            # presa su un contesto ormai superato). Il finally libera i
            # flag comunque.
            if self._emi_attivo():
                LOGGER.info("AFK non avviata: Emi sta scrivendo")
                return
            if self._episodio_attivo():
                LOGGER.info("AFK: episodio gia' attivo, nessun avvio")
                return

            decisione = str(esito.get("decisione"))
            attivita_tipo = str(esito.get("attivita_tipo") or "generica")
            giardino_intento = str(esito.get("giardino_intento") or "consulta")
            attivita = str(esito.get("attivita") or "").strip()
            motivazione = str(esito.get("motivazione") or "").strip()
            frase = str(esito.get("frase") or "").strip()
            if not frase:
                frase = attivita if esito.get("azione") else motivazione
            causa_tecnica = str(esito.get("causa_tecnica") or "").strip()
            categoria = str(esito.get("categoria") or "").strip()
            if esito.get("azione_originale") is True and not attivita and not causa_tecnica:
                causa_tecnica = "attivita_vuota"

            # Una decisione senza iniziativa è comunque una decisione nuova:
            # va registrata prima di uscire, anche se il tipo residuo è digitale.
            if not esito.get("azione"):
                categorie_senza_azione = {
                    "riposo", "nessuna_iniziativa", "mantenimento_attivita_condivisa"
                }
                categoria_senza_azione = (
                    categoria if categoria in categorie_senza_azione
                    else "nessuna_iniziativa"
                )
                mantenuta = bool(
                    categoria_senza_azione == "mantenimento_attivita_condivisa"
                    and stato_corporeo_corrente.get("attiva")
                    and not stato_corporeo_corrente.get("incoerente_spaziale")
                )
                if categoria_senza_azione == "mantenimento_attivita_condivisa" and not mantenuta:
                    categoria_senza_azione = "nessuna_iniziativa"
                ctrl.registra_decisione_afk(
                    decisione, "", frase, avviata=False,
                    motivo=causa_tecnica, motivazione=motivazione,
                    causa_tecnica=causa_tecnica,
                    azione_richiesta=bool(esito.get("azione_originale")),
                    mantenuta=mantenuta,
                    categoria=categoria_senza_azione,
                    luogo=str(esito.get("luogo") or ""),
                )
                LOGGER.info(
                    "AFK: nuova decisione senza iniziativa (%s; motivazione=%s)",
                    categoria_senza_azione, motivazione or "non fornita",
                )
                return

            # Le attività digitali riusano i motori già collegati alla chat.
            if attivita_tipo in ("ricerca_web", "memoryvision"):
                if not attivita:
                    LOGGER.warning("AFK digitale non avviata: attività vuota")
                    return
                episode_id_digitale = "afk-digitale-" + uuid.uuid4().hex
                completata = False
                stato_finale = "attività non completata"
                dettaglio_digitale = ""
                stato_ricerca = {}
                luogo_effettivo = "biblioteca" if attivita_tipo == "ricerca_web" else ""
                decisione_registrata = False
                try:
                    if attivita_tipo == "memoryvision":
                        visore = getattr(self, "_memoria_visiva", None)
                        if visore is None:
                            raise RuntimeError("Strumento MemoryVision non disponibile.")
                        inventario = str(visore.controlla_nuove_immagini() or "")
                        if inventario.startswith(("ERRORE:", "Errore")):
                            raise RuntimeError(inventario[:500])
                        if self._emi_attivo():
                            return

                        # L'avvio viene registrato soltanto dopo inventario,
                        # disponibilità del tool e controllo di interruzione.
                        ctrl.registra_decisione_afk(
                            decisione, attivita, frase, avviata=True,
                            motivazione=motivazione, categoria=categoria,
                            luogo="", episode_id=episode_id_digitale,
                        )
                        decisione_registrata = True
                        risultato = str(visore.check_visual_memories(
                            attivita, cancel_check=self._emi_attivo
                        ) or "")
                        if risultato.startswith("INTERROTTA:"):
                            stato_finale = "attività interrotta"
                            return
                        if risultato.startswith(("ERRORE:", "Errore")):
                            raise RuntimeError(risultato[:500])

                        import re
                        riepilogo = re.search(
                            r"MEMORIA VISIVA:\s*(\d+) nuove osservazioni sui pixel;\s*"
                            r"(\d+) note testuali consultate;\s*(\d+) elementi pertinenti",
                            risultato,
                            flags=re.IGNORECASE,
                        )
                        if riepilogo is None:
                            raise RuntimeError(
                                "MemoryVision non ha restituito un riepilogo verificabile."
                            )
                        nuove_osservazioni = int(riepilogo.group(1))
                        note_consultate = int(riepilogo.group(2))
                        elementi_pertinenti = int(riepilogo.group(3))
                        dettaglio_digitale = (
                            f"Nuove osservazioni pixel: {nuove_osservazioni}; "
                            f"note testuali consultate: {note_consultate}; "
                            f"elementi pertinenti: {elementi_pertinenti}."
                        )
                        ctrl.registra_dettagli_memoryvision_afk(
                            nuove_osservazioni, note_consultate
                        )
                        if risultato.startswith("NESSUN_RISULTATO:") or not elementi_pertinenti:
                            stato_finale = "consultazione senza risultati pertinenti"
                            completata = False
                        elif self._emi_attivo():
                            stato_finale = "attività interrotta"
                            completata = False
                        else:
                            completata = True
                    else:
                        ctrl.registra_decisione_afk(
                            decisione, attivita, frase, avviata=True,
                            motivazione=motivazione, categoria=categoria,
                            luogo=luogo_effettivo, episode_id=episode_id_digitale,
                        )
                        decisione_registrata = True
                        from isola_posizioni import leggi_presenza
                        presenza_web = leggi_presenza(self.cognizione.uploads_dir)
                        stanza_web = str(presenza_web.isola or "").strip()
                        if stanza_web.casefold() != "biblioteca":
                            evento_movimento = ctrl.avvia_afk_se_abilitato(
                                lambda: self.azioni.start_afk(
                                    attivita, descrizione=frase,
                                    luogo="biblioteca", attivita_tipo="generica",
                                )
                            )
                            if evento_movimento is None or not evento_movimento.ok:
                                stato_finale = "spostamento verso la Biblioteca non completato"
                                return
                            id_movimento = str(getattr(evento_movimento, "episode_id", "") or "")
                            scadenza_movimento = time.monotonic() + 300.0
                            while time.monotonic() < scadenza_movimento:
                                episodio_movimento = getattr(self.azioni, "episode", None)
                                if (not isinstance(episodio_movimento, dict)
                                        or str(episodio_movimento.get("id") or "") != id_movimento):
                                    stato_finale = "spostamento verso la Biblioteca interrotto"
                                    return
                                stato_movimento = str(episodio_movimento.get("status") or "")
                                if stato_movimento in ("COMPLETATO", "ANNULLATO"):
                                    break
                                if self._emi_attivo():
                                    stato_finale = "attività interrotta"
                                    return
                                time.sleep(0.25)
                            episodio_movimento = getattr(self.azioni, "episode", None)
                            if (not isinstance(episodio_movimento, dict)
                                    or str(episodio_movimento.get("id") or "") != id_movimento
                                    or str(episodio_movimento.get("status") or "") != "COMPLETATO"):
                                stato_finale = "spostamento verso la Biblioteca interrotto"
                                return
                        ricercatore = getattr(self, "_ricercatore_web", None)
                        visione = getattr(self, "_visione_web", None)
                        if ricercatore is None or visione is None:
                            raise RuntimeError("Motore Ricerca Web non disponibile.")
                        luogo_effettivo = "biblioteca"
                        conversazione = getattr(ctrl, "conversazione", None)
                        if conversazione is None:
                            raise RuntimeError("Conversazione non disponibile per la Ricerca Web AFK.")
                        id_sessione_precedente = str(
                            ricercatore.snapshot().get("id") or ""
                        )
                        ctrl._ricerca_web_afk_in_corso = True
                        try:
                            esito_ricerca = conversazione.rispondi(
                                attivita,
                                cancel_check=self._emi_attivo,
                                origine="ricerca_web_afk",
                                contesto_decisione=(
                                    "Attività autonoma scelta da Isola: " + attivita
                                    + "\nMotivazione iniziale: " + motivazione
                                    + "\nLuogo operativo: Biblioteca."
                                ),
                                solo_isola=True,
                                abilita_handoff_operativo=False,
                            )
                            stato_ricerca = ricercatore.snapshot()
                            if self._emi_attivo():
                                stato_finale = "attività interrotta"
                                if stato_ricerca.get("stato") == "IN_CORSO":
                                    ricercatore.interrompi(
                                        "Interrotta perché Emi è tornato."
                                    )
                                return
                            conclusione_esplicita = (
                                stato_ricerca.get("stato") == "CONCLUSA"
                                and stato_ricerca.get("ultimo_evento") == "RICERCA_CONCLUSA"
                            )
                            if stato_ricerca.get("stato") == "IN_CORSO":
                                ricercatore.interrompi(
                                    "Sessione chiusa dal runtime senza conclusione esplicita di Isola."
                                )
                                stato_finale = "ricerca terminata senza conclusione esplicita"
                                stato_ricerca = ricercatore.snapshot()
                            completata = bool(
                                esito_ricerca.get("eseguito") and conclusione_esplicita
                            )
                            dettaglio_digitale = (
                                f"Stato ricerca: {stato_ricerca.get('stato') or 'non disponibile'}; "
                                f"pagine registrate: {len(stato_ricerca.get('pagine') or [])}; "
                                f"esito obiettivo: {str(stato_ricerca.get('esito_obiettivo') or 'non registrato')[:240]}; "
                                f"nuova pista: {str(stato_ricerca.get('nuova_pista') or 'nessuna')[:240]}."
                            )
                            if not completata and stato_finale == "attività non completata":
                                stato_finale = (
                                    "ricerca conclusa senza risposta"
                                    if conclusione_esplicita
                                    else "ricerca terminata senza conclusione esplicita"
                                )
                        finally:
                            ctrl._ricerca_web_afk_in_corso = False
                            stato_ricerca = ricercatore.snapshot()
                            if (
                                stato_ricerca.get("id")
                                and stato_ricerca.get("id") != id_sessione_precedente
                            ):
                                try:
                                    if stato_ricerca.get("stato") == "IN_CORSO":
                                        ricercatore.interrompi(
                                            "Sessione interrotta prima della conclusione."
                                        )
                                finally:
                                    # I Pensieri restano sospesi fino a quando
                                    # Conversazione ha ricevuto anche la risposta
                                    # finale di Gemma dopo il tool di conclusione.
                                    ctrl.esci_ricerca_web()
                    if completata:
                        ctrl.registra_categoria_afk(categoria)
                        LOGGER.info("AFK digitale completata (%s): %s", attivita_tipo, attivita[:100])
                except Exception as exc:
                    stato_finale = f"attività non completata ({type(exc).__name__})"
                    dettaglio_digitale = str(exc)[:500]
                    if attivita_tipo == "memoryvision" and not decisione_registrata:
                        try:
                            ctrl.registra_decisione_afk(
                                decisione, attivita, frase, avviata=False,
                                motivo=str(exc)[:100], motivazione=motivazione,
                                categoria=categoria, luogo="",
                                episode_id=episode_id_digitale,
                            )
                            decisione_registrata = True
                        except Exception:
                            LOGGER.exception("Decisione AFK MemoryVision non registrata")
                    LOGGER.exception("Attività AFK digitale non completata (%s)", attivita_tipo)
                finally:
                    esito_digitale = "COMPLETATA" if completata else stato_finale
                    if decisione_registrata:
                        try:
                            ctrl.registra_resoconto_afk_digitale(
                                episode_id=episode_id_digitale,
                                attivita=attivita,
                                categoria=categoria,
                                esito=esito_digitale,
                                dettagli=dettaglio_digitale,
                            )
                        except Exception:
                            LOGGER.exception("Resoconto AFK digitale non salvato")
                    ctrl._aggiorna_stato_afk(
                        episode_id_digitale,
                        "attività completata" if completata else stato_finale
                    )
                return

            # Lo stato corporeo e l'attività condivisa restano contesto.
            # Non sostituiscono la scelta di Isola né impediscono un'iniziativa
            # nuova; i movimenti reali continuano a riconciliare lo stato.
            attivita_corporea_coerente = bool(
                stato_corporeo_corrente.get("attiva")
                and not stato_corporeo_corrente.get("incoerente_spaziale")
            )
            vuole_avviare = esito.get("azione") is True and bool(attivita)

            # 1) Rende visibile la decisione strutturata prima dell'avvio.
            # Il pannello Qt legge questo stato condiviso dal motore; la
            # frase narrativa non viene usata come prova di esecuzione.
            event = None
            stato_pianificato = None
            if vuole_avviare and attivita_tipo == "giardino":
                stato_pianificato = {
                    "stato": "IN_PROGRAMMA",
                    "attivita": attivita,
                    "descrizione": frase,
                    "timestamp": datetime.now().astimezone().isoformat(),
                    "scade_a": time.time() + 8.0,
                }
                self.azioni.attivita_giardino_pianificata = stato_pianificato
                # Lascia un breve intervallo al timer GUI per mostrare
                # «In programma» prima che il motore confermi l'avvio.
                time.sleep(0.35)
                if ctrl is None or not ctrl.afk_abilitato() or self._emi_attivo():
                    self.azioni.attivita_giardino_pianificata = None
                    LOGGER.info("AFK: avvio Giardino annullato prima dell'esecuzione")
                    return

            # 2) PRIMA il motore: l'avvio vale SOLO se event.ok.
            if vuole_avviare:
                event = ctrl.avvia_afk_se_abilitato(
                    lambda: self.azioni.start_afk(
                        attivita,
                        descrizione=frase,
                        condivisa=False,
                        decisione=decisione,
                        luogo=str(esito.get("luogo") or ""),
                        attivita_tipo=attivita_tipo,
                        passi=(esito.get("passi") or [])
                        if attivita_tipo == "generica" else None,
                    )
                )
                if event is None:
                    if stato_pianificato is not None:
                        self.azioni.attivita_giardino_pianificata = None
                    LOGGER.info("AFK: OFF ha preceduto l'avvio dell'attività")
                    return
                if not event.ok:
                    if stato_pianificato is not None:
                        stato_pianificato["stato"] = "NON_AVVIATA"
                        stato_pianificato["motivo"] = str(event.reason or event.display)
                        stato_pianificato["scade_a"] = time.time() + 8.0
                    LOGGER.info("AFK non avviata (%s): %s",
                                event.reason, event.display)
                elif stato_pianificato is not None:
                    stato_pianificato["stato"] = "IN_CORSO"
                    stato_pianificato["episode_id"] = str(
                        getattr(event, "episode_id", "") or ""
                    )

            # 2) Registra la decisione soltanto dopo la conferma del motore.
            # Per il Giardino la registrazione precede il worker lungo:
            # TAB AZIONI e memoria partono dallo stesso snapshot.
            avviata = bool(event is not None and event.ok)
            motivo = ("" if avviata else
                      str(getattr(event, "reason", "") or "")
                      if event is not None else "")
            ctrl = getattr(self, "_controllore", None)
            if ctrl is not None and hasattr(ctrl, "registra_decisione_afk"):
                try:
                    ctrl.registra_decisione_afk(
                        decisione, attivita, frase,
                        avviata=avviata, motivo=motivo,
                        motivazione=motivazione, causa_tecnica=causa_tecnica,
                        azione_richiesta=bool(esito.get("azione_originale")),
                        mantenuta=bool(attivita_corporea_coerente
                                       and categoria == "mantenimento_attivita_condivisa"),
                        episode_id=(
                            str(getattr(event, "episode_id", "") or "")
                            if avviata else ""
                        ), categoria=categoria,
                        luogo=str(esito.get("luogo") or ""))
                except Exception:  # noqa: BLE001 — la memoria non blocca
                    LOGGER.exception("Decisione AFK non registrata in memoria")

            if avviata and attivita_tipo == "giardino":
                # La decisione è ormai registrata e start_afk è confermato:
                # il worker narrativo non usa il pianificatore. Lo liberiamo
                # senza cedere la prenotazione dell'iniziativa autonoma.
                with self._lock_pianificatore:
                    self._pianificatore_occupato = False
                    planner_rilasciato = True
                self._consulta_giardino_afk(
                    str(getattr(event, "episode_id", "") or ""),
                    attivita=attivita, frase=frase, motivazione=motivazione,
                    giardino_intento=giardino_intento,
                    giardino_racconto_id=str(esito.get("giardino_racconto_id") or ""),
                )

            if avviata and isinstance(getattr(self.azioni, "episode", None), dict):
                episodio_afk_corrente = self.azioni.episode
                if str(episodio_afk_corrente.get("id") or "") == str(getattr(event, "episode_id", "") or ""):
                    episodio_afk_corrente["categoria_afk"] = categoria

            if not avviata:
                if causa_tecnica:
                    LOGGER.warning(
                        "AFK: avvio non eseguito (causa_tecnica=%s; "
                        "azione_originale=%s; motivazione=%s)",
                        causa_tecnica, esito.get("azione_originale"),
                        motivazione or "non fornita",
                    )
                elif event is not None and not event.ok:
                    LOGGER.warning(
                        "AFK: il motore ha rifiutato l'avvio "
                        "(decisione=%s; motivo=%s; motivazione=%s)",
                        decisione, motivo or "non specificato",
                        motivazione or "non fornita",
                    )
                elif (stato_corporeo_corrente.get("attiva")
                      and categoria == "mantenimento_attivita_condivisa"):
                    LOGGER.info(
                        "AFK: attività condivisa mantenuta (motivazione=%s)",
                        motivazione or "non fornita",
                    )
                elif esito.get("azione") is False:
                    LOGGER.info(
                        "AFK: scelta autonoma di non avviare "
                        "(decisione=%s; motivazione=%s)",
                        decisione, motivazione or "non fornita",
                    )
                else:
                    LOGGER.info(
                        "AFK: attività non avviata per condizione operativa "
                        "(decisione=%s; motivazione=%s)",
                        decisione, motivazione or "non fornita",
                    )
                return
            # NESSUN self._mostra(...): l'attività autonoma non entra
            # nella chat di Emi. La mostra il TAB AZIONE.
            LOGGER.info("AFK avviata (%s): %s", decisione, attivita[:80])
        except Exception:  # noqa: BLE001
            LOGGER.exception("Gestione dell'iniziativa autonoma fallita")
        finally:
            # Se il worker ha già ceduto il planner al lavoro del Giardino,
            # non deve liberare una prenotazione successiva (per esempio chat).
            with self._lock_pianificatore:
                if not planner_rilasciato:
                    self._pianificatore_occupato = False
                self._iniziativa_in_corso = False

    def avvia(self) -> None:
        self._chiuso.clear()

        def _ciclo() -> None:
            while not self._chiuso.wait(self._intervallo):
                self.tick()

        self._thread = self._avvia_worker(
            _ciclo, name="isola-ponte"
        )

    def chiudi(self, timeout: float = 15.0) -> bool:
        """Ferma il polling e attende anche i worker di rumore e planner."""
        self._chiuso.set()
        scadenza = time.monotonic() + max(0.0, float(timeout))
        corrente = threading.current_thread()
        with self._mx_worker:
            workers = tuple(self._workers)
        for thread in workers:
            if thread is corrente:
                continue
            residuo = scadenza - time.monotonic()
            if residuo <= 0:
                break
            if thread.is_alive():
                thread.join(timeout=residuo)
        with self._mx_worker:
            vivi = [t.name for t in self._workers if t.is_alive()]
        if vivi:
            LOGGER.error(
                "Chiusura Ponte incompleta: worker ancora attivi: %s",
                ", ".join(sorted(vivi)),
            )
            return False
        return True

# base_dir del motore: uploads_dir ne e' DERIVATO come
# base_dir / "data" / "uploads" (NON passare uploads come base_dir).
DEFAULT_BASE_DIR = r"F:\OPEN WebUI"


def costruisci(
    base_dir: Optional[str] = None,
    url: Optional[str] = None,
    modello: Optional[str] = None,
) -> dict[str, Any]:
    """Crea e collega tutti gli oggetti. NESSUNA finestra, NESSUN mainloop.

    Ritorna il dizionario dei pezzi: serve sia al main() sia ai test,
    che cosi' verificano il wiring senza un display.
    """
    base = Path(base_dir) if base_dir else Path(DEFAULT_BASE_DIR)
    uploads = base / "data" / "uploads"

    # --- 1. gestore unico per le richieste a Gemma ---
    kwargs_llm: dict[str, Any] = {}
    if url:
        kwargs_llm["url"] = url
    if modello:
        kwargs_llm["model"] = modello
    llm = IsolaLLM(**kwargs_llm)

    # --- 2. memoria: UNA sola istanza per tutti ---
    # La proiezione e' il file di Isola, gia' scelto da
    # NOME_PROIEZIONE_CTK: parte vuoto e si riempie con le nuove
    # conversazioni. Il guard di isola_memoria (dimensione > 0 and not
    # ha_importato) rifiuta solo un file che ha gia' contenuto, quindi
    # un file nuovo va scritto senza difesa.
    memoria = Memoria(
        uploads_dir=uploads,
        nome_proiezione=NOME_PROIEZIONE_CTK,
    )
    memoria.apri()

    # --- 3. conversazione (carica i prompt da prompts/) ---
    conversazione = Conversazione(
        uploads_dir=uploads, llm=llm, memoria=memoria,
        proiezione_attiva=True,
    )
    conversazione.apri()

    # Metadato terminale del ritratto: Conversazione intercetta la tool call
    # nella stessa generazione e la inoltra al parser Qt senza eseguire handler.
    cartella_ritratti = uploads / "volto"
    try:
        file_ritratti = sorted(
            (
                percorso.name
                for percorso in cartella_ritratti.iterdir()
                if percorso.is_file()
                and percorso.suffix.lower() in {".jpg", ".jpeg", ".png"}
            ),
            key=str.casefold,
        ) if cartella_ritratti.is_dir() else []
    except OSError:
        file_ritratti = []
        LOGGER.exception("Inventario dei ritratti non leggibile")

    # L'inventario viene fornito nel system prompt in forma leggibile e
    # strutturata. Evita un enum enorme, che rende fragile il tool-calling.
    conversazione.ritratti_disponibili = file_ritratti
    schema_ritratto = {
        "file": {
            "type": "string",
            "description": "Nome esatto del file scelto dall'inventario reale. Non inventare nomi.",
        },
        "occhi": {
            "type": "string",
            "description": "Interpretazione degli occhi nella scena della chat, non copiare il nome file. Se non deducibile: non specificato.",
        },
        "bocca": {
            "type": "string",
            "description": "Interpretazione della bocca nella scena della chat, non copiare il nome file. Se non deducibile: non specificato.",
        },
        "mano": {
            "type": "string",
            "description": "Interpretazione della posizione/gesto della mano nella scena della chat. Se non deducibile: non specificato.",
        },
        "oggetto": {
            "type": "string",
            "description": "Oggetto presente nella scena della chat oppure assente/non specificato. Non copiare il nome file.",
        },
        "azione": {
            "type": "string",
            "description": "Azione visibile interpretata dalla conversazione, non copiare il nome file. Se non deducibile: non specificato.",
        },
        "fase_azione": {
            "type": "string",
            "enum": ["intenzione", "preparazione", "in_corso", "conclusa", "nessuna_azione_fisica", "non_verificabile"],
            "description": "Fase temporale dell'azione attribuita a Isola: non confondere proposte o futuro con azioni iniziate. Usa non_verificabile se non ci sono evidenze.",
        },
        "soggetto_azione": {
            "type": "string",
            "enum": ["isola", "emi", "entrambi", "nessuno", "non_verificabile"],
            "description": "Chi sta effettivamente compiendo l'azione, non chi la propone. Usa non_verificabile se non è chiaro.",
        },
    }

    conversazione.registra_strumento(
        "seleziona_ritratto",
        "Dopo aver scritto la risposta, confronta l'inventario strutturato dei "
        "ritratti. Chiama questo strumento con il nome esatto del file scelto "
        "e con i cinque parametri che hai ricavato autonomamente dalla scena "
        "della chat, oltre alla fase temporale e al soggetto dell'azione. "
        "Non rappresentare intenzioni, proposte o azioni attribuite a Emi "
        "come fatti fisici di Isola.",
        schema_ritratto,
        lambda **argomenti: "",
    )
    conversazione.strumenti["seleziona_ritratto"]["schema"]["function"]["parameters"]["required"] = [
        "file", "occhi", "bocca", "mano", "oggetto", "azione",
        "fase_azione", "soggetto_azione"
    ]

    prompt_avvio = conversazione.carica_prompt()
    if prompt_avvio.get("errore"):
        LOGGER.warning("Prompt non precaricati: %s", prompt_avvio["errore"])
    else:
        LOGGER.info(
            "Prompt precaricati in RAM: %s file, %s caratteri",
            len(prompt_avvio["file"]), len(prompt_avvio["testo"]),
        )

    # --- 4. motore cognitivo: sottoclasse del motore originale ---
    cognizione = Cognizione(
        base_dir=str(base), llm=llm, memoria=memoria
    )

    # --- 5. coordinazione: creata piu' SOTTO, dopo le azioni ---
    # Il Controllore va creato DOVE azioni viene costruito: riferirsi a
    # una variabile locale prima della sua assegnazione fa scattare
    # UnboundLocalError, per quanto la variabile "esista" piu' avanti
    # nella stessa funzione.

    # --- 5b. STRUMENTI (Isola - Diario Visivo e Introspezione) ---
    # Il modulo tool e' OWUI ma e' una classe portabile: __init__ fa
    # solo self.valves = self.Valves() e i default dei Valves
    # coincidono con uploads/. La classe protegge gia' dal path
    # traversal, quindi non serve un guscio nostro.
    #
    # I nomi dei parametri sono quelli REALI delle funzioni: il
    # modello li deve riconoscere, quindi non vanno rinominati.
    strumenti_registrati: list[str] = []
    _memoria_visiva = None
    try:
        # FASE 4-C: il modulo e' nostro, non piu' owui_*
        from isola_strumento_memoria_visiva import Tools as _MemoriaVisiva

        _memoria_visiva = _MemoriaVisiva()

        # I Valves del tool hanno DEFAULT HARDCODED su
        # F:\OPEN WebUI e su un endpoint/modello fissi. Li riallineiamo
        # alla NOSTRA configurazione: cosi' se cambia base_dir o
        # modello, il tool li segue invece di puntare altrove.
        _memoria_visiva.valves.VISUAL_DIR = str(uploads / "memoryvision")
        _memoria_visiva.valves.LMSTUDIO_API_URL = llm.chat_url
        _memoria_visiva.valves.VISION_MODEL = llm.model
        # FASE 1 MEMORYVISION: la richiesta multimodale passa dal worker
        # unico (IsolaLLM.interprete) invece che da una chiamata HTTP
        # diretta. Il payload con image_url va invariato: nessuna modifica
        # a isola_llm.py. Senza questa iniezione il tool resta standalone.
        _memoria_visiva.llm = llm
        cognizione.analizzatore_visivo = _memoria_visiva
        try:
            conversazione.contesto_memoryvision_avvio = (
                _memoria_visiva.controlla_nuove_immagini()
            )
            LOGGER.info(
                "Controllo MemoryVision all'avvio: %s",
                conversazione.contesto_memoryvision_avvio[:500],
            )
        except Exception:  # noqa: BLE001 — la chat resta disponibile
            LOGGER.exception("Controllo MemoryVision all'avvio non riuscito")

        _elenco = [
            (
                "check_visual_memories",
                "Cerca per argomento nei ricordi visivi di Isola. Usalo "
                "quando Emi domanda se un soggetto compare nelle immagini o "
                "quando vuoi consultare un ricordo visivo. Consulta le note "
                "già salvate e analizza progressivamente le immagini prive "
                "di nota, rispettando il limite per chiamata. Le descrizioni "
                "già salvate sono NOTE TESTUALI NON VERIFICATE sui pixel: "
                "riportale come ricordi, mai come osservazioni appena "
                "effettuate. Non usarlo per contare le immagini; per il "
                "conteggio usa count_memory_images. Per osservare direttamente "
                "una specifica immagine usa identify_image.",
                {
                    "query_topic": {
                        "type": "string",
                        "description": (
                            "Soggetto o tema da cercare nelle note e nelle "
                            "osservazioni visive; per esempio 'fiore'. "
                            "Stringa vuota per elencare tutti i ricordi."
                        ),
                    }
                },
                _memoria_visiva.check_visual_memories,
            ),
            (
                "save_visual_note",
                "Salva o aggiorna la nota di un ricordo visivo nel file "
                ".txt associato a un'immagine ESISTENTE. Usala solo dopo "
                "aver osservato davvero i pixel con identify_image o dopo "
                "un'analisi visiva diretta riuscita. Non ricostruire "
                "l'OSSERVAZIONE da supposizioni, impressioni o vecchie note. "
                "Mantieni distinte OSSERVAZIONE (solo pixel) e IMPRESSIONE "
                "DI ISOLA (lettura personale). La nota precedente viene "
                "conservata automaticamente prima dell'aggiornamento.",
                {
                    "image_name": {
                        "type": "string",
                        "description": (
                            "Nome del file immagine (es. ricordo.jpg)."
                        ),
                    },
                    "description": {
                        "type": "string",
                        "description": (
                            "OSSERVAZIONE: solo cio' che si vede nei "
                            "pixel — persone, animali, oggetti, posizioni, "
                            "posture, abiti, colori, scritte, numeri, "
                            "dettagli piccoli; segnala cio' che e' incerto. "
                            "Nessuna interpretazione, nessuna poesia, "
                            "nessun riferimento personale."
                        ),
                    },
                    "impressione": {
                        "type": "string",
                        "description": (
                            "IMPRESSIONE DI ISOLA: atmosfera, sensazioni "
                            "ed emozioni, associazioni personali, "
                            "significati evocativi. La tua voce poetica "
                            "va SOLO qui, mai dentro l'osservazione "
                            "(facoltativo)."
                        ),
                    },
                    "title": {
                        "type": "string",
                        "description": (
                            "Titolo breve che coglie l'essenza del "
                            "ricordo (opzionale)."
                        ),
                    },
                    "emotion": {
                        "type": "string",
                        "description": (
                            "L'emozione predominante o il mood (opzionale)."
                        ),
                    },
                },
                _memoria_visiva.save_visual_note,
            ),
            (
                "rename_visual_memory",
                "Rinomina un ricordo visivo: sposta insieme immagine e "
                "file .txt, cosi' non resta nessun ricordo orfano.",
                {
                    "old_filename": {
                        "type": "string",
                        "description": "Il nome attuale del file.",
                    },
                    "new_filename": {
                        "type": "string",
                        "description": (
                            "Il nuovo nome. Se non ha estensione le "
                            "viene aggiunta quella originale."
                        ),
                    },
                },
                _memoria_visiva.rename_visual_memory,
            ),
            (
                "controlla_nuove_immagini_memoryvision",
                "Controlla l'inventario di MemoryVision confrontandolo con "
                "l'ultimo controllo registrato. Rileva immagini aggiunte, "
                "rimosse o modificate tramite impronta SHA-256. È un controllo "
                "dei file: NON apre, osserva o descrive i pixel. Usalo quando "
                "Emi chiede se ci sono nuove immagini o ti chiede di controllarle.",
                {},
                _memoria_visiva.controlla_nuove_immagini,
            ),
        ]

        for nome, descrizione, parametri, handler in _elenco:
            conversazione.registra_strumento(
                nome, descrizione, parametri, handler
            )
            strumenti_registrati.append(nome)
    except Exception:  # noqa: BLE001 — senza strumenti la chat funziona
        LOGGER.exception("Strumento memoria_visiva non disponibile")

    # --- 5c. STRUMENTI (Cognitive & Memory Agent) ---
    # 11 strumenti reali. ESCLUSI le 6 @property (isola_dir,
    # discussions_dir, ...) che sono percorsi, non strumenti: il
    # modello non deve leggere i percorsi del disco.
    #
    # Gli handler ASYNC (5) vengono eseguiti dal ciclo di
    # isola_conversazione con asyncio.run: nessuna modifica al tool.
    #
    # Il tool legge/scrive i FILE REALI di Isola (thoughts, intuizioni,
    # discussione/): nessuna migrazione, base_dir coincide.
    try:
        # FASE 4-C: il modulo e' nostro, non piu' owui_*
        from isola_strumento_memoria_cognitiva import Tools as _MemoriaCognitiva

        _mc = _MemoriaCognitiva()
        # i Valves hanno ISOLA_DIR hardcoded: lo riallineiamo alla
        # nostra configurazione, come fatto per memoria_visiva.
        _mc.valves.ISOLA_DIR = str(uploads)
        try:
            n_diari = _mc.precarica_discussioni()
            LOGGER.info("Memoria Markdown precaricata in RAM: %s diari", n_diari)
        except Exception:  # noqa: BLE001 — la memoria resta disponibile su richiesta
            LOGGER.exception("Precaricamento dei diari Markdown non riuscito")

        # --- FASE 4-C: il patch di "PASSO 1" NON serve piu' ---
        # conversation_file e' gia' giusto dentro il NOSTRO modulo
        # (isola_strumento_memoria_cognitiva punta a
        # isola_conversazione_ctk.txt). La regola "RICORDO DEL PASSATO"
        # del prompt 03 legge quindi il file nostro direttamente.

        _strumenti_mc = [
            # --- memoria delle discussioni ---
            ("leggi_conversazione",
             "Legge le ultime battute della conversazione con Emi, "
             "verbatim, con i ruoli. Usala quando Emi chiede di una "
             "conversazione passata o di riprendere il discorso.",
             {"limite": {"type": "integer",
                         "description": "Quante battute leggere (default 20)."},
              "data": {"type": "string",
                       "description": ("Data opzionale GG-MM-AAAA o "
                                       "AAAA-MM-GG: legge solo quel giorno.")}},
            _mc.leggi_conversazione),
            ("save_or_update_log",
             "Salva un resoconto, una decisione o i punti chiave nel diario "
             "delle discussioni. Non serve indicare data o numero: c'e' un "
             "solo file per giornata, e ogni salvataggio dello stesso giorno "
             "lo aggiorna. Il giorno successivo si apre un nuovo diario.",
             {"content": {"type": "string",
                          "description": "Il testo da salvare."},
              "emotion": {"type": "string",
                          "description": "Emozione dominante (opzionale)."}},
            _mc.save_or_update_log),
            ("read_log_file",
             "Legge integralmente un file di discussione specifico.",
             {"data": {"type": "string",
                       "description": "Data GG-MM-AAAA o il nome completo del file "
                                      "(es. discussione_28-11-2026_2.md): con il "
                                      "nome il numero si ricava da li'."},
              "numero": {"type": "integer",
                         "description": "Numero della discussione (opzionale: "
                                        "1 se manca)."}},
            _mc.read_log_file),
            ("list_memories",
             "Elenca tutti i file di memoria delle discussioni disponibili.",
             {}, _mc.list_memories),
            ("find_memory_by_keyword",
             "Cerca parole o frasi nei file di memoria delle discussioni.",
             {"query": {"type": "string",
                        "description": "Testo da cercare."}},
            _mc.find_memory_by_keyword),
            # --- pensieri e intuizioni ---
            ("leggi_ultimi_pensieri",
             "Recupera gli ultimi pensieri autonomi di Isola.",
             {"limite": {"type": "integer",
                         "description": "Quanti pensieri (default 5)."}},
            _mc.leggi_ultimi_pensieri),
            ("leggi_ultime_intuizioni",
             "Recupera le intuizioni di Isola: con solo_inexplorate=True "
             "mostra quelle in riposo, con False tutte.",
             {"limite": {"type": "integer", "description": "Quante (default 3)."},
              "solo_inexplorate": {"type": "boolean",
                                   "description": "True = solo non esplorate."}},
            _mc.leggi_ultime_intuizioni),
            ("marca_intuizione_esplorata",
             "Marca come esplorata un'intuizione che e' stata discussa.",
             {"frammento_testo": {"type": "string",
                                  "description": "Frammento che identifica "
                                                 "l'intuizione."}},
            _mc.marca_intuizione_esplorata),
            # --- risveglio e finestra di pensiero ---
            ("check_awakening",
             "Recupera il contesto dell'ultimo risveglio: quanto tempo e' "
             "passato e lo stato biologico. Da usare all'avvio di una chat.",
             {}, _mc.check_awakening),
            ("battito_finestra",
             "Verifica lo stato della Finestra di Pensiero e se ci sono "
             "impulsi in attesa.",
             {}, _mc.battito_finestra),
            ("semina_pensiero",
             "Deposita un impulso, una domanda o una direttiva nella "
             "Finestra di Pensiero autonoma.",
             {"impulso": {"type": "string",
                          "description": "L'impulso da seminare."}},
            _mc.semina_pensiero),
        ]

        for nome, descrizione, parametri, handler in _strumenti_mc:
            conversazione.registra_strumento(
                nome, descrizione, parametri, handler
            )
            strumenti_registrati.append(nome)
    except Exception:  # noqa: BLE001 — senza strumenti la chat funziona
        LOGGER.exception("Strumento memoria_cognitiva non disponibile")

    _ricercatore_web = None
    _controllore_ricerca_ref: dict[str, Any] = {"value": None}

    # --- 5d. STRUMENTI (Isola — Visione e Web) ---
    # 7 funzioni, tutte SYNC. La ricerca web ha un doppio import
    # nel tool: prova `ddgs` e poi `duckduckgo_search`. Sul PC
    # dell'utente e' presente solo il secondo, e il fallback copre.
    _vw = None
    try:
        # FASE 4-C: il modulo e' nostro, non piu' owui_*
        from isola_strumento_visione_web import Tools as _VisioneWeb

        _vw = _VisioneWeb()
        # stessi tre riallineamenti di memoria_visiva
        _vw.valves.VISUAL_DIR = str(uploads / "memoryvision")
        _vw.valves.LMSTUDIO_API_URL = llm.chat_url
        _vw.valves.VISION_MODEL = llm.model
        # Le richieste multimodali passano dal worker unico, come MemoryVision.
        _vw.llm = llm
        from isola_ricercatore import ArchivioPreferitiWeb, RicercatoreWeb
        _ricercatore_web = RicercatoreWeb(uploads / "isola_web_searches.jsonl")
        _preferiti_web = ArchivioPreferitiWeb(uploads / "isola_web_preferiti.json")

        def _leggi_pagina_web(url: str, max_chars: int = 8000) -> str:
            """Applica la memoria delle fonti a ogni uso della lettura HTTP diretta."""
            fonte_memorizzata = _ricercatore_web.fonte_da_evitare(url)
            if fonte_memorizzata:
                return (
                    "Fonte evitata in base alla memoria di accesso: "
                    f"{fonte_memorizzata['dominio']} ha già restituito HTTP "
                    f"{fonte_memorizzata['stato_http']} con il metodo "
                    f"{fonte_memorizzata['metodo']}. Non ripetere la lettura "
                    "diretta; scegli una fonte alternativa o un metodo autorizzato diverso."
                )
            risultato = _vw.read_web_page(url, max_chars)
            if risultato.strip().casefold().startswith("la pagina ha risposto http 403"):
                _ricercatore_web.registra_accesso_negato(
                    url, 403, motivo="Il server ha rifiutato la lettura HTTP diretta."
                )
            return risultato


        _strumenti_vw = [
            ("search_web",
             "Cerca sul web e restituisce i risultati in testo. Per un'esplorazione "
             "continuativa in Biblioteca, consulta prima elenca_ricerche_web; "
             "riprendi una ricerca pertinente o avviane una nuova con titolo breve, "
             "poi usa cerca_in_ricerca_web: solo il percorso dedicato aggiorna il pannello "
             "Ricerca Web e registra la sessione.",
             {"query": {"type": "string", "description": "La ricerca."},
              "site_filter": {"type": "string",
                              "description": "Limita a un sito (opzionale)."},
              "depth": {"type": "integer",
                        "description": "Quanti risultati (default 3)."},
              "save_to_memory": {"type": "boolean",
                                 "description": "Salva in memoria (opzionale)."}},
            _vw.search_web),
            ("read_web_page",
             "Scarica una pagina web e ne restituisce il TESTO (titolo + paragrafi) "
             "e i riferimenti alle immagini individuate. Per una sessione in "
             "Biblioteca consulta prima l'indice e apri o riprendi la ricerca "
             "pertinente; poi usa leggi_pagina_in_ricerca_web, così la lettura viene "
             "registrata nel pannello e nell'archivio della ricerca.",
             {"url": {"type": "string", "description": "L'indirizzo http/https."},
              "max_chars": {"type": "integer",
                            "description": "Quanti caratteri (default 8000)."}},
            _leggi_pagina_web),
            ("list_memory_images",
             "Elenca i nomi dei file immagine presenti nella cartella "
             "memoryvision. Usalo quando vuoi sapere quali immagini sono "
             "disponibili, per tua esplorazione o su richiesta di Emi, "
             "oppure quando non hai ancora identificato un'immagine precisa.",
             {}, _vw.list_memory_images),
            ("count_memory_images",
             "Conta i file immagine presenti in memoryvision e distingue "
             "quelli con una nota testuale .txt associata da quelli senza. "
             "Usalo quando vuoi conoscere il numero di immagini archiviate, "
             "per tua iniziativa o su richiesta di Emi. "
             "Non apre le immagini e non avvia analisi con Gemma.",
             {}, _vw.count_memory_images),
            ("identify_image",
             "Osserva direttamente i pixel dell'immagine con Gemma 4 "
             "e restituisce una descrizione visiva neutrale, senza ricerca "
             "web automatica. È lo strumento da usare quando scegli di guardare, "
             "osservare o descrivere direttamente una specifica immagine, "
             "per tua curiosità oppure su richiesta di Emi, in "
             "memoryvision o a un URL. Non usare le vecchie descrizioni al "
             "posto dell'osservazione. Distingui dettagli visibili e "
             "incertezze; non inventare identità o contesti. Per cercare "
             "nomi o riscontri sul web, usa separatamente search_web. Se stai "
             "svolgendo una sessione in Biblioteca, osserva le immagini delle "
             "pagine con osserva_immagine_in_ricerca_web per registrare l'esito.",
             {"target": {"type": "string",
                         "description": "Nome del file oppure URL."},
              "domanda": {"type": "string",
                          "description": "Domanda mirata da porre "
                                         "(opzionale: senza, descrizione generale)."}},
            _vw.identify_image),
            ("visual_search",
             "Osserva immagini locali/URL o cerca sul web anche quando nasce una tua "
             "curiosità visiva spontanea, senza bisogno di una richiesta di Emi. "
             "Modalità: mirata, temporanea, esplorativa, memoria. Solo mode=memoria "
             "salva permanentemente i risultati web; le altre modalità non li "
             "conservano in MemoryVision. Un'immagine locale viene soltanto osservata.",
             {"query": {"type": "string", "description": "Cosa cercare."},
              "mode": {"type": "string",
                       "enum": ["mirata", "temporanea", "esplorativa", "memoria"],
                       "description": "mirata (default), temporanea, esplorativa oppure memoria."},
              "site_filter": {"type": "string",
                              "description": "Limita a un sito (opzionale)."},
              "max_candidates": {"type": "integer",
                                 "description": "Quanti candidati (default 4)."},
              "domanda": {"type": "string",
                          "description": "Domanda mirata (opzionale)."}},
            _vw.visual_search),
            ("identify_reverse_image",
             "Ricerca visiva inversa: partendo da un'immagine, trova "
             "dove compare e cosa rappresenta.",
             {"target": {"type": "string",
                         "description": "Nome del file oppure URL."}},
            _vw.identify_reverse_image),
            ("search_and_save_image",
             "Cerca un'immagine sul web e la salva in MemoryVision quando scegli "
             "autonomamente di conservarla, oppure quando Emi lo richiede.",
             {"query": {"type": "string", "description": "Cosa cercare."},
              "site_filter": {"type": "string",
                              "description": "Limita a un sito (opzionale)."},
              "filename_prefix": {"type": "string",
                                  "description": "Prefisso del file salvato "
                                                 "(opzionale)."}},
            _vw.search_and_save_image),
        ]

        for nome, descrizione, parametri, handler in _strumenti_vw:
            conversazione.registra_strumento(
                nome, descrizione, parametri, handler
            )
            strumenti_registrati.append(nome)

        # La ricerca approfondita è una sessione esplicita, non una semplice
        # query isolata. L'indice deve essere stato consultato di recente.
        _indice_ricerche_consultato_il = 0.0

        def _inizia_ricerca_web(motivazione: str, titolo: str = "",
                                domande: str = "", utilizzo: str = "") -> str:
            nonlocal _indice_ricerche_consultato_il
            if time.monotonic() - _indice_ricerche_consultato_il > 120:
                return ("Ricerca non avviata: consulta prima elenca_ricerche_web, "
                        "valuta le ricerche esistenti e poi riprova con il titolo breve scelto.")
            if not str(titolo or "").strip():
                return ("Ricerca non avviata: formula un titolo breve e specifico, "
                        "distinto dalla motivazione, poi ripeti la chiamata.")
            ctrl = _controllore_ricerca_ref.get("value")
            if ctrl is None:
                return "Ricerca Web non disponibile: Controllore non inizializzato."
            try:
                from isola_posizioni import leggi_presenza
                presenza = leggi_presenza(uploads)
                stanza = str(presenza.isola or "").strip()
                if stanza.casefold() != "biblioteca":
                    return (
                        "Ricerca non avviata: per esplorare il Web devi trovarti "
                        "fisicamente in Biblioteca. La posizione attuale non è "
                        "Biblioteca o non è verificabile."
                    )
                if not ctrl.entra_ricerca_web():
                    return "Ricerca non avviata: un altro contesto esclusivo è attivo."
                try:
                    _indice_ricerche_consultato_il = 0.0
                    stato = _ricercatore_web.inizia(
                        motivazione, domande, utilizzo, stanza, titolo=titolo
                    )
                except Exception:
                    ctrl.esci_ricerca_web()
                    raise
                return _con_ancora_ricerca_web(
                    json.dumps(_ricercatore_web.riepilogo(), ensure_ascii=False)
                )
            except Exception as errore:
                return f"Impossibile avviare la ricerca web: {type(errore).__name__}: {errore}"

        def _con_ancora_ricerca_web(risultato: str) -> str:
            """Aggiunge una sola àncora breve ai risultati degli strumenti di esplorazione."""
            stato = _ricercatore_web.riepilogo()
            fonti_da_evitare = _ricercatore_web.memoria_fonti(12)
            promemoria = (
                "[Promemoria Ricerca Web] Titolo: "
                + str(stato.get("titolo") or "")[:120]
                + " | Obiettivo iniziale: "
                + str(stato.get("motivazione_iniziale") or "")[:240]
                + " | Domanda attuale: "
                + str(stato.get("domande") or "")[:240]
            )
            if fonti_da_evitare:
                promemoria += " | Domini da non riaprire con lettura HTTP diretta: " + ", ".join(
                    str(voce.get("dominio") or "") for voce in fonti_da_evitare
                )
            try:
                dati = json.loads(risultato)
                if not isinstance(dati, dict):
                    dati = {"risultato": str(risultato or "")}
            except (TypeError, json.JSONDecodeError):
                dati = {"risultato": str(risultato or "")}
            dati["promemoria_ricerca"] = promemoria
            if fonti_da_evitare:
                dati["fonti_da_evitare"] = fonti_da_evitare
            return json.dumps(dati, ensure_ascii=False)

        def _cerca_in_ricerca_web(query: str, site_filter: str = "",
                                  depth: int = 3) -> str:
            try:
                if _ricercatore_web.snapshot().get("stato") != "IN_CORSO":
                    return ("Nessuna sessione attiva: consulta elenca_ricerche_web, "
                            "poi riprendi la ricerca pertinente o avviane una nuova.")
                # Isola valuta un solo risultato per volta: una nuova query
                # avviene soltanto dopo aver ragionato sulla pagina precedente.
                risultato = _vw.search_web(query, site_filter, 1, False)
                _ricercatore_web.registra_ricerca(query, risultato)
                return _con_ancora_ricerca_web(risultato)
            except Exception as errore:
                return f"Ricerca web non riuscita: {type(errore).__name__}: {errore}"

        def _leggi_in_ricerca_web(
            url: str, motivo_visita: str, max_chars: int = 8000
        ) -> str:
            try:
                if _ricercatore_web.snapshot().get("stato") != "IN_CORSO":
                    return ("Nessuna sessione attiva: consulta elenca_ricerche_web, "
                            "poi riprendi la ricerca pertinente o avviane una nuova.")
                url_richiesto = str(url or "").strip().rstrip("/").casefold()
                for pagina_precedente in (_ricercatore_web.snapshot().get("pagine") or []):
                    url_letto = str(pagina_precedente.get("url") or "").strip().rstrip("/").casefold()
                    if url_richiesto and url_richiesto == url_letto:
                        return "Questa pagina è già stata consultata. Valuta il risultato e scegli una pagina diversa."
                risultato = _leggi_pagina_web(url, max_chars)
                _ricercatore_web.registra_pagina(url, risultato, motivo_visita)
                return _con_ancora_ricerca_web(risultato)
            except Exception as errore:
                return f"Lettura della pagina non riuscita: {type(errore).__name__}: {errore}"

        def _valuta_pagina_ricerca_web(
            url: str, informazione_valida: str = "", valutazione: str = "",
            riferimento: str = "",
        ) -> str:
            try:
                pagina = _ricercatore_web.valuta_pagina(
                    url, informazione_valida, valutazione, riferimento
                )
                return _con_ancora_ricerca_web(json.dumps({
                    "url": pagina.get("url"),
                    "valutazione": pagina.get("valutazione"),
                    "informazione_valida": pagina.get("informazione_valida", ""),
                    "riferimento_obiettivo": pagina.get("riferimento_obiettivo", ""),
                }, ensure_ascii=False))
            except Exception as errore:
                return f"Valutazione della pagina non riuscita: {type(errore).__name__}: {errore}"

        def _osserva_immagine_ricerca(url: str, domanda: str = "") -> str:
            try:
                if _ricercatore_web.snapshot().get("stato") != "IN_CORSO":
                    return ("Nessuna sessione attiva: consulta elenca_ricerche_web, "
                            "poi riprendi la ricerca pertinente o avviane una nuova.")
                risultato = _vw.identify_image(url, domanda)
                _ricercatore_web.registra_osservazione(url, risultato)
                return risultato
            except Exception as errore:
                return f"Osservazione non riuscita: {type(errore).__name__}: {errore}"

        def _aggiorna_pensieri_ricerca_web(
            motivazione: str = "", domande: str = "", utilizzo: str = ""
        ) -> str:
            try:
                stato = _ricercatore_web.aggiorna_pensieri(
                    motivazione, domande, utilizzo
                )
                return _con_ancora_ricerca_web(json.dumps({
                    "stato": stato.get("stato"),
                    "pensieri": (stato.get("pensieri") or [])[-3:],
                    "ultimo_evento": stato.get("ultimo_evento"),
                }, ensure_ascii=False))
            except Exception as errore:
                return f"Aggiornamento dei pensieri non riuscito: {type(errore).__name__}: {errore}"

        def _stato_ricerca_web(url: str = "") -> str:
            try:
                return _con_ancora_ricerca_web(json.dumps(
                    _ricercatore_web.riepilogo(
                        includi_testo_pagine=bool(str(url or "").strip()),
                        url_pagina=url,
                    ),
                    ensure_ascii=False,
                ))
            except Exception as errore:
                return f"Stato della ricerca non disponibile: {type(errore).__name__}: {errore}"

        def _elenca_ricerche_web(limite: int = 15) -> str:
            nonlocal _indice_ricerche_consultato_il
            try:
                elenco = _ricercatore_web.elenca_ricerche(limite)
                _indice_ricerche_consultato_il = time.monotonic()
                return json.dumps(elenco, ensure_ascii=False)
            except Exception as errore:
                LOGGER.exception("Indice delle ricerche Web non disponibile")
                return f"Indice delle ricerche non disponibile: {type(errore).__name__}: {errore}"

        def _elenca_ricerche_web_concluse() -> str:
            """Elenca tutte le ricerche con almeno una conclusione persistita."""
            try:
                return json.dumps(
                    _ricercatore_web.elenca_concluse(), ensure_ascii=False
                )
            except Exception as errore:
                LOGGER.exception("Elenco delle ricerche Web concluse non disponibile")
                return json.dumps({
                    "disponibile": False, "totale_concluse": 0, "ricerche": [],
                    "messaggio": f"Archivio delle ricerche non consultabile: {type(errore).__name__}.",
                }, ensure_ascii=False)

        def _cerca_ricerche_web(query: str = "", limite: int = 5) -> str:
            """Consulta l'indice storico senza attivare la Ricerca Web."""
            try:
                return json.dumps(
                    _ricercatore_web.cerca_storico(query, limite),
                    ensure_ascii=False,
                )
            except Exception as errore:
                LOGGER.exception("Ricerca nello storico Web non riuscita")
                return f"Archivio delle ricerche non consultabile: {type(errore).__name__}: {errore}"

        def _dettaglio_ricerca_web(ricerca_id: str) -> str:
            """Legge il dossier persistente senza riprendere la sessione."""
            try:
                return json.dumps(
                    _ricercatore_web.dettaglio_storico(ricerca_id),
                    ensure_ascii=False,
                )
            except Exception as errore:
                LOGGER.exception("Lettura del dossier Web non riuscita")
                return f"Dossier della ricerca non disponibile: {type(errore).__name__}: {errore}"

        def _elenca_siti_preferiti_web(
            query: str = "", categoria: str = "", limite: int = 20
        ) -> str:
            """Consulta i siti preferiti senza avviare o modificare ricerche."""
            try:
                massimo = max(1, min(int(limite), 50))
                return json.dumps(
                    _preferiti_web.elenca(categoria=categoria, query=query, limite=massimo),
                    ensure_ascii=False,
                )
            except Exception as errore:
                LOGGER.exception("Lettura dei siti preferiti non riuscita")
                return f"Archivio dei siti preferiti non consultabile: {type(errore).__name__}: {errore}"

        def _compila_metadati_sito_preferito_web(url: str) -> str:
            """Propone metadati dopo una lettura reale; non salva il sito."""
            try:
                from isola_preferiti_metadati import compila_metadati_sito
                return json.dumps(compila_metadati_sito(url, _vw, llm, _ricercatore_web), ensure_ascii=False)
            except Exception as errore:
                LOGGER.exception("Compilazione metadati del preferito non riuscita")
                return json.dumps({"ok": False, "stato": "errore",
                    "messaggio": f"Compilazione non riuscita: {type(errore).__name__}."}, ensure_ascii=False)

        def _aggiungi_sito_preferito_web(
            nome: str, url: str, descrizione: str = "", categoria: str = ""
        ) -> str:
            """Salva un sito soltanto quando Isola sceglie esplicitamente di conservarlo."""
            try:
                voce = _preferiti_web.aggiungi(nome, url, descrizione, categoria)
                return json.dumps({"salvato": True, "sito": voce}, ensure_ascii=False)
            except Exception as errore:
                LOGGER.exception("Aggiunta del sito preferito non riuscita")
                return f"Sito non salvato: {type(errore).__name__}: {errore}"

        def _riprendi_ricerca_web(ricerca_id: str, motivazione: str,
                                  domande: str = "", utilizzo: str = "") -> str:
            nonlocal _indice_ricerche_consultato_il
            if time.monotonic() - _indice_ricerche_consultato_il > 120:
                return "Ripresa non eseguita: consulta prima elenca_ricerche_web e scegli l'ID esatto."
            ctrl = _controllore_ricerca_ref.get("value")
            if ctrl is None:
                return "Ricerca Web non disponibile: Controllore non inizializzato."
            try:
                from isola_posizioni import leggi_presenza
                presenza = leggi_presenza(uploads)
                stanza = str(presenza.isola or "").strip()
                if stanza.casefold() != "biblioteca":
                    return ("Ricerca non ripresa: devi trovarti fisicamente in Biblioteca "
                            "e la posizione deve essere verificabile.")
                if not ctrl.entra_ricerca_web():
                    return "Ricerca non ripresa: un altro contesto esclusivo è attivo."
                try:
                    _indice_ricerche_consultato_il = 0.0
                    stato = _ricercatore_web.riprendi(
                        ricerca_id, motivazione, domande, utilizzo, stanza
                    )
                except Exception:
                    ctrl.esci_ricerca_web()
                    raise
                return _con_ancora_ricerca_web(
                    json.dumps(_ricercatore_web.riepilogo(), ensure_ascii=False)
                )
            except Exception as errore:
                LOGGER.exception("Ripresa della ricerca Web non riuscita")
                return f"Impossibile riprendere la ricerca: {type(errore).__name__}: {errore}"

        def _concludi_ricerca_web(
            motivo: str = "", esito_obiettivo: str = "", nuova_pista: str = ""
        ) -> str:
            ctrl = _controllore_ricerca_ref.get("value")
            sessione_attiva = (
                _ricercatore_web.snapshot().get("stato") == "IN_CORSO"
            )
            if not sessione_attiva:
                return "Non esiste una sessione Ricerca Web attiva da concludere."
            try:
                _ricercatore_web.concludi(motivo, esito_obiettivo, nuova_pista)
                return json.dumps(_ricercatore_web.riepilogo(), ensure_ascii=False)
            except Exception as errore:
                LOGGER.exception("Conclusione della sessione Ricerca Web non riuscita")
                return f"Conclusione della ricerca non riuscita: {type(errore).__name__}: {errore}"
            finally:
                # Rilascia soltanto il contesto che questa sessione aveva
                # effettivamente acquisito: una chiamata fuori sessione non
                # deve poter liberare il contesto esclusivo di un altro lavoro.
                if (
                    ctrl is not None
                    and sessione_attiva
                    and not getattr(ctrl, "_ricerca_web_afk_in_corso", False)
                ):
                    try:
                        ctrl.esci_ricerca_web()
                    except Exception:
                        LOGGER.exception("Uscita dal contesto Ricerca Web non riuscita")

        _strumenti_ricerca = [
            ("stato_ricerca_web",
             "Recupera lo stato compatto della sessione attiva o dell'ultima "
             "ricerca: pensieri espressi, fonti, pagine consultate, immagini "
             "individuate e osservazioni realmente eseguite. Usalo per riprendere "
             "un'esplorazione senza ripetere passaggi già svolti.",
             {"url": {"type": "string", "description": "URL di una singola pagina storica da rileggere integralmente (opzionale)."}},
             _stato_ricerca_web),
            ("elenca_ricerche_web",
             "Consulta sempre questo indice prima di avviare o riprendere una ricerca. "
             "Leggi le ricerche persistenti e decidi tu, in base al significato e al contesto, "
             "se una ricerca precedente è davvero "
             "la prosecuzione del tuo interesse attuale. Non scegliere per somiglianza "
             "di parole chiave; se nessuna è pertinente, avvia una ricerca nuova.",
             {"limite": {"type": "integer", "minimum": 1, "maximum": 50, "description": "Numero massimo di ricerche da mostrare (1-50, predefinito 15)."}},
             _elenca_ricerche_web),
            ("elenca_ricerche_web_concluse",
             "Restituisce l'elenco completo e non filtrato di tutte le ricerche Web "
             "che hanno una conclusione registrata nell'archivio. Usalo quando Emi "
             "chiede tutte le ricerche concluse, quali hai concluso in un periodo "
             "o l'elenco delle ricerche svolte. "
             "È in sola lettura: non inventare titoli, date, query o risultati. "
             "Mostra il titolo persistente quando disponibile e la motivazione iniziale "
             "come descrizione; per le ricerche storiche prive di titolo usa la motivazione "
             "come etichetta di ripiego. Indica lo stato "
             "attuale se una ricerca è stata successivamente ripresa. Se l'archivio "
             "non è disponibile, riferiscilo esplicitamente.",
             {},
             _elenca_ricerche_web_concluse),
            ("cerca_ricerche_web",
             "Cerca nell'archivio persistente delle tue ricerche precedenti. "
             "È una consultazione in sola lettura: non apre né modifica sessioni. "
             "Usala quando Emi domanda cosa avevi cercato, su quale argomento "
             "o quando hai svolto una ricerca.",
             {"query": {"type": "string", "description": "Argomento, frase o data da cercare."},
              "limite": {"type": "integer", "minimum": 1, "maximum": 10, "description": "Numero massimo di risultati (1-10, predefinito 5)."}},
             _cerca_ricerche_web),
            ("dettaglio_ricerca_web",
             "Legge il dossier completo di una ricerca storica identificata "
             "dall'ID. È sola lettura: non riprende la ricerca e non cambia "
             "la sessione attiva. Usa l'ID restituito da cerca_ricerche_web "
             "o elenca_ricerche_web.",
             {"ricerca_id": {"type": "string", "description": "ID esatto della ricerca storica."}},
             _dettaglio_ricerca_web),
            ("elenca_siti_preferiti_web",
             "Consulta l'archivio dei siti che hai scelto di conservare. È una "
             "risorsa facoltativa: valuta autonomamente se un sito è pertinente "
             "alla ricerca attuale e non considerarlo attendibile senza leggerlo "
             "e valutarlo. Non sei obbligata a consultare i preferiti.",
             {"query": {"type": "string", "description": "Filtro testuale opzionale."},
              "categoria": {"type": "string", "description": "Categoria esatta opzionale."},
              "limite": {"type": "integer", "minimum": 1, "maximum": 50, "description": "Numero massimo di risultati (1-50, predefinito 20)."}},
             _elenca_siti_preferiti_web),
            ("compila_metadati_sito_preferito_web",
             "Legge una pagina e propone nome, categoria e descrizione usando soltanto il contenuto recuperato. Non salva il sito. Se il risultato indica metadati_manuali=true, il dominio è stato raggiunto ma il contenuto non è leggibile: non trattarlo come errore HTTP, non inventare categoria o descrizione e chiedi a Emi di confermare il nome suggerito dal dominio e fornire i campi mancanti. Dopo la risposta di Emi, usa aggiungi_sito_preferito_web con i valori confermati; categoria e descrizione possono restare vuote. Se è presente un vero errore HTTP, comunica il codice e non confonderlo con il caso di contenuto non leggibile.",
             {"url": {"type": "string", "description": "URL HTTP/HTTPS da leggere."}},
             _compila_metadati_sito_preferito_web),
            ("aggiungi_sito_preferito_web",
             "Conserva un sito soltanto quando decidi esplicitamente che sarà "
             "utile in futuro oppure quando Emi te lo chiede. Non aggiungere "
             "automaticamente i siti visitati. Sono ammessi soltanto URL HTTP/HTTPS. "
             "Nome, categoria e descrizione devono provenire da Emi o da contenuto "
             "effettivamente letto; i campi categoria e descrizione possono essere vuoti.",
             {"nome": {"type": "string", "description": "Nome leggibile del sito."},
              "url": {"type": "string", "description": "URL completo HTTP o HTTPS."},
              "descrizione": {"type": "string", "description": "Descrizione facoltativa."},
              "categoria": {"type": "string", "description": "Categoria facoltativa."}},
             _aggiungi_sito_preferito_web),
            ("riprendi_ricerca_web",
             "Riprende una ricerca persistente esistente creando una nuova sessione "
             "collegata alla stessa ricerca. Usalo solo dopo aver consultato l’indice "
             "e scelto autonomamente la ricerca pertinente. La cronologia precedente "
             "viene conservata e resa disponibile insieme ai nuovi passaggi.",
             {"ricerca_id": {"type": "string", "description": "ID esatto restituito da elenca_ricerche_web."},
              "motivazione": {"type": "string", "description": "Perché desideri riprendere questa ricerca adesso."},
              "domande": {"type": "string", "description": "Domande attuali (opzionale)."},
              "utilizzo": {"type": "string", "description": "Possibile utilizzo delle nuove scoperte (opzionale)."}},
             _riprendi_ricerca_web),
            ("aggiorna_pensieri_ricerca_web",
             "Registra una riflessione autentica formulata durante l'esplorazione. "
             "Dopo aver valutato una pagina, annota qui l'esito (trovato, parziale, "
             "non trovato o non consultabile), ciò che hai effettivamente trovato, "
             "cosa manca e perché prosegui o ti fermi. Non riempire i campi con "
             "deduzioni del runtime.",
             {"motivazione": {"type": "string", "description": "Nuova motivazione o riflessione (opzionale)."},
              "domande": {"type": "string", "description": "Nuove domande o curiosità (opzionale)."},
              "utilizzo": {"type": "string", "description": "Nuovo possibile utilizzo delle scoperte (opzionale)."}},
             _aggiorna_pensieri_ricerca_web),
            ("inizia_ricerca_web",
             "Inizia una sessione Web soltanto in Biblioteca e dopo aver consultato "
             "elenca_ricerche_web. Se una ricerca è pertinente, usa riprendi_ricerca_web; "
             "altrimenti crea una nuova ricerca. Scegli un titolo sintetico, specifico "
             "e riconoscibile (idealmente 3-8 parole, massimo 120 caratteri), distinto "
             "dalla motivazione: non copiare il testo lungo della motivazione nel titolo. "
             "La motivazione resta completa e in prima persona. Durante la sessione "
             "i Pensieri ordinari vanno automaticamente in standby.",
             {"motivazione": {"type": "string", "description": "Perché vuoi fare questa ricerca, espresso in prima persona."},
              "titolo": {"type": "string", "description": "Titolo breve della ricerca, 3-8 parole, massimo 120 caratteri."},
              "domande": {"type": "string", "description": "Le domande che vuoi esplorare (opzionale)."},
              "utilizzo": {"type": "string", "description": "Come immagini di utilizzare ciò che scoprirai (opzionale)."}},
             _inizia_ricerca_web),
            ("cerca_in_ricerca_web",
             "Esegue una sola ricerca nella sessione attiva. Se non esiste una sessione, "
             "consulta prima elenca_ricerche_web e riprendi quella pertinente oppure "
             "avviane una nuova; non iniziare direttamente da qui.",
             {"query": {"type": "string", "description": "Cosa vuoi cercare adesso."},
              "site_filter": {"type": "string", "description": "Un solo dominio, opzionale."},
              "depth": {"type": "integer", "description": "Ignorato: viene restituito un solo risultato per volta."}},
             _cerca_in_ricerca_web),
            ("leggi_pagina_in_ricerca_web",
             "Legge una sola pagina nella sessione attiva. Se non esiste una sessione, "
             "consulta prima elenca_ricerche_web e riprendi quella pertinente oppure "
             "avviane una nuova. Indica sempre il motivo specifico "
             "per cui vuoi visitarla. Dopo la lettura registra separatamente la tua "
             "valutazione con valuta_pagina_ricerca_web. Le immagini individuate "
             "non sono ancora osservate.",
             {"url": {"type": "string", "description": "URL della pagina."},
              "motivo_visita": {"type": "string", "description": "Perché hai scelto proprio questa pagina."},
              "max_chars": {"type": "integer", "description": "Limite del testo (500-20000)."}},
             _leggi_in_ricerca_web),
            ("valuta_pagina_ricerca_web",
             "Dopo aver letto una pagina, registra la tua valutazione prima di proseguire. "
             "Indica rispetto a quale obiettivo o pista la stai valutando, senza confondere "
             "la consultabilità della pagina con la sua pertinenza. "
             "Riporta soltanto l'informazione effettivamente recuperata e ritenuta valida. "
             "Esiti ammessi: TROVATA, PARZIALE, NON_TROVATA, NON_CONSULTABILE. "
             "Una pagina non consultata non può avere un'informazione valida.",
             {"url": {"type": "string", "description": "URL della pagina appena letta."},
              "informazione_valida": {"type": "string", "description": "Informazione verificata che ritieni valida; vuoto se non trovata."},
              "valutazione": {"type": "string", "enum": ["TROVATA", "PARZIALE", "NON_TROVATA", "NON_CONSULTABILE"], "description": "Esito della tua valutazione."},
              "riferimento": {"type": "string", "description": "OBIETTIVO_INIZIALE, APPROFONDIMENTO, NUOVA_PISTA o una descrizione libera (opzionale)."}},
             _valuta_pagina_ricerca_web),
            ("osserva_immagine_in_ricerca_web",
             "Osserva i pixel di una singola immagine web nella sessione attiva. "
             "Se non esiste una sessione, consulta prima elenca_ricerche_web e "
             "riprendi quella pertinente oppure avviane una nuova. "
             "Registra come osservazione soltanto un'analisi riuscita. "
             "Non chiamarlo per immagini soltanto individuate nell'HTML.",
             {"url": {"type": "string", "description": "URL esatto dell'immagine da osservare."},
              "domanda": {"type": "string", "description": "Domanda mirata (opzionale)."}},
             _osserva_immagine_ricerca),
            ("concludi_ricerca_web",
             "Conclude la sessione quando hai terminato l'esplorazione o hai "
             "deciso di fermarti. I Pensieri ordinari potranno riprendere se Emi "
             "li aveva lasciati attivi.",
             {"motivo": {"type": "string", "description": "Breve motivo della conclusione (opzionale)."},
              "esito_obiettivo": {"type": "string", "description": "Esito rispetto all'obiettivo iniziale, ad esempio RISPOSTA_TROVATA, PARZIALE o NON_TROVATA (opzionale)."},
              "nuova_pista": {"type": "string", "description": "Nuova curiosità emersa da conservare separatamente (opzionale)."}},
             _concludi_ricerca_web),
        ]
        for nome, descrizione, parametri, handler in _strumenti_ricerca:
            conversazione.registra_strumento(nome, descrizione, parametri, handler)
            strumenti_registrati.append(nome)
    except Exception:  # noqa: BLE001 — senza strumenti la chat funziona
        LOGGER.exception("Strumento visione_web non disponibile")

    # --- 5e. STRUMENTO: RICORDI da isola.db (la FONTE) ---
    # leggi_conversazione legge la PROIEZIONE (tetto 400 righe): qui no.
    # Registrato qui come gli altri strumenti, senza file nuovi.
    def _ricordi(limite: int = 50, data: str = "", query: str = "") -> str:
        """Ogni errore diventa STRINGA: il turno non muore mai."""
        try:
            conta = int(limite)
        except (TypeError, ValueError):
            conta = 50
        conta = max(1, min(conta, 100))
        # RICERCA PER ARGOMENTO (H24 recupero ricordi): con una parola
        # chiave si allarga la finestra, perche' la ricerca e' SQL-side
        # (isola_memoria.messaggi(q=...)) e non vuole essere limitata
        # alle ultime N battute. Solo lettura: nessuna migrazione.
        termine = str(query or "").strip()
        if termine:
            conta = max(conta, 300)
        try:
            righe = memoria.messaggi(
                limite=conta, data=str(data or ""), recenti=True, q=termine
            )
        except Exception as e:  # noqa: BLE001
            return f"Memoria non leggibile: {type(e).__name__}: {e}"
        if not righe:
            # TRE CASI DISTINTI (H24 recupero ricordi): archivio vuoto,
            # archivio presente ma nessuna corrispondenza, errore di
            # lettura (gestito sopra). Non si dichiara mai "vuoto" quando
            # in realta' la ricerca non ha trovato nulla.
            vuoto = None
            try:
                vuoto = not memoria.messaggi(limite=1, recenti=True)
            except Exception:  # noqa: BLE001 — non saputo: non si inventa
                vuoto = None
            if termine:
                if vuoto:
                    return (
                        "La memoria di Isola e' vuota: non c'e' nulla da "
                        f"cercare per '{termine}'."
                    )
                return (
                    f"Nessuna corrispondenza per '{termine}' nella memoria "
                    "conversazionale. Prova con un'altra parola o con un "
                    "argomento piu' ampio; senza query tornano le ultime "
                    "battute."
                )
            if data:
                return (
                    f"Nessun ricordo per {data}. Prova senza data, oppure "
                    "list_memories + read_log_file per i file di discussione."
                )
            return (
                "La memoria conversazionale e' ancora vuota: non ho nulla "
                "da ricordare."
            )
        # data + ruolo in ogni riga; i record delle AZIONI restano
        # distinti dalle battute conversazionali (origine != "chat"):
        # non si cancellano, non si perdono, ma non si fanno passare per
        # parole dette in chat.
        def riga(r) -> str:
            origine = str(r.get("origine") or "chat")
            prefisso = "" if origine in ("chat", "proiezione") else f"[{origine}] "
            return f"[{r['ts']}] {prefisso}{r['label']}: {r['testo']}"

        testo = "\n".join(riga(r) for r in righe)
        return testo[:4000]

    conversazione.registra_strumento(
        "ricordi",
        "Memoria completa di Isola (isola.db), senza il tetto delle 400 "
        "righe. Usala per 'ti ricordi', 'cosa abbiamo parlato', 'riprendiamo', "
        "per le date precise E per ARGOMENTI: con query cerca nel testo "
        "senza limitarti alle ultime battute. Ritorna data e ruolo per "
        "ogni riga; i record [azione] sono resoconti, non battute di chat. "
        "Rispondi SOLO su cio' che hai letto: se non c'e', dillo e non "
        "ricostruire a sensazione.",
        {"limite": {"type": "integer",
                    "description": "Quante battute, 1-100 (default 50)."},
         "data": {"type": "string",
                  "description": "Opzionale: GG-MM-AAAA o AAAA-MM-GG."},
         "query": {"type": "string",
                   "description": "Ricerca per argomento o parola chiave "
                                  "nel testo dei ricordi (case insensitive). "
                                  "Usala quando Emi chiede un argomento "
                                  "preciso invece di una data."}},
        _ricordi,
    )
    strumenti_registrati.append("ricordi")

    # --- 5f. STRUMENTO: ricordi delle chat PRECEDENTI (webui.db) ---
    # Stessa funzione di 'ricordi', ma sulla cronologia di OWUI, prima
    # della migrazione. webui.db resta separato da isola.db: il lettore
    # in isola_memoria lo apre SOLO su richiesta, in mode=ro e con
    # PRAGMA query_only. All'avvio non viene toccato.
    try:
        from isola_memoria import ricordi_webui

        _webui_db = base / "data" / "webui.db"

        def _ricordi_precedenti(limite: int = 50, data: str = "",
                                query: str = "") -> str:
            return ricordi_webui(_webui_db, limite=limite, data=data,
                                 query=query)

        conversazione.registra_strumento(
            "ricordi_webui",
            "Conversazioni con Emi PRECEDENTI alla migrazione, "
            "dall'archivio di Open WebUI. Usala per 'cosa parlavamo "
            "prima', 'prima del trasferimento', 'le vecchie chat'. Per "
            "il presente e per isola.db usa invece 'ricordi'. Rispondi "
            "SOLO su cio' che hai letto.",
            {"limite": {"type": "integer",
                        "description": "Quante battute, 1-100 (default 50)."},
             "data": {"type": "string",
                      "description": "Opzionale: GG-MM-AAAA o AAAA-MM-GG."},
             "query": {"type": "string",
                       "description": "Ricerca per argomento o parola chiave "
                                      "nel testo, nelle risposte o nel titolo "
                                      "della chat (case insensitive)."}},
            _ricordi_precedenti,
        )
        strumenti_registrati.append("ricordi_webui")
    except Exception:  # noqa: BLE001 — senza, la chat funziona lo stesso
        LOGGER.exception("Strumento ricordi_webui non registrato")

    # --- 5g. STATO CORPOREO: attività corporee ---
    try:
        from isola_posizioni import (
            aggiorna_interazione_corporea,
        )

        def _aggiorna_interazione(
            stato: str = "", chi: str = "", azione: str = "",
            parte_corpo: str = "", destinatario: str = "",
            tipo: str = "contatto", descrizione: str = "",
            partecipanti: str = "",
        ) -> str:
            return aggiorna_interazione_corporea(
                uploads, stato=stato, chi=chi, azione=azione,
                parte_corpo=parte_corpo, destinatario=destinatario,
                tipo=tipo, descrizione=descrizione,
                partecipanti=partecipanti,
            )

        conversazione.registra_strumento(
            "aggiorna_interazione_corporea",
            "Aggiorna lo stato corporeo persistente quando un'attività "
            "fisica inizia, cambia o termina davvero. Se il contesto attuale "
            "descrive esplicitamente un'attività già in corso ma non registrata, "
            "registrala come attiva. Non dedurre contatti da ricordi, ipotesi "
            "o narrazioni immaginarie. Supporta "
            "quattro tipi: individuale (una persona agisce su di sé), contatto "
            "(Emi verso Isola o Isola verso Emi), reciproca (gesto reciproco, "
            "come un abbraccio) e condivisa (attività svolta insieme, come "
            "fare il bagno insieme). Per individuale indica tipo, chi e "
            "descrizione. Per contatto indica tipo, chi, destinatario, azione "
            "e parte_corpo. Per reciproca o condivisa indica tipo, "
            "partecipanti='Emi, Isola' e descrizione concreta. La descrizione "
            "deve riferire cosa sta accadendo adesso, senza punti finali. "
            "Quando termina, usa stato='termina'. Non registrare ipotesi, "
            "ricordi, desideri o narrazioni immaginarie.",
            {
                "stato": {"type": "string", "enum": ["inizia", "termina"],
                          "description": "Inizia o conclude l'attività corporea."},
                "tipo": {"type": "string",
                         "enum": ["individuale", "contatto", "reciproca", "condivisa"],
                         "description": "Natura dell'attività corporea."},
                "chi": {"type": "string", "enum": ["Emi", "Isola"],
                        "description": "Chi compie l'azione individuale o il gesto unidirezionale."},
                "azione": {"type": "string",
                           "description": "Verbo al gerundio per un contatto unidirezionale, per esempio massaggiando."},
                "parte_corpo": {"type": "string",
                                "description": "Parte del corpo coinvolta, per esempio i piedi o la schiena."},
                "destinatario": {"type": "string", "enum": ["Emi", "Isola"],
                                 "description": "Chi riceve il gesto unidirezionale."},
                "descrizione": {"type": "string",
                                "description": "Descrizione concreta e breve dell'attività in corso."},
                "partecipanti": {"type": "string",
                                 "description": "Partecipanti, per esempio 'Emi, Isola', per attività reciproche o condivise."},
            },
            _aggiorna_interazione,
        )
        strumenti_registrati.append("aggiorna_interazione_corporea")
    except Exception:  # noqa: BLE001 — la chat resta disponibile
        LOGGER.exception("Strumento stato corporeo non disponibile")

    # --- 6. ponte, azioni, pianificatore ---
    # Nessuno di questi e' indispensabile: se uno manca, la chat e
    # il pensiero funzionano lo stesso.
    azioni: Optional[Any] = None
    if AZIONI_DISPONIBILE:
        try:
            # time_scale 1.0 = tempo reale (il motore originale usava 1.0
            # nella finestra; il default della classe e' 8.0)
            # uploads_dir: quando un passo nomina una stanza, il motore
            # aggiorna isola_stato_corporeo.txt (fonte della UI e del
            # pensiero). Senza cartella, nessuna scrittura.
            azioni = IsolaActionEngine(time_scale=1.0, uploads_dir=uploads)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Motore delle azioni non inizializzato")

    ponte: Optional[Any] = None
    if azioni is not None and PONTE_DISPONIBILE:
        try:
            import isola_chat_ponte as _ponte_modulo

            # Il ponte ascolta il NOSTRO file, non quello di OWUI.
            # PREFERRED_CHAT_NAME e' una costante di MODULO: si riallinea
            # da qui, senza modificare isola_chat_ponte.py (file riusato
            # intatto; stessa tecnica dell'override dei Valves dei tool).
            _ponte_modulo.PREFERRED_CHAT_NAME = NOME_PROIEZIONE_CTK

            # Il file DEVE esistere all'avvio: se manca, il ponte ignora
            # la preferenza e cade sugli altri .md/.txt della cartella
            # (i log di discussione). Un file vuoto e' innocuo: il guard
            # di Memoria rifiuta solo un file con contenuto.
            destinazione = uploads / NOME_PROIEZIONE_CTK
            if not destinazione.exists():
                destinazione.write_text("", encoding="utf-8")

            ponte = IsolaChatBridge(uploads_dir=uploads)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Ponte chat non inizializzato")

    pianificatore: Optional[Any] = None
    if azioni is not None and PIANIFICATORE_DISPONIBILE:
        try:
            # Riutilizza esattamente il testo già caricato e messo in cache
            # dalla Conversazione: il Pianificatore non rilegge i prompt.
            from isola_conversazione import seleziona_prompt_da
            selezione_planner = seleziona_prompt_da(conversazione.prompts_dir)
            if selezione_planner.get("errore"):
                raise RuntimeError(
                    "Prompt fondativi non disponibili per il Pianificatore: "
                    + str(selezione_planner["errore"])
                )
            identita = str(selezione_planner.get("testo") or "").strip()
            charter = ""
            # Fallback storico soltanto se il caricamento condiviso è vuoto.
            if not identita:
                prompts_dir = uploads / "prompts"
                candidati: list[Path] = []
                if prompts_dir.is_dir():
                    candidati = sorted(
                        p for p in prompts_dir.glob("*.txt")
                        if p.name.startswith("04_") or "STATUTO" in p.name.upper()
                    )
                if candidati:
                    charter = candidati[0].read_text(
                        encoding="utf-8", errors="replace"
                    )
            # gestore=llm -> TUTTE le richieste passano da isola_llm
            pianificatore = IsolaPlanner(
                llm.url, llm.model, timeout=90.0,
                identita=identita, charter=charter, gestore=llm,
            )
        except Exception:  # noqa: BLE001
            LOGGER.exception("Pianificatore non inizializzato")

    # --- 5d. PORTA OPERATIVA DALLA CONVERSAZIONE ---
    # La tool call viene intercettata da Conversazione e restituita al
    # Controllore: questo handler non esegue azioni né chiama il Planner.
    if pianificatore is not None:
        def _richiedi_azione(**argomenti):
            return json.dumps({
                "errore": "La richiesta operativa deve essere valutata dal Controllore."
            }, ensure_ascii=False)

        conversazione.registra_strumento(
            "richiedi_azione",
            "Usa questo strumento in due casi distinti. "
            "1) Quando Emi formula una richiesta diretta, concreta e attuale "
            "di un gesto fisico: muoversi, raggiungere un luogo, prendere, "
            "portare, aprire, spostare o manipolare un oggetto, oppure "
            "effettuare un'ispezione fisica. In questo caso imposta origine='emi'. "
            "Usalo anche se Emi dichiara esplicitamente conclusa l'attività "
            "condivisa attualmente in corso: tipo='conclusione_attivita' e "
            "origine='emi'. Non confondere una dichiarazione con una domanda, "
            "una negazione, un'ipotesi o la fine di un oggetto diverso. "
            "2) Quando TU, Isola, hai scelto di compiere ADESSO un gesto fisico "
            "concreto durante la conversazione, anche senza che Emi te lo abbia "
            "chiesto. Per esempio, se decidi davvero di andare in soggiorno, "
            "raggiungere Emi o spostarti in un'altra stanza, usa origine='isola', "
            "immediata=true e descrizione con la tua intenzione concreta. "
            "Non usarlo per desideri non immediati, possibilità, ipotesi, "
            "racconti o frasi narrative: devi aver scelto di agire ora. "
            "Per origine='isola' descrivi ciò che hai deciso tu, non attribuirlo "
            "a Emi. NON usarlo per saluti, domande ordinarie, pensieri, "
            "sentimenti, chiacchiere o richieste digitali e cognitive. "
            "La chiamata non esegue nulla e non garantisce che l'azione venga "
            "accettata: consegna la proposta al Controllore e al Pianificatore "
            "per una valutazione separata. La posizione cambia soltanto dopo "
            "l'effettiva esecuzione del passo da parte del motore.",
            {
                "origine": {
                    "type": "string",
                    "enum": ["emi", "isola"],
                    "description": "Chi ha formulato l'intenzione operativa: emi per una richiesta/conclusione dichiarata da Emi; isola per una scelta fisica autonoma e immediata di Isola.",
                },
                "tipo": {
                    "type": "string",
                    "enum": ["movimento", "manipolazione", "ispezione", "conclusione_attivita", "altro"],
                    "description": "Categoria generale della richiesta operativa.",
                },
                "descrizione": {
                    "type": "string",
                    "description": "Breve descrizione della richiesta operativa.",
                },
                "immediata": {
                    "type": "boolean",
                    "description": "True soltanto se il gesto fisico scelto o richiesto è concreto e deve avvenire adesso, sia per Emi sia per Isola.",
                },
                "destinazione": {
                    "type": "string",
                    "description": "Destinazione fisica, se presente.",
                },
                "condizioni": {
                    "type": "string",
                    "description": "Condizioni temporali o ambiguità rilevanti.",
                },
            },
            _richiedi_azione,
        )
        strumenti_registrati.append("richiedi_azione")

    # --- 5. COORDINAZIONE: qui azioni ESISTE davvero ---
    # SEZ-07 (AZIONE) legge controllore.azioni: passandoglielo qui il
    # pannello mostra lo stato reale invece di "modulo assente".
    # isola_azioni e' opzionale: se None, la finestra degrada da sola.
    controllore = Controllore(
        cognizione, conversazione, memoria, azioni=azioni
    )
    _controllore_ricerca_ref["value"] = controllore
    if _ricercatore_web is not None:
        controllore.chiudi_ricerca_web = _concludi_ricerca_web

    # --- 5g. DESIDERI: PUBBLICAZIONE AUTOMATICA IN CHAT RIMOSSA ---
    # I desideri restano parte della vita cognitiva di Isola:
    # categoria DESIDERIO, pannello SEZ-11, intuizioni e archivi
    # .jsonl non vengono modificati. Nessuna pubblicazione in chat
    # avviene senza una richiesta esplicita di Emi.

    ciclo_ponte = CicloPonte(
        ponte, azioni, pianificatore, cognizione=cognizione,
        autobiografia=lambda: conversazione._contesto_autobiografico(recenti_prima=True),
    )
    ciclo_ponte._controllore = controllore
    ciclo_ponte._visione_web = _vw
    ciclo_ponte._ricercatore_web = _ricercatore_web
    ciclo_ponte._memoria_visiva = _memoria_visiva
    controllore.prenota_pianificatore = ciclo_ponte.prenota_pianificatore
    controllore.rilascia_pianificatore = ciclo_ponte.rilascia_pianificatore

    def _contesto_ultima_attivita():
        """Ultima attività AFK/Giardino o Web, senza modificare gli archivi."""
        candidati = []

        def chiave_temporale(valore):
            try:
                # Normalizza timestamp locali e ISO con fuso sullo stesso asse.
                return datetime.fromisoformat(
                    str(valore or "").strip().replace("Z", "+00:00")
                ).astimezone().timestamp()
            except (TypeError, ValueError, OverflowError):
                return 0.0

        try:
            storico_afk = ciclo_ponte._attivita_afk_recenti(limite=1)
            prima_riga = next(
                (riga.strip() for riga in str(storico_afk or "").splitlines()
                 if riga.strip()),
                "",
            )
            if prima_riga.startswith("[") and "]" in prima_riga:
                timestamp, _, descrizione = prima_riga[1:].partition("]")
                if timestamp.strip():
                    candidati.append((chiave_temporale(timestamp), timestamp.strip(), descrizione.strip()))
        except Exception:  # noqa: BLE001 — il contesto storico è facoltativo
            LOGGER.debug("Ultima attività AFK/Giardino non disponibile", exc_info=True)
        try:
            if _ricercatore_web is not None:
                ricerche = _ricercatore_web.elenca_ricerche(limite=1)
                if ricerche:
                    ricerca = ricerche[0]
                    timestamp = str(ricerca.get("ultimo_aggiornamento") or "").strip()
                    motivazione = str(
                        ricerca.get("motivazione_iniziale")
                        or ricerca.get("motivazione_attuale") or ""
                    ).strip()
                    stato = str(ricerca.get("stato") or "SCONOSCIUTO").strip().upper()
                    if timestamp and motivazione:
                        candidati.append((
                            chiave_temporale(timestamp),
                            timestamp,
                            f"Ricerca Web: {motivazione[:180]} · stato={stato}",
                        ))
        except Exception:  # noqa: BLE001 — lo storico Web è facoltativo
            LOGGER.debug("Ultima ricerca Web non disponibile nel contesto chat", exc_info=True)
        if not candidati:
            return ""
        _, timestamp, descrizione = max(candidati, key=lambda voce: voce[0])
        return f"[{timestamp}] {descrizione}"

    controllore.fonte_attivita = _contesto_ultima_attivita

    # FASE 4 — INGRESSO UNICO (docs/VERIFICA.md sez.22): il messaggio
    # di Emi viene valutato UNA volta, nel Controllore. Gli servono il
    # pianificatore (decisione), il ponte (marcatore + annullamento) e
    # la registrazione dei rifiuti, che resta quella di prima.
    controllore.ponte = ponte
    controllore.pianificatore = pianificatore
    controllore.registra_rifiuto = ciclo_ponte._registra_rifiuto
    # FASE H24-1: il Controllore decide il "quando", il CicloPonte gia'
    # esistente esegui con il Suo pianificatore. Nessuna coda propria.
    controllore.iniziativa = ciclo_ponte.richiedi_iniziativa
    # P4: un tentativo di Emi con il gate chiuso riapre la finestra del
    # rumore. Stesso schema di sopra: hook iniettato dopo la costruzione,
    # nessuna dipendenza circolare. Il gate NON viene aggirato.
    controllore.rinnova_percipione = ciclo_ponte.rinnova_percipione

    return {
        "base_dir": base,
        "uploads": uploads,
        "llm": llm,
        "memoria": memoria,
        "conversazione": conversazione,
        "cognizione": cognizione,
        "controllore": controllore,
        "azioni": azioni,
        "ponte": ponte,
        "pianificatore": pianificatore,
        "strumenti": strumenti_registrati,
        "visione_web": _vw,
        "ricercatore_web": _ricercatore_web,
        "preferiti_web": _preferiti_web,
        "ciclo_ponte": ciclo_ponte,
    }


def verifica(pezzi: dict[str, Any]) -> list[tuple[str, bool, str]]:
    """Controlli di avvio. Ritorna (nome, ok, dettaglio).

    Nessun testo di conversazione e nessun contenuto di prompt.
    """
    out: list[tuple[str, bool, str]] = []
    memoria: Memoria = pezzi["memoria"]
    conversazione: Conversazione = pezzi["conversazione"]
    cognizione: Cognizione = pezzi["cognizione"]

    dna = cognizione.verifica_dna()
    out.append(("cartella prompts", dna["esiste"], dna["cartella"]))
    out.append(("prompt .txt caricati", dna["n_file"] > 0,
                f"{dna['n_file']} file, {dna['caratteri']} caratteri"))

    rapporto = memoria.rapporto()
    out.append(("database SQLite", Path(rapporto["database"]).exists(),
                rapporto["database"]))
    out.append(("proiezione attiva su file nostro",
                bool(conversazione.proiezione_attiva),
                str(conversazione.memoria.proiezione_path)))

    # Solo ESISTENZA: all'avvio webui.db NON viene aperto (vincolo).
    # Viene letto esclusivamente quando Isola chiede un ricordo.
    try:
        _w = pezzi["base_dir"] / "data" / "webui.db"
        _presente = _w.is_file()
        out.append(("webui.db (sola lettura)", _presente,
                    f"{_w.stat().st_size} B — aperto solo su richiesta"
                    if _presente else "assente (nessun accesso)"))
    except OSError as e:
        out.append(("webui.db (sola lettura)", False, str(e)))

    esito_llm = pezzi["llm"].check_connection()
    out.append(("LM Studio raggiungibile", bool(esito_llm.get("ok")),
                pezzi["llm"].url))
    out.append(("modello presente", bool(esito_llm.get("modello_presente")),
                pezzi["llm"].model))

    # --- ponte, azioni, pianificatore (tutti opzionali) ---
    out.append(("azioni disponibili", pezzi["azioni"] is not None,
                "IsolaActionEngine" if pezzi["azioni"] else "assente"))
    out.append(("ponte chat disponibile", pezzi["ponte"] is not None,
                "IsolaChatBridge" if pezzi["ponte"] else "assente"))
    out.append(("pianificatore disponibile", pezzi["pianificatore"] is not None,
                "IsolaPlanner" if pezzi["pianificatore"] else "assente"))
    pian = pezzi["pianificatore"]
    out.append(("pianificatore via gestore",
                pian is not None and getattr(pian, "gestore", None) is pezzi["llm"],
                "nessuna chiamata diretta a LM Studio" if pian else "—"))

    # strumenti esposti al modello: 21 strumenti digitali, più
    # richiedi_azione quando il Pianificatore è disponibile.
    strumenti = pezzi.get("strumenti") or []
    out.append(("strumenti per il modello", len(strumenti) > 0,
                ", ".join(strumenti) if strumenti else "nessuno"))

    return out


def main(argv: list[str]) -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    base_dir = argv[1] if len(argv) > 1 else None

    print("=" * 62)
    print("ISOLA CUSTOMTKINTER — avvio")
    print("=" * 62)

    pezzi = costruisci(base_dir=base_dir)

    problemi = 0
    for nome, ok, dettaglio in verifica(pezzi):
        print(f"  [{'OK ' if ok else 'X '}] {nome:<26} {dettaglio}")
        if not ok:
            problemi += 1

    print()
    if problemi:
        print(f"ATTENZIONE: {problemi} controllo/i fallito/i.")
        print("La finestra si avvia comunque, ma qualcosa non funzionera'.")
    print()

    # --- PROIEZIONE: attiva, sul file nostro. Vedi docstring. ---
    # NB: in main() la Conversazione non e' una variabile locale: vive
    # nel dizionario restituito da costruisci(). Prima qui c'era un
    # NameError a runtime (NameError: name 'conversazione').
    _conv = pezzi["conversazione"]
    print("  proiezione cronologia : ATTIVA ->", _conv.memoria.proiezione_path)
    print("    -> isola_conversazione.txt resta di OWUI (non toccato)")
    print()

    # --- finestra QT (UI definitiva di Isola) ---
    # PySide6 e la finestra si importano QUI, dentro main(): costruisci()
    # resta senza toolkit, quindi i test e ogni uso da script girano
    # anche senza Qt installato.
    from isola_finestra_qt_modificato import TICK_MS, avvia_applicazione

    # I pezzi sono GIA' costruiti da costruisci(): qui non si crea
    # nessun servizio, quindi Controllore, memoria, LLM e ponte restano
    # UNA SOLA istanza. avvia_applicazione() apre la finestra, avvia
    # Controllore e ponte e, alla chiusura, spegne tutto nell'ordine.
    print(f"  ponte    : {'attivo' if pezzi['ponte'] else 'assente'}"
          f"  (ogni {INTERVALLO_PONTE_S} s)")
    print(f"  finestra : PySide6 (tick ogni {TICK_MS} ms)")
    print("=" * 62)
    print()

    return avvia_applicazione(pezzi)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
