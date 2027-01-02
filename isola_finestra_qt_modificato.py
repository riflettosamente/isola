"""
isola_finestra_qt.py — la finestra di Isola in Qt (PySide6)
version: 1.14.4

1.14.4 — RIMOZIONE DEL FALSO TAG FALLBACK
  Un ritratto scelto dal matcher locale mostra soltanto le parole riconosciute
  nella risposta; non aggiunge il tag tecnico «fallback».

1.14.3 — TAG AVATAR DISTINTI DAL NOME FILE
  Nel fallback locale mostra le parole della risposta che hanno determinato
  il ritratto, senza sostituirle con i metadati del JPG.

1.14.2 — RIPRISTINO DEL FILO DELLA CHAT ALL'AVVIO
  Mostra le ultime battute di Emi e Isola senza riscriverle nel database
  né reinviarle a Gemma4.

1.14.1 — TITOLI SINTETICI E STORICO RICERCHE WEB
  Mostra il titolo persistente separato dalla motivazione, aggiorna lo storico
  su stato e ultima attività e non duplica la ricerca attuale appena conclusa.

1.14.0 — RECUPERO TAG AVATAR E GEOMETRIA IN STREAMING
  Marker legacy e fallback recuperano i cinque parametri dal nome file;
  un marker tool successivo prevale sul marker legacy. Il layout avatar
  ricalcola esplicitamente le geometrie dopo l'aggiornamento dei TAG.

1.13.6 — PULIZIA IMPORT INUTILIZZATI
  Rimuove gli import os e modifica_matrice non utilizzati dal modulo.

1.13.5 — DIAGNOSTICA DEI CICLI E DEI PANNELLI
  Gli errori del tick e dei pannelli sono registrati una volta per episodio di errore, con riarmo dopo il recupero; avvio, sintesi e chiusura registrano gli errori senza bloccare gli altri componenti.

1.13.4 — CACHE DELLE LETTURE DEL GIARDINO
  Il polling controlla prima le firme dei file: registro attività e note
  vengono riletti soltanto quando i dati persistenti cambiano.

1.13.3 — TITOLI DELLE RICERCHE NELLA BIBLIOTECA
  Mostra il titolo ricavato dalla motivazione iniziale, nella pagina e nello
  storico; non genera titoli e mantiene l'ID di selezione invariato.

1.13.2 — TAG DEL RITRATTO DA NOME FILE
  La selezione diretta conserva il nome esatto e ricostruisce le etichette
  occhi, bocca, mano, oggetto, azione e capelli dai segmenti del filename.

1.13.1 — COMPILAZIONE ASINCRONA DEI METADATI PREFERITI
  Il dialogo può chiedere a Gemma4 di compilare i campi dopo la lettura
  effettiva della pagina, senza bloccare Qt e senza salvare automaticamente.

1.13.0 — ARCHIVIO SITI WEB PREFERITI
  Aggiunge gestione UI dei preferiti e collegamento sicuro dalle fonti Web.

1.12.2 — CORREZIONE COSTANTI DEL TEMA GdP
  Definisce i colori per i comandi pericolosi e la famiglia serif introdotti
  dal layout Lovable, prima della costruzione del QSS.

1.12.1 — INTEGRAZIONE DEL LAYOUT GdP LOVABLE
  Trasferisce la nuova impaginazione del Giardino, le schede a destra,
  le liste a due righe, i dettagli visivi e il manoscritto in carattere serif.
  Mantiene il rendering delle Note di Emi e l'ordinamento cronologico inverso
  del Diario introdotto nella versione 1.10.4.

1.10.4 — DIARIO GdP IN ORDINE CRONOLOGICO INVERSO
  Le annotazioni datate sono mostrate dalla più recente alla più vecchia;
  gli appunti privi di data restano in fondo. La colonna del Diario è ampliata.

1.10.3 — CANCELLAZIONE RICERCHE WEB E CACHE ERRORI ANTEPRIME
  Aggiunge la cancellazione confermata delle ricerche storiche e corregge
  la cache degli errori delle miniature, che deve essere un insieme.

1.10.2 — ETICHETTA NEUTRA PER LE DECISIONI AFK SENZA ATTIVITÀ
  Riposo e nessuna iniziativa non mostrano più il fallback della prima decisione
  quando Isola ha già registrato una scelta senza attività da avviare.

1.10.0 — ESPLORAZIONE WEB CON SCHEDE EDITORIALI
  Le pagine consultate sono presentate in schede ardesia con intestazioni
  compatte, stati leggibili, motivo distinto e informazione valida in evidenza.
  Immagini e osservazioni restano associate alla rispettiva pagina.

1.9.9 — MINIATURE WEB ROBUSTE E AGGIORNAMENTO MIRATO
  Errori di download memorizzati, cache LRU, immagini ridimensionate e
  rendering isolato del pannello immagini con HTML compatibile QTextBrowser.

1.9.8 — ANTEPRIME DELLE IMMAGINI WEB
  Fonti e riferimenti scarica in modo asincrono un numero limitato di
  miniature, le mostra con didascalia/stato e mantiene il link all'originale.
  Cache in memoria per la sessione UI; immagini non scaricate dal worker AFK.

1.9.7 — FONTI E RIFERIMENTI ALLINEATI ALLE PAGINE LETTE
  Le pagine registrate entrano nell'elenco anche se assenti dai risultati;
  lo stato esplicito di lettura prevale sullo stato della fonte di ricerca.

1.9.4 — CORREZIONE DEI CARATTERI DI A CAPO
  Usa newline reali tra i campi e converte i newline in HTML per la vista espansa.

1.9.3 — CORREZIONE FORMATTAZIONE DEI PENSIERI ESPANSI
  I campi del pensiero tornano separati da veri a capo e vengono
  convertiti in HTML sicuro prima della visualizzazione.

1.9.2 — FINESTRE ESPANDIBILI NEL DIARIO DI RICERCA
  Ogni pensiero mostra orario e anteprima cliccabili; l’apertura rivela
  il testo completo e resta associata alla sessione selezionata.

1.9.1 — DIARIO DI RICERCA PIÙ COMPATTO
  Riduce interlinea e spaziatura tra i pensieri; compatta gli a capo
  tra motivazione, domande e utilizzo senza alterare Esplorazione.

1.9.0 — CANCELLAZIONE ESPLICITA DEI RACCONTI DAL GdP
  Aggiunge il comando Cancella per il progetto selezionato, con conferma
  esplicita e avviso del carattere definitivo. Il backend elimina solo
  la cartella identificata dall’ID del racconto.

1.8.99 — STORICO PERSISTENTE DELLA RICERCA WEB
  La pagina Web permette di consultare le ultime 15 sessioni ricostruite
  dal JSONL e mantiene separata la selezione storica dalla ricerca attiva.


1.8.98 — ESPLORAZIONE RICOMPATTA PER PAGINA
  Valutazione e dominio passano nell'intestazione; informazione valida in evidenza.
  Immagini e osservazioni associate restano dentro il blocco della pagina.

1.8.97 — FONTI RAGGRUPPATE PER VALORE E STATO REALE
  Consultate, risultati non aperti e immagini sono mostrate in sezioni distinte.
  Lo stato delle pagine deriva da pagine[]; caption e alt descrivono le immagini.

1.8.96 — CORREZIONE SINTASSI LINK HTML IN ESPLORAZIONE
  Gli attributi href dei collegamenti a pagine e immagini usano apici singoli,
  evitando escape non validi nelle f-string Python.

1.8.95 — DIARIO IN FLUSSO ED ESPLORAZIONE VALUTATA DA ISOLA
  Il Diario mostra i pensieri come testo continuo; Esplorazione ordina
  le pagine visitate e distingue motivo, consultazione e informazione valida.

1.8.94 — COMMENTI PROVENIENZA ALLINEATI AI DIECI INDICATORI
  Aggiornata la documentazione interna del pannello PROVENIENZA.

1.8.93 — DIARIO CRONOLOGICO DEI PENSIERI NELLA RICERCA WEB
  Le riflessioni sono mostrate come schede cronologiche in stile ardesia e ambra.
  Il refresh conserva la posizione di lettura e segue i nuovi pensieri in coda.

1.8.92 — STATO REALE DELLE PAGINE NELLA RICERCA WEB
  Il pannello distingue le pagine consultate da quelle non riuscite e usa
  una firma strutturale compatta per evitare la serializzazione integrale.

1.8.91 — DETTAGLIO DELLE CONSULTAZIONI MEMORYVISION NEL RAPPORTO AFK
  Il rapporto mostra separatamente nuove osservazioni sui pixel e note
  testuali consultate, usando i contatori cumulativi migrabili.

1.8.90 — PRIORITÀ ALLA CONSULTAZIONE NELLA CLASSIFICAZIONE STORICA
  Il rapporto riconosce prima la consultazione delle suggestioni nel GdP,
  evitando di confonderla con la creazione di una nuova suggestione.
  Il Motore Cognitivo genera su richiesta un confronto in sola lettura
  tra decisioni AFK, resoconti SQLite e statistiche cumulative.
  Le categorie storiche vengono inferite in modo prudente; le nuove
  decisioni conservano il codice categoria esplicito.

1.8.88 — CONTATORI PER CATEGORIA CON BARRE NEL TAB AZIONE
  Le undici categorie mostrano il proprio conteggio della sessione AFK
  e una barra proporzionale alla categoria più frequente.
  Il pannello iniziale AFK resta visibile anche se il motore conserva
  un episodio non AFK già concluso, senza coprire un episodio attivo.

1.8.86 — CONTATORE AFK VISIBILE FIN DALL'ATTIVAZIONE
  Il TAB Azione mostra il contatore anche prima della prima decisione
  della sessione, partendo da zero e indicando che nessuna categoria
  è ancora stata selezionata.

1.8.85 — CONTATORE E CATEGORIA DELLE DECISIONI AFK

1.8.84 — MEMORIA AUTOBIOGRAFICA RECENTE NEL TAB MEMORIA
  Il pannello mostra i record disponibili tra ieri e oggi, distinguendo
  conversazioni ed eventi interni. I conteggi sono in sola lettura e
  vengono aggiornati quando cambia la revisione del database.

1.8.83 — TAB DUBBI NEL MOTORE COGNITIVO
  Nuova raccolta dei dubbi separata da intuizioni e desideri, con stati,
  archivio e limite di 25 voci aperte gestito dal motore cognitivo.

1.8.82 — PRESENTAZIONE DELLA SCELTA AFK SENZA BINARIO CONDIVISA/TEMPO LIBERO
  Il cambio posizione usa l’helper condiviso che ricava entrambe le stanze
  dallo stato corporeo autorevole e registra un eventuale fallimento.

1.8.80 — LUOGO AFK DALLA POSIZIONE CORRENTE E PANNELLO AZIONI PIÙ LARGO
  Se la decisione AFK non specifica un luogo, il TAB Azioni mostra la stanza
  corrente letta dalla presenza corporea autorevole. Il pannello destro passa
  a 360 px minimi e 450 px massimi.

1.8.79 — SCRITTURE MATRICE SERIALIZZATE CON IL LOCK CONDIVISO
  L'allineamento dopo uno spostamento usa modifica_matrice(), come gli
  altri writer. Nessuna lettura fallita viene convertita in matrice vuota.

1.8.78 — PRESERVA LO STATO CORPOREO INTERROTTO E REGISTRA GLI ERRORI MATRICE
  Il cambio stanza conserva la frase dell'attività corporea interrotta;
  gli errori di allineamento della matrice vengono registrati senza
  bloccare l'aggiornamento della posizione autorevole.

1.8.77 — CRUSCOTTO DELLE INIZIATIVE AFK
  Il TAB Azioni mostra countdown, attività scelta, luogo, categoria e
  catalogo delle undici categorie. Non espone i contatori persistenti.

1.8.76 — STATO DELLA RICERCA VISIBILE NEL MOTORE COGNITIVO
  L'header della pagina indica la Biblioteca e lo stato operativo compare
  anche nella barra di stato generale.


1.8.75 — RIFERIMENTI DIRETTI ALLE IMMAGINI NEL PANNELLO FONTI
  Le immagini individuate nelle pagine compaiono anche tra i riferimenti,
  con stato distinto tra semplice individuazione e osservazione dei pixel.

1.8.74 — STORICO DEI PENSIERI E QUERY NELLA RICERCA WEB
  Il pannello mostra le riflessioni successive, le query effettive e gli
  esiti, distingue immagini individuate/osservate e fonti trovate/consultate.

1.8.73 — TRE PANNELLI OPERATIVI PER LA RICERCA WEB
  La pagina Web mostra pensieri dichiarati da Isola, contenuti effettivamente
  letti/osservati e fonti cliccabili; aggiorna lo snapshot della sessione.
  I Pensieri segnalano lo standby automatico durante la ricerca in Biblioteca.

1.8.72 — ETICHETTE VERDI PER I TAG DEL RITRATTO NEI BLOB
  Sotto ogni immagine Isola mostra il nome del file e i termini realmente
  riconosciuti dal resolver. Nome e tag usano QT_VERDE; il matching resta
  invariato. I fallback sono indicati senza attribuire loro tag inesistenti.

1.8.70 — MATCHING DEI RITRATTI PER CARATTERISTICHE DISTINTE
  Le immagini composte richiedono almeno due caratteristiche riconosciute;
  le immagini mono-termine possono essere selezionate con un solo riscontro
  nel marker/tool. Il fallback narrativo richiede sempre due caratteristiche.
  I dettagli non confermati penalizzano il punteggio senza eliminare il candidato.
  Il conteggio per radice evita doppie corrispondenze e i log distinguono
  i riscontri grezzi da quelli ammessi alla selezione.

1.8.69 — RICONOSCIMENTO DEL METADATO RITRATTO STRUTTURATO
  Distingue il metadato ricevuto dalla tool call dal marker testuale legacy
  e registra l'origine della selezione senza confondere i due percorsi.

1.8.68 — ESCLUSIONE DI DETTAGLI VISIVI NON DICHIARATI
  Oltre al matching esatto/morfologico, un candidato viene escluso se contiene
  un termine molto distintivo non riconosciuto nella descrizione. Evita che
  un'immagine con occhiali venga scelta solo per altri tratti condivisi.
  
1.8.67 — MATCHING LESSICALE CONSERVATIVO DEI RITRATTI
  Rimosse le corrispondenze per prefisso e somiglianza ortografica fuzzy:
  restano token esatti e radici morfologiche, evitando falsi positivi come
  occhi/occhiali. Se non c'e' riscontro lessicale affidabile, resta il fallback.

1.8.66 — DIAGNOSTICA DELLA PRESENZA E DELL'ESITO DEL MARKER
  La finalizzazione distingue marker assente, marker presente senza candidato
  specifico e fallback dalla risposta completa, senza registrare testi privati.

1.8.65 — DIAGNOSTICA DELLA SELEZIONE DEI RITRATTI
  I log distinguono marker e fallback dalla risposta completa, registrano
  dimensione dell'input, termini riconosciuti nei nomi immagine e risultato,
  senza riportare il testo della conversazione.


1.8.64 — RITRATTO DEFINITIVO SENZA FLASH DEL FALLBACK
  Durante lo streaming il testo compare subito, ma lo spazio del volto resta
  riservato senza mostrare base.jpg. Il ritratto viene caricato quando arriva
  il marker; se manca, viene applicato il risultato del fallback a fine risposta.

1.8.63 — PUNTEGGIO DISTINTIVO E ROTAZIONE STABILE DEI RITRATTI
  Il matching pesa maggiormente i termini rari nell'archivio e somma
  le caratteristiche riconosciute. Le varianti a pari merito ruotano
  usando la famiglia di nomi condivisa, non la formulazione della descrizione.

1.8.56 — RISOLUZIONE LOCALE DELLE ETICHETTE ESPRESSIVE
  Gemma sceglie un'etichetta, non un nome file. Il runtime cerca JPG,
  JPEG e PNG con radice corrispondente e ruota le varianti numerate.
  La scelta del ritratto viene isolata per ogni risposta in coda.


1.8.55 — RICONOSCIMENTO DEL MARCATORE ANCHE DOPO TESTO INIZIALE
  Il parser cerca il marcatore in tutta la risposta, anche se Gemma
  emette prima del marcatore un frammento di testo. Il marcatore viene
  rimosso e il ritratto del blob aggiornato anche a streaming avviato.

1.8.54 — SCELTA APERTA DEI RITRATTI DURANTE LO STREAM
  Il marcatore iniziale accetta qualsiasi nome .jpg presente direttamente
  in uploads/volto; la verifica del percorso impedisce nomi esterni alla
  cartella. base.jpg resta il fallback.

1.8.53 — SCELTA DEL RITRATTO DURANTE LO STREAM
  Il marcatore iniziale di Gemma seleziona un file base*.jpg realmente
  presente in uploads/volto; il marcatore non viene mostrato nella chat.
  base.jpg resta il fallback. Le descrizioni opzionali sono file .txt omonimi.

1.8.52 — RITRATTO BASE NEI BLOB DELLA CHAT
  Ogni risposta di Isola mostra a sinistra Base.png dalla cartella locale
  uploads/volto, con dimensione 200 × 200 px. Emi resta senza ritratto.
  Il caricamento è condiviso tra streaming e risposta completa.

1.8.51 — INVALIDAZIONE ESPLICITA DEI COLLEGAMENTI DELLA SCALETTA
  I blocchi precedenti non vengono riutilizzati quando i metadati dichiarano
  esplicitamente la loro invalidazione, anche se gli hash coincidono.

1.8.50 — ETICHETTE FEEDBACK REVISIONE MIRATA/INTEGRALE
  Il pannello Attività usa l'operazione comunicata dal worker e non descrive
  una revisione mirata come nuova stesura completa.

1.8.49 — CACHE GIARDINO INIZIALIZZATE ALL'INIZIO DEL COSTRUTTORE
  Le cache sono predisposte subito dopo super().__init__(), prima di callback,
  costruzione e refresh UI; il primo aggiornamento non può leggerle prima che esistano.

1.8.48 — INIZIALIZZAZIONE PRECOCE DELLE CACHE GIARDINO
  Gli attributi usati durante il primo refresh della pagina vengono inizializzati
  prima della costruzione dell'interfaccia, evitando l'AttributeError all'avvio.

1.8.47 — CACHE SCALETTA E COLLEGAMENTI VERIFICATI
  I riferimenti rifiutano offset booleani e la scheda distingue i collegamenti invalidati;
  la navigazione gestisce anche errori di codifica Unicode.

1.8.45 — COLLEGAMENTI TRA SCALETTA E MANOSCRITTO
  Ogni passaggio salvato è raggiungibile dalla relativa parte della scaletta;
  i riferimenti sono verificati sul testo corrente e le revisioni non riutilizzano ancore obsolete.

1.8.44 — CONSULTAZIONE DELLA SCALETTA NARRATIVA
  Il GdP mostra parti, stati e sintesi della scaletta persistente in sola lettura;
  l'aggiornamento segue il racconto selezionato senza intervenire sulle scelte autoriali.

1.8.43 — FEEDBACK VIVO DELLE NOTE DI EMI
  La scheda aggiorna lo stato di lettura e valutazione senza ricaricare il manoscritto;
  gli esiti non disponibili e le interruzioni restano spiegati accanto alla nota.

1.8.42 — ATTIVITÀ DEL GIARDINO: SCORRIMENTO E SELEZIONE
  La cronologia non viene più ricostruita a ogni tick: si aggiorna solo se i record cambiano,
  preservando selezione e posizione di scorrimento. Il click seleziona direttamente la riga.

1.8.41 — NOTE DI EMI: CONFRONTO FACOLTATIVO
  La UI chiarisce che una nota da discutere non sospende la scrittura;
  la registrazione del confronto aggiorna soltanto lo stato della nota.

1.8.40 — ATTIVITÀ DEL GIARDINO LEGGIBILI E COPIABILI
  Il pannello dettagli riceve più spazio, il testo è selezionabile e due
  comandi copiano negli appunti lo stato corrente o i dettagli completi.

1.8.39 — NOTE DI EMI IN SCHEDE DISTINTE
  Le note originali e le valutazioni autoriali sono mostrate in sezioni separate,
  con data e stato leggibili. La visualizzazione non modifica l'archivio.

1.8.38 — DIARIO DEL GIARDINO CON CRONOLOGIA VISIVA
  Le annotazioni sono presentate in schede cronologiche con data, categoria,
  spaziatura e gerarchia visiva; il testo originale resta invariato.

1.8.37 — SEZIONE NARRATIVA NEL PANNELLO ATTIVITÀ
  La proposta e il passaggio salvato mostrano la sezione della struttura
  narrativa che Isola sta sviluppando.

1.8.36 — STATO OFF DEI PENSIERI DURANTE IL GIARDINO
  L'interruttore mostra la sospensione automatica durante il lavoro nel GdP
  e resta disabilitato finché il contesto operativo non viene rilasciato.

1.8.35 — OSSERVAZIONE E IMPRESSIONE NELLE SCHEDE IMMAGINE
  Il TAB Immagini mostra separatamente l'osservazione dei pixel di Gemma,
  l'impressione personale di Isola e le note aggiuntive di Emi.
  Il pannello Attività espone gli esiti dell'osservazione autonoma.

1.8.34 — ANNOTAZIONI NEL REGISTRO DELLE SENSAZIONI
  Il pannello Attività distingue annotazione in corso, appunto conservato
  e indisponibilità del percorso.

1.8.33 — FILTRI SUGGESTIONI A PULSANTE
  I quattro filtri della sezione Suggestioni sono pulsanti affiancati a MOSTRA;
  il filtro selezionato resta evidenziato e la logica di consultazione è invariata.

1.8.32 — CREAZIONE DI NUOVE SUGGESTIONI AFK
  Il pannello Attività mostra preparazione, salvataggio e indisponibilità
  della creazione di una nuova suggestione autonoma.

1.8.29 — MARKDOWN DURANTE LO STREAMING CHAT
  Il fumetto provvisorio rielabora il markup a ogni batch già previsto,
  mostrando grassetto e corsivo appena i delimitatori sono completi.
  Il ritmo di aggiornamento resta invariato; la finalizzazione conferma
  comunque il testo definitivo ricevuto dalla Conversazione.

1.8.28 — SEPARAZIONE VISIVA DI INTUIZIONI E DESIDERI
  Il TAB Intuizioni e il TAB Desideri usano trace_type esplicito;
  i record storici senza tipo mantengono il riconoscimento precedente.

1.8.27 — SCHEDA ESTESA DELLA DECISIONE AFK
  La voce Isola nel TAB Azione usa una scheda dedicata con testo a capo,
  senza colonna numerica e senza QSizePolicy.Ignored nei layout annidati.

1.8.26 — VISUALIZZAZIONE DIRETTA DELLE INTUIZIONI
  Il TAB Intuizioni mostra la sintesi già prodotta dal Motore Cognitivo,
  senza una seconda sintesi o un taglio basato sulla punteggiatura.

1.8.25 — CORREZIONE SEPARATORI VALIDAZIONE
  I dettagli delle operazioni usano newline effettivi nel pannello Attività.
  Il pannello distingue la richiesta autoriale dalla certificazione conclusiva.

1.8.23 — VALIDAZIONE FINALE DEI RACCONTI NEL PANNELLO ATTIVITÀ
  Mostra valutazione conclusiva in corso, completamento riuscito,
  richiesta di revisione e validazione non disponibile.

1.8.22 — VALUTAZIONE DELLE NOTE DI EMI NEL PANNELLO ATTIVITÀ
  Mostra in modo distinto l'attesa del confronto, la valutazione in corso,
  la valutazione salvata e l'indisponibilità della valutazione.

1.8.21 — CONSULTAZIONE VISIBILE DOPO IL PASSO FISICO
  Se il passo AFK termina mentre il worker continua la consultazione, la
  scheda mantiene visibile l'operazione finché resta attivo il contesto Giardino.

1.8.20 — ESITO DELLA CONSULTAZIONE AFK NON DISPONIBILE
  Il pannello Giardino mostra quando non è stato trovato materiale testuale leggibile.

1.8.19 — SUGGERIMENTO DI PAUSA DALLA RIFLESSIONE AUTORIALE
  Il punto di pausa usa la motivazione realmente salvata nella riflessione autoriale.

1.8.18 — STATO E DECISIONI DELLE NOTE DI EMI
  La scheda Note mostra esito, motivazione e consente di chiudere un confronto.

1.8.17 — CONTROLLI ESPLICITI DI PAUSA E RIPRESA DEI RACCONTI
  Il TAB Giardino rende accessibili le API esistenti di pausa/ripresa e
  mostra fase e punto di ripresa senza modificare il manoscritto.

1.8.16 — CICLO AUTORIALE CONTINUATIVO
  Il pannello Attività mostra la riflessione successiva alla rilettura e il prossimo intervento scelto.

1.8.15 — IDEAZIONE DEL PROGETTO NARRATIVO
  Il pannello Attività mostra sviluppo, proposta e salvataggio del dossier ideativo.

1.8.14 — PROVENIENZA E RILETTURA DEL DOSSIER DI INNESCO
  La provenienza Giardino è ammessa nel pannello e il contesto narrativo
  include il dossier di innesco nelle riletture del racconto.
  Il pannello Attività mostra la scelta di sviluppare una suggestione,
  la creazione del progetto e la sua permanenza nella fase INNESCO.

1.8.12 — RILETTURA COMPARATIVA DELLA REVISIONE
  Il pannello Attività mostra confronto, decisione, miglioramenti e criticità residue.

1.8.11 — REVISIONE AUTORIALE DEL MANOSCRITTO
  Il pannello Attività mostra preparazione, proposta, salvataggio, versione
  precedente conservata e attesa della rilettura comparativa.

1.8.10 — ESITO DELLA RILETTURA DEL MANOSCRITTO
  Il pannello mostra punti riusciti, criticità, motivazione e revisione richiesta.

1.8.8 — AUTOVALUTAZIONE COMPARATIVA DELLE SUGGESTIONI
  Il pannello mostra la nuova stesura, l'aspetto ripensato, il nucleo
  mantenuto e il salvataggio con versione precedente conservata.

1.8.6 — VALUTAZIONE DELLE SUGGESTIONI VISIBILE
  Il pannello mostra rilettura, valutazione, motivazione, decisione e
  applicazione effettiva della decisione durante l'attività AFK.

1.8.5 — DESCRIZIONE DEL RACCONTO VISIBILE
  La scheda del manoscritto mostra anche la descrizione autoriale conservata
  nei metadati, distinta dal testo narrativo e dal diario di lavoro.

1.8.4 — OPERAZIONE NARRATIVA VISIBILE NEL PANNELLO
  Il pannello Attività di Isola mostra lo stato pubblicato dal Controllore:
  ideazione, scrittura, rilettura o revisione, con titolo e fase del racconto.
  Una pausa resta visibile e mantiene Isola nel contesto operativo del Giardino.

1.8.3 — MATERIALE CONSULTATO VISIBILE NEL PANNELLO
  Mostra il materiale selezionato, la lettura in corso e la consultazione
  completata, usando gli stati comunicati dal servizio del Giardino.

1.8.2 — STATO «IN PROGRAMMA» DEL GIARDINO
  Il pannello mostra la decisione strutturata prima di start_afk(),
  poi passa allo stato effettivo dell'episodio o segnala l'avvio rifiutato.

1.8.1 — PANNELLO OPERATIVO DEL GIARDINO
  Il pannello Attività di Isola mostra in evidenza l'attività AFK del Giardino
  realmente avviata, con stato e descrizione, e mantiene sotto la cronologia
  delle consultazioni concluse. Aggiornamento periodico sul thread GUI.

1.7.0 — METADATI E ARCHIVIAZIONE DELLE IMMAGINI
  Titolo, descrizione, fonti e collegamenti diventano modificabili dalla UI.
  Aggiunta azione di archiviazione senza eliminare il file originale.

1.6.0 — SEZIONE IMMAGINI DEL GIARDINO
  Importazione di file originali, elenco persistente e anteprima nel tab Immagini.

1.5.5 — ACCESSO AI RACCONTI TRAMITE API PUBBLICHE
  La UI delega all'archivio elenco, lettura e note di Emi, senza accesso diretto
  ai file né chiamate ai metodi interni.

1.5.4 — IDENTITÀ GRAFICA DEL GIARDINO
  Fondo ardesia anche sulle pagine interne, superfici coordinate con le
  card del Motore Cognitivo e intestazioni ambra. Nessuna modifica funzionale.

1.5.2 — FILTRO DELLE SUGGESTIONI PER STATO
  La consultazione distingue idee in coltivazione, in disparte e concluse.
  Il filtro è solo visivo e non modifica gli archivi.

1.5.1 — CONSULTAZIONE COMPLETA DELLE SUGGESTIONI
  Il Giardino mostra elenco, contenuto, evoluzione, fonti e collegamenti
  delle suggestioni, senza modificarle o generare nuove idee.

1.5.0 — RICERCA TEMATICA NEL REGISTRO DELLE SENSAZIONI
  Ricerca lessicale locale e ordinamento per pertinenza; mostra soltanto
  le voci corrispondenti senza modificare o creare materiali.

1.4.9 — REGISTRO DELLE SENSAZIONI
  Aggiunta consultazione del Registro persistente, distinto da Diario,
  suggestioni e manoscritti. Nessuna generazione autonoma viene avviata.

1.4.8 — PRIMA INTERFACCIA DEL GIARDINO
  Elenco manoscritti, testo centrale in sola lettura, Diario, Note di Emi
  e consultazione suggestioni. Le note sono aggiunte atomicamente ad
  appunti_Emi.md; nessun worker o attività autonoma viene avviato.

1.4.7 — IL TAB RACCONTI DIVENTA IL GIARDINO DELLE POSSIBILITÀ
  La voce di navigazione e il titolo della pagina identificano l'intero
  ambiente creativo; non viene aggiunto un quinto TAB.

1.4.6 — NAVIGAZIONE COMPLETA DELLE QUATTRO PAGINE
  Il pulsante Motore Cognitivo riporta alla Chat principale; Racconti,
  Codice e Web aprono le rispettive pagine. La navigazione resta nell'header.
 
1.4.5 — PAGINE AUTONOME RACCONTI, CODICE E WEB
  Aggiunta navigazione principale accanto a Motore Cognitivo e tre pagine
  dedicate, inizialmente contenitori grafici senza esecuzione di attività.
  La Chat esistente viene mantenuta integra nella propria pagina; header e
  navigazione restano visibili durante il cambio pagina.


1.4.4 — PRIORITÀ ALLE TRACCE ATTIVE E CAMBIO TAB NON FORZATO
  La deduplicazione delle intuizioni ordina prima gli stati attivi e in
  riposo, poi le tracce esplorate/archiviate, sempre per timestamp recente.
  Il cambio tab riallinea i pannelli senza forzare ricostruzioni già aggiornate.

1.4.3 — PANNELLI INTUIZIONI/DESIDERI A FIRMA E AGGIORNAMENTO LAZY
  I tab leggono l'archivio solo quando il file cambia e ricostruiscono
  le schede solo quando cambiano le sorgenti. Una sola lista di intuizioni
  viene condivisa con il tab attivo e con le statistiche memoria.
  Gestiti EXPLORED, cache sintesi legata al testo, gruppi limitati
  singolarmente, desideri espandibili e selezione/copia del testo.

1.4.2 — PRIORITÀ ALL'ULTIMA DECISIONE AFK
  Il blocco AFK resta visibile quando la decisione senza episodio operativo
  si riferisce all'ultimo episodio terminale precedente, ma cede il posto
  a un episodio successivo avviato da Emi.

1.4.1 — STREAMING CHAT PIÙ STABILE
  I frammenti token vengono accorpati in brevi finestre GUI prima di
  aggiornare il QLabel e il layout. La finalizzazione attende un ciclo
  Qt per ricalcolare altezza e scroll; il fumetto mantiene un margine
  verticale aggiuntivo per evitare il taglio dell'ultima riga.

1.4.0 — CACHE DESIDERI AGGIORNATA ALLA SORGENTE
  La UI valida sintesi ed esclusioni contro il testo corrente della traccia;
  una variazione della sorgente mostra ATTESA e richiede una nuova sintesi.

1.3.9 — CHIUSURA SESSIONE HTTP VISIONE WEB
  Dopo l'arresto dei worker della Conversazione, il coordinatore chiude
  la sessione HTTP persistente della Visione Web. Se i worker non sono
  terminati, la sessione resta aperta per non interrompere richieste vive.

1.3.8 — CONSOLIDAMENTO UI E RIMOZIONE MODULI LEGACY
  Costanti e helper prima importati da isola_ui sono ora locali; il
  modulo usa direttamente spezza_in_blocchi dal motore cognitivo.

1.3.7 — CHIUSURA CON TIMEOUT E GESTIONE ERRORI
  L'arresto dei worker ha un limite complessivo per servizio; i False
  continuano a essere ritentati entro la scadenza, mentre un'eccezione
  interrompe i tentativi e segnala l'arresto incompleto.
  Conversazione chiude la propria Memoria: la seconda chiusura viene
  saltata quando si tratta della stessa istanza. Se Ponte o Controllore
  non terminano, le risorse che potrebbero usare restano aperte.

1.3.6 — OTTIMIZZAZIONE PANNELLI E SCRITTURA MATRICE
  Rimossi 178 righe di rendering azioni irraggiungibile; forza viene
  propagato ai pannelli compatibili; assi aggiornati solo quando cambia
  il pensiero visualizzato; matrice JSON scritta atomicamente.
  Cache delle letture di presenza/interazione basata su mtime e size;
  mapping stanze e regex markup preparati una sola volta.

1.3.5 — PULIZIA ANTEPRIMA STREAM
  Se Gemma passa a una tool call, il fumetto provvisorio e la relativa
  riga di layout vengono rimossi completamente.
  La chat mostra i token appena arrivano da LM Studio. Il fumetto
  provvisorio viene completato con il testo finale e il markup; se
  Gemma avvia uno strumento, l'anteprima viene azzerata.

1.3.3 — CHAT RISERVATA A ISOLA DURANTE AFK
  Il pulsante Invia viene disabilitato durante AFK; il campo resta
  modificabile e il testo digitato viene conservato fino ad AFK OFF.

1.3.2 — ARRESTO CENTRALIZZATO E VERIFICABILE
  I timer UI si fermano separatamente; il coordinatore arresta Ponte e
  Controllore prima di Conversazione, Memoria e LLM. Un worker non
  terminato impedisce la chiusura delle risorse che potrebbe usare.
  Il coordinatore attende nuovamente e non lascia che il processo esca
  mentre un worker non-daemon e' ancora attivo.

1.2.0 — PRESERVA IL NUOVO STATO CORPOREO
  componi_stato() conserva le attività corporee strutturate e non
  ripristina la frase di inattività finché un'attività è in corso.

1.0.6 — INTUIZIONI DEDUPLICATE E CON METADATI
  Il TAB Intuizioni elimina i duplicati di visualizzazione usando il testo
  normalizzato e mostra categoria, data e rinforzi quando presenti.

1.0.5 — PRESERVA LE INTERAZIONI CORPOREE
  componi_stato() conserva l'interazione fisica attiva quando Emi cambia
  stanza; scrivi_posizione() usa la modifica atomica condivisa.

1.0.0 — TAB AZIONI A DECISIONE SINGOLA
  Mostra solo obiettivo e frase completa di Gemma, senza fasi,
  passaggi, numerazioni o contatori. Il motore conserva i passi
  esclusivamente per eseguirli e aggiornare la posizione.
  _set_stanza registra il cambio stanza reale di Emi per la percezione.

0.8.1 — SCRITTURA ATOMICA DELLA POSIZIONE (docs/VERIFICA.md, A1)
  scrivi_posizione() scrive isola_stato_corporeo.txt con temp + fsync +
  os.replace, lo stesso schema di isola_memoria. Prima write_text
  troncava prima di scrivere: un lettore su un thread diverso poteva
  vedere un file vuoto e tornare "posizione_sconosciuta".
  Nessun cambi alle regole di componi_stato() ne alla matrice.

Migrazione della UI: stessi pannelli, stessi servizi, stesso Controllore
(isola_controllore.py). Nessun nuovo motore, nessuna architettura nuova:
si leggono gli stessi metodi del Controllore e gli stessi archivi.

0.3.0 — SOLO LAYOUT GRAFICO (portato in 0.4.0), allineato al mockup "Ardesia e ambra"
(lo stesso di isola_ui v0.8.0):
  - palette PROPRIA della finestra Qt (costanti QT_*): non legge piu' i
    colori da isola_ui, dove TESTO e' il fondo delle aree di testo e non
    il colore del testo (con isola_ui 0.8.0 il testo risultava invisibile);
  - un solo foglio di stile (QSS) per oggetto, niente stili sparsi;
  - header ISOLA / Motore Cognitivo con pallino di stato a destra;
  - card arrotondate con titolo ambra; colonne laterali elastiche fra un
    minimo e un massimo, la chat prende lo spazio che resta;
  - provenienza e stanze come pillole con bordo e pallino, che vanno a
    capo da sole (FlowLayout);
  - chat a fumetti (Isola a sinistra, Tu a destra, max 72% di larghezza);
  - tab Intuizioni/Desideri/Memoria a tutta larghezza (segmentate);
  - intuizioni e desideri come schede scure con striscia colorata;
  - memoria in righe chiave/valore;
  - i messaggi di servizio (_mostra_stato) vanno nella status bar in
    basso: prima finivano in SEZ-01 e venivano sovrascritti dal tick.
  La logica (Controllore, posizione, intuizioni, desideri, chiusura) e'
  invariata.

PANNELLI (parita' con la versione CustomTkinter)
  SEZ-00 header      SEZ-01 stato       SEZ-02 modalita'
  SEZ-03 pensieri    SEZ-04 provenienza (9 dot)  SEZ-05/06 casa (EMI cliccabile)
  SEZ-07 azioni      SEZ-11 chat         SEZ-08/09/10 intuizioni/desideri/memoria
  SEZ-12 status bar

THREAD E CALLBACK
  I callback del Controllore girano su thread propri: emettono Signal
  (connessione automatica cross-thread) e lo slot tocca il widget SOLO
  dal thread GUI.

AVVIO
    Questo modulo NON ha una entrada propria: isola_customtkinter.pyw
    costruisce i servizi (costruisci()) e chiama avvia_applicazione().
    Cosi' di Controllore, memoria, conversazione, LLM e ponte esiste
    UNA sola istanza.

    0.7.0 — TAB AZIONE NELLA COLONNA DESTRA: il pannello AZIONE (SEZ-07)
    viene spostato dalla colonna sinistra alla colonna laterale destra
    come nuovo TAB accanto a INTUIZIONI, DESIDERI e MEMORIA, con spazio
    verticale dedicato per mostrare stato, origine (richiesta di Emi o
    iniziativa autonoma di Isola), obiettivo e l'elenco completo dei
    passaggi con avanzamento. Nessuna duplicazione del motore ne'
    modifica alla logica di esecuzione.
    0.6.1 — MARKUP DEI FUMETTI: i delimitatori spariscono SEMPRE, anche
    senza isola_ui (parser locale) e anche a meta' animazione; blocchi
    segmentati una volta sola e condivisi fra fumetto e scrittura.
    0.6.0 — ANIMAZIONI CHAT / PENSIERI E ASSI:
    - chat: scrittura progressiva dei fumetti a blocchi (_prossima_risposta,
      _scrivi_fumetto), indicatore «Isola sta scrivendo», formattazione
      grassetto/corsivo e scorrimento automatico;
    - pensieri: rivelazione progressiva frase per frase (spezza_frasi) con
      pausa_lettura tra una frase e la successiva, sostituzione del solo
      pensiero precedente all'arrivo del nuovo;
    - coordinamento: i pensieri attendono se sta_scrivendo, chat_attiva o
      _chat_animando sono attivi, riprendendo dal punto esatto;
    - assi TONALITA' e CATEGORIA sincronizzate con l'ultimo pensiero.
    0.5.0 — TAB MEMORIA: etichette umane, tre gruppi (MEMORIA
    CONVERSAZIONALE / ARCHIVIO COGNITIVO / STATO INTERIORE) e sezione
    INTUZIONI PER STATO in tre righe. Nessun dizionario a schermo, gli
    stati a zero restano visibili. statistiche_memoria() NON toccato.
    0.4.0 — UI definitiva: la finestra CustomTkinter non viene piu'
    creata ne' importata; isola_finestra_qt.py (la prima versione Qt)
    e' stato rimosso perche' sostituito da questo file.
"""

from __future__ import annotations

import hashlib
import base64
import logging
import json
import html
import csv
import io
import re
import datetime as _datetime
import sys
import unicodedata
import time
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import QEvent, QPoint, QRect, QSize, Qt, QTimer, Signal, QUrl, QBuffer, QIODevice
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkRequest, QNetworkReply
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPixmap, QTextCharFormat, QTextCursor, QDesktopServices
from PySide6.QtWidgets import (
    QApplication, QButtonGroup, QFrame, QGridLayout, QHBoxLayout, QLabel,
    QLayout, QLineEdit, QMainWindow, QPushButton, QScrollArea, QProgressBar,
    QSizePolicy, QStackedWidget, QTextEdit, QVBoxLayout, QWidget,
    QInputDialog, QListWidget, QListWidgetItem, QMessageBox, QSplitter, QTabWidget,
    QComboBox, QFileDialog, QTextBrowser, QStyle, QStyledItemDelegate,
    QStyleOptionViewItem, QDialog, QDialogButtonBox, QFormLayout, QPlainTextEdit,
)

from isola_giardino import ArchivioGiardino, ErroreGiardino
try:
    from isola_giardino import LIMITE_RACCONTI as LIMITE_RACCONTI_GIARDINO
except ImportError:
    LIMITE_RACCONTI_GIARDINO = 10

LOGGER = logging.getLogger("isola.qt")

from isola_posizioni import (
    leggi_interazione_corporea,
    leggi_presenza,
    modifica_stato_corporeo,
    sincronizza_matrice_da_stato_corporeo,
    registra_spostamento_emi,
)

from isola_cognitive_engine import (
    EMOTION_ICON,
    EMOTION_WEIGHT,
    HOUSE_ROOMS,
    HOUSE_ROOM_NAMES,
    INTUITION_COLOR,
    INTUITION_ICON,
    spezza_in_blocchi,
)

HOUSE_ROOM_ID_BY_LABEL = {
    str(label).strip().lower(): room_id
    for room_id, label in HOUSE_ROOM_NAMES.items()
}

# --- ritmo e regole della finestra Qt ---
TICK_MS = 500
TICK_PANNELLI = 6
ANIM_VEL_MS = 16
STREAM_BATCH_MS = 24
ANIM_PASSO = 4
ANIM_PAUSA_MS = 320
CHAT_AVATAR_SIZE = 200
ATTESA_SCRITTURA_MS = 200
LUNGHEZZA_FRASE = 160
SINTESI_RIGHE = 4
ANIMA_RISPOSTE = True
MOSTRA_TONALITA_PENSIERI = False
MAX_SCHEDE_INTUIZIONI = 12
MAX_DUBBI_APERTI = 25
CHIAVI_PROVENIENZA = (
    "dna", "chat", "visione", "web", "memoria",
    "traccia", "azione", "tema", "corpo", "giardino",
)
ICONA_NASCITA = "◈"
ICONA_AGGIORNATA = "↻"
ICONA_DETTA = "♪"
STATI_INTUIZIONE = ("AVAILABLE", "RESTING", "EXPLORED", "ARCHIVED")
GEOMETRIA = "1480x940"

def _data_leggibile(valore: Any) -> str:
    """ISO -> 'GG-MM-AAAA HH:MM'; mancante -> '—' (mai inventato)."""
    if not valore:
        return "—"
    try:
        return datetime.fromisoformat(str(valore)).strftime("%d-%m-%Y %H:%M")
    except (ValueError, TypeError):
        return "—"


DATA_LEGGIBILE = _data_leggibile


def pausa_lettura(n_car: int) -> int:
    """Pausa proporzionale alla lunghezza della frase: 2,5-9 secondi."""
    return min(max(2500, int(n_car) * 45), 9000)


PAUSA_LETTURA = pausa_lettura

# --- parser markdown condiviso dalla precedente UI, ora locale ---
_MARKUP = re.compile(
    r"(\*\*\*.+?\*\*\*|\*\*.+?\*\*|__.+?__|\*[^*\n]+?\*)",
    re.DOTALL,
)


def _segmenti(testo):
    """Testo markdown -> [(contenuto, tag)]; i delimitatori spariscono."""
    out = []
    for pezzo in _MARKUP.split(testo or ""):
        if not pezzo:
            continue
        if pezzo.startswith("***") and pezzo.endswith("***") and len(pezzo) >= 7:
            out.append((pezzo[3:-3], "mBI"))
        elif pezzo.startswith("**") and pezzo.endswith("**") and len(pezzo) >= 5:
            out.append((pezzo[2:-2], "mB"))
        elif pezzo.startswith("__") and pezzo.endswith("__") and len(pezzo) >= 5:
            out.append((pezzo[2:-2], "mI"))
        elif pezzo.startswith("*") and pezzo.endswith("*") and len(pezzo) >= 3:
            out.append((pezzo[1:-1], "mI"))
        else:
            out.append((pezzo, None))
    return out


SEGMENTI = _segmenti


def _lunghezza(segmenti):
    return sum(len(t) for t, _ in segmenti)


LUNGHEZZA = _lunghezza


def spezza_frasi(testo: str, max_lung: int = LUNGHEZZA_FRASE) -> list[str]:
    """FRASI, non paragrafi: mantiene la pausa di lettura progressiva."""
    pulito = str(testo or "").strip()
    if not pulito:
        return []
    paragrafi = [p.strip() for p in re.split(r"\n\s*\n", pulito) if p.strip()]
    blocchi: list[str] = []
    for paragrafo in paragrafi or [pulito]:
        frasi = [s for s in re.split(r"(?<=[.!?…])\s+", paragrafo) if s]
        if not frasi:
            blocchi.append(paragrafo)
            continue
        buffer = ""
        for frase in frasi:
            if not buffer:
                buffer = frase
            elif len(buffer) + 1 + len(frase) <= max_lung:
                buffer = f"{buffer} {frase}"
            else:
                blocchi.append(buffer)
                buffer = frase
        if buffer:
            blocchi.append(buffer)
    return blocchi or [pulito]


SPEZZA_FRASI = spezza_frasi


def _prepara_blocchi(testo) -> list:
    """Testo -> blocchi segmentati per il markup."""
    out = []
    for blocco in spezza_in_blocchi(testo):
        segmenti = SEGMENTI(blocco)
        if segmenti:
            out.append(segmenti)
    return out


PREPARA_BLOCCHI = _prepara_blocchi

# --- palette "Ardesia e ambra": PROPRIA della finestra Qt ---
QT_BG = "#0f1216"           # fondo finestra
QT_PANEL = "#161b21"        # card
QT_AREA = "#1d232b"         # aree di testo dentro le card
QT_LINEA = "#222932"        # separatori
QT_BORDO = "#2a323c"        # bordi pillole spente, binari
QT_TESTO = "#e9eef3"        # testo principale
QT_MUTED = "#8792a0"        # testo secondario
QT_OFF = "#6b7684"          # spento
QT_PUNTO_OFF = "#47515d"    # pallino delle pillole spente
QT_ON = "#5eb3d6"           # provenienza attiva
QT_ON_BG = "#1d3442"
QT_WARN = "#e0a84e"
QT_WARN_BG = "#3a2e1a"
QT_ACCENTO = "#e0a84e"      # ambra: titoli, stanza attuale, Invia
QT_ACCENTO_HOVER = "#c8913a"
QT_ACCENTO_BG = "#3a2e1a"
QT_VERDE = "#7cd4a0"
QT_TAB_SEL = "#2b3a4a"
QT_FUMETTO_TU = "#2b3a4a"
QT_FUMETTO_ISOLA = "#1f2730"
QT_SCHEDA = "#1d232b"
QT_PERICOLO = "#e07b7b"
QT_PERICOLO_BG = "#3a2226"

COLONNA_SX = 500            # larghezza massima della colonna sinistra
COLONNA_SX_MIN = 400        # ...e minima, quando la finestra e' stretta
COLONNA_DX = 450            # larghezza massima del pannello a tab
COLONNA_DX_MIN = 360
CHAT_MIN = 380              # la chat non scende sotto questa larghezza
FUMETTO_LARGHEZZA = 0.72    # frazione massima della larghezza della chat

FONT_UI = ["Segoe UI", "Noto Sans", "Helvetica Neue", "Arial"]
FONT_MONO = ["IBM Plex Mono", "Cascadia Mono", "Consolas", "DejaVu Sans Mono"]
FONT_SERIF = ["Georgia", "Cambria", "Noto Serif", "Times New Roman"]
_FAM_UI = ", ".join(f'"{f}"' for f in FONT_UI)
_FAM_MONO = ", ".join(f'"{f}"' for f in FONT_MONO)
_FAM_SERIF = ", ".join(f'"{f}"' for f in FONT_SERIF)

# ---------------------------------------------------------------------
# Pannello MEMORIA: le chiavi di statistiche_memoria() diventano nomi
# comprensibili. Solo traduzione e descrizione: nessun valore aggiunto,
# nessun conteggio inventato, nessun nuovo archivio.
# ---------------------------------------------------------------------
GRUPPI_MEMORIA = (
    ("MEMORIA CONVERSAZIONALE", (
        ("messaggi", "Messaggi conversazionali",
         "battute di Isola ed Emi conservate in SQLite"),
    )),
    ("ARCHIVIO COGNITIVO", (
        ("pensieri", "Pensieri archiviati",
         "pensieri autonomi nel flusso interiore (JSONL)"),
        ("intuizioni", "Intuizioni totali",
         "intuizioni nate dai pensieri, di ogni stato"),
        ("desideri", "Desideri non archiviati",
         "intuizioni con categoria DESIDERIO ancora aperte"),
    )),
    ("STATO INTERIORE", (
        ("tracce_aperte", "Tracce nello stato interiore",
         "dubbi e direzioni che Isola tiene aperti"),
    )),
)

# le tre righe di INTUZIONI PER STATO: lo zero resta visibile
STATI_MEMORIA = (
    ("AVAILABLE", "DISPONIBILI", QT_VERDE),
    ("RESTING", "A RIPOSO (RESTING)", QT_ACCENTO),
    ("EXPLORED", "ESPLORATE", QT_MUTED),
    ("ARCHIVED", "ARCHIVIATE", QT_OFF),
)

# stato -> (colore del gruppo, titolo del gruppo), come il mockup
STILE_STATO_QT = {
    "AVAILABLE": (QT_VERDE, "DISPONIBILI"),
    "RESTING": (QT_ACCENTO, "A RIPOSO"),
    "EXPLORED": (QT_MUTED, "ESPLORATE"),
    "ARCHIVED": (QT_OFF, "ARCHIVIATE"),
}

def _blocchi_markup(testo) -> list:
    """Testo -> [[(pezzo, tag)], ...] con gli a capo ORIGINALI conservati.

    0.9.1 — non passa piu' da PREPARA_BLOCCHI: quello strip i paragrafi
    (re.split su blank line + .strip()) e, nelle frasi piu' lunghe dei
    300 caratteri, rifonde i pezzi con uno SPAZIO — quindi i ritorni a
    capo di Gemma sparivano e la scrittura del fumetto compensava
    inserendo \n\n ARTIFICIALI fra blocchi consecutivi (spazi vuoti
    che nel testo originale non c'erano).

    Ora il testo viene spezzato solo dove e' spezzato davvero:
      1) ai paragrafi, con il separatore ATTACCATO in coda al blocco;
      2) alle frasi oltre i 300 caratteri, per tagli sull'ORIGINALE:
         l'unione dei pezzi e' il testo di partenza, carattere per
         carattere (nessuna aggiunta, nessuna rimozione).
    Le righe vuote si scartano; il markup (*grassetto*, *corsivo*) resta
    gestito da SEGMENTI come prima.
    """
    import re                                    # locale: il modulo viene
    grezzo = str(testo or "")                    # estratto a parte dai
    if not grezzo.strip():                       # test statici
        return []

    # 1) paragrafi, con il separatore originale in coda al blocco
    parti = re.split(r"(\n[ \t]*\n)", grezzo)
    paragrafi: list[str] = []
    for i in range(0, len(parti), 2):
        blocco = parti[i]
        if i + 1 < len(parti):
            blocco += parti[i + 1]               # "\n\n" originale
        if blocco.strip():
            paragrafi.append(blocco)

    # 2) frasi lunghe: tagli sull'originale, mai riscritture
    def _spezza(paragrafo: str, max_chars: int = 300) -> list[str]:
        if len(paragrafo) <= max_chars:
            return [paragrafo]
        pezzi, resto = [], paragrafo
        while len(resto) > max_chars:
            finestra, taglio = resto[:max_chars], None
            for i, ch in enumerate(finestra):
                if ch in ".!?…" and (i + 1 >= len(finestra)
                                     or finestra[i + 1].isspace()):
                    taglio = i + 1
            if taglio is None or taglio < max_chars // 2:
                taglio = max_chars              # nessuna frase: taglio netto
            pezzi.append(resto[:taglio])
            resto = resto[taglio:]
        if resto:
            pezzi.append(resto)
        return pezzi

    out: list[list] = []
    for paragrafo in paragrafi:
        for pezzo in _spezza(paragrafo):
            segmenti = SEGMENTI(pezzo)
            if segmenti:
                out.append(segmenti)
    if not out:
        out = [s for s in (SEGMENTI(x) for x in SPEZZA_FRASI(grezzo)) if s]
    return out


def _fetta_segmenti(segmenti: list, pos: int,
                    fine: int) -> list[tuple[str, Optional[str]]]:
    """Estrae la porzione [pos, fine) preservando il tag di ogni segmento."""
    out: list[tuple[str, Optional[str]]] = []
    cursore = 0
    for dentro, tag in segmenti:
        inizio, lung = cursore, len(dentro)
        cursore += lung
        if lung == 0 or inizio + lung <= pos or inizio >= fine:
            continue
        a = max(inizio, pos) - inizio
        b = min(inizio + lung, fine) - inizio
        pezzo = dentro[a:b]
        if pezzo:
            out.append((pezzo, tag))
    return out


def _html_da_segmenti(segmenti: list) -> str:
    """Converte [(pezzo, tag)] in HTML minimale per QLabel (b/i/br),
    unendo i frammenti consecutivi con lo stesso tag."""
    import html as _html
    uniti: list[tuple[str, Optional[str]]] = []
    for pezzo, tag in segmenti:
        if not pezzo:
            continue
        if uniti and uniti[-1][1] == tag:
            uniti[-1] = (uniti[-1][0] + pezzo, tag)
        else:
            uniti.append((pezzo, tag))
    parti: list[str] = []
    for pezzo, tag in uniti:
        esc = _html.escape(pezzo).replace("\n", "<br>")
        if tag == "mBI":
            parti.append(f"<b><i>{esc}</i></b>")
        elif tag == "mB":
            parti.append(f"<b>{esc}</b>")
        elif tag == "mI":
            parti.append(f"<i>{esc}</i>")
        else:
            parti.append(esc)
    return "".join(parti)


QSS = f"""
QMainWindow, QWidget#radice {{ background: {QT_BG}; }}
QWidget#pagina_giardino {{ background: {QT_BG}; }}
QWidget#pagina_giardino_interno {{ background: {QT_PANEL}; }}
QWidget {{ color: {QT_TESTO}; font-family: {_FAM_UI}; font-size: 14px; }}
QLabel {{ background: transparent; }}

/* header e status bar */
QFrame#testa {{ background: {QT_BG}; border-bottom: 1px solid {QT_LINEA}; }}
QLabel#titolo_app {{ font-size: 22px; font-weight: 700; letter-spacing: 1px; }}
QLabel#sottotitolo {{ font-size: 17px; color: {QT_MUTED}; }}
QPushButton#nav_attivita {{ background: transparent; border: 1px solid {QT_BORDO};
                            border-radius: 8px; color: {QT_MUTED};
                            padding: 7px 12px; font-size: 13px; }}
QPushButton#nav_attivita:hover {{ color: {QT_TESTO}; border-color: {QT_ACCENTO}; }}
QPushButton#nav_attivita:checked {{ background: {QT_TAB_SEL};
                                    border-color: {QT_TAB_SEL};
                                    color: {QT_TESTO}; font-weight: 700; }}
QLabel#stato_testo {{ font-family: {_FAM_MONO}; font-size: 13px;
                     color: {QT_MUTED}; }}
QFrame#barra {{ background: {QT_BG}; border-top: 1px solid {QT_LINEA}; }}
QLabel#barra_testo {{ color: {QT_MUTED}; font-size: 12px; font-style: italic; }}

/* card */
QFrame#card {{ background: {QT_PANEL}; border-radius: 10px; }}
QLabel#titolo_card {{ color: {QT_ACCENTO}; font-size: 12px; font-weight: 700;
                     letter-spacing: 1px; }}
QLabel#nota_card {{ color: {QT_MUTED}; font-size: 12px; font-style: italic; }}
QLabel#etichetta {{ color: {QT_MUTED}; font-size: 12px; }}
QLabel#valore {{ color: {QT_TESTO}; font-size: 14px; }}
QLabel#chi {{ color: {QT_TESTO}; font-size: 13px; font-weight: 600; }}

QTextEdit#area {{ background: {QT_AREA}; border: none; border-radius: 8px;
                  padding: 10px; color: {QT_TESTO};
                  selection-background-color: {QT_TAB_SEL}; }}
QScrollArea {{ background: transparent; border: none; }}

/* controlli standard: stesso tema scuro della Chat */
QTextEdit, QPlainTextEdit, QListWidget, QTreeWidget, QTableWidget,
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit, QTimeEdit,
QDateTimeEdit {{
    background: {QT_AREA}; color: {QT_TESTO};
    border: 1px solid {QT_BORDO}; border-radius: 7px;
    padding: 6px; selection-background-color: {QT_TAB_SEL};
    selection-color: {QT_TESTO};
}}
QTextEdit:focus, QPlainTextEdit:focus, QListWidget:focus,
QLineEdit:focus, QComboBox:focus {{ border-color: {QT_ACCENTO}; }}
QListWidget::item {{ padding: 6px 8px; border-radius: 5px; }}
QListWidget::item:selected {{ background: {QT_TAB_SEL}; color: {QT_TESTO}; }}
QListWidget::item:hover:!selected {{ background: {QT_PANEL}; }}
QComboBox {{ min-height: 24px; padding-right: 24px; }}
QComboBox::drop-down {{ background: {QT_PANEL}; border: none;
                         border-left: 1px solid {QT_BORDO};
                         border-top-right-radius: 7px;
                         border-bottom-right-radius: 7px; width: 22px; }}
QComboBox QAbstractItemView {{ background: {QT_PANEL}; color: {QT_TESTO};
    border: 1px solid {QT_BORDO}; selection-background-color: {QT_TAB_SEL};
    selection-color: {QT_TESTO}; outline: 0; }}
QTabWidget::pane {{ background: {QT_PANEL}; border: 1px solid {QT_BORDO};
                    border-radius: 7px; top: -1px; }}
QTabBar::tab {{ background: {QT_BG}; color: {QT_MUTED};
    border: 1px solid {QT_BORDO}; padding: 7px 12px;
    border-top-left-radius: 6px; border-top-right-radius: 6px; }}
QTabBar::tab:selected {{ background: {QT_PANEL}; color: {QT_TESTO};
                         border-bottom-color: {QT_PANEL}; }}
QTabBar::tab:hover:!selected {{ color: {QT_TESTO}; }}
QPushButton {{ background: {QT_PANEL}; color: {QT_TESTO};
    border: 1px solid {QT_BORDO}; border-radius: 7px; padding: 7px 12px; }}
QPushButton:hover {{ border-color: {QT_ACCENTO}; background: {QT_AREA}; }}
QPushButton:pressed {{ background: {QT_TAB_SEL}; }}
QPushButton:disabled {{ color: {QT_OFF}; background: {QT_BG}; }}
QDialog, QMessageBox, QInputDialog {{ background: {QT_BG}; color: {QT_TESTO}; }}
QLabel {{ color: {QT_TESTO}; }}
QSplitter::handle {{ background: {QT_BG}; }}
QScrollBar:horizontal {{ background: transparent; height: 8px; margin: 2px; }}
QScrollBar::handle:horizontal {{ background: {QT_BORDO}; border-radius: 3px;
                                  min-width: 30px; }}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal,
QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal
    {{ width: 0; background: none; }}
QWidget#fondo_chat {{ background: {QT_AREA}; border-radius: 8px; }}
QLabel#avatar_isola {{ background: transparent; border: none; }}
QWidget#fondo_lista {{ background: transparent; }}

/* pillole */
QFrame#pillola {{ border: 1px solid {QT_BORDO}; border-radius: 12px;
                  background: transparent; }}
QFrame#pillola QLabel#pill_testo {{ color: {QT_OFF}; font-size: 13px; }}
QFrame#pillola QLabel#pill_punto {{ color: {QT_PUNTO_OFF}; font-size: 9px; }}
QFrame#pillola[stato="on"] {{ background: {QT_ON_BG}; border-color: {QT_ON_BG}; }}
QFrame#pillola[stato="on"] QLabel#pill_testo {{ color: {QT_TESTO}; }}
QFrame#pillola[stato="on"] QLabel#pill_punto {{ color: {QT_ON}; }}
QFrame#pillola[stato="warn"] {{ background: {QT_WARN_BG}; border-color: {QT_WARN_BG}; }}
QFrame#pillola[stato="warn"] QLabel#pill_testo {{ color: {QT_TESTO}; }}
QFrame#pillola[stato="warn"] QLabel#pill_punto {{ color: {QT_WARN}; }}
QFrame#pillola[stato="casa"] {{ background: {QT_ACCENTO_BG}; border-color: {QT_ACCENTO_BG}; }}
QFrame#pillola[stato="casa"] QLabel#pill_testo {{ color: {QT_TESTO}; }}
QFrame#pillola[stato="casa"] QLabel#pill_punto {{ color: {QT_ACCENTO}; }}
QFrame#pillola[cliccabile="true"]:hover {{ border-color: {QT_ACCENTO}; }}

/* fumetti */
QLabel#fumetto_isola {{ background: {QT_FUMETTO_ISOLA}; border-radius: 12px;
                        padding: 10px 14px; }}
QLabel#fumetto_tu {{ background: {QT_FUMETTO_TU}; border-radius: 12px;
                     padding: 10px 14px; }}
QLabel#vuoto {{ color: {QT_OFF}; font-style: italic; }}

/* invio */
QLineEdit#campo {{ background: {QT_AREA}; border: 1px solid {QT_BORDO};
                   border-radius: 8px; padding: 0 14px; color: {QT_TESTO};
                   selection-background-color: {QT_TAB_SEL}; }}
QLineEdit#campo:focus {{ border-color: {QT_ACCENTO}; }}
QPushButton#invia {{ background: {QT_ACCENTO}; color: #1a1408; border: none;
                     border-radius: 8px; padding: 10px 28px; font-weight: 700; }}
QPushButton#invia:hover {{ background: {QT_ACCENTO_HOVER}; }}

/* tab segmentate */
QFrame#segmenti {{ background: {QT_AREA}; border-radius: 9px; }}
QPushButton#segmento {{ background: transparent; border: none; border-radius: 7px;
                        color: {QT_MUTED}; padding: 7px 0; font-size: 13px; }}
QPushButton#segmento:hover {{ color: {QT_TESTO}; }}
QPushButton#segmento:checked {{ background: {QT_TAB_SEL}; color: {QT_TESTO};
                                font-weight: 700; }}

/* schede intuizioni / desideri / memoria */
QLabel#gruppo {{ font-size: 12px; font-weight: 700; letter-spacing: 1px; }}
QFrame#scheda {{ background: {QT_SCHEDA}; border-radius: 6px; }}
QLabel#scheda_testo {{ color: {QT_TESTO}; }}
QLabel#scheda_testo[spenta="true"] {{ color: {QT_MUTED}; }}
QLabel#scheda_date {{ color: {QT_MUTED}; font-family: {_FAM_MONO}; font-size: 11px; }}
QLabel#nota_lista {{ color: {QT_OFF}; font-size: 12px; font-style: italic; }}
QLabel#mem_chiave {{ color: {QT_MUTED}; }}
QLabel#mem_valore {{ color: {QT_TESTO}; font-family: {_FAM_MONO}; }}

/* barre di scorrimento sottili */
QScrollBar:vertical {{ background: transparent; width: 8px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: {QT_BORDO}; border-radius: 3px;
                               min-height: 30px; }}
QScrollBar::handle:vertical:hover {{ background: {QT_OFF}; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical
    {{ height: 0; background: none; }}


/* Giardino delle Possibilità */
QLabel#giardino_titolo {{ color: {QT_ACCENTO}; font-size: 15px; font-weight: 700;
                          letter-spacing: 1.5px; }}
QLabel#giardino_sottotitolo {{ color: {QT_MUTED}; font-size: 12px; }}
QPushButton#primario {{ background: {QT_ACCENTO}; color: #1a1408; border: none;
                        border-radius: 7px; padding: 7px 16px; font-weight: 700; }}
QPushButton#primario:hover {{ background: {QT_ACCENTO_HOVER}; }}
QPushButton#primario:disabled {{ background: {QT_BORDO}; color: {QT_OFF}; }}
QPushButton#pericolo {{ background: transparent; color: {QT_PERICOLO};
                        border: 1px solid {QT_PERICOLO_BG}; border-radius: 7px;
                        padding: 7px 14px; }}
QPushButton#pericolo:hover {{ background: {QT_PERICOLO_BG};
                              border-color: {QT_PERICOLO}; }}
QPushButton#pericolo:disabled {{ color: {QT_OFF}; border-color: {QT_BORDO};
                                 background: transparent; }}
QPushButton#sobrio {{ padding: 5px 12px; font-size: 13px; }}
QFrame#card_giardino {{ background: {QT_PANEL}; border: 1px solid {QT_LINEA};
                        border-radius: 10px; }}
QLabel#conteggio_racconti {{ color: {QT_MUTED}; font-family: {_FAM_MONO};
                             font-size: 11px; }}
QListWidget#lista_racconti {{ background: transparent; border: none; padding: 0; }}
QListWidget#lista_racconti::item {{ padding: 9px 10px; margin: 1px 0;
                                    border-radius: 6px; color: {QT_MUTED}; }}
QListWidget#lista_racconti::item:selected {{ background: {QT_TAB_SEL};
                                             color: {QT_TESTO};
                                             border-left: 3px solid {QT_ACCENTO}; }}
QListWidget#lista_racconti::item:hover:!selected {{ background: {QT_AREA};
                                                    color: {QT_TESTO}; }}
QLabel#titolo_racconto {{ color: {QT_TESTO}; font-family: {_FAM_SERIF};
                          font-size: 21px; font-weight: 700; }}
QLabel#meta_racconto {{ color: {QT_MUTED}; font-family: {_FAM_MONO};
                        font-size: 11px; }}
QLabel#descrizione_racconto {{ color: {QT_MUTED}; font-size: 13px;
                               font-style: italic; }}
QLabel#stato_lavoro {{ color: {QT_ACCENTO}; background: {QT_ACCENTO_BG};
                       border-radius: 10px; padding: 3px 10px;
                       font-size: 11px; font-weight: 700; letter-spacing: 0.5px; }}
QFrame#separatore {{ background: {QT_LINEA}; border: none; }}
QTextEdit#manoscritto {{ background: {QT_AREA}; border: none; border-radius: 8px;
                         padding: 18px 26px; color: {QT_TESTO};
                         font-family: {_FAM_SERIF}; font-size: 16px; }}
QTabWidget#tabs_giardino::pane {{ border: none; border-top: 1px solid {QT_BORDO};
                                  border-radius: 0; background: {QT_PANEL}; top: 0; }}
QTabWidget#tabs_giardino QTabBar::tab {{ background: transparent; border: none;
    border-bottom: 2px solid transparent; color: {QT_MUTED};
    padding: 7px 8px; margin-right: 2px; font-size: 13px; }}
QTabWidget#tabs_giardino QTabBar::tab:selected {{ color: {QT_TESTO};
    border-bottom-color: {QT_ACCENTO}; }}
QTabWidget#tabs_giardino QTabBar::tab:hover:!selected {{ color: {QT_TESTO}; }}
QTabBar QToolButton {{ background: {QT_PANEL}; border: 1px solid {QT_BORDO};
                       border-radius: 4px; color: {QT_TESTO}; }}
QTabWidget#tabs_giardino QTextEdit, QTabWidget#tabs_giardino QTextBrowser
    {{ border: none; background: {QT_PANEL}; }}
QTabWidget#tabs_giardino QListWidget, QTabWidget#tabs_giardino QSplitter QTextEdit
    {{ background: {QT_AREA}; border: 1px solid {QT_LINEA}; }}
QFrame#composer {{ background: {QT_AREA}; border: 1px solid {QT_BORDO};
                   border-radius: 8px; }}
QFrame#composer QTextEdit {{ background: transparent; border: none; padding: 2px; }}
QLabel#etichetta_sezione {{ color: {QT_MUTED}; font-size: 11px; font-weight: 700;
                            letter-spacing: 1px; }}
QLabel#area_immagine_giardino {{ background: {QT_AREA}; border: 1px dashed {QT_BORDO};
                                 border-radius: 8px; color: {QT_OFF}; }}
QLabel#nota_sottile {{ color: {QT_MUTED}; font-size: 11px; }}
QFrame#card_stato_giardino {{ background: {QT_AREA}; border: 1px solid {QT_LINEA};
    border-left: 3px solid {QT_ACCENTO}; border-radius: 8px; }}
QFrame#card_stato_giardino[inattivo="true"] {{ border-left-color: {QT_PUNTO_OFF}; }}
QLabel#titolo_stato_giardino {{ color: {QT_ACCENTO}; font-size: 14px; font-weight: 700; }}
QLabel#titolo_stato_giardino[inattivo="true"] {{ color: {QT_TESTO}; }}
QLabel#testo_stato_giardino {{ color: #b9c3cd; font-size: 12px; }}
QPushButton#mini {{ background: transparent; border: 1px solid {QT_BORDO};
    border-radius: 6px; color: {QT_MUTED}; padding: 3px 10px; font-size: 12px; }}
QPushButton#mini:hover {{ color: {QT_TESTO}; border-color: {QT_ACCENTO}; }}
QPushButton#filtro_giardino {{ background: transparent; color: {QT_MUTED};
    border: 1px solid {QT_BORDO}; border-radius: 12px; padding: 3px 11px;
    font-size: 12px; }}
QPushButton#filtro_giardino:hover {{ color: {QT_TESTO}; border-color: {QT_PUNTO_OFF}; }}
QPushButton#filtro_giardino:checked {{ background: {QT_ACCENTO_BG}; color: {QT_ACCENTO};
    border-color: {QT_ACCENTO}; font-weight: 600; }}
QTabWidget#tabs_giardino QListWidget#lista_voci_giardino {{ background: {QT_AREA};
    border: 1px solid {QT_LINEA}; border-radius: 8px; padding: 4px; }}
QListWidget#lista_voci_giardino::item {{ border-radius: 6px; margin: 1px 0; padding: 0; }}
QListWidget#lista_voci_giardino::item:selected {{ background: {QT_TAB_SEL}; }}
QListWidget#lista_voci_giardino::item:hover:!selected {{ background: {QT_PANEL}; }}
QTabWidget#tabs_giardino QTextEdit#dettaglio_giardino {{ background: {QT_PANEL};
    border: 1px solid {QT_LINEA}; border-radius: 8px; }}
QLineEdit#titolo_immagine {{ font-size: 15px; font-weight: 700; }}
QTabWidget#tabs_giardino QTextEdit#impressione_immagine {{ font-family: {_FAM_SERIF};
    font-style: italic; font-size: 14px; }}
QFrame#vuoto_giardino {{ background: {QT_AREA}; border: 1px dashed {QT_BORDO};
                         border-radius: 10px; }}
QLabel#titolo_vuoto {{ color: {QT_ACCENTO}; font-size: 12px; font-weight: 700;
                       letter-spacing: 1px; }}
QLabel#testo_vuoto {{ color: {QT_MUTED}; font-size: 12px; }}
QTabWidget#tabs_giardino QSplitter::handle {{ background: transparent; }}
"""


def _ripolisci(w: QWidget) -> None:
    """Riapplica il QSS dopo aver cambiato una proprieta' dinamica."""
    st = w.style()
    st.unpolish(w)
    st.polish(w)
    for figlio in w.findChildren(QWidget):
        st.unpolish(figlio)
        st.polish(figlio)


# --- Giardino: impaginazione condivisa delle schede di destra ---------------
# Solo presentazione: i testi arrivano dall'archivio e non vengono riscritti.
_COLORI_VOCE_GIARDINO = {
    "ideazione": "#e0a84e", "scrittura": "#5eb3d6", "riflessione": "#b59cf0",
    "revisione": "#7cd4a0", "decisione": "#7cd4a0", "associazione": "#5eb3d6",
    "osservazione": "#9aa8b8", "racconto": "#5eb3d6", "suggestione": "#e0a84e",
    "sensazione": "#b59cf0", "sensazioni": "#b59cf0", "immagine": "#7cd4a0",
}
_STATI_SUGGESTIONE_GIARDINO = {
    "NUOVA": ("Nuova", "#e0a84e"),
    "IN_MATURAZIONE": ("In maturazione", "#5eb3d6"),
    "RIELABORATA": ("Rielaborata", "#5eb3d6"),
    "COLLEGATA": ("Collegata", "#b59cf0"),
    "SVILUPPATA": ("Sviluppata", "#7cd4a0"),
    "IN_DISPARTE": ("In disparte", "#8792a0"),
    "CONCLUSA": ("Conclusa", "#6b7684"),
}
RUOLO_SOTTOTITOLO_GIARDINO = int(Qt.ItemDataRole.UserRole) + 1
RUOLO_COLORE_GIARDINO = int(Qt.ItemDataRole.UserRole) + 2
_FONT_HTML_UI = "Segoe UI, Noto Sans, sans-serif"
_FONT_HTML_SERIF = "Georgia, Cambria, Noto Serif, serif"
_FONT_HTML_MONO = "Consolas, IBM Plex Mono, DejaVu Sans Mono, monospace"


def _colore_voce_giardino(chiave: Any, predefinito: str = "") -> str:
    return _COLORI_VOCE_GIARDINO.get(
        str(chiave or "").strip().casefold(), predefinito or QT_MUTED)


def _stato_suggestione_giardino(stato: Any) -> tuple:
    chiave = str(stato or "").strip().upper()
    return _STATI_SUGGESTIONE_GIARDINO.get(
        chiave, (chiave.replace("_", " ").capitalize() or "—", QT_MUTED))


def _tinta_giardino(colore: str, quota: float = 0.16, fondo: str = "") -> str:
    """Colore attenuato sul fondo delle schede, per pillole leggibili."""
    a, b = QColor(colore), QColor(fondo or QT_AREA)
    mix = lambda x, y: int(round(y + (x - y) * quota))
    return QColor(mix(a.red(), b.red()), mix(a.green(), b.green()),
                  mix(a.blue(), b.blue())).name()


def _esc_giardino(testo: Any) -> str:
    import html as _html
    return _html.escape(str(testo if testo is not None else ""))


def _html_pillola_giardino(testo: str, colore: str, fondo: str = "") -> str:
    return (
        f'<span style="background-color:{_tinta_giardino(colore, 0.2, fondo)}; '
        f'color:{colore}; font-size:10px; font-weight:700;">'
        f'&nbsp;&nbsp;{_esc_giardino(testo).upper()}&nbsp;&nbsp;</span>'
    )


def _html_data_giardino(valore: Any, prefisso: str = "") -> str:
    data = _data_leggibile(valore) if valore else "—"
    if data == "—":
        return ""
    return (f'<span style="color:{QT_MUTED}; font-family:{_FONT_HTML_MONO}; '
            f'font-size:11px;">{_esc_giardino(prefisso)}{data}</span>')


def _html_riga_giardino(sinistra: str, destra: str = "") -> str:
    return (
        '<table width="100%" cellspacing="0" cellpadding="0"><tr>'
        f'<td valign="middle">{sinistra}</td>'
        f'<td align="right" valign="middle">{destra}</td></tr></table>'
    )


def _html_paragrafi_giardino(
    testo: Any, colore: str = "", dimensione: int = 13, serif: bool = False,
    vuoto: str = "Nessun testo in questa annotazione.",
) -> str:
    """Paragrafi con grassetto/corsivo Markdown; i titoli # diventano sottotitoli."""
    colore = colore or "#dce4eb"
    famiglia = _FONT_HTML_SERIF if serif else _FONT_HTML_UI
    resi = []
    for blocco in re.split(r"\n\s*\n", str(testo or "").strip()):
        blocco = blocco.strip()
        if not blocco:
            continue
        titolo = re.match(r"^#{1,6}\s+(.+)$", blocco)
        if titolo and "\n" not in blocco:
            resi.append(
                f'<p style="color:{QT_MUTED}; font-size:11px; font-weight:700; '
                f'margin:10px 0 4px 0;">{_esc_giardino(titolo.group(1)).upper()}</p>')
            continue
        sicuro = _esc_giardino(blocco)
        sicuro = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", sicuro, flags=re.DOTALL)
        sicuro = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<i>\1</i>", sicuro)
        sicuro = sicuro.replace("\n", "<br>")
        resi.append(
            f'<p style="color:{colore}; font-family:{famiglia}; '
            f'font-size:{dimensione}px; line-height:145%; margin:0 0 8px 0;">'
            f'{sicuro}</p>')
    if not resi:
        return (f'<p style="color:{QT_MUTED}; font-size:12px; font-style:italic; '
                f'margin:0;">{_esc_giardino(vuoto)}</p>')
    return "".join(resi)


def _html_scheda_giardino(corpo: str, accento: str = "", fondo: str = "",
                          margine: int = 10) -> str:
    """Scheda con striscia colorata a sinistra: leggibile anche in QTextDocument."""
    accento = accento or QT_BORDO
    fondo = fondo or QT_AREA
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" bgcolor="{fondo}" '
        f'style="margin:0 0 {margine}px 0; border:none;"><tr>'
        f'<td width="3" bgcolor="{accento}"></td>'
        f'<td style="padding:11px 14px 10px 12px;">{corpo}</td></tr></table>'
    )


def _html_sezione_giardino(testo: str) -> str:
    return (f'<p style="color:{QT_MUTED}; font-size:11px; font-weight:700; '
            f'margin:14px 0 7px 0;">{_esc_giardino(testo).upper()}</p>')


def _html_vuoto_giardino(titolo: str, testo: str) -> str:
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" bgcolor="{QT_AREA}" '
        f'style="border:1px dashed {QT_BORDO};"><tr>'
        '<td align="center" style="padding:26px 22px;">'
        f'<p style="color:{QT_ACCENTO}; font-size:12px; font-weight:700; '
        f'margin:0 0 7px 0;">{_esc_giardino(titolo).upper()}</p>'
        f'<p style="color:{QT_MUTED}; font-size:12px; line-height:145%; margin:0;">'
        f'{_esc_giardino(testo)}</p></td></tr></table>'
    )


def _html_pagina_giardino(titolo: str, sottotitolo: str = "",
                          contenuto: str = "", destra: str = "",
                          serif: bool = False) -> str:
    if serif:
        stile_titolo = (f'color:{QT_TESTO}; font-family:{_FONT_HTML_SERIF}; '
                        'font-size:19px; font-weight:700;')
    else:
        stile_titolo = f'color:{QT_ACCENTO}; font-size:16px; font-weight:700;'
    intestazione = (
        '<table width="100%" cellspacing="0" cellpadding="0" '
        f'style="margin:0 0 {4 if sottotitolo else 14}px 0;"><tr>'
        f'<td valign="bottom" style="{stile_titolo}">{_esc_giardino(titolo)}</td>'
        f'<td align="right" valign="bottom" style="color:{QT_MUTED}; '
        f'font-family:{_FONT_HTML_MONO}; font-size:11px;">{destra}</td>'
        '</tr></table>'
    )
    if sottotitolo:
        intestazione += (f'<p style="color:{QT_MUTED}; font-size:11px; '
                         f'margin:0 0 14px 0;">{sottotitolo}</p>')
    return (
        '<html><head><meta charset="utf-8"></head>'
        f'<body style="background:{QT_PANEL}; color:{QT_TESTO}; '
        f'font-family:{_FONT_HTML_UI}; font-size:13px; margin:0; padding:14px;">'
        + intestazione + contenuto + "</body></html>"
    )


def _html_cronologia_giardino(testo: Any, colore_predefinito: str = "") -> tuple:
    """Divide un registro '## data · categoria' in schede; ritorna (titolo, html, n)."""
    originale = str(testo or "")
    righe = originale.splitlines()
    titolo = ""
    if righe and righe[0].lstrip().startswith("# "):
        titolo = righe.pop(0).lstrip()[2:].strip()
        originale = "\n".join(righe).lstrip("\n")
    parti = re.split(r"(?m)^##\s+(.+?)\s*$", originale)
    voci = []
    if len(parti) > 1:
        if parti[0].strip():
            voci.append(("Appunti iniziali", parti[0].strip()))
        for indice in range(1, len(parti), 2):
            corpo = parti[indice + 1] if indice + 1 < len(parti) else ""
            voci.append((parti[indice].strip(), corpo.strip()))
    elif originale.strip():
        voci.append(("Annotazioni", originale.strip()))
    schede = []
    for intestazione, corpo in voci:
        data = ""
        categoria = intestazione
        trovata = re.match(r"^(\d{4}-\d{2}-\d{2}T[^·]+?)\s*·\s*(.*)$", intestazione)
        if trovata:
            data = trovata.group(1).strip()
            categoria = trovata.group(2).strip() or "Annotazione"
        colore = _colore_voce_giardino(categoria, colore_predefinito or QT_ACCENTO)
        etichetta = (f'<span style="color:{colore}; font-size:11px; font-weight:700;">'
                     f'{_esc_giardino(categoria).upper()}</span>')
        schede.append(_html_scheda_giardino(
            _html_riga_giardino(etichetta, _html_data_giardino(data))
            + '<p style="margin:0; font-size:4px;">&nbsp;</p>'
            + _html_paragrafi_giardino(corpo),
            accento=colore,
        ))
    return titolo, "".join(schede), len(voci)


class DelegatoVoceGiardino(QStyledItemDelegate):
    """Voce a due righe: titolo a capo e sottotitolo attenuato, con pallino."""

    MX, MY, PALLINO, SPAZIO = 11, 8, 7, 2

    @staticmethod
    def _font(base: QFont, dimensione: int, peso: int) -> QFont:
        font = QFont(base)
        font.setPixelSize(dimensione)
        font.setWeight(QFont.Weight(peso))
        return font

    def _misure(self, option, index):
        testo = str(index.data(Qt.ItemDataRole.DisplayRole) or "")
        sotto = str(index.data(RUOLO_SOTTOTITOLO_GIARDINO) or "")
        colore = index.data(RUOLO_COLORE_GIARDINO)
        larghezza = option.rect.width()
        vista = option.widget
        if larghezza <= 0 and vista is not None and hasattr(vista, "viewport"):
            larghezza = vista.viewport().width()
        rientro = (self.PALLINO + 9) if colore else 0
        utile = max(60, larghezza - 2 * self.MX - rientro - 6)
        f_titolo = self._font(option.font, 13, 600)
        f_sotto = self._font(option.font, 11, 400)
        r_titolo = QFontMetrics(f_titolo).boundingRect(
            QRect(0, 0, utile, 10000), int(Qt.TextFlag.TextWordWrap), testo)
        h_sotto = QFontMetrics(f_sotto).height() if sotto else 0
        return testo, sotto, colore, rientro, utile, f_titolo, f_sotto, r_titolo, h_sotto

    def sizeHint(self, option, index):
        *_, r_titolo, h_sotto = self._misure(option, index)
        altezza = 2 * self.MY + r_titolo.height() + (self.SPAZIO + h_sotto if h_sotto else 0)
        return QSize(max(80, option.rect.width()), altezza)

    def paint(self, painter, option, index):
        opzione = QStyleOptionViewItem(option)
        self.initStyleOption(opzione, index)
        opzione.text = ""
        stile = opzione.widget.style() if opzione.widget else QApplication.style()
        stile.drawControl(QStyle.ControlElement.CE_ItemViewItem, opzione, painter, opzione.widget)
        (testo, sotto, colore, rientro, utile, f_titolo, f_sotto,
         r_titolo, h_sotto) = self._misure(option, index)
        selezionata = bool(option.state & QStyle.StateFlag.State_Selected)
        x = option.rect.x() + self.MX
        y = option.rect.y() + self.MY
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        if colore:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(str(colore)))
            alto = y + (QFontMetrics(f_titolo).height() - self.PALLINO) // 2
            painter.drawEllipse(x, alto, self.PALLINO, self.PALLINO)
            x += rientro
        painter.setFont(f_titolo)
        painter.setPen(QColor(QT_TESTO if selezionata else "#d3dae2"))
        painter.drawText(QRect(x, y, utile, r_titolo.height()),
                         int(Qt.TextFlag.TextWordWrap), testo)
        if sotto:
            painter.setFont(f_sotto)
            painter.setPen(QColor(QT_MUTED))
            metrica = QFontMetrics(f_sotto)
            painter.drawText(
                QRect(x, y + r_titolo.height() + self.SPAZIO, utile, h_sotto),
                int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter),
                metrica.elidedText(sotto, Qt.TextElideMode.ElideRight, utile))
        painter.restore()


def _prepara_lista_voci_giardino(lista: QListWidget) -> QListWidget:
    lista.setObjectName("lista_voci_giardino")
    lista.setItemDelegate(DelegatoVoceGiardino(lista))
    lista.setResizeMode(QListWidget.ResizeMode.Adjust)
    lista.setUniformItemSizes(False)
    lista.setVerticalScrollMode(QListWidget.ScrollMode.ScrollPerPixel)
    return lista


def _voce_lista_giardino(titolo: str, sottotitolo: str = "",
                         colore: str = "") -> QListWidgetItem:
    item = QListWidgetItem(titolo)
    if sottotitolo:
        item.setData(RUOLO_SOTTOTITOLO_GIARDINO, sottotitolo)
    if colore:
        item.setData(RUOLO_COLORE_GIARDINO, colore)
    return item


class FlowLayout(QLayout):
    """Layout che manda a capo i widget quando finisce la riga
    (esempio ufficiale Qt, ridotto)."""

    def __init__(self, parent: Optional[QWidget] = None,
                 spazio_h: int = 6, spazio_v: int = 6) -> None:
        super().__init__(parent)
        self._voci: list = []
        self._sh, self._sv = spazio_h, spazio_v
        self.setContentsMargins(0, 0, 0, 0)

    def addItem(self, item) -> None:              # noqa: N802 (Qt)
        self._voci.append(item)

    def count(self) -> int:
        return len(self._voci)

    def itemAt(self, i):                          # noqa: N802 (Qt)
        return self._voci[i] if 0 <= i < len(self._voci) else None

    def takeAt(self, i):                          # noqa: N802 (Qt)
        return self._voci.pop(i) if 0 <= i < len(self._voci) else None

    def expandingDirections(self):                # noqa: N802 (Qt)
        return Qt.Orientation(0)

    def hasHeightForWidth(self) -> bool:          # noqa: N802 (Qt)
        return True

    def heightForWidth(self, w: int) -> int:      # noqa: N802 (Qt)
        return self._disponi(QRect(0, 0, w, 0), prova=True)

    def setGeometry(self, rect) -> None:          # noqa: N802 (Qt)
        super().setGeometry(rect)
        self._disponi(rect, prova=False)

    def sizeHint(self) -> QSize:                  # noqa: N802 (Qt)
        return self.minimumSize()

    def minimumSize(self) -> QSize:               # noqa: N802 (Qt)
        s = QSize()
        for v in self._voci:
            s = s.expandedTo(v.minimumSize())
        return s

    def _disponi(self, rect, prova: bool) -> int:
        x, y, alto = rect.x(), rect.y(), 0
        for v in self._voci:
            hint = v.sizeHint()
            nx = x + hint.width() + self._sh
            if nx - self._sh > rect.right() and alto > 0:
                x, y = rect.x(), y + alto + self._sv
                nx = x + hint.width() + self._sh
                alto = 0
            if not prova:
                v.setGeometry(QRect(QPoint(x, y), hint))
            x = nx
            alto = max(alto, hint.height())
        return y + alto - rect.y()


class Pillola(QFrame):
    """Pillola con bordo e pallino: stato "off" / "on" / "warn" / "casa"."""

    cliccata = Signal()

    def __init__(self, testo: str, cliccabile: bool = False) -> None:
        super().__init__()
        self.setObjectName("pillola")
        self.setProperty("stato", "off")
        self.setProperty("cliccabile", "true" if cliccabile else "false")
        lay = QHBoxLayout(self)
        lay.setContentsMargins(8, 3, 10, 3)
        lay.setSpacing(5)
        self._punto = QLabel("●")
        self._punto.setObjectName("pill_punto")
        self._testo = QLabel(testo)
        self._testo.setObjectName("pill_testo")
        lay.addWidget(self._punto)
        lay.addWidget(self._testo)
        self._cliccabile = cliccabile
        if cliccabile:
            self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

    def imposta(self, stato: str) -> None:
        if self.property("stato") != stato:
            self.setProperty("stato", stato)
            _ripolisci(self)

    def mousePressEvent(self, event) -> None:     # noqa: N802 (Qt)
        if self._cliccabile and event.button() == Qt.MouseButton.LeftButton:
            self.cliccata.emit()
        super().mousePressEvent(event)


# =====================================================================
# SCRITTURA DELLA POSIZIONE — specchio delle regole di isola_ui
# (FASE 2/3): nessun default, nessuna sovrascrittura, matrice allineata.
# Funzione PURA sulle stringhe: testabile senza finestra.
# =====================================================================
def componi_stato(letto: str, chi: str, stanza_nuova: str) -> str:
    """Nuovo contenuto di isola_stato_corporeo.txt.

    Regole (uguali a isola_ui._aggiorna_stato_corporeo):
      - la posizione di chi NON ha cliccato viene presa DAL FILE;
      - una frase si scrive solo se esiste nel file o e' quella cliccata;
      - la frase di stato (la terza) viene conservata;
      - nessuna stanza predefinita: un valore mancante resta fuori.
    """
    import re

    m_isola = re.search(r"Isola si trova in ([^.]+)\.", letto or "")
    m_emi = re.search(r"Emi si trova in ([^.]+)\.", letto or "")
    m_stato = re.search(r"(Non sta compiendo[^.]*\.)", letto or "")
    m_interrotta = re.search(
        r"(Attività corporea interrotta per cambio stanza \[[^]]+\] "
        r"\([^)]*\): [^.]*\.)",
        letto or "",
    )
    m_attivita = re.search(
        r"(Attività corporea in corso \[(?:individuale|contatto|reciproca|condivisa)\] \((?:Emi(?:, Isola)?|Isola)\): [^.]*\.)",
        letto or "",
    )
    m_interazione_legacy = re.search(
        r"(Interazione fisica in corso: [^.]*\.)", letto or ""
    )
    if chi == "emi":
        etichetta_emi = (stanza_nuova or "").strip()
        etichetta_isola = m_isola.group(1).strip() if m_isola else ""
    else:
        etichetta_isola = (stanza_nuova or "").strip()
        etichetta_emi = m_emi.group(1).strip() if m_emi else ""

    parti = []
    if etichetta_isola:
        parti.append(f"Isola si trova in {etichetta_isola}.")
    if etichetta_emi:
        parti.append(f"Emi si trova in {etichetta_emi}.")
    if m_attivita:
        parti.append(m_attivita.group(1).strip())
    elif m_interazione_legacy:
        parti.append(m_interazione_legacy.group(1).strip())
    elif m_interrotta:
        parti.append(m_interrotta.group(1).strip())
        if m_stato:
            parti.append(m_stato.group(1).strip())
    elif m_stato:
        parti.append(m_stato.group(1).strip())
    return " ".join(parti)


def scrivi_posizione(uploads_dir, chi: str, stanza_nuova: str) -> str:
    """Scrive il file di posizione e allinea la matrice. Ritorna il testo."""
    percorso = Path(uploads_dir) / "isola_stato_corporeo.txt"
    try:
        nuovo = modifica_stato_corporeo(
            uploads_dir, lambda corrente: componi_stato(corrente, chi, stanza_nuova)
        )
    except Exception:  # noqa: BLE001
        nuovo = None
    if not nuovo:
        try:
            return percorso.read_text(encoding="utf-8", errors="replace") if percorso.exists() else ""
        except OSError:
            return ""

    if not sincronizza_matrice_da_stato_corporeo(uploads_dir):
        LOGGER.error(
            "Allineamento matrice dopo cambio posizione non riuscito "
            "(soggetto=%s, stanza=%s)",
            chi,
            stanza_nuova,
        )
    return nuovo



# =====================================================================
# FINESTRA QT
# =====================================================================
class FinestraQt(QMainWindow):
    """Stessi pannelli della versione CustomTkinter, sopra lo stesso
    Controllore. I callback emettono Signal: i widget vengono toccati
    SOLO dal thread GUI."""

    segnale_pensiero = Signal(str, str, str, str, object)  # emozione, colore, testo, categoria, provenienza
    segnale_chat = Signal(str)                             # battuta di Isola
    segnale_token = Signal(str)                            # token progressivo
    segnale_stream_reset = Signal()                        # reset anteprima
    segnale_stato = Signal(str)                            # riga di servizio
    segnale_tool = Signal(object)                           # evento tool minimale
    segnale_preferito_metadati = Signal(object, object)      # dialogo e risultato worker

    def __init__(
        self, controllore: Any, ricercatore_web: Any = None,
        preferiti_web: Any = None, llm: Any = None,
        visione_web: Any = None,
    ) -> None:
        super().__init__()
        self.ctrl = controllore
        self.ricercatore_web = ricercatore_web
        self.preferiti_web = preferiti_web
        self.llm = llm
        self.visione_web = visione_web
        self._firma_preferiti_web = None
        self._preferiti_vista_web: list[dict[str, Any]] = []
        self._fonti_vista_ricerca_web: list[dict[str, Any]] = []
        self._firma_ricerca_web = None
        self._firma_elenco_ricerca_web = None
        self._storico_ricerca_web: dict[str, dict[str, Any]] = {}
        self._archivio_giardino = ArchivioGiardino()
        self._racconto_corrente = None
        self._provenienza_mostrata: Any = None
        self._mostra_archiviate = False           # come _mostra_chiuse
        self._mostra_esplorate = False
        self._mostra_tutti_desideri = False
        self._records_intuizioni = None
        self._firma_file_intuizioni = object()
        self._firma_intuizioni = object()
        self._firma_desideri = object()
        self._firma_dubbi = object()
        self._tick_n = 0
        self._chiuso = False
        self._fumetti: list = []
        self._avatar_pixmap_cache: dict[str, QPixmap] = {}
        self._avatar_marker_buffer = ""
        self._avatar_tag_chat_turno: list[str] = []
        self._avatar_marker_deciso = False
        self._avatar_marker_ricevuto = False
        self._avatar_origine_selezione = ""
        self._avatar_marker_input_caratteri = 0
        self._avatar_marker_input_parole = 0
        self._avatar_selezione_marker = ""
        self._avatar_selezionato_turno = "base.jpg"
        self._avatar_ultima_variante: dict[str, str] = {}

        # Cache del Giardino disponibili prima di qualsiasi costruzione/refresh UI.
        self._firma_attivita_isola_giardino = None
        self._firma_note_emi_giardino = None
        self._firma_scaletta_giardino = None
        self._blocchi_scaletta_giardino = []
        self._manoscritto_giardino_testo = ""

        # --- code di animazione (pensieri e chat) ---
        self._coda_mostra: list = []
        self._animando = False
        self._attesa_pensiero = False
        self._ultima_categoria = ""
        self._assini: dict[str, str] = {}
        self._firma_assi = None
        self._firma_casa = object()
        self._firma_corporeo = object()
        self._cache_corporeo = {"attiva": False}
        self._coda_chat: list[tuple[str, str]] = []
        self._chat_animando = False
        self._indicatore: Optional[QLabel] = None
        self._fumetto_stream: Optional[QLabel] = None
        self._stream_testo = ""
        self._token_buffer = ""
        self._token_flush_pending = False
        self._tool_widget_in_corso: dict[str, QLabel] = {}

        self.setWindowTitle("Isola // Motore Cognitivo (Qt)")
        larghezza, altezza = (str(GEOMETRIA).split("x") + ["940"])[:2]
        self.resize(int(larghezza), int(altezza))
        self.setMinimumSize(1180, 720)
        self.setStyleSheet(QSS)

        # callback: dal thread del Controllore al thread GUI
        self.segnale_pensiero.connect(self._aggiungi_pensiero)
        self.segnale_chat.connect(self._su_chat)
        self.segnale_token.connect(self._su_token)
        self.segnale_stream_reset.connect(self._su_stream_reset)
        self.segnale_stato.connect(self._su_stato)
        self.segnale_tool.connect(self._su_tool_evento)
        self.segnale_preferito_metadati.connect(self._su_metadati_preferito_web)
        controllore._mostra_pensiero = self._cb_pensiero
        controllore._mostra_risposta = self._cb_chat
        controllore._mostra_token = self._cb_token
        controllore._reset_stream = self._cb_stream_reset
        controllore._mostra_stato = self._cb_stato
        controllore._mostra_tool = self._cb_tool

        self._anim_timer = QTimer(self)
        self._anim_timer.setInterval(ANIM_VEL_MS)
        self._anim_colore = QT_TESTO

        self._costruisci()
        self._ripristina_ultimi_messaggi_chat()
        self._aggiorna_afk()

        self._timer = QTimer(self)
        self._timer.setInterval(TICK_MS)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

        self._timer_attivita_giardino = QTimer(self)
        self._timer_attivita_giardino.setInterval(500)
        self._timer_attivita_giardino.timeout.connect(
            self._aggiorna_attivita_isola_giardino
        )
        self._timer_attivita_giardino.start()

    def _ripristina_ultimi_messaggi_chat(self) -> None:
        """Mostra l'ultima battuta di ciascun autore senza riscrivere il DB."""
        memoria = getattr(self.ctrl, "memoria", None)
        leggi = getattr(memoria, "ultimi_messaggi_chat_per_ruolo", None)
        if not callable(leggi):
            return
        try:
            messaggi = leggi()
        except Exception:  # noqa: BLE001 — il ripristino visivo è facoltativo
            LOGGER.exception("Ripristino ultime battute della chat non riuscito")
            return
        for messaggio in messaggi or []:
            ruolo = str(messaggio.get("ruolo") or "").strip().lower()
            testo = str(messaggio.get("testo") or "").strip()
            if ruolo not in {"emi", "isola"} or not testo:
                continue
            self._aggiungi_fumetto(testo, tu=(ruolo == "emi"))

    def after(self, ms: int, fn: Any) -> None:
        """Pianifica `fn` tra `ms` ms sul thread GUI (come after in Tk)."""
        if self._chiuso:
            return
        QTimer.singleShot(max(0, int(ms)), fn)

    # ------------------------------------------------------------------
    # CHIUSURA — stessa della shell CustomTkinter
    # ------------------------------------------------------------------
    def spegni(self) -> None:
        """Ferma i timer UI; i servizi sono chiusi dal coordinatore centrale."""
        if self._chiuso:
            return
        self._chiuso = True
        for t in (getattr(self, "_timer", None),
                  getattr(self, "_anim_timer", None),
                  getattr(self, "_timer_attivita_giardino", None)):
            try:
                if t is not None:
                    t.stop()
            except Exception:  # noqa: BLE001
                pass

    def closeEvent(self, event) -> None:          # noqa: N802 (Qt)
        self.spegni()
        super().closeEvent(event)

    # ------------------------------------------------------------------
    # callback (chiamati dai thread del Controllore) -> Signal
    # ------------------------------------------------------------------
    def _cb_pensiero(self, emozione: str, colore: str, testo: str,
                     categoria: str = "", provenienza: Any = None) -> None:
        # Provenienza, emozione e categoria viaggiano CON il pensiero
        # fino a quando viene effettivamente mostrato a schermo.
        self.segnale_pensiero.emit(
            str(emozione or ""),
            str(colore or QT_TESTO),
            str(testo or ""),
            str(categoria or ""),
            provenienza,
        )

    def _cb_chat(self, testo: str) -> None:
        self.segnale_chat.emit(str(testo or ""))

    def _cb_token(self, testo: str) -> None:
        self.segnale_token.emit(str(testo or ""))

    def _cb_stream_reset(self) -> None:
        self.segnale_stream_reset.emit()

    def _cb_stato(self, testo: str) -> None:
        self.segnale_stato.emit(str(testo or ""))

    def _cb_tool(self, evento: dict) -> None:
        if isinstance(evento, dict):
            self.segnale_tool.emit(dict(evento))

    # ------------------------------------------------------------------
    # SEZ-01/02 — TONALITA' e CATEGORIA (riferimento: isola_ui
    # _aggiorna_assi). Nessun valore inventato: tutto dal record.
    # ------------------------------------------------------------------
    @staticmethod
    def _stile_barra_asse(colore: str, riempimento: float,
                          larghezza_tot: int) -> str:
        """Stile QSS della barra proporzionale (0.0 -> vuota, >0 -> riempita)."""
        r = min(1.0, max(0.0, float(riempimento)))
        if r <= 0.0:
            return f"background: {QT_BORDO}; border-radius: 2px;"
        larghezza = max(2, int(max(10, larghezza_tot) * r))
        if r >= 0.999:
            return (f"background: {colore}; border-radius: 2px; "
                    f"min-width: {larghezza}px;")
        s1 = f"{r:.3f}"
        s2 = f"{min(1.0, r + 0.001):.3f}"
        return (
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, "
            f"stop:0 {colore}, stop:{s1} {colore}, "
            f"stop:{s2} {QT_BORDO}, stop:1 {QT_BORDO}); "
            f"border-radius: 2px; min-width: {larghezza}px;"
        )

    def _aggiorna_assi(self, emozione: Optional[str] = None,
                       categoria: Optional[str] = None,
                       colore: Optional[str] = None) -> None:
        """TONALITA' + CATEGORIA dall'ultimo pensiero (senza inventare dati)."""
        if emozione is None and categoria is None:
            # Mostra soltanto i dati del pensiero attualmente visualizzato.
            # Lo storico resta disponibile altrove, ma non alimenta lo STATO.
            assini = getattr(self, "_assini", None) or {}
            emozione = assini.get("emozione", "")
            categoria = assini.get("categoria", "")
            colore = assini.get("colore", "")

        emozione = (emozione or "").strip()
        categoria = (categoria or "").strip()
        colore = (colore or "").strip() or QT_TESTO
        larghezze = tuple(
            self._asse.get(k, {}).get("barra").width()
            if self._asse.get(k, {}).get("barra") is not None else 0
            for k in ("emozione", "categoria")
        )
        firma = (emozione, categoria, colore, larghezze)
        if firma == self._firma_assi:
            return
        self._firma_assi = firma
        if not emozione and not categoria:
            # nessun record: le due barre si azzerano, il nome resta "—"
            for chiave in ("emozione", "categoria"):
                a = self._asse.get(chiave)
                if a is not None:
                    a["icona"].setText("·")
                    a["nome"].setText("—")
                    a["nome"].setStyleSheet(f"color: {QT_TESTO};")
                    a["barra"].setStyleSheet(
                        f"background: {QT_BORDO}; border-radius: 2px;")
                    a["barra"].setToolTip("")
            return

        # TONALITA': icona, nome, colore, barra = peso/15 (come isola_ui)
        a = self._asse.get("emozione")
        if a is not None:
            if emozione:
                a["icona"].setText(
                    str(EMOTION_ICON.get(emozione, ("·", "·"))[0]))
                a["nome"].setText(emozione.upper())
                a["nome"].setStyleSheet(f"color: {colore};")
                peso = EMOTION_WEIGHT.get(emozione, 1) * 3
                riempimento = min(1.0, max(0.0, peso / 15.0))
                a["barra"].setStyleSheet(
                    self._stile_barra_asse(colore, riempimento,
                                           a["barra"].width()))
                a["barra"].setToolTip(f"peso: {peso}/15")
            else:
                a["icona"].setText("·")
                a["nome"].setText("—")
                a["barra"].setStyleSheet(
                    f"background: {QT_BORDO}; border-radius: 2px;")

        # CATEGORIA: icona, nome, colore, % + tendenza
        c = self._asse.get("categoria")
        if c is not None:
            if categoria:
                c["icona"].setText(
                    str(INTUITION_ICON.get(categoria, ("·", "·"))[0]))
                c_col = INTUITION_COLOR.get(categoria, "#7b6681")
                c["nome"].setText(categoria.upper())
                c["nome"].setStyleSheet(f"color: {c_col};")
                percentuale = ""
                riempimento = 0.0
                try:
                    # la stessa statistica della vecchia finestra: %
                    # sui recenti + delta sui 100 precedenti
                    pct, trend, _d = self.ctrl.cognizione \
                        .get_category_stream_stats(categoria)
                    percentuale = f"  {pct:.0f}% {trend}"
                    riempimento = min(1.0, max(0.0, pct / 100.0))
                except Exception:  # noqa: BLE001 — niente dati, barra vuota
                    riempimento = 0.0
                c["barra"].setStyleSheet(
                    self._stile_barra_asse(c_col, riempimento,
                                           c["barra"].width()))
                if percentuale:
                    c["nome"].setText(categoria.upper() + percentuale)
            else:
                c["icona"].setText("·")
                c["nome"].setText("—")
                c["barra"].setStyleSheet(
                    f"background: {QT_BORDO}; border-radius: 2px;")

    def _su_pensiero(self, colore: str, emozione: str, testo: str,
                     categoria: str = "", provenienza: Any = None) -> None:
        """Compatibilita': inoltra al percorso animato a frasi."""
        self._aggiungi_pensiero(emozione, colore, testo, categoria,
                                provenienza)

    def _su_token(self, testo: str) -> None:
        """Cerca e rimuove il marcatore anche se preceduto da testo."""
        if not testo or self._chiuso:
            return
        # La tool call terminale è più completa del marker legacy: se arriva
        # dopo, deve poter sostituire la selezione già interpretata.
        if (
            self._avatar_marker_deciso
            and "[[ISOLA_AVATAR_TOOL:" in testo.casefold()
        ):
            self._avatar_marker_deciso = False
            self._avatar_marker_buffer = ""
        if not self._avatar_marker_deciso:
            self._avatar_marker_buffer += testo
            prefissi = (
                ("[[ISOLA_AVATAR:", "marker"),
                ("[[ISOLA_AVATAR_TOOL:", "tool"),
            )
            trovati = [
                (posizione, prefisso, origine)
                for prefisso, origine in prefissi
                if (posizione := self._avatar_marker_buffer.casefold().find(
                    prefisso.casefold()
                )) >= 0
            ]
            if trovati:
                inizio, prefisso, origine_selezione = min(
                    trovati, key=lambda voce: voce[0]
                )
                fine = self._avatar_marker_buffer.find(
                    "]]", inizio + len(prefisso)
                )
                if fine < 0:
                    # Il marcatore può essere diviso fra più token.
                    # Il testo precedente è già completo e può essere mostrato.
                    testo = self._avatar_marker_buffer[:inizio]
                    self._avatar_marker_buffer = self._avatar_marker_buffer[inizio:]
                else:
                    payload_marker = self._avatar_marker_buffer[
                        inizio + len(prefisso):fine
                    ].strip()
                    tag_chat = []
                    if origine_selezione == "tool":
                        try:
                            dati_marker = json.loads(payload_marker)
                            nome = str(dati_marker.get("file") or "").strip()
                            valori_tag = dati_marker.get("tag_chat") or {}
                            tag_chat = [
                                f"{etichetta}: {str(valori_tag.get(campo) or 'non specificato').strip()}"
                                for campo, etichetta in (
                                    ("occhi", "Occhi"), ("bocca", "Bocca"),
                                    ("mano", "Mano"), ("oggetto", "Oggetto"),
                                    ("azione", "Azione"),
                                )
                            ]
                        except (json.JSONDecodeError, AttributeError, TypeError, ValueError):
                            nome = "" if payload_marker.startswith("{") else payload_marker
                            tag_chat = []
                    else:
                        nome = payload_marker
                        tag_chat = self._tag_avatar_da_nome_file(nome)
                    self._avatar_tag_chat_turno = list(tag_chat)
                    self._avatar_marker_ricevuto = True
                    self._avatar_marker_input_caratteri = len(nome)
                    self._avatar_marker_input_parole = len(nome.split())
                    self._avatar_origine_selezione = origine_selezione
                    percorso_avatar = self._percorso_avatar_locale(
                        nome, origine=origine_selezione
                    )
                    self._avatar_tag_riconosciuti = list(tag_chat)
                    self._avatar_selezionato_turno = (
                        percorso_avatar.name if percorso_avatar is not None
                        else "base.jpg"
                    )
                    self._avatar_selezione_marker = self._avatar_selezionato_turno
                    testo = (
                        self._avatar_marker_buffer[:inizio]
                        + self._avatar_marker_buffer[fine + 2:]
                    )
                    self._avatar_marker_buffer = ""
                    self._avatar_marker_deciso = True

                    # Se il fumetto è già nato, aggiorna il suo ritratto.
                    fumetto = self._fumetto_stream
                    avatar_corrente = (
                        getattr(fumetto, "_avatar_widget", None)
                        if fumetto is not None else None
                    )
                    if avatar_corrente is not None:
                        avatar_nuovo = self._avatar_isola(
                            self._avatar_selezionato_turno,
                            tag_chat=self._avatar_tag_chat_turno,
                        )
                        if avatar_nuovo is not None:
                            self._aggiorna_colonna_avatar(
                                getattr(fumetto, "_avatar_colonna", None),
                                avatar_nuovo,
                            )
                            avatar_nuovo.deleteLater()
            else:
                # Conserva la coda necessaria a riconoscere il marcatore
                # anche quando il modello lo divide fra token successivi.
                conserva = max(len(prefisso) for prefisso, _ in prefissi) - 1
                if len(self._avatar_marker_buffer) <= conserva:
                    return
                testo = self._avatar_marker_buffer[:-conserva]
                self._avatar_marker_buffer = self._avatar_marker_buffer[-conserva:]
        if not testo:
            return
        self._token_buffer += testo
        self._chat_animando = True
        if not self._token_flush_pending:
            self._token_flush_pending = True
            self.after(STREAM_BATCH_MS, self._scarica_token_stream)

    def _scarica_token_stream(self) -> None:
        """Applica in un solo passaggio i token arrivati nella finestra."""
        self._token_flush_pending = False
        if self._chiuso or not self._token_buffer:
            return
        testo = self._token_buffer
        self._token_buffer = ""
        f = self._fumetto_stream
        if f is None:
            self._etichetta_vuota.hide()
            f = QLabel()
            f.setObjectName("fumetto_isola")
            f.setWordWrap(True)
            f.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse)
            f.setTextFormat(Qt.TextFormat.PlainText)
            f._testo_pieno = ""
            f._testo_visibile = ""
            f._usa_html = False
            f._segmenti_visibili = []
            riga = QHBoxLayout()
            riga.setContentsMargins(0, 0, 0, 0)
            if self._avatar_marker_deciso:
                avatar = self._avatar_isola(self._avatar_selezionato_turno)
            else:
                # Riserva subito la colonna del volto senza mostrare il
                # fallback base prima che Gemma abbia scelto il ritratto.
                avatar = None
            if avatar is not None or not self._avatar_marker_deciso:
                colonna_avatar = self._colonna_avatar(avatar)
                f._avatar_widget = getattr(colonna_avatar, "_avatar_immagine")
                f._avatar_colonna = colonna_avatar
                f._con_avatar = True
                riga.addWidget(
                    colonna_avatar, alignment=Qt.AlignmentFlag.AlignTop)
            else:
                f._con_avatar = False
            riga.addWidget(f)
            riga.addStretch()
            coda = 2 if self._indicatore is not None else 1
            pos_ins = max(0, self._lay_chat.count() - coda)
            self._lay_chat.insertLayout(pos_ins, riga)
            self._fumetti.append(f)
            self._fumetto_stream = f
        self._stream_testo += testo

        # Interpreta progressivamente il Markdown sul testo accumulato.
        # I delimitatori incompleti restano testo semplice fino alla chiusura:
        # quando arriva il token finale, il segmento passa al tag b/i.
        blocchi = _blocchi_markup(self._stream_testo)
        segmenti = [
            (pezzo, tag) for blocco in blocchi for pezzo, tag in blocco
        ]
        f._testo_pieno = "".join(pezzo for pezzo, _ in segmenti)
        f._testo_visibile = f._testo_pieno or self._stream_testo
        f._segmenti_visibili = segmenti or [(self._stream_testo, None)]
        f._usa_html = any(tag is not None for _, tag in segmenti)
        f.setTextFormat(
            Qt.TextFormat.RichText if f._usa_html
            else Qt.TextFormat.PlainText)
        self._aggiorna_testo_fumetto(f)
        self._dimensiona_fumetto(f)
        self._lay_chat.activate()
        self._scorri_in_fondo()

    def _su_stream_reset(self) -> None:
        """Rimuove un'anteprima se il modello passa a una tool call."""
        self._token_buffer = ""
        self._token_flush_pending = False
        self._avatar_marker_buffer = ""
        self._avatar_marker_deciso = False
        self._avatar_marker_ricevuto = False
        self._avatar_origine_selezione = ""
        self._avatar_marker_input_caratteri = 0
        self._avatar_marker_input_parole = 0
        self._avatar_selezione_marker = ""
        self._avatar_selezionato_turno = "base.jpg"
        self._avatar_tag_chat_turno = []
        f = self._fumetto_stream
        if f is not None:
            # Rimuove anche la riga di layout, così una tool call non
            # lascia contenitori vuoti nella cronologia visibile.
            for indice in range(self._lay_chat.count() - 1, -1, -1):
                elemento = self._lay_chat.itemAt(indice)
                riga = elemento.layout() if elemento is not None else None
                if riga is not None and riga.indexOf(f) >= 0:
                    self._lay_chat.takeAt(indice)
                    riga.removeWidget(f)
                    avatar = getattr(f, "_avatar_widget", None)
                    if avatar is not None:
                        riga.removeWidget(avatar)
                        avatar.setParent(None)
                        avatar.deleteLater()
                    riga.deleteLater()
                    break
            if f in self._fumetti:
                self._fumetti.remove(f)
            f.setParent(None)
            f.deleteLater()
        self._fumetto_stream = None
        self._stream_testo = ""
        self._chat_animando = False

    def _su_chat(self, testo: str) -> None:
        """Finalizza il fumetto progressivo o usa il percorso ordinario."""
        self._togli_indicatore()
        # Il testo finale deve includere anche l'ultimo batch non ancora
        # scaricato dal timer di streaming.
        self._scarica_token_stream()

        # Il marker di Gemma è la prima scelta. Se manca o non trova un
        # candidato specifico, usa il testo effettivo della risposta: il
        # modello può omettere il marker, ma il contenuto resta disponibile.
        fallback_eseguito = False
        percorso_fallback = None
        selezione_marker = self._avatar_selezione_marker or (
            self._avatar_selezionato_turno if self._avatar_marker_ricevuto else ""
        )
        if (
            not self._avatar_marker_ricevuto
            or str(self._avatar_selezionato_turno or "").casefold() == "base.jpg"
        ):
            fallback_eseguito = True
            testo_ritratto = self._stream_testo or str(testo or "")
            testo_ritratto = re.sub(
                r"\[\[ISOLA_AVATAR(?:_TOOL)?:.*?\]\]",
                " ",
                testo_ritratto,
                flags=re.IGNORECASE | re.DOTALL,
            )
            # Il resolver accetta descrizioni su una sola riga: normalizza
            # la risposta completa prima del matching di riserva.
            testo_ritratto = " ".join(testo_ritratto.replace("]]", " ").split())
            percorso_fallback = self._percorso_avatar_locale(
                testo_ritratto, origine="fallback_risposta"
            )
            if (
                percorso_fallback is not None
                and percorso_fallback.stem.casefold() != "base"
            ):
                self._avatar_selezionato_turno = percorso_fallback.name
                # Conserva i termini estratti dalla risposta e riconosciuti
                # nel candidato: non sostituirli con i TAG del filename.
                tag_fallback = list(self._avatar_tag_riconosciuti)
                self._avatar_tag_chat_turno = list(tag_fallback)
                fumetto_corrente = self._fumetto_stream
                avatar_corrente = (
                    getattr(fumetto_corrente, "_avatar_widget", None)
                    if fumetto_corrente is not None else None
                )
                if avatar_corrente is not None:
                    avatar_nuovo = self._avatar_isola(
                        percorso_fallback.name, tag_chat=tag_fallback,
                        tag_fallback=False,
                    )
                    if avatar_nuovo is not None:
                        self._aggiorna_colonna_avatar(
                            getattr(fumetto_corrente, "_avatar_colonna", None),
                            avatar_nuovo,
                        )
                        avatar_nuovo.deleteLater()

        # Se il marker manca o il fallback non trova una variante specifica,
        # completa comunque lo slot vuoto con il ritratto selezionato/base.
        fumetto_corrente = self._fumetto_stream
        avatar_corrente = (
            getattr(fumetto_corrente, "_avatar_widget", None)
            if fumetto_corrente is not None else None
        )
        if avatar_corrente is not None:
            pixmap_corrente = avatar_corrente.pixmap()
            if pixmap_corrente is None or pixmap_corrente.isNull():
                avatar_nuovo = self._avatar_isola(
                    self._avatar_selezionato_turno or "base.jpg")
                if avatar_nuovo is not None:
                    self._aggiorna_colonna_avatar(
                        getattr(fumetto_corrente, "_avatar_colonna", None),
                        avatar_nuovo,
                    )
                    avatar_nuovo.deleteLater()

        motivo_fallback = (
            "marker_assente" if not self._avatar_marker_ricevuto
            else "marker_senza_candidato_specifico"
            if str(selezione_marker or "").casefold() == "base.jpg"
            else "non_richiesto"
        )
        LOGGER.info(
            "Ritratto Isola esito turno: marker_ricevuto=%s "
            "origine_selezione=%s marker_input_caratteri=%d "
            "marker_input_parole=%d selezione_marker=%s "
            "fallback_eseguito=%s motivo_fallback=%s "
            "selezione_fallback=%s selezione_finale=%s",
            self._avatar_marker_ricevuto,
            self._avatar_origine_selezione or "non_disponibile",
            self._avatar_marker_input_caratteri,
            self._avatar_marker_input_parole,
            selezione_marker or "non_disponibile",
            fallback_eseguito,
            motivo_fallback,
            percorso_fallback.name if percorso_fallback is not None else "non_disponibile",
            self._avatar_selezionato_turno or "base.jpg",
        )
        self._avatar_marker_buffer = ""
        self._avatar_marker_deciso = False
        self._avatar_marker_ricevuto = False
        self._avatar_origine_selezione = ""
        self._avatar_marker_input_caratteri = 0
        self._avatar_marker_input_parole = 0
        self._avatar_selezione_marker = ""
        tag_chat_turno = list(getattr(self, "_avatar_tag_chat_turno", []))
        self._avatar_tag_chat_turno = []
        if not (testo or "").strip():
            self._su_stream_reset()
            return
        f = self._fumetto_stream
        if f is not None and self._stream_testo:
            blocchi = _blocchi_markup(testo)
            f._testo_pieno = "".join(
                pezzo for blocco in blocchi for pezzo, _ in blocco
            ) or testo
            f._usa_html = any(
                tag is not None for blocco in blocchi for _, tag in blocco
            )
            f._segmenti_visibili = [
                (pezzo, tag) for blocco in blocchi for pezzo, tag in blocco
            ]
            f._testo_visibile = f._testo_pieno
            f.setTextFormat(
                Qt.TextFormat.RichText if f._usa_html
                else Qt.TextFormat.PlainText)
            if not f._segmenti_visibili:
                f._segmenti_visibili = [(testo, None)]
                f._testo_visibile = testo
            self._aggiorna_testo_fumetto(f)
            self._dimensiona_fumetto(f)
            self._fumetto_stream = None
            self._stream_testo = ""
            self._chat_animando = False
            self._avatar_selezionato_turno = "base.jpg"
            self.after(0, lambda fumetto=f: self._stabilizza_fumetto(fumetto))
            return
        if f is not None:
            self._su_stream_reset()
        avatar_turno = self._avatar_selezionato_turno
        if ANIMA_RISPOSTE:
            self._coda_chat.append((testo, avatar_turno, tag_chat_turno))
            self._avatar_selezionato_turno = "base.jpg"
            if not self._chat_animando:
                self._prossima_risposta()
        else:
            self._aggiungi_fumetto(testo, tu=False, tag_chat=tag_chat_turno)
            self._avatar_selezionato_turno = "base.jpg"

    def _su_stato(self, testo: str) -> None:
        # SEZ-12: i messaggi di servizio vanno nella status bar
        self.barra.setText(str(testo))

    def _su_tool_evento(self, evento: Any) -> None:
        """Mostra l'attività strumenti come nota tecnica, mai come battuta."""
        if not isinstance(evento, dict) or self._chiuso:
            return
        nome = str(evento.get("name") or "strumento")
        stato = str(evento.get("status") or "")
        identificativo = str(evento.get("tool_call_id") or "")
        sequenza = evento.get("sequence", 0)
        chiave = identificativo or f"seq:{sequenza}"
        etichette = {
            "ATTEMPT": "in uso…",
            "INVALID_ARGS": "argomenti non validi",
            "MISSING": "non disponibile",
            "ERROR": "errore",
            "RETURNED": "ha restituito un risultato",
        }
        testo = f"Strumento · {nome} · {etichette.get(stato, stato.lower())}"
        etichetta = self._tool_widget_in_corso.get(chiave)
        if etichetta is None:
            self._etichetta_vuota.hide()
            etichetta = QLabel()
            etichetta.setObjectName("nota_card")
            etichetta.setWordWrap(True)
            etichetta.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse)
            self._lay_chat.insertWidget(
                max(0, self._lay_chat.count() - 1), etichetta)
        etichetta.setText(testo)
        if stato == "ATTEMPT":
            self._tool_widget_in_corso[chiave] = etichetta
        else:
            self._tool_widget_in_corso.pop(chiave, None)
        self._scorri_in_fondo()

    def _imposta_afk(self, abilitato: bool) -> None:
        """Comanda le iniziative autonome, senza toccare i Pensieri."""
        try:
            self.ctrl.imposta_afk_abilitato(bool(abilitato))
        except Exception:  # noqa: BLE001
            self.interruttore_afk.blockSignals(True)
            self.interruttore_afk.setChecked(not abilitato)
            self.interruttore_afk.blockSignals(False)
            return
        self._aggiorna_afk()
        self.barra.setText(
            "AFK attivato: iniziative disponibili tra 30 secondi"
            if abilitato else
            "AFK disattivato: l'attività in corso terminerà")

    def _aggiorna_afk(self) -> None:
        """Allinea pulsante e conto alla rovescia allo stato del Controllore."""
        try:
            stato = self.ctrl.stato_afk()
        except Exception:  # noqa: BLE001
            return
        abilitato = bool(stato.get("abilitato"))
        rimanenti = int(stato.get("secondi_rimanenti") or 0)
        self.interruttore_afk.blockSignals(True)
        if self.interruttore_afk.isChecked() != abilitato:
            self.interruttore_afk.setChecked(abilitato)
        self.interruttore_afk.setText(
            f"AFK ON · {rimanenti}s" if abilitato and rimanenti > 0
            else "AFK ON" if abilitato else "AFK OFF")
        self.interruttore_afk.blockSignals(False)
        self.interruttore_afk.setToolTip(
            "AFK attivo: Isola può avviare iniziative autonome"
            if abilitato and rimanenti == 0 else
            f"AFK attivo: prima iniziativa tra {rimanenti} secondi"
            if abilitato else
            "AFK disattivato: nessuna nuova iniziativa autonoma")
        # Il campo resta attivo per consentire a Emi di preparare un testo;
        # soltanto l'invio viene bloccato finché AFK è ON.
        pulsante = getattr(self, "btn_invia", None)
        if pulsante is not None:
            pulsante.setEnabled(not abilitato)
            pulsante.setToolTip(
                "Chat riservata a Isola durante AFK"
                if abilitato else "Invia il messaggio a Isola")

    def _sincronizza_interruttore_pensieri(self, stato: dict) -> None:
        """Mostra lo stato effettivo, distinto dalla preferenza manuale."""
        giardino = bool(stato.get("giardino_operativo"))
        ricerca_web = bool(stato.get("ricerca_web_operativa"))
        sospensione_automatica = giardino or ricerca_web
        abilitati = bool(stato.get("pensieri_abilitati"))
        pulsante = getattr(self, "interruttore_pensieri", None)
        if pulsante is None:
            return
        pulsante.blockSignals(True)
        pulsante.setChecked(abilitati)
        pulsante.setText("ON" if abilitati else "OFF")
        pulsante.setEnabled(not sospensione_automatica)
        pulsante.blockSignals(False)
        pulsante.setToolTip(
            "Pensieri in standby: Isola sta lavorando nel Giardino"
            if giardino else
            "Pensieri in standby: Isola sta facendo ricerche in Biblioteca"
            if ricerca_web else
            "Pensieri autonomi attivi" if abilitati else
            "Pensieri autonomi sospesi manualmente; chat e iniziative restano attive"
        )

    def _imposta_pensieri(self, abilitati: bool) -> None:
        """Comanda la preferenza manuale dei soli pensieri autonomi."""
        try:
            self.ctrl.imposta_pensieri_abilitati(bool(abilitati))
            stato = self.ctrl.stato()
        except Exception:  # noqa: BLE001
            self.interruttore_pensieri.blockSignals(True)
            self.interruttore_pensieri.setChecked(not abilitati)
            self.interruttore_pensieri.blockSignals(False)
            return
        self._sincronizza_interruttore_pensieri(stato)
        if stato.get("giardino_operativo"):
            self.barra.setText("Pensieri in standby durante il lavoro nel Giardino")
        elif stato.get("ricerca_web_operativa"):
            self.barra.setText("Pensieri in standby durante la ricerca in Biblioteca")
        else:
            self.barra.setText(
                "Pensieri autonomi riattivati" if stato.get("pensieri_abilitati")
                else "Pensieri autonomi sospesi"
            )

    # ------------------------------------------------------------------
    # costruzione
    # ------------------------------------------------------------------
    def _costruisci(self) -> None:
        centrale = QWidget()
        centrale.setObjectName("radice")
        self.setCentralWidget(centrale)
        root = QVBoxLayout(centrale)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # --- SEZ-00 header ---
        testa = QFrame()
        testa.setObjectName("testa")
        lt = QHBoxLayout(testa)
        lt.setContentsMargins(24, 16, 28, 16)
        lt.setSpacing(10)
        self.etichetta_titolo = QLabel("ISOLA")
        self.etichetta_titolo.setObjectName("titolo_app")
        lt.addWidget(self.etichetta_titolo)
        self._gruppo_pagine = QButtonGroup(self)
        self._gruppo_pagine.setExclusive(True)
        self._pulsanti_pagine = {}
        pulsante_motore = QPushButton("Motore Cognitivo")
        pulsante_motore.setObjectName("nav_attivita")
        pulsante_motore.setCheckable(True)
        pulsante_motore.setChecked(True)
        pulsante_motore.setCursor(Qt.CursorShape.PointingHandCursor)
        self._gruppo_pagine.addButton(pulsante_motore, 0)
        self._pulsanti_pagine["motore"] = pulsante_motore
        lt.addWidget(pulsante_motore)
        for indice, nome in enumerate(("Giardino delle Possibilità", "Codice", "Web")): 
            pulsante = QPushButton(nome)
            pulsante.setObjectName("nav_attivita")
            pulsante.setCheckable(True)
            pulsante.setCursor(Qt.CursorShape.PointingHandCursor)
            self._gruppo_pagine.addButton(pulsante, indice + 1)
            self._pulsanti_pagine[nome.lower()] = pulsante
            lt.addWidget(pulsante)
        self._gruppo_pagine.idClicked.connect(
            self._cambia_pagina_principale)
        lt.addStretch()
        self.interruttore_afk = QPushButton("AFK OFF")
        self.interruttore_afk.setObjectName("interruttore_afk")
        self.interruttore_afk.setCheckable(True)
        self.interruttore_afk.setChecked(False)
        self.interruttore_afk.setCursor(Qt.CursorShape.PointingHandCursor)
        self.interruttore_afk.setFixedWidth(112)
        self.interruttore_afk.setToolTip(
            "Attiva le iniziative autonome dopo 30 secondi")
        self.interruttore_afk.setStyleSheet(
            "QPushButton { background: #49363a; color: #e4a6a6; "
            "border: 1px solid #80565b; border-radius: 8px; "
            "padding: 5px 8px; font-weight: bold; }"
            "QPushButton:checked { background: #25483f; color: #a9dfbd; "
            "border-color: #477a62; }")
        self.interruttore_afk.toggled.connect(self._imposta_afk)
        lt.addWidget(self.interruttore_afk)
        self.spia = QLabel("●")
        self.spia.setStyleSheet(f"color: {QT_VERDE}; font-size: 12px;")
        self.etichetta_versione = QLabel("in ascolto")
        self.etichetta_versione.setObjectName("stato_testo")
        lt.addWidget(self.spia)
        lt.addWidget(self.etichetta_versione)
        root.addWidget(testa)

        self.pagine_principali = QStackedWidget()
        self.pagina_chat = QWidget()
        self._layout_pagina_chat = QVBoxLayout(self.pagina_chat)
        self._layout_pagina_chat.setContentsMargins(0, 0, 0, 0)
        self._layout_pagina_chat.setSpacing(0)
        self.pagine_principali.addWidget(self.pagina_chat)
        self.pagina_giardino = self._pagina_giardino()
        self.pagine_principali.addWidget(self.pagina_giardino)
        self.pagine_principali.addWidget(self._pagina_attivita(
            "Codice", "Studio",
            "Spazio dedicato alla lettura e all'autoverifica dei file Python."))
        self.pagine_principali.addWidget(self._pagina_ricerca_web())
        root.addWidget(self.pagine_principali, 1)

        corpo_w = QWidget()
        corpo = QHBoxLayout(corpo_w)
        corpo.setContentsMargins(16, 14, 16, 14)
        corpo.setSpacing(14)
        self._layout_pagina_chat.addWidget(corpo_w, 1)

        # --- colonna SINISTRA (larghezza fissa)
        sx_w = QWidget()
        sx_w.setMinimumWidth(COLONNA_SX_MIN)
        sx_w.setMaximumWidth(COLONNA_SX)
        sinistra = QVBoxLayout(sx_w)
        sinistra.setContentsMargins(0, 0, 0, 0)
        sinistra.setSpacing(12)
        corpo.addWidget(sx_w, 5)

        # SEZ-01/02 stato + modalita' in una card
        stato_w = QWidget()
        g = QGridLayout(stato_w)
        g.setContentsMargins(0, 2, 0, 0)
        g.setHorizontalSpacing(14)
        g.setVerticalSpacing(6)
        e1 = QLabel("Stato")
        e1.setObjectName("etichetta")
        self.etichetta_stato = QLabel("—")
        self.etichetta_stato.setObjectName("valore")
        e2 = QLabel("Modalità")
        e2.setObjectName("etichetta")
        self.etichetta_modalita = QLabel("—")
        self.etichetta_modalita.setObjectName("valore")
        g.addWidget(e1, 0, 0)
        g.addWidget(self.etichetta_stato, 0, 1)
        g.addWidget(e2, 1, 0)

        # --- FASE assi (SEZ-01/02): TONALITA' e CATEGORIA --------------
        # L'ultimo pensiero le porta con se': qui si mostrano. Se non
        # c'e' record, si mostra "—" senza inventare valori.
        self._asse = {}
        for titolo, chiave, riga in (("Tonalità", "emozione", 2),
                                     ("Categoria", "categoria", 4)):
            e = QLabel(titolo)
            e.setObjectName("etichetta")
            g.addWidget(e, riga, 0)

            sotto = QWidget()
            s_lay = QVBoxLayout(sotto)
            s_lay.setContentsMargins(0, 0, 0, 0)
            s_lay.setSpacing(3)
            testa = QHBoxLayout()
            testa.setSpacing(6)
            icona = QLabel("·")
            icona.setFont(QFont("Segoe UI Emoji", 14))
            icona.setObjectName("valore")
            testa.addWidget(icona)
            nome = QLabel("—")
            nome.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            nome.setObjectName("valore")
            testa.addWidget(nome)
            testa.addStretch()
            s_lay.addLayout(testa)
            barra = QFrame()
            barra.setFixedHeight(4)
            barra.setStyleSheet(
                f"background: {QT_BORDO}; border-radius: 2px;")
            barra.setSizePolicy(QSizePolicy.Policy.Expanding,
                                QSizePolicy.Policy.Fixed)
            s_lay.addWidget(barra)
            g.addWidget(sotto, riga, 1)
            self._asse[chiave] = {"icona": icona, "nome": nome,
                                  "barra": barra}
        g.addWidget(self.etichetta_modalita, 1, 1)
        g.setColumnStretch(1, 1)
        sinistra.addWidget(self._sezione("STATO", stato_w))

        # SEZ-03 pensieri
        self.area_pensieri = QTextEdit()
        self.area_pensieri.setObjectName("area")
        self.area_pensieri.setReadOnly(True)
        self.area_pensieri.setPlaceholderText("…")
        self.interruttore_pensieri = QPushButton("ON")
        self.interruttore_pensieri.setObjectName("interruttore_pensieri")
        self.interruttore_pensieri.setCheckable(True)
        self.interruttore_pensieri.setChecked(True)
        self.interruttore_pensieri.setCursor(
            Qt.CursorShape.PointingHandCursor)
        self.interruttore_pensieri.setToolTip(
            "Sospende o riattiva soltanto i pensieri autonomi di Isola")
        self.interruttore_pensieri.setFixedWidth(48)
        self.interruttore_pensieri.setStyleSheet(
            "QPushButton { background: #25483f; color: #a9dfbd; "
            "border: 1px solid #477a62; border-radius: 8px; "
            "padding: 4px 8px; font-weight: bold; }"
            "QPushButton:!checked { background: #49363a; color: #e4a6a6; "
            "border-color: #80565b; }")
        self.interruttore_pensieri.toggled.connect(
            self._imposta_pensieri)
        sinistra.addWidget(self._sezione(
            "PENSIERI DI ISOLA", self.area_pensieri, espandi=True,
            controllo=self.interruttore_pensieri), 1)

        # SEZ-04 provenienza: 10 pillole con pallino
        self._dot: dict[str, Pillola] = {}
        prov = QWidget()
        flow = FlowLayout(prov, 6, 6)
        for chiave in CHIAVI_PROVENIENZA:
            p = Pillola(chiave)
            flow.addWidget(p)
            self._dot[chiave] = p
        sinistra.addWidget(self._sezione("PROVENIENZA", prov))

        # SEZ-05/06 casa
        self._righe_casa = QVBoxLayout()
        self._righe_casa.setContentsMargins(0, 2, 0, 0)
        self._righe_casa.setSpacing(8)
        self._pillole: dict[str, dict] = {"isola": {}, "emi": {}}
        casa = QWidget()
        casa.setLayout(self._righe_casa)
        sinistra.addWidget(self._sezione("POSIZIONE", casa))

        # SEZ-07 azione: spostata nella colonna destra come TAB ("Azione").
        # Le due etichette restano istanziate per piena compatibilita'.
        self.etichetta_azione = QLabel("Nessuna azione fisica in corso.")
        self.etichetta_azione.setObjectName("valore")
        self.etichetta_azione.setWordWrap(True)
        self.etichetta_azione_stato = QLabel("")
        self.etichetta_azione_stato.setObjectName("nota_card")
        self._firma_azione: Any = None

        # --- colonna CENTRALE: chat a fumetti (SEZ-11)
        centro_card = QFrame()
        centro_card.setObjectName("card")
        centro = QVBoxLayout(centro_card)
        centro.setContentsMargins(14, 14, 14, 14)
        centro.setSpacing(12)
        tit = QLabel("CHAT")
        tit.setObjectName("titolo_card")
        centro.addWidget(tit)

        self.area_chat = QScrollArea()
        self.area_chat.setWidgetResizable(True)
        self.area_chat.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        fondo = QWidget()
        fondo.setObjectName("fondo_chat")
        self._lay_chat = QVBoxLayout(fondo)
        self._lay_chat.setContentsMargins(16, 16, 16, 16)
        self._lay_chat.setSpacing(12)
        self._etichetta_vuota = QLabel(
            "Nessun messaggio. Scrivi a Isola qui sotto.")
        self._etichetta_vuota.setObjectName("vuoto")
        self._etichetta_vuota.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._lay_chat.addWidget(self._etichetta_vuota)
        self._lay_chat.addStretch()
        self.area_chat.setWidget(fondo)
        self.area_chat.viewport().installEventFilter(self)
        self.area_chat.verticalScrollBar().rangeChanged.connect(
            self._scorri_in_fondo)
        centro.addWidget(self.area_chat, 1)

        riga_invio = QHBoxLayout()
        riga_invio.setSpacing(12)
        self.campo = QLineEdit()
        self.campo.setObjectName("campo")
        self.campo.setPlaceholderText("Scrivi a Isola…")
        self.campo.setFixedHeight(48)
        self.campo.returnPressed.connect(self._invia)
        self.btn_invia = QPushButton("Invia")
        self.btn_invia.setFixedHeight(48)
        self.btn_invia.setObjectName("invia")
        self.btn_invia.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_invia.clicked.connect(self._invia)
        riga_invio.addWidget(self.campo, 1)
        riga_invio.addWidget(self.btn_invia)
        centro.addLayout(riga_invio)
        centro_card.setMinimumWidth(CHAT_MIN)
        corpo.addWidget(centro_card, 6)

        # --- colonna DESTRA: tab segmentate
        dx_card = QFrame()
        dx_card.setObjectName("card")
        dx_card.setMinimumWidth(COLONNA_DX_MIN)
        dx_card.setMaximumWidth(COLONNA_DX)
        dx = QVBoxLayout(dx_card)
        dx.setContentsMargins(12, 12, 12, 12)
        dx.setSpacing(12)
        segmenti = QFrame()
        segmenti.setObjectName("segmenti")
        ls = QHBoxLayout(segmenti)
        ls.setContentsMargins(3, 3, 3, 3)
        ls.setSpacing(2)
        self.tab = QStackedWidget()
        self._gruppo_tab = QButtonGroup(self)
        self.lista_intuizioni = self._lista()
        self.lista_desideri = self._lista()
        self.lista_dubbi = self._lista()
        self.lista_memoria = self._lista()
        self.lista_azione = self._lista()
        self._rapporto_afk_txt = ""
        self._rapporto_afk_csv = ""
        self.pagina_statistiche = QWidget()
        self.pagina_statistiche.setObjectName("pagina_statistiche")
        layout_statistiche = QVBoxLayout(self.pagina_statistiche)
        layout_statistiche.setContentsMargins(2, 4, 2, 4)
        layout_statistiche.setSpacing(8)
        titolo_statistiche = QLabel("RAPPORTO DELLE ATTIVITÀ AFK")
        titolo_statistiche.setObjectName("titolo_card")
        layout_statistiche.addWidget(titolo_statistiche)
        descrizione_statistiche = QLabel(
            "Confronta le decisioni di Isola, gli esiti verificati dal motore "
            "e i contatori cumulativi. La lettura non modifica gli archivi."
        )
        descrizione_statistiche.setObjectName("nota_card")
        descrizione_statistiche.setWordWrap(True)
        layout_statistiche.addWidget(descrizione_statistiche)
        comandi_statistiche = QHBoxLayout()
        self.btn_genera_rapporto_afk = QPushButton("Genera rapporto AFK")
        self.btn_genera_rapporto_afk.clicked.connect(self._genera_rapporto_afk)
        self.btn_salva_rapporto_afk = QPushButton("Salva TXT")
        self.btn_salva_rapporto_afk.clicked.connect(self._salva_rapporto_afk_txt)
        self.btn_salva_rapporto_afk.setEnabled(False)
        self.btn_salva_rapporto_afk_csv = QPushButton("Salva CSV")
        self.btn_salva_rapporto_afk_csv.clicked.connect(self._salva_rapporto_afk_csv)
        self.btn_salva_rapporto_afk_csv.setEnabled(False)
        comandi_statistiche.addWidget(self.btn_genera_rapporto_afk)
        comandi_statistiche.addWidget(self.btn_salva_rapporto_afk)
        comandi_statistiche.addWidget(self.btn_salva_rapporto_afk_csv)
        layout_statistiche.addLayout(comandi_statistiche)
        self.area_rapporto_afk = QTextBrowser()
        self.area_rapporto_afk.setObjectName("area")
        self.area_rapporto_afk.setPlaceholderText(
            "Premi «Genera rapporto AFK» per leggere gli archivi e creare il confronto."
        )
        layout_statistiche.addWidget(self.area_rapporto_afk, 1)
        for i, (nome, pagina) in enumerate((
                ("Intuizioni", self.lista_intuizioni),
                ("Desideri", self.lista_desideri),
                ("Dubbi", self.lista_dubbi),
                ("Memoria", self.lista_memoria),
                ("Azione", self.lista_azione),
                ("Statistiche", self.pagina_statistiche))):
            b = QPushButton(nome)
            b.setObjectName("segmento")
            b.setCheckable(True)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            self._gruppo_tab.addButton(b, i)
            ls.addWidget(b, 1)
            self.tab.addWidget(pagina)
        self._gruppo_tab.button(0).setChecked(True)
        self._gruppo_tab.idClicked.connect(self._cambia_tab)
        dx.addWidget(segmenti)
        dx.addWidget(self.tab, 1)
        corpo.addWidget(dx_card, 4)

        # --- SEZ-12 status
        barra_f = QFrame()
        barra_f.setObjectName("barra")
        lb = QHBoxLayout(barra_f)
        lb.setContentsMargins(24, 8, 24, 10)
        self.barra = QLabel("pronto")
        self.barra.setObjectName("barra_testo")
        lb.addWidget(self.barra)
        self._layout_pagina_chat.addWidget(barra_f)

        self._costruisci_pillole()
        self._aggiorna_pannelli(forza=True)

    def _pagina_giardino(self) -> QWidget:
        """Pagina documentale del Giardino, senza attività autonome."""
        pagina = QWidget()
        pagina.setObjectName("pagina_giardino")
        root = QVBoxLayout(pagina)
        root.setContentsMargins(20, 16, 20, 18)
        root.setSpacing(14)

        # --- intestazione unica: titolo a sinistra, comandi a destra ---
        top = QHBoxLayout()
        top.setSpacing(8)
        testata = QVBoxLayout()
        testata.setSpacing(2)
        titolo = QLabel("GIARDINO DELLE POSSIBILITÀ")
        titolo.setObjectName("giardino_titolo")
        luogo = QLabel("Studio · ambiente creativo di Isola")
        luogo.setObjectName("giardino_sottotitolo")
        testata.addWidget(titolo)
        testata.addWidget(luogo)
        top.addLayout(testata)
        top.addStretch()
        aggiorna = QPushButton("Aggiorna")
        aggiorna.setToolTip("Rilegge racconti, suggestioni, sensazioni e immagini.")
        aggiorna.clicked.connect(self._aggiorna_giardino)
        self.cancella_racconto_btn = QPushButton("Cancella")
        self.cancella_racconto_btn.setObjectName("pericolo")
        self.cancella_racconto_btn.setToolTip(
            "Elimina definitivamente il racconto selezionato e tutti i suoi file."
        )
        self.cancella_racconto_btn.setEnabled(False)
        self.cancella_racconto_btn.clicked.connect(self._cancella_racconto_giardino)
        nuovo = QPushButton("+  Nuovo racconto")
        nuovo.setObjectName("primario")
        nuovo.clicked.connect(self._crea_racconto_giardino)
        for w in (aggiorna, self.cancella_racconto_btn, nuovo):
            w.setCursor(Qt.CursorShape.PointingHandCursor)
            top.addWidget(w, 0, Qt.AlignmentFlag.AlignVCenter)
        root.addLayout(top)

        colonne = QSplitter(Qt.Orientation.Horizontal)
        colonne.setHandleWidth(10)
        colonne.setChildrenCollapsible(False)

        # --- colonna sinistra: elenco dei racconti ---
        sinistra = QFrame()
        sinistra.setObjectName("card_giardino")
        sinistra.setMinimumWidth(210)
        sl = QVBoxLayout(sinistra)
        sl.setContentsMargins(12, 14, 12, 12)
        sl.setSpacing(8)
        riga_racconti = QHBoxLayout()
        intestazione_racconti = QLabel("RACCONTI")
        intestazione_racconti.setObjectName("titolo_card")
        self.conteggio_racconti_giardino = QLabel("")
        self.conteggio_racconti_giardino.setObjectName("conteggio_racconti")
        self.conteggio_racconti_giardino.setToolTip(
            f"Il Giardino conserva al massimo {LIMITE_RACCONTI_GIARDINO} racconti.")
        riga_racconti.addWidget(intestazione_racconti)
        riga_racconti.addStretch()
        riga_racconti.addWidget(self.conteggio_racconti_giardino)
        sl.addLayout(riga_racconti)
        self.lista_racconti_giardino = QListWidget()
        self.lista_racconti_giardino.setObjectName("lista_racconti")
        self.lista_racconti_giardino.setWordWrap(True)
        self.lista_racconti_giardino.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.lista_racconti_giardino.setVerticalScrollMode(
            QListWidget.ScrollMode.ScrollPerPixel)
        self.lista_racconti_giardino.currentItemChanged.connect(
            self._seleziona_racconto_giardino)
        sl.addWidget(self.lista_racconti_giardino, 1)

        # --- colonna centrale: il racconto selezionato ---
        centro = QFrame()
        centro.setObjectName("card_giardino")
        centro.setMinimumWidth(380)
        cl = QVBoxLayout(centro)
        cl.setContentsMargins(20, 16, 20, 16)
        cl.setSpacing(6)
        self.titolo_racconto_giardino = QLabel("TELA BIANCA")
        self.titolo_racconto_giardino.setObjectName("titolo_racconto")
        self.titolo_racconto_giardino.setWordWrap(True)
        self.fase_racconto_giardino = QLabel("Nessun manoscritto selezionato")
        self.fase_racconto_giardino.setObjectName("meta_racconto")
        self.descrizione_racconto_giardino = QLabel("")
        self.descrizione_racconto_giardino.setWordWrap(True)
        self.descrizione_racconto_giardino.setObjectName("descrizione_racconto")
        cl.addWidget(self.titolo_racconto_giardino)
        cl.addWidget(self.fase_racconto_giardino)
        cl.addWidget(self.descrizione_racconto_giardino)

        gestione_lavoro = QHBoxLayout()
        gestione_lavoro.setContentsMargins(0, 6, 0, 4)
        gestione_lavoro.setSpacing(8)
        self.stato_controlli_racconto = QLabel(
            "Seleziona un racconto per consultarne lo stato."
        )
        self.stato_controlli_racconto.setObjectName("stato_lavoro")
        self.pausa_racconto_btn = QPushButton("Metti in pausa")
        self.pausa_racconto_btn.setObjectName("sobrio")
        self.pausa_racconto_btn.clicked.connect(self._metti_in_pausa_racconto_giardino)
        self.riprendi_racconto_btn = QPushButton("Riprendi lavoro")
        self.riprendi_racconto_btn.setObjectName("sobrio")
        self.riprendi_racconto_btn.clicked.connect(self._riprendi_racconto_giardino)
        gestione_lavoro.addWidget(self.stato_controlli_racconto, 0,
                                  Qt.AlignmentFlag.AlignVCenter)
        gestione_lavoro.addStretch()
        gestione_lavoro.addWidget(self.pausa_racconto_btn)
        gestione_lavoro.addWidget(self.riprendi_racconto_btn)
        cl.addLayout(gestione_lavoro)
        separatore = QFrame()
        separatore.setObjectName("separatore")
        separatore.setFixedHeight(1)
        cl.addWidget(separatore)
        cl.addSpacing(6)

        self.manoscritto_giardino = QTextEdit()
        self.manoscritto_giardino.setObjectName("manoscritto")
        self.manoscritto_giardino.setReadOnly(True)
        self.manoscritto_giardino.setPlaceholderText(
            "Qui apparirà il manoscritto scritto da Isola.")
        cl.addWidget(self.manoscritto_giardino, 1)

        # --- colonna destra: materiali e messaggi ---
        destra = QFrame()
        destra.setObjectName("card_giardino")
        destra.setMinimumWidth(420)
        dl = QVBoxLayout(destra)
        dl.setContentsMargins(12, 8, 12, 12)
        dl.setSpacing(8)
        self.tabs_giardino = QTabWidget()
        self.tabs_giardino.setObjectName("tabs_giardino")
        self.tabs_giardino.setUsesScrollButtons(True)
        self.tabs_giardino.tabBar().setExpanding(False)
        self.tabs_giardino.tabBar().setDrawBase(False)
        self.diario_giardino = QTextEdit()
        self.diario_giardino.setReadOnly(True)
        self.scaletta_giardino = QTextBrowser()
        self.scaletta_giardino.setOpenLinks(False)
        self.scaletta_giardino.anchorClicked.connect(self._apri_blocco_scaletta_giardino)
        self.scaletta_giardino.setPlaceholderText(
            "La scaletta narrativa di Isola apparirà qui quando sarà stata definita."
        )
        self.note_giardino = QTextEdit()
        self.note_giardino.setReadOnly(True)
        self.tabs_giardino.addTab(self.diario_giardino, "Diario")
        self.tabs_giardino.addTab(self.scaletta_giardino, "Scaletta")
        self.tabs_giardino.addTab(self.note_giardino, "Note di Emi")
        self.concludi_confronto_note_btn = QPushButton("Segna confronto come concluso (facoltativo)")
        self.concludi_confronto_note_btn.clicked.connect(self._concludi_confronto_note_giardino)
        self.concludi_confronto_note_btn.setVisible(False)
        dl.addWidget(self.concludi_confronto_note_btn)
        self._costruisci_tab_attivita_isola_giardino()
        self._costruisci_tab_suggestioni_giardino()
        self._costruisci_tab_sensazioni_giardino()
        self._costruisci_tab_immagini_giardino()
        # "Attività di Isola" resta il nome completo nel suggerimento:
        # l'etichetta breve evita le frecce di scorrimento delle schede.
        indice_attivita = self.tabs_giardino.indexOf(self._pagina_attivita_isola_giardino)
        if indice_attivita >= 0:
            self.tabs_giardino.setTabText(indice_attivita, "Attività")
            self.tabs_giardino.setTabToolTip(indice_attivita, "Attività di Isola")
        dl.addWidget(self.tabs_giardino, 1)

        composer = QFrame()
        composer.setObjectName("composer")
        col = QVBoxLayout(composer)
        col.setContentsMargins(12, 10, 10, 10)
        col.setSpacing(6)
        etichetta_nota = QLabel("LASCIA UN MESSAGGIO A ISOLA")
        etichetta_nota.setObjectName("etichetta_sezione")
        col.addWidget(etichetta_nota)
        self.nuova_nota_giardino = QTextEdit()
        self.nuova_nota_giardino.setMinimumHeight(46)
        self.nuova_nota_giardino.setMaximumHeight(72)
        self.nuova_nota_giardino.setPlaceholderText(
            "Un pensiero o un suggerimento per Isola…")
        self.nuova_nota_giardino.setToolTip(
            "Scrivi un pensiero o un suggerimento. Isola lo leggerà quando riprenderà il lavoro.")
        riga_invio = QHBoxLayout()
        riga_invio.setSpacing(10)
        riga_invio.addWidget(self.nuova_nota_giardino, 1)
        salva = QPushButton("Lascia nota")
        salva.setObjectName("primario")
        salva.setCursor(Qt.CursorShape.PointingHandCursor)
        salva.clicked.connect(self._salva_nota_giardino)
        riga_invio.addWidget(salva, 0, Qt.AlignmentFlag.AlignBottom)
        col.addLayout(riga_invio)
        dl.addWidget(composer)

        for w in (sinistra, centro, destra):
            colonne.addWidget(w)
        colonne.setStretchFactor(0, 0)
        colonne.setStretchFactor(1, 5)
        colonne.setStretchFactor(2, 4)
        colonne.setSizes([240, 640, 560])
        root.addWidget(colonne, 1)
        self._aggiorna_giardino()
        return pagina

    def _stile_manoscritto_giardino(self) -> None:
        """Interlinea ampia sul manoscritto, senza toccare il testo né le posizioni."""
        from PySide6.QtGui import QTextBlockFormat
        documento = self.manoscritto_giardino.document()
        documento.setDocumentMargin(4)
        formato = QTextBlockFormat()
        formato.setLineHeight(140, 1)  # 1 = ProportionalHeight
        formato.setBottomMargin(0)
        cursore = QTextCursor(documento)
        cursore.select(QTextCursor.SelectionType.Document)
        cursore.mergeBlockFormat(formato)

    def _costruisci_tab_attivita_isola_giardino(self) -> None:
        """Mostra soltanto operazioni concluse e registrate dal backend."""
        pagina = QWidget()
        pagina.setObjectName("pagina_giardino_interno")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(4, 12, 4, 4)
        layout.setSpacing(10)
        nota = QLabel(
            "Registro delle consultazioni e delle operazioni realmente "
            "completate da Isola. Le intenzioni non vengono mostrate come "
            "lavori già eseguiti."
        )
        nota.setWordWrap(True)
        nota.setObjectName("nota_sottile")

        self.stato_attivita_isola_giardino = QLabel(
            "Nessuna attività del Giardino in corso."
        )
        self.stato_attivita_isola_giardino.setWordWrap(True)
        self.stato_attivita_isola_giardino.setObjectName("titolo_stato_giardino")
        self.dettaglio_stato_attivita_isola_giardino = QLabel(
            "Quando Isola avvierà un'attività di esplorazione del Giardino, "
            "qui vedrai cosa sta facendo. La cronologia sottostante conserva "
            "le consultazioni effettivamente completate."
        )
        self.dettaglio_stato_attivita_isola_giardino.setWordWrap(True)
        self.dettaglio_stato_attivita_isola_giardino.setObjectName("testo_stato_giardino")
        card_stato = QFrame()
        card_stato.setObjectName("card_stato_giardino")
        self._card_stato_attivita_giardino = card_stato
        card_layout = QVBoxLayout(card_stato)
        card_layout.setContentsMargins(14, 11, 12, 12)
        card_layout.setSpacing(5)
        self.stato_attivita_isola_giardino.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        self.dettaglio_stato_attivita_isola_giardino.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        riga_stato = QHBoxLayout()
        riga_stato.setSpacing(8)
        etichetta_ora = QLabel("ORA")
        etichetta_ora.setObjectName("etichetta_sezione")
        riga_stato.addWidget(etichetta_ora, 0, Qt.AlignmentFlag.AlignVCenter)
        riga_stato.addStretch()
        copia_stato = QPushButton("Copia")
        copia_stato.setObjectName("mini")
        copia_stato.setCursor(Qt.CursorShape.PointingHandCursor)
        copia_stato.setToolTip("Copia tutto il testo dello stato e dei dettagli correnti.")
        copia_stato.clicked.connect(
            lambda: self._copia_testo_giardino(
                self.stato_attivita_isola_giardino.text()
                + "\n\n"
                + self.dettaglio_stato_attivita_isola_giardino.text()
            )
        )
        riga_stato.addWidget(copia_stato)
        card_layout.addLayout(riga_stato)
        card_layout.addWidget(self.stato_attivita_isola_giardino)
        card_layout.addWidget(self.dettaglio_stato_attivita_isola_giardino)
        layout.addWidget(card_stato)

        self.lista_attivita_isola_giardino = _prepara_lista_voci_giardino(QListWidget())
        self.lista_attivita_isola_giardino.setWordWrap(True)
        self.lista_attivita_isola_giardino.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.lista_attivita_isola_giardino.setMinimumHeight(110)
        self.lista_attivita_isola_giardino.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.lista_attivita_isola_giardino.setSelectionMode(
            QListWidget.SelectionMode.SingleSelection
        )
        self.dettaglio_attivita_isola_giardino = QTextEdit()
        self.dettaglio_attivita_isola_giardino.setObjectName("dettaglio_giardino")
        self.dettaglio_attivita_isola_giardino.setReadOnly(True)
        self.dettaglio_attivita_isola_giardino.setMinimumHeight(150)
        self.dettaglio_attivita_isola_giardino.setLineWrapMode(
            QTextEdit.LineWrapMode.WidgetWidth
        )
        self.dettaglio_attivita_isola_giardino.setPlaceholderText(
            "Seleziona un'attività per leggerne tutti i dettagli. "
            "Il testo può essere selezionato e copiato."
        )
        self._testo_dettaglio_attivita_giardino = ""
        copia_dettaglio = QPushButton("Copia dettagli")
        copia_dettaglio.setObjectName("mini")
        copia_dettaglio.setCursor(Qt.CursorShape.PointingHandCursor)
        copia_dettaglio.setToolTip("Copia l'intero contenuto dell'attività selezionata.")
        copia_dettaglio.clicked.connect(
            lambda: self._copia_testo_giardino(
                self._testo_dettaglio_attivita_giardino
                if self.dettaglio_attivita_isola_giardino.toPlainText().strip()
                else ""
            )
        )

        def _colonna(titolo: str, widget: QWidget, pulsante=None) -> QWidget:
            contenitore = QWidget()
            colonna = QVBoxLayout(contenitore)
            colonna.setContentsMargins(0, 0, 0, 0)
            colonna.setSpacing(6)
            riga = QHBoxLayout()
            riga.addWidget(self._etichetta_sezione_giardino(titolo))
            riga.addStretch()
            if pulsante is not None:
                riga.addWidget(pulsante)
            colonna.addLayout(riga)
            colonna.addWidget(widget, 1)
            return contenitore

        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.setChildrenCollapsible(False)
        splitter.setHandleWidth(10)
        splitter.addWidget(_colonna("CRONOLOGIA", self.lista_attivita_isola_giardino))
        splitter.addWidget(_colonna("DETTAGLIO", self.dettaglio_attivita_isola_giardino,
                                    copia_dettaglio))
        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 3)
        splitter.setSizes([220, 300])
        layout.addWidget(splitter, 1)
        layout.addWidget(nota)
        self.lista_attivita_isola_giardino.currentItemChanged.connect(
            self._seleziona_attivita_isola_giardino
        )
        self.lista_attivita_isola_giardino.itemClicked.connect(
            self._seleziona_attivita_isola_giardino
        )
        self._pagina_attivita_isola_giardino = pagina
        self.tabs_giardino.addTab(pagina, "Attività di Isola")

    def _evidenzia_stato_attivita_giardino(self) -> None:
        """Striscia ambra solo quando Isola sta davvero facendo qualcosa."""
        card = getattr(self, "_card_stato_attivita_giardino", None)
        if card is None:
            return
        inattivo = (self.stato_attivita_isola_giardino.text().strip()
                    == "Nessuna attività del Giardino in corso.")
        if card.property("inattivo") != inattivo:
            card.setProperty("inattivo", inattivo)
            self.stato_attivita_isola_giardino.setProperty("inattivo", inattivo)
            _ripolisci(card)

    def _copia_testo_giardino(self, testo: str) -> None:
        """Copia negli appunti il testo completo mostrato nel pannello."""
        contenuto = str(testo or "")
        if not contenuto.strip():
            return
        QApplication.clipboard().setText(contenuto)

    def _aggiorna_attivita_isola_giardino(self) -> None:
        lista = getattr(self, "lista_attivita_isola_giardino", None)
        if lista is None:
            return
        self._aggiorna_note_emi_giardino()
        try:
            record = self._archivio_giardino.elenca_attivita_isola(100)
        except (OSError, ValueError, TypeError, ErroreGiardino):
            LOGGER.exception("Registro attività del Giardino non leggibile")
            record = []

        # La card operativa legge soltanto l'episodio AFK già creato dal
        # motore delle azioni. Una frase del Planner, da sola, non basta.
        episodio = getattr(getattr(self.ctrl, "azioni", None), "episode", None)
        episodio_giardino_afk = (
            isinstance(episodio, dict)
            and episodio.get("type") == "AFK"
            and episodio.get("attivita_tipo") == "giardino"
        )
        presenza_giardino = bool(
            getattr(self.ctrl, "giardino_operativo", False)
        )
        attivo = (
            episodio_giardino_afk
            and (
                episodio.get("status") == "IN_CORSO"
                or (
                    episodio.get("status") == "COMPLETATO"
                    and presenza_giardino
                )
            )
        )
        pianificata = getattr(
            getattr(self.ctrl, "azioni", None),
            "attivita_giardino_pianificata", None,
        )
        if (isinstance(pianificata, dict)
                and float(pianificata.get("scade_a") or 0) < time.time()):
            self.ctrl.azioni.attivita_giardino_pianificata = None
            pianificata = None

        if (isinstance(pianificata, dict)
                and pianificata.get("stato") == "IN_PROGRAMMA"):
            self.stato_attivita_isola_giardino.setText(
                "ISOLA HA SCELTO LA PROSSIMA ATTIVITÀ"
            )
            self.dettaglio_stato_attivita_isola_giardino.setText(
                f"In programma: {pianificata.get('attivita') or 'Attività del Giardino'}"
                f"\n\n{pianificata.get('descrizione') or ''}"
            )
        elif (isinstance(pianificata, dict)
              and pianificata.get("stato") == "NON_AVVIATA"):
            self.stato_attivita_isola_giardino.setText(
                "ATTIVITÀ PIANIFICATA, MA NON AVVIATA"
            )
            self.dettaglio_stato_attivita_isola_giardino.setText(
                f"{pianificata.get('attivita') or 'Attività del Giardino'}"
                f"\n\nMotivo: {pianificata.get('motivo') or 'Avvio non riuscito.'}"
            )
        elif (
            isinstance(getattr(self.ctrl, "attivita_giardino", None), dict)
            and self.ctrl.attivita_giardino.get("stato") in {"IN_CORSO", "IN_PAUSA"}
        ):
            attivita = self.ctrl.attivita_giardino
            in_pausa = attivita.get("stato") == "IN_PAUSA"
            self.stato_attivita_isola_giardino.setText(
                "ISOLA HA MESSO IN PAUSA IL LAVORO NARRATIVO"
                if in_pausa else "ISOLA STA LAVORANDO A UN RACCONTO"
            )
            dettagli = [
                f"Operazione: {attivita.get('operazione') or 'Lavoro narrativo'}",
                f"Racconto: {attivita.get('titolo') or 'Nuovo racconto'}",
                f"Fase: {attivita.get('fase') or 'non specificata'}",
                str(attivita.get("descrizione") or "").strip(),
            ]
            self.dettaglio_stato_attivita_isola_giardino.setText("\n\n".join(x for x in dettagli if x))
        elif attivo:
            vista = self.ctrl.azioni.current_view()
            obiettivo = str(episodio.get("goal") or "Attività del Giardino")
            operazione = str(vista.get("display") or obiettivo).strip()
            self.stato_attivita_isola_giardino.setText("ISOLA STA LAVORANDO NEL GIARDINO")
            consultazione = episodio.get("consultazione_giardino") or {}
            stato_consultazione = str(consultazione.get("stato") or "")
            materiale = str(consultazione.get("materiale") or "").replace("_", " ").title()
            titolo_materiale = str(consultazione.get("titolo") or "")
            dettaglio_consultazione = ""
            if stato_consultazione == "SCELTO":
                dettaglio_consultazione = (
                    f"\n\nHa scelto di consultare: {titolo_materiale} ({materiale})."
                )
            elif stato_consultazione == "IN_LETTURA":
                dettaglio_consultazione = (
                    f"\n\nSta consultando: {titolo_materiale} ({materiale})."
                )
            elif stato_consultazione == "COMPLETATA":
                dettaglio_consultazione = (
                    f"\n\nConsultazione completata: {titolo_materiale} ({materiale})."
                )
            elif stato_consultazione == "ATTESA_CONFRONTO_EMI":
                dettaglio_consultazione = (
                    "\n\nIsola attende che Emi affronti il confronto richiesto."
                    f"\nNote in attesa: {consultazione.get('note_in_attesa', 0)}."
                    "\nIl racconto resta in attesa e non viene modificato."
                )
            elif stato_consultazione == "VALUTAZIONE_NOTA_EMI_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\nIsola sta leggendo il contributo di Emi e lo confronta con la direzione del racconto."
                    f"\nNota: {consultazione.get('nota_id', '')}"
                )
            elif stato_consultazione == "VALUTAZIONE_NOTA_EMI_SALVATA":
                dettaglio_consultazione = (
                    "\n\nValutazione della nota di Emi salvata."
                    f"\nDecisione: {consultazione.get('decisione', '')}."
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                    "\nIl manoscritto non è stato modificato."
                )
            elif stato_consultazione == "VALUTAZIONE_NOTA_EMI_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    "\n\nValutazione della nota di Emi non disponibile: "
                    + str(consultazione.get('dettaglio') or "la nota resta in attesa di valutazione.")
                )
            elif stato_consultazione == "RICHIESTA_VALIDAZIONE_FINALE_SALVATA":
                dettaglio_consultazione = (
                    "\n\nIsola ha deciso di sottoporre il racconto alla validazione editoriale finale."
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                    "\nLa verifica deve ancora essere eseguita: il racconto non è COMPLETATO."
                )
            elif stato_consultazione == "VALIDAZIONE_FINALE_RACCONTO_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nIsola sta verificando la versione completa di: {titolo_materiale}."
                    "\nControlla struttura, continuità, coerenza, personaggi, voce e conclusione."
                )
            elif stato_consultazione == "RACCONTO_COMPLETATO":
                dettaglio_consultazione = (
                    "\n\nValidazione finale superata: il racconto è stato completato."
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                )
            elif stato_consultazione == "VALIDAZIONE_FINALE_RICHIEDE_REVISIONE":
                dettaglio_consultazione = (
                    "\n\nLa validazione finale richiede ulteriori interventi."
                    f"\nCriticità: {'; '.join(consultazione.get('criticita') or [])}"
                    "\nIl racconto è tornato in REVISIONE."
                )
            elif stato_consultazione == "VALIDAZIONE_FINALE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    "\n\nValidazione finale non disponibile: "
                    + str(consultazione.get('dettaglio') or "il racconto resta in VALIDAZIONE.")
                )
            elif stato_consultazione == "RILETTURA_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nSta rileggendo integralmente la suggestione: {titolo_materiale}."
                )
            elif stato_consultazione == "VALUTAZIONE_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nSta valutando l'idea, le fonti e il diario: {titolo_materiale}."
                )
            elif stato_consultazione == "VALUTAZIONE_COMPLETATA":
                dettaglio_consultazione = (
                    f"\n\nValutazione di Isola: {consultazione.get('decisione', 'non disponibile')}."
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                    f"\nProssimo passaggio: {consultazione.get('prossimo_passaggio', '')}"
                )
            elif stato_consultazione == "APPLICAZIONE_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nSta registrando la decisione: {consultazione.get('decisione', '')}."
                )
            elif stato_consultazione == "DECISIONE_APPLICATA":
                dettaglio_consultazione = (
                    f"\n\nDecisione applicata: {consultazione.get('decisione', '')}."
                    f"\nStato della suggestione: {consultazione.get('stato_finale', '')}."
                    f"\nIl testo originale è rimasto invariato."
                )
            elif stato_consultazione == "AVVIO_RACCONTO_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\nIsola ha scelto di sviluppare questa idea e sta creando "
                    "un progetto narrativo nella fase INNESCO."
                )
            elif stato_consultazione == "RACCONTO_AVVIATO":
                dettaglio_consultazione = (
                    f"\n\nProgetto narrativo avviato: {consultazione.get('titolo', '')}."
                    f"\nFase attuale: {consultazione.get('fase', 'INNESCO')}."
                    "\nLa suggestione originale è conservata e collegata al progetto."
                    "\nIl manoscritto è ancora vuoto: la scrittura non è iniziata."
                )
            elif stato_consultazione == "IDEAZIONE_RACCONTO_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nSta sviluppando il progetto: {titolo_materiale}. "
                    "Lavora su trama, personaggi, ambientazione e struttura, senza scrivere capitoli."
                )
            elif stato_consultazione == "IDEAZIONE_RACCONTO_PROPOSTA":
                dettaglio_consultazione = (
                    f"\n\nDossier di ideazione pronto per {titolo_materiale}."
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                    f"\nProssimo passaggio: {consultazione.get('prossimo_passaggio', '')}"
                )
            elif stato_consultazione == "IDEAZIONE_RACCONTO_SALVATA":
                dettaglio_consultazione = (
                    f"\n\nDossier di ideazione conservato per {titolo_materiale}."
                    f"\nFase attuale: {consultazione.get('fase', 'BOZZETTO')}."
                    "\nIl manoscritto non è stato modificato."
                )
            elif stato_consultazione == "PRIMO_PASSAGGIO_SCRITTO":
                dettaglio_consultazione = (
                    f"\n\nPrimo passaggio scritto e salvato nel manoscritto di {titolo_materiale}."
                    f"\nFase attuale: {consultazione.get('fase', 'SCRITTURA')}."
                )
                motivazione_scrittura = str(consultazione.get("motivazione") or "").strip()
                if motivazione_scrittura:
                    dettaglio_consultazione += "\nMotivazione: " + motivazione_scrittura
                punto_ripresa = str(consultazione.get("punto_ripresa") or "").strip()
                if punto_ripresa:
                    dettaglio_consultazione += "\nPunto di ripresa: " + punto_ripresa
            elif stato_consultazione == "PRIMO_PASSAGGIO_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nPrimo passaggio non completato: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "IDEAZIONE_RACCONTO_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nIdeazione non completata: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "AVVIO_RACCONTO_NON_RIUSCITO":
                dettaglio_consultazione = (
                    "\n\nLa decisione di sviluppare è stata registrata, ma il progetto "
                    f"non è stato creato: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "RIELABORAZIONE_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nSta rielaborando l'aspetto individuato, preservando il nucleo dell'idea."
                )
            elif stato_consultazione == "RIELABORAZIONE_COMPLETATA":
                dettaglio_consultazione = (
                    f"\n\nNuova stesura pronta."
                    f"\nIntervento: {consultazione.get('motivazione_rielaborazione', '')}"
                    f"\nNucleo mantenuto: {consultazione.get('nucleo_mantenuto', '')}"
                )
            elif stato_consultazione == "SALVATAGGIO_RIELABORAZIONE_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nSta conservando la versione precedente e salvando la nuova stesura."
                )
            elif stato_consultazione == "RIELABORAZIONE_SALVATA":
                dettaglio_consultazione = (
                    f"\n\nRielaborazione salvata. Versione precedente: {consultazione.get('versione_precedente', '')}."
                    f"\nStato: {consultazione.get('stato_finale', '')}."
                    f"\nIntervento: {consultazione.get('motivazione_rielaborazione', '')}"
                )
            elif stato_consultazione == "RIELABORAZIONE_NON_VALIDATA":
                dettaglio_consultazione = (
                    f"\n\nRielaborazione non salvata: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "AUTOVALUTAZIONE_IN_CORSO":
                dettaglio_consultazione = "\n\nIsola sta confrontando la nuova stesura con la versione precedente."
            elif stato_consultazione == "AUTOVALUTAZIONE_COMPLETATA":
                decisione_auto = str(consultazione.get("decisione") or "")
                dettaglio_consultazione = (
                    "\n\nIsola ha convalidato la rielaborazione."
                    if decisione_auto == "valida"
                    else "\n\nIsola ha ripristinato la versione precedente."
                )
                motivazione_auto = str(consultazione.get("motivazione") or "").strip()
                if motivazione_auto:
                    dettaglio_consultazione += "\n" + motivazione_auto
                criticita_auto = str(consultazione.get("criticita_residue") or "").strip()
                if criticita_auto:
                    dettaglio_consultazione += "\nAspetti ancora aperti: " + criticita_auto
            elif stato_consultazione == "AUTOVALUTAZIONE_NON_DISPONIBILE":
                dettaglio_consultazione = "\n\n" + str(
                    consultazione.get("dettaglio")
                    or "Il confronto non è stato completato; le versioni restano conservate."
                )
            elif stato_consultazione == "AUTORILETTURA_RACCONTO_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\nIsola sta rileggendo criticamente il manoscritto appena salvato."
                )
            elif stato_consultazione == "AUTORILETTURA_RACCONTO_COMPLETATA":
                decisione_rilettura = str(consultazione.get("decisione") or "")
                dettaglio_consultazione = (
                    "\n\nEsito della rilettura: "
                    + ("passaggio convalidato, il racconto resta aperto."
                       if decisione_rilettura == "valida"
                       else "revisione richiesta, nessuna modifica automatica.")
                )
                riusciti = consultazione.get("punti_riusciti") or []
                criticita = consultazione.get("criticita") or []
                if riusciti:
                    dettaglio_consultazione += "\nPunti riusciti:\n- " + "\n- ".join(riusciti)
                if criticita:
                    dettaglio_consultazione += "\nCriticità:\n- " + "\n- ".join(criticita)
                motivazione_rilettura = str(consultazione.get("motivazione") or "").strip()
                if motivazione_rilettura:
                    dettaglio_consultazione += "\nValutazione: " + motivazione_rilettura
                intervento = str(consultazione.get("intervento_proposto") or "").strip()
                if intervento:
                    dettaglio_consultazione += "\nProssimo intervento: " + intervento
            elif stato_consultazione == "AUTORILETTURA_RACCONTO_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    "\n\nRilettura non completata: "
                    + str(consultazione.get("dettaglio") or "il manoscritto salvato resta invariato.")
                )
            elif stato_consultazione == "PAUSA_AUTORIALE_ATTIVA":
                dettaglio_consultazione = (
                    "\n\nIsola ha scelto di mantenere il racconto in pausa."
                    "\nIl punto di ripresa è conservato e non viene avviata altra scrittura."
                )
            elif stato_consultazione == "ATTESA_CONTRIBUTO_EMI":
                dettaglio_consultazione = (
                    "\n\nIsola ha chiesto un contributo a Emi e attende una sua nota prima di riprendere."
                    "\nIl manoscritto resta invariato."
                )
            elif stato_consultazione == "RIFLESSIONE_AUTORIALE_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\nIsola sta riflettendo sul lavoro appena scritto e sta scegliendo come proseguire."
                )
            elif stato_consultazione == "RIFLESSIONE_AUTORIALE_SALVATA":
                azione_autoriale = str(consultazione.get("prossima_azione") or "")
                etichette_azione = {
                    "continua_scrittura": "continuare la scrittura",
                    "approfondisci": "approfondire un elemento narrativo",
                    "mantieni_in_pausa": "mantenere il progetto in pausa",
                    "chiedi_contributo_emi": "chiedere un contributo a Emi",
                    "revisione": "affrontare una revisione",
                }
                dettaglio_consultazione = (
                    "\n\nRiflessione autoriale conservata nel diario."
                    "\nProssimo intervento scelto: "
                    + etichette_azione.get(azione_autoriale, azione_autoriale or "da definire")
                    + ".\nPunto di ripresa: "
                    + str(consultazione.get("punto_ripresa") or "")
                    + "\nRiflessione: "
                    + str(consultazione.get("riflessione") or "")
                    + "\nMotivazione: "
                    + str(consultazione.get("motivazione") or "")
                    + "\nIl manoscritto non è stato modificato."
                )
            elif stato_consultazione == "RIFLESSIONE_AUTORIALE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    "\n\nRiflessione non completata: "
                    + str(consultazione.get("dettaglio") or "manoscritto e rilettura restano conservati.")
                )
            elif stato_consultazione == "RILETTURA_COMPARATIVA_RACCONTO_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\nIsola sta confrontando la nuova stesura con la versione precedente "
                    "e con la critica originaria."
                )
            elif stato_consultazione == "RILETTURA_COMPARATIVA_RACCONTO_COMPLETATA":
                dettaglio_consultazione = (
                    "\n\nConfronto completato: la revisione ha risolto le criticità individuate."
                    "\nLa validazione finale resta un passaggio distinto."
                    + "\nVersione precedente: " + str(consultazione.get("versione_precedente") or "")
                    + "\nMotivazione: " + str(consultazione.get("motivazione") or "")
                    + "\nMiglioramenti: " + str(consultazione.get("miglioramenti") or "")
                )
                residue = str(consultazione.get("criticita_residue") or "").strip()
                if residue:
                    dettaglio_consultazione += "\nCriticità residue: " + residue
            elif stato_consultazione == "RILETTURA_COMPARATIVA_RACCONTO_NON_SODDISFACENTE":
                dettaglio_consultazione = (
                    "\n\nConfronto completato: la revisione non ha ancora risolto tutte le criticità."
                    "\nIsola non avvia un'altra riscrittura automatica."
                    + "\nMotivazione: " + str(consultazione.get("motivazione") or "")
                    + "\nMiglioramenti: " + str(consultazione.get("miglioramenti") or "")
                    + "\nCriticità residue: " + str(consultazione.get("criticita_residue") or "")
                )
            elif stato_consultazione == "RILETTURA_COMPARATIVA_RACCONTO_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    "\n\nRilettura comparativa non completata: "
                    + str(consultazione.get("dettaglio") or "il confronto resta in attesa.")
                )
            elif stato_consultazione == "REVISIONE_MANOSCRITTO_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\n" + str(consultazione.get("operazione") or
                    "Isola sta rileggendo la critica pendente e preparando una revisione del manoscritto.")
                )
            elif stato_consultazione == "REVISIONE_MANOSCRITTO_PROPOSTA":
                dettaglio_consultazione = (
                    "\n\n" + str(consultazione.get("operazione") or
                    "La proposta di revisione è pronta, ma non è ancora stata salvata.")
                    + "\nMotivazione: " + str(consultazione.get("motivazione_revisione") or "")
                )
                preservati = consultazione.get("elementi_preservati") or []
                if preservati:
                    dettaglio_consultazione += "\nElementi preservati:\n- " + "\n- ".join(preservati)
            elif stato_consultazione == "SALVATAGGIO_REVISIONE_MANOSCRITTO_IN_CORSO":
                dettaglio_consultazione = (
                    "\n\nIsola sta conservando la versione precedente e applicando la revisione."
                )
            elif stato_consultazione == "REVISIONE_MANOSCRITTO_SALVATA":
                dettaglio_consultazione = (
                    "\n\nRevisione autoriale salvata. Versione precedente conservata: "
                    + str(consultazione.get("versione_precedente") or "")
                    + ". Il manoscritto resta in REVISIONE e attende la rilettura comparativa."
                    + "\nMotivazione: " + str(consultazione.get("motivazione_revisione") or "")
                )
                preservati = consultazione.get("elementi_preservati") or []
                if preservati:
                    dettaglio_consultazione += "\nElementi preservati:\n- " + "\n- ".join(preservati)
            elif stato_consultazione == "REVISIONE_MANOSCRITTO_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    "\n\nRevisione non completata: "
                    + str(consultazione.get("dettaglio") or "il manoscritto originale resta invariato.")
                )
            elif stato_consultazione == "SCRITTURA_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nIsola sta rileggendo il manoscritto e preparando un nuovo passaggio. Fase: {consultazione.get('fase', '')}."
                )
            elif stato_consultazione == "SCRITTURA_PROPOSTA":
                dettaglio_consultazione = (
                    f"\n\nNuovo passaggio elaborato.\nSezione in sviluppo: {consultazione.get('sezione_in_sviluppo', 'non indicata')}"
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                    f"\nPunto di ripresa: {consultazione.get('punto_ripresa', '')}"
                )
            elif stato_consultazione == "SALVATAGGIO_SCRITTURA_IN_CORSO":
                dettaglio_consultazione = "\n\nIsola sta conservando la versione precedente e salvando il nuovo passaggio."
            elif stato_consultazione == "SCRITTURA_SALVATA":
                dettaglio_consultazione = (
                    f"\n\nPassaggio aggiunto al manoscritto. Versione precedente: {consultazione.get('versione_precedente', '')}."
                    f"\nFase: {consultazione.get('fase', '')}.\nSezione in sviluppo: {consultazione.get('sezione_in_sviluppo', 'non indicata')}"
                    f"\nMotivazione: {consultazione.get('motivazione', '')}"
                    f"\nPunto di ripresa: {consultazione.get('punto_ripresa', '')}"
                )
            elif stato_consultazione == "SCRITTURA_NON_PRONTA":
                dettaglio_consultazione = f"\n\nScrittura non avviata: {consultazione.get('dettaglio', '')}"
            elif stato_consultazione == "SCRITTURA_NON_VALIDATA":
                dettaglio_consultazione = f"\n\nPassaggio non salvato: {consultazione.get('dettaglio', '')}"
            elif stato_consultazione == "RIELABORAZIONE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nRielaborazione non disponibile: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "OSSERVAZIONE_IMMAGINE_IN_CORSO":
                dettaglio_consultazione = (
                    f"\n\nIsola sta osservando l'immagine «{titolo_materiale}»: Gemma descrive i pixel e Isola prepara la propria impressione."
                )
            elif stato_consultazione == "IMMAGINE_ANNOTATA":
                dettaglio_consultazione = (
                    f"\n\nOsservazione visiva e impressione personale conservate nella scheda: {consultazione.get('titolo', '')}."
                )
            elif stato_consultazione == "OSSERVAZIONE_IMMAGINE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nOsservazione dell'immagine non completata: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "ANNOTAZIONE_SENSAZIONE_IN_CORSO":
                dettaglio_consultazione = "\n\nIsola sta preparando un appunto personale per il Registro delle Sensazioni."
            elif stato_consultazione == "SENSAZIONE_ANNOTATA":
                dettaglio_consultazione = (
                    f"\n\nAppunto personale conservato nel Registro delle Sensazioni: {consultazione.get('titolo', '')}. "
                    "Non è stata avviata una suggestione o un racconto."
                )
            elif stato_consultazione == "ANNOTAZIONE_SENSAZIONE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nAppunto non salvato: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "CREAZIONE_SUGGESTIONE_IN_CORSO":
                dettaglio_consultazione = "\n\nIsola sta raccogliendo il proprio dossier per formulare una nuova suggestione."
            elif stato_consultazione == "SUGGESTIONE_CREATA":
                dettaglio_consultazione = (
                    f"\n\nNuova suggestione salvata nel Giardino: {consultazione.get('titolo', '')}."
                    " Il racconto non è stato avviato."
                )
            elif stato_consultazione == "CREAZIONE_SUGGESTIONE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nNuova suggestione non creata: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "VALUTAZIONE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nLa valutazione non è disponibile: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "CONSULTAZIONE_NON_DISPONIBILE":
                dettaglio_consultazione = (
                    f"\n\nConsultazione non disponibile: {consultazione.get('dettaglio', '')}"
                )
            elif stato_consultazione == "ERRORE_OPERAZIONE":
                dettaglio_consultazione = (
                    f"\n\nOperazione non completata: {consultazione.get('dettaglio', '')}"
                )
            self.dettaglio_stato_attivita_isola_giardino.setText(
                f"{obiettivo}\n\nOperazione corrente: {operazione}"
                f"{dettaglio_consultazione}"
            )
        else:
            self.stato_attivita_isola_giardino.setText(
                "Nessuna attività del Giardino in corso."
            )
            self.dettaglio_stato_attivita_isola_giardino.setText(
                "Le operazioni concluse restano consultabili nella cronologia."
            )

        self._evidenzia_stato_attivita_giardino()

        # Il timer aggiorna lo stato operativo, ma la cronologia va ricostruita
        # soltanto quando il registro cambia. Svuotarla a ogni tick (prima ogni
        # 150 ms) annullava click, selezione e posizione della rotella del mouse.
        firma_record = repr(record)
        if firma_record == self._firma_attivita_isola_giardino:
            return

        def chiave_voce(voce):
            return (
                str(voce.get("timestamp") or ""),
                str(voce.get("operazione") or ""),
                str(voce.get("materiale") or ""),
                str(voce.get("id_materiale") or ""),
                str(voce.get("titolo") or ""),
            )

        corrente = lista.currentItem()
        chiave_selezionata = (
            chiave_voce(corrente.data(Qt.ItemDataRole.UserRole) or {})
            if corrente is not None else None
        )
        posizione_scroll = lista.verticalScrollBar().value()
        lista.blockSignals(True)
        lista.clear()
        riga_selezionata = -1
        for indice, voce in enumerate(record):
            timestamp = _data_leggibile(voce.get("timestamp"))
            operazione = str(voce.get("operazione") or "").replace("_", " ").capitalize()
            titolo = str(voce.get("titolo") or voce.get("id_materiale") or "Materiale")
            item = _voce_lista_giardino(
                f"{operazione} · {titolo}", timestamp,
                _colore_voce_giardino(voce.get("materiale")))
            item.setToolTip(f"{operazione} · {titolo}")
            item.setData(Qt.ItemDataRole.UserRole, voce)
            lista.addItem(item)
            if chiave_selezionata is not None and chiave_voce(voce) == chiave_selezionata:
                riga_selezionata = indice
        lista.blockSignals(False)
        self._firma_attivita_isola_giardino = firma_record
        if riga_selezionata >= 0:
            lista.setCurrentRow(riga_selezionata)
        elif lista.count():
            lista.setCurrentRow(0)
        else:
            self.dettaglio_attivita_isola_giardino.clear()
        lista.verticalScrollBar().setValue(posizione_scroll)

    def _seleziona_attivita_isola_giardino(self, corrente, precedente=None) -> None:
        if corrente is None:
            self.dettaglio_attivita_isola_giardino.clear()
            self._testo_dettaglio_attivita_giardino = ""
            return
        voce = corrente.data(Qt.ItemDataRole.UserRole) or {}
        campi = [
            ("Operazione", str(voce.get('operazione', '')).replace('_', ' ').capitalize()),
            ("Materiale", str(voce.get('materiale', '')).capitalize()),
            ("Titolo", str(voce.get('titolo', '') or '')),
            ("Quando", _data_leggibile(voce.get('timestamp')) if voce.get('timestamp') else ''),
            ("Esito", str(voce.get('esito', '') or '')),
            ("Dettagli", str(voce.get('dettagli', '') or '')),
        ]
        campi = [(k, v) for k, v in campi if str(v).strip()]
        self._testo_dettaglio_attivita_giardino = "\n\n".join(f"{k}: {v}" for k, v in campi)
        righe = "".join(
            '<tr>'
            f'<td width="92" valign="top" style="color:{QT_MUTED}; font-size:11px; '
            f'font-weight:700; padding:5px 10px 5px 0;">{_esc_giardino(k).upper()}</td>'
            f'<td valign="top" style="color:{QT_TESTO}; font-size:13px; line-height:140%; '
            f'padding:4px 0;">{_esc_giardino(v).replace(chr(10), "<br>")}</td></tr>'
            for k, v in campi
        )
        materiale = str(voce.get("materiale") or "")
        titolo = str(voce.get("titolo") or "Attività")
        self.dettaglio_attivita_isola_giardino.setHtml(
            '<html><body style="margin:0; padding:12px 14px; '
            f'font-family:{_FONT_HTML_UI};">'
            + _html_riga_giardino(
                f'<span style="color:{QT_TESTO}; font-size:14px; font-weight:700;">'
                f'{_esc_giardino(titolo)}</span>',
                _html_pillola_giardino(materiale.capitalize() or "—",
                                       _colore_voce_giardino(materiale), QT_PANEL)
                if materiale else "",
            )
            + '<table width="100%" cellspacing="0" cellpadding="0" '
            f'style="margin-top:10px;">{righe}</table></body></html>'
        )

    def _costruisci_tab_suggestioni_giardino(self) -> None:
        """Esplorazione in sola lettura delle idee custodite nel Giardino."""
        pagina = QWidget()
        pagina.setObjectName("pagina_giardino_interno")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(4, 12, 4, 4)
        layout.setSpacing(10)
        barra = QHBoxLayout()
        barra.setSpacing(6)
        barra.addWidget(self._etichetta_sezione_giardino("MOSTRA"))
        barra.addSpacing(4)
        self._filtro_suggestioni_giardino = "TUTTE"
        self.gruppo_filtri_suggestioni_giardino = QButtonGroup(self)
        self.gruppo_filtri_suggestioni_giardino.setExclusive(True)
        self.pulsanti_filtri_suggestioni_giardino = {}
        for etichetta, valore in (
            ("Tutte", "TUTTE"),
            ("In coltivazione", "ATTIVE"),
            ("In disparte", "IN_DISPARTE"),
            ("Concluse", "CONCLUSA"),
        ):
            pulsante = QPushButton(etichetta)
            pulsante.setCheckable(True)
            pulsante.setCursor(Qt.CursorShape.PointingHandCursor)
            pulsante.setObjectName("filtro_giardino")
            self.gruppo_filtri_suggestioni_giardino.addButton(pulsante)
            self.pulsanti_filtri_suggestioni_giardino[valore] = pulsante
            barra.addWidget(pulsante)
            pulsante.clicked.connect(
                lambda checked=False, filtro=valore:
                    self._seleziona_filtro_suggestioni_giardino(filtro)
            )
        self.pulsanti_filtri_suggestioni_giardino["TUTTE"].setChecked(True)
        barra.addStretch()
        layout.addLayout(barra)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        self.lista_suggestioni_giardino = _prepara_lista_voci_giardino(QListWidget())
        self.lista_suggestioni_giardino.setMinimumWidth(150)
        self.lista_suggestioni_giardino.setWordWrap(True)
        self.lista_suggestioni_giardino.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.lista_suggestioni_giardino.currentItemChanged.connect(
            self._seleziona_suggestione_giardino)
        self.dettaglio_suggestione_giardino = QTextEdit()
        self.dettaglio_suggestione_giardino.setObjectName("dettaglio_giardino")
        self.dettaglio_suggestione_giardino.setReadOnly(True)
        self.dettaglio_suggestione_giardino.setPlaceholderText(
            "Le suggestioni conservate da Isola appariranno qui.")
        splitter.addWidget(self.lista_suggestioni_giardino)
        splitter.addWidget(self.dettaglio_suggestione_giardino)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 2)
        splitter.setChildrenCollapsible(False)
        splitter.setHandleWidth(10)
        splitter.setSizes([170, 340])
        layout.addWidget(splitter, 1)
        self.tabs_giardino.addTab(pagina, "Suggestioni")

    def _seleziona_filtro_suggestioni_giardino(self, filtro: str) -> None:
        """Aggiorna il filtro attivo senza alterare le suggestioni archiviate."""
        if filtro not in {"TUTTE", "ATTIVE", "IN_DISPARTE", "CONCLUSA"}:
            return
        self._filtro_suggestioni_giardino = filtro
        self._aggiorna_suggestioni_giardino()

    def _aggiorna_suggestioni_giardino(self) -> None:
        lista = getattr(self, "lista_suggestioni_giardino", None)
        if lista is None:
            return
        selezionato = (
            lista.currentItem().data(Qt.ItemDataRole.UserRole)
            if lista.currentItem() else None
        )
        try:
            record = self._archivio_giardino.elenca_suggestioni(includi_archivio=True)
            filtro = self._filtro_suggestioni_giardino
            if filtro == "IN_DISPARTE":
                record = [voce for voce in record
                          if str(voce.get("stato") or "").upper() == "IN_DISPARTE"]
            elif filtro == "CONCLUSA":
                record = [voce for voce in record
                          if str(voce.get("stato") or "").upper() == "CONCLUSA"]
            elif filtro == "ATTIVE":
                record = [voce for voce in record
                          if str(voce.get("stato") or "").upper()
                          not in {"IN_DISPARTE", "CONCLUSA"}]
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Suggestioni", f"Lettura non riuscita: {errore}")
            return
        lista.blockSignals(True)
        lista.clear()
        for voce in record:
            sid = str(voce.get("id") or "")
            if not sid:
                continue
            titolo = str(voce.get("titolo") or "Suggestione")
            etichetta_stato, colore_stato = _stato_suggestione_giardino(voce.get("stato"))
            item = _voce_lista_giardino(titolo, etichetta_stato, colore_stato)
            item.setToolTip(titolo)
            item.setData(Qt.ItemDataRole.UserRole, sid)
            lista.addItem(item)
            if sid == selezionato:
                lista.setCurrentItem(item)
        lista.blockSignals(False)
        if lista.currentItem() is None and lista.count():
            lista.setCurrentRow(0)
        elif lista.currentItem() is None:
            self.dettaglio_suggestione_giardino.clear()
            self.dettaglio_suggestione_giardino.setPlaceholderText(
                "Il Giardino è ancora vuoto. Le idee appariranno qui quando Isola sceglierà di conservarle.")
            self.dettaglio_suggestione_giardino.setHtml(_html_pagina_giardino(
                "Suggestioni", "", _html_vuoto_giardino(
                    "Nessuna suggestione",
                    self.dettaglio_suggestione_giardino.placeholderText())))
        else:
            self._seleziona_suggestione_giardino(lista.currentItem())

    def _seleziona_suggestione_giardino(self, corrente, precedente=None) -> None:
        if corrente is None:
            return
        sid = corrente.data(Qt.ItemDataRole.UserRole)
        try:
            voce = self._archivio_giardino.leggi_suggestione(sid)
            meta = voce["metadati"]
            etichetta, colore = _stato_suggestione_giardino(meta.get("stato"))
            contenuto = str(voce.get("contenuto") or "")
            titolo = str(meta.get("titolo") or corrente.text() or "Suggestione")
            righe = contenuto.strip().splitlines()
            if righe and righe[0].lstrip().startswith("# "):
                titolo = righe[0].lstrip()[2:].strip() or titolo
                contenuto = "\n".join(righe[1:])
            date = _html_data_giardino(meta.get("creato_il"))
            if (_data_leggibile(meta.get("aggiornato_il"))
                    not in ("—", _data_leggibile(meta.get("creato_il")))):
                date += "&nbsp;·&nbsp;" + _html_data_giardino(
                    meta.get("aggiornato_il"), "agg. ")
            corpo = [
                f'<p style="margin:0 0 14px 0;">{_html_pillola_giardino(etichetta, colore, QT_PANEL)}'
                f'&nbsp;&nbsp;{date}</p>',
                _html_paragrafi_giardino(contenuto, colore=QT_TESTO, dimensione=14,
                                         serif=True, vuoto="Nessun testo."),
            ]
            fonti = meta.get("fonti") or []
            if fonti:
                corpo.append(_html_sezione_giardino("Fonti"))
                corpo.append("".join(
                    f'<p style="color:#c3ccd6; font-size:12px; margin:0 0 4px 0;">'
                    f'•&nbsp; {_esc_giardino(x)}</p>' for x in fonti))
            collegate = voce.get("suggestioni_collegate") or []
            if collegate:
                corpo.append(_html_sezione_giardino("Idee collegate"))
                for altra in collegate:
                    e_altra, c_altra = _stato_suggestione_giardino(altra.get("stato"))
                    nota = str(altra.get("nota_collegamento") or "").strip()
                    corpo.append(_html_scheda_giardino(
                        _html_riga_giardino(
                            f'<span style="color:{QT_TESTO}; font-size:12px; font-weight:700;">'
                            f'{_esc_giardino(altra.get("titolo", "Suggestione"))}</span>',
                            _html_pillola_giardino(e_altra, c_altra),
                        )
                        + (f'<p style="color:{QT_MUTED}; font-size:11px; margin:4px 0 0 0;">'
                           f'{_esc_giardino(nota)}</p>' if nota else ""),
                        accento=c_altra, margine=6,
                    ))
            elif voce.get("collegamenti"):
                corpo.append(
                    f'<p style="color:{QT_MUTED}; font-size:11px; font-style:italic; '
                    'margin:10px 0 0 0;">Sono presenti collegamenti non risolvibili.</p>')
            evoluzione = str(voce.get("evoluzione") or "").strip()
            if evoluzione:
                _, schede, totale = _html_cronologia_giardino(evoluzione, QT_ACCENTO)
                corpo.append(_html_sezione_giardino(
                    f"Evoluzione · {totale} tapp{'a' if totale == 1 else 'e'}" if totale
                    else "Evoluzione"))
                corpo.append(schede or _html_paragrafi_giardino(evoluzione))
            self.dettaglio_suggestione_giardino.setHtml(
                _html_pagina_giardino(titolo, "", "".join(corpo), serif=True))
        except (OSError, ValueError, TypeError, KeyError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Suggestioni", f"Voce non leggibile: {errore}")

    def _costruisci_tab_sensazioni_giardino(self) -> None:
        """Registro consultabile, non editor: il materiale è custodito da Isola."""
        pagina = QWidget()
        pagina.setObjectName("pagina_giardino_interno")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(4, 12, 4, 4)
        layout.setSpacing(10)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        self.ricerca_sensazioni_giardino = QLineEdit()
        self.ricerca_sensazioni_giardino.setPlaceholderText(
            "Cerca nel Registro per tema, parola o atmosfera…")
        self.ricerca_sensazioni_giardino.textChanged.connect(
            self._aggiorna_sensazioni_giardino)
        layout.addWidget(self.ricerca_sensazioni_giardino)
        self.lista_sensazioni_giardino = _prepara_lista_voci_giardino(QListWidget())
        self.lista_sensazioni_giardino.setMinimumWidth(150)
        self.lista_sensazioni_giardino.setWordWrap(True)
        self.lista_sensazioni_giardino.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.lista_sensazioni_giardino.currentItemChanged.connect(
            self._seleziona_sensazione_giardino)
        self.dettaglio_sensazione_giardino = QTextEdit()
        self.dettaglio_sensazione_giardino.setObjectName("dettaglio_giardino")
        self.dettaglio_sensazione_giardino.setReadOnly(True)
        self.dettaglio_sensazione_giardino.setPlaceholderText(
            "Le sensazioni che Isola sceglie di conservare appariranno qui.")
        splitter.addWidget(self.lista_sensazioni_giardino)
        splitter.addWidget(self.dettaglio_sensazione_giardino)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 2)
        splitter.setChildrenCollapsible(False)
        splitter.setHandleWidth(10)
        splitter.setSizes([170, 340])
        layout.addWidget(splitter, 1)
        self.tabs_giardino.addTab(pagina, "Sensazioni")

    def _aggiorna_sensazioni_giardino(self) -> None:
        lista = getattr(self, "lista_sensazioni_giardino", None)
        if lista is None:
            return
        selezionato = (lista.currentItem().data(Qt.ItemDataRole.UserRole)
                       if lista.currentItem() else None)
        lista.blockSignals(True)
        lista.clear()
        try:
            query = self.ricerca_sensazioni_giardino.text().strip()
            record = (
                self._archivio_giardino.cerca_sensazioni(query, limite=50)
                if query else self._archivio_giardino.elenca_sensazioni()
            )
        except (OSError, ValueError, TypeError) as errore:
            lista.blockSignals(False)
            QMessageBox.warning(self, "Registro delle Sensazioni",
                                f"Lettura non riuscita: {errore}")
            return
        for voce in record:
            sid = str(voce.get("id") or "")
            if not sid:
                continue
            titolo = str(voce.get("titolo") or "Sensazione")
            categoria = str(voce.get("categoria") or "")
            sottotitolo = categoria.capitalize() if categoria else "Senza categoria"
            if query:
                sottotitolo += f" · pertinenza {voce.get('punteggio', 0)}"
            item = _voce_lista_giardino(titolo, sottotitolo, "#b59cf0")
            item.setToolTip(titolo)
            item.setData(Qt.ItemDataRole.UserRole, sid)
            lista.addItem(item)
            if sid == selezionato:
                lista.setCurrentItem(item)
        lista.blockSignals(False)
        if lista.currentItem() is None and lista.count():
            lista.setCurrentRow(0)
        elif lista.currentItem() is None:
            self.dettaglio_sensazione_giardino.clear()
            self.dettaglio_sensazione_giardino.setPlaceholderText(
                ("Nessuna sensazione corrisponde alla ricerca." if self.ricerca_sensazioni_giardino.text().strip()
                 else "Il Registro è ancora vuoto. Isola potrà conservarvi materiali quando lo riterrà."))
            self.dettaglio_sensazione_giardino.setHtml(_html_pagina_giardino(
                "Registro delle Sensazioni", "", _html_vuoto_giardino(
                    "Nessuna sensazione",
                    self.dettaglio_sensazione_giardino.placeholderText())))

    def _seleziona_sensazione_giardino(self, corrente, precedente=None) -> None:
        if corrente is None:
            return
        sid = corrente.data(Qt.ItemDataRole.UserRole)
        try:
            voce = self._archivio_giardino.leggi_sensazione(sid)
            meta = voce["metadati"]
            categoria = str(meta.get("categoria") or "senza categoria")
            testo = str(voce.get("contenuto") or "")
            titolo = str(meta.get("titolo") or "Sensazione")
            righe = testo.strip().splitlines()
            if righe and righe[0].lstrip().startswith("# "):
                titolo = righe[0].lstrip()[2:].strip() or titolo
                testo = "\n".join(righe[1:])
            date = _html_data_giardino(meta.get("creato_il"))
            if (_data_leggibile(meta.get("aggiornato_il"))
                    not in ("—", _data_leggibile(meta.get("creato_il")))):
                date += "&nbsp;·&nbsp;" + _html_data_giardino(
                    meta.get("aggiornato_il"), "agg. ")
            corpo = [
                f'<p style="margin:0 0 14px 0;">'
                f'{_html_pillola_giardino(categoria, "#b59cf0", QT_PANEL)}&nbsp;&nbsp;{date}</p>',
                _html_paragrafi_giardino(testo, colore=QT_TESTO, dimensione=14,
                                         serif=True, vuoto="Nessun testo."),
            ]
            for titolo_sezione, chiave in (("Fonti", "fonti"), ("Collegamenti", "collegamenti")):
                valori = meta.get(chiave) or []
                if valori:
                    corpo.append(_html_sezione_giardino(titolo_sezione))
                    corpo.append("".join(
                        f'<p style="color:#c3ccd6; font-size:12px; margin:0 0 4px 0;">'
                        f'•&nbsp; {_esc_giardino(x)}</p>' for x in valori))
            self.dettaglio_sensazione_giardino.setHtml(
                _html_pagina_giardino(titolo, "", "".join(corpo), serif=True))
        except (OSError, ValueError, TypeError, KeyError) as errore:
            QMessageBox.warning(self, "Registro delle Sensazioni",
                                f"Voce non leggibile: {errore}")

    def _aggiorna_giardino(self) -> None:
        lista = getattr(self, "lista_racconti_giardino", None)
        if lista is None:
            return
        selezionato = self._racconto_corrente
        try:
            racconti = self._archivio_giardino.elenca_racconti(includi_archivio=True)
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Giardino", f"Elenco non leggibile: {errore}")
            return
        lista.blockSignals(True)
        lista.clear()
        for dati in racconti:
            rid = str(dati.get("id") or "")
            if not rid:
                continue
            item = QListWidgetItem(str(dati.get("titolo") or "Senza titolo"))
            item.setToolTip(str(dati.get("titolo") or "Senza titolo"))
            item.setData(Qt.ItemDataRole.UserRole, rid)
            lista.addItem(item)
            if rid == selezionato:
                lista.setCurrentItem(item)
        lista.blockSignals(False)
        conteggio = getattr(self, "conteggio_racconti_giardino", None)
        if conteggio is not None:
            conteggio.setText(f"{lista.count()}/{LIMITE_RACCONTI_GIARDINO}")
        if lista.currentItem() is None and lista.count():
            lista.setCurrentRow(0)
        elif lista.currentItem() is None:
            self._mostra_racconto_giardino(None)
        self._aggiorna_sensazioni_giardino()
        self._aggiorna_suggestioni_giardino()
        self._aggiorna_immagini_giardino()
        self._aggiorna_attivita_isola_giardino()

    def _costruisci_tab_immagini_giardino(self) -> None:
        """Raccolta e consultazione delle immagini conservate nel Giardino."""
        pagina = QWidget()
        pagina.setObjectName("pagina_giardino_interno")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(4, 12, 4, 4)
        layout.setSpacing(10)
        barra = QHBoxLayout()
        barra.setSpacing(8)
        importa = QPushButton("+ Importa immagine")
        importa.setObjectName("primario")
        importa.setCursor(Qt.CursorShape.PointingHandCursor)
        importa.clicked.connect(self._importa_immagine_giardino)
        aggiorna = QPushButton("Aggiorna")
        aggiorna.setObjectName("mini")
        aggiorna.setCursor(Qt.CursorShape.PointingHandCursor)
        aggiorna.clicked.connect(self._aggiorna_immagini_giardino)
        self.conteggio_immagini_giardino = QLabel("")
        self.conteggio_immagini_giardino.setObjectName("conteggio_racconti")
        barra.addWidget(importa)
        barra.addWidget(aggiorna)
        barra.addStretch()
        barra.addWidget(self.conteggio_immagini_giardino)
        layout.addLayout(barra)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setChildrenCollapsible(False)
        splitter.setHandleWidth(10)
        self.lista_immagini_giardino = _prepara_lista_voci_giardino(QListWidget())
        self.lista_immagini_giardino.setWordWrap(True)
        self.lista_immagini_giardino.setMinimumWidth(140)
        self.lista_immagini_giardino.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.lista_immagini_giardino.currentItemChanged.connect(
            self._seleziona_immagine_giardino
        )
        dettaglio = QWidget()
        dettaglio_layout = QVBoxLayout(dettaglio)
        self.anteprima_immagine_giardino = QLabel(
            "Seleziona un'immagine conservata nel Giardino."
        )
        self.anteprima_immagine_giardino.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.anteprima_immagine_giardino.setMinimumSize(220, 200)
        self.anteprima_immagine_giardino.setObjectName("area_immagine_giardino")
        self.titolo_immagine_giardino = QLineEdit()
        self.titolo_immagine_giardino.setObjectName("titolo_immagine")
        self.titolo_immagine_giardino.setPlaceholderText("Titolo dell'immagine")
        self.osservazione_immagine_giardino = QTextEdit()
        self.osservazione_immagine_giardino.setObjectName("lettura_immagine")
        self.osservazione_immagine_giardino.setReadOnly(True)
        self.osservazione_immagine_giardino.setPlaceholderText("L'osservazione oggettiva dei pixel prodotta da Gemma apparirà qui.")
        self.osservazione_immagine_giardino.setMinimumHeight(96)
        self.osservazione_immagine_giardino.setMaximumHeight(150)
        self.impressione_immagine_giardino = QTextEdit()
        self.impressione_immagine_giardino.setObjectName("impressione_immagine")
        self.impressione_immagine_giardino.setReadOnly(True)
        self.impressione_immagine_giardino.setPlaceholderText("L'impressione personale di Isola apparirà qui.")
        self.impressione_immagine_giardino.setMinimumHeight(80)
        self.impressione_immagine_giardino.setMaximumHeight(130)
        self.descrizione_immagine_giardino = QTextEdit()
        self.descrizione_immagine_giardino.setPlaceholderText("Note aggiuntive di Emi")
        self.descrizione_immagine_giardino.setMinimumHeight(60)
        self.descrizione_immagine_giardino.setMaximumHeight(100)
        self.fonti_immagine_giardino = QLineEdit()
        self.fonti_immagine_giardino.setPlaceholderText("Fonti, separate da punto e virgola")
        self.collegamenti_immagine_giardino = QLineEdit()
        self.collegamenti_immagine_giardino.setPlaceholderText(
            "Collegamenti a racconti, suggestioni o sensazioni, separati da punto e virgola"
        )
        azioni = QHBoxLayout()
        azioni.setSpacing(8)
        salva = QPushButton("Salva scheda")
        salva.setObjectName("primario")
        salva.setCursor(Qt.CursorShape.PointingHandCursor)
        salva.clicked.connect(self._salva_metadati_immagine_giardino)
        archivia = QPushButton("Archivia")
        archivia.setObjectName("pericolo")
        archivia.setCursor(Qt.CursorShape.PointingHandCursor)
        archivia.clicked.connect(self._archivia_immagine_giardino)
        azioni.addStretch()
        azioni.addWidget(archivia)
        azioni.addWidget(salva)
        dettaglio_layout.addWidget(self.anteprima_immagine_giardino)
        dettaglio_layout.addSpacing(4)
        dettaglio_layout.addWidget(self.titolo_immagine_giardino)
        for etichetta, widget in (
            ("OSSERVAZIONE VISIVA · GEMMA", self.osservazione_immagine_giardino),
            ("IMPRESSIONE PERSONALE · ISOLA", self.impressione_immagine_giardino),
            ("NOTE DI EMI", self.descrizione_immagine_giardino),
            ("FONTI", self.fonti_immagine_giardino),
            ("COLLEGAMENTI", self.collegamenti_immagine_giardino),
        ):
            dettaglio_layout.addSpacing(6)
            dettaglio_layout.addWidget(self._etichetta_sezione_giardino(etichetta))
            dettaglio_layout.addWidget(widget)
        dettaglio_layout.addSpacing(6)
        dettaglio_layout.addLayout(azioni)
        dettaglio_layout.addStretch()
        dettaglio_layout.setContentsMargins(4, 0, 10, 6)
        dettaglio_layout.setSpacing(5)
        scorrimento_dettaglio = QScrollArea()
        scorrimento_dettaglio.setWidgetResizable(True)
        scorrimento_dettaglio.setFrameShape(QFrame.Shape.NoFrame)
        scorrimento_dettaglio.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        dettaglio.setObjectName("pagina_giardino_interno")
        scorrimento_dettaglio.setWidget(dettaglio)
        splitter.addWidget(self.lista_immagini_giardino)
        splitter.addWidget(scorrimento_dettaglio)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 3)
        splitter.setSizes([160, 380])

        # Stato vuoto: un invito unico al posto di lista e modulo deserti.
        vuoto = QFrame()
        vuoto.setObjectName("vuoto_giardino")
        vl = QVBoxLayout(vuoto)
        vl.setContentsMargins(24, 24, 24, 24)
        vl.setSpacing(8)
        vl.addStretch()
        titolo_vuoto = QLabel("NESSUNA IMMAGINE NEL GIARDINO")
        titolo_vuoto.setObjectName("titolo_vuoto")
        titolo_vuoto.setAlignment(Qt.AlignmentFlag.AlignCenter)
        testo_vuoto = QLabel(
            "Le immagini importate appariranno qui, con l'osservazione visiva "
            "di Gemma e l'impressione personale di Isola."
        )
        testo_vuoto.setObjectName("testo_vuoto")
        testo_vuoto.setWordWrap(True)
        testo_vuoto.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vl.addWidget(titolo_vuoto)
        vl.addWidget(testo_vuoto)
        vl.addStretch()
        self._pila_immagini_giardino = QStackedWidget()
        self._pila_immagini_giardino.addWidget(splitter)
        self._pila_immagini_giardino.addWidget(vuoto)
        layout.addWidget(self._pila_immagini_giardino, 1)
        self.tabs_giardino.addTab(pagina, "Immagini")

    @staticmethod
    def _etichetta_sezione_giardino(testo: str) -> QLabel:
        etichetta = QLabel(testo)
        etichetta.setObjectName("etichetta_sezione")
        return etichetta

    def _aggiorna_immagini_giardino(self) -> None:
        lista = getattr(self, "lista_immagini_giardino", None)
        if lista is None:
            return
        selezionato = (
            lista.currentItem().data(Qt.ItemDataRole.UserRole)
            if lista.currentItem() else None
        )
        try:
            record = self._archivio_giardino.elenca_immagini(includi_archivio=True)
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Immagini", f"Lettura non riuscita: {errore}")
            return
        lista.blockSignals(True)
        lista.clear()
        for voce in record:
            iid = str(voce.get("id") or "")
            if not iid:
                continue
            titolo = str(voce.get("titolo") or "Immagine")
            archiviata = bool(voce.get("archiviata"))
            data = _data_leggibile(voce.get("creato_il"))
            item = _voce_lista_giardino(
                titolo,
                "Archiviata" if archiviata else ("" if data == "—" else data),
                QT_PUNTO_OFF if archiviata else "#7cd4a0",
            )
            item.setToolTip(titolo)
            item.setData(Qt.ItemDataRole.UserRole, iid)
            lista.addItem(item)
            if iid == selezionato:
                lista.setCurrentItem(item)
        lista.blockSignals(False)
        pila = getattr(self, "_pila_immagini_giardino", None)
        if pila is not None:
            pila.setCurrentIndex(0 if lista.count() else 1)
        conteggio = getattr(self, "conteggio_immagini_giardino", None)
        if conteggio is not None:
            conteggio.setText(
                f"{lista.count()} immagin{'e' if lista.count() == 1 else 'i'}"
                if lista.count() else "")
        if lista.currentItem() is None and lista.count():
            lista.setCurrentRow(0)
        elif lista.currentItem() is None:
            self.anteprima_immagine_giardino.setPixmap(QPixmap())
            self.anteprima_immagine_giardino.setText(
                "Il Giardino non contiene ancora immagini."
            )
            self.descrizione_immagine_giardino.clear()
            self.osservazione_immagine_giardino.clear()
            self.impressione_immagine_giardino.clear()
        else:
            self._seleziona_immagine_giardino(lista.currentItem())

    def _seleziona_immagine_giardino(self, corrente, precedente=None) -> None:
        if corrente is None:
            return
        identificativo = corrente.data(Qt.ItemDataRole.UserRole)
        try:
            record = self._archivio_giardino.leggi_immagine(identificativo)
            meta = record["metadati"]
            pixmap = QPixmap(record["percorso"])
            if pixmap.isNull():
                self.anteprima_immagine_giardino.setPixmap(QPixmap())
                self.anteprima_immagine_giardino.setText(
                    "Anteprima non disponibile per questo formato o file."
                )
            else:
                dimensione = self.anteprima_immagine_giardino.size()
                self.anteprima_immagine_giardino.setText("")
                self.anteprima_immagine_giardino.setPixmap(
                    pixmap.scaled(
                        dimensione,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
            descrizione = str(meta.get("descrizione") or "").strip()
            originale = str(meta.get("nome_originale") or "")
            self.titolo_immagine_giardino.setText(str(meta.get("titolo") or ""))
            self.osservazione_immagine_giardino.setPlainText(
                str(meta.get("osservazione") or "").strip()
            )
            self.impressione_immagine_giardino.setPlainText(
                str(meta.get("impressione") or "").strip()
            )
            self.descrizione_immagine_giardino.setPlainText(descrizione)
            self.fonti_immagine_giardino.setText(
                "; ".join(str(x) for x in meta.get("fonti", []) if str(x).strip())
            )
            self.collegamenti_immagine_giardino.setText(
                "; ".join(str(x) for x in meta.get("collegamenti", []) if str(x).strip())
            )
            self._immagine_giardino_archiviata = bool(meta.get("stato") == "ARCHIVIATA")
            self._immagine_giardino_id = str(identificativo)
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Immagini", f"Lettura non riuscita: {errore}")

    def _salva_metadati_immagine_giardino(self) -> None:
        identificativo = getattr(self, "_immagine_giardino_id", "")
        if not identificativo:
            return
        try:
            separa = lambda testo: [
                parte.strip() for parte in str(testo or "").split(";") if parte.strip()
            ]
            self._archivio_giardino.aggiorna_immagine(
                identificativo,
                titolo=self.titolo_immagine_giardino.text(),
                descrizione=self.descrizione_immagine_giardino.toPlainText(),
                fonti=separa(self.fonti_immagine_giardino.text()),
                collegamenti=separa(self.collegamenti_immagine_giardino.text()),
            )
            self._aggiorna_immagini_giardino()
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Immagini", f"Salvataggio non riuscito: {errore}")

    def _archivia_immagine_giardino(self) -> None:
        identificativo = getattr(self, "_immagine_giardino_id", "")
        if not identificativo or getattr(self, "_immagine_giardino_archiviata", False):
            return
        risposta = QMessageBox.question(
            self, "Archivia immagine",
            "Spostare questa immagine nell'archivio del Giardino? Il file originale sarà conservato.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if risposta != QMessageBox.StandardButton.Yes:
            return
        try:
            self._archivio_giardino.archivia_immagine(identificativo)
            self._aggiorna_immagini_giardino()
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Immagini", f"Archiviazione non riuscita: {errore}")

    def _importa_immagine_giardino(self) -> None:
        percorso, _ = QFileDialog.getOpenFileName(
            self,
            "Aggiungi un'immagine al Giardino",
            "",
            "Immagini (*.jpg *.jpeg *.png *.webp *.gif *.bmp *.tif *.tiff)",
        )
        if not percorso:
            return
        try:
            self._archivio_giardino.importa_immagine(percorso)
            self._aggiorna_immagini_giardino()
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Immagini", f"Importazione non riuscita: {errore}")

    def _aggiorna_controlli_lavoro_racconto(self, meta: Optional[dict] = None) -> None:
        """Allinea stato e pulsanti alle sole fasi persistite nell'archivio."""
        if meta is None:
            self.stato_controlli_racconto.setText(
                "Seleziona un racconto per consultarne lo stato."
            )
            self.pausa_racconto_btn.setEnabled(False)
            self.riprendi_racconto_btn.setEnabled(False)
            return
        fase = str(meta.get("fase") or meta.get("stato") or "").strip().upper()
        if fase == "PAUSA":
            precedente = str(meta.get("fase_precedente") or "IDEAZIONE").strip()
            punto = str(meta.get("punto_ripresa") or "").strip()
            stato = f"IN PAUSA · riprenderà da {precedente}"
            if punto:
                stato += f" · Punto: {punto}"
            self.stato_controlli_racconto.setText(stato)
        else:
            self.stato_controlli_racconto.setText(
                f"STATO DEL LAVORO · {fase or 'NON DEFINITO'}"
            )
        self.pausa_racconto_btn.setEnabled(
            bool(fase) and fase not in {"PAUSA", "COMPLETATO"}
        )
        self.riprendi_racconto_btn.setEnabled(fase == "PAUSA")

    def _html_diario_giardino(self, testo: str) -> str:
        """Presenta il diario originale in schede cronologiche, senza riscriverlo."""
        import html as _html

        originale = str(testo or "")
        righe = originale.splitlines()
        titolo = "Diario di bordo"
        if righe and righe[0].lstrip().startswith("# "):
            titolo = righe.pop(0).lstrip()[2:].strip() or titolo
            originale = "\n".join(righe).lstrip("\n")

        parti = re.split(r"(?m)^##\s+(.+?)\s*$", originale)
        voci = []
        if len(parti) > 1:
            if parti[0].strip():
                voci.append(("Appunti iniziali", parti[0].strip()))
            for indice in range(1, len(parti), 2):
                intestazione = parti[indice].strip()
                corpo = parti[indice + 1] if indice + 1 < len(parti) else ""
                voci.append((intestazione, corpo.strip()))
        elif originale.strip():
            voci.append(("Annotazioni", originale.strip()))

        def _chiave_cronologica(voce: tuple[str, str]) -> tuple[int, float]:
            intestazione = str(voce[0] or "").strip()
            corrispondenza = re.match(
                r"^(\d{4}-\d{2}-\d{2}T[^·]+?)\s*·", intestazione
            )
            if not corrispondenza:
                return (0, 0.0)
            try:
                istante = _datetime.datetime.fromisoformat(
                    corrispondenza.group(1).strip()
                ).timestamp()
            except (TypeError, ValueError, OverflowError, OSError):
                return (0, 0.0)
            return (1, istante)

        # Le voci datate precedono quelle senza timestamp; tra le datate
        # l'ordine è decrescente. L'archivio Markdown resta invariato.
        voci.sort(key=_chiave_cronologica, reverse=True)

        def _corpo_html(corpo: str) -> str:
            blocchi = re.split(r"\n\s*\n", corpo)
            resi = []
            for blocco in blocchi:
                if not blocco.strip():
                    continue
                sicuro = _html.escape(blocco.strip())
                sicuro = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", sicuro, flags=re.DOTALL)
                sicuro = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", sicuro)
                resi.append(
                    '<div style="margin:0 0 12px 0; white-space:pre-wrap;">'
                    + sicuro + "</div>"
                )
            return "".join(resi) or '<span style="color:#8792a0;">Nessun testo in questa annotazione.</span>'

        schede = []
        for intestazione, corpo in voci:
            data = ""
            categoria = intestazione
            corrispondenza = re.match(
                r"^(\d{4}-\d{2}-\d{2}T[^·]+?)\s*·\s*(.*)$",
                intestazione,
            )
            if corrispondenza:
                data = _html.escape(_data_leggibile(corrispondenza.group(1).strip()))
                categoria = corrispondenza.group(2).strip() or "Annotazione"
            categoria = _html.escape(categoria)
            data_html = (
                f'<span style="color:{QT_MUTED}; font-size:11px;">{data}</span>'
                if data else ""
            )
            schede.append(
                '<table width="100%" cellspacing="0" cellpadding="0" '
                'style="background:#202a34; border:1px solid #34414d; border-radius:9px; '
                'margin:0 0 13px 0;"><tr><td style="padding:13px 15px;">'
                f'<div style="color:{QT_ACCENTO}; font-size:12px; font-weight:700; '
                f'letter-spacing:1px; margin-bottom:7px;">{categoria}</div>'
                f'{data_html}'
                '<div style="color:#e9eef3; font-size:13px; line-height:1.55; '
                'margin-top:9px;">'
                + _corpo_html(corpo)
                + "</div></td></tr></table>"
            )

        contenuto = "".join(schede)
        if not contenuto:
            contenuto = (
                '<div style="color:#8792a0; padding:24px; text-align:center;">'
                'Il diario è ancora vuoto. Le annotazioni di Isola appariranno qui.'
                '</div>'
            )
        return (
            '<html><head><meta charset="utf-8"></head>'
            '<body style="background:#161b21; color:#e9eef3; '
            'font-family:Segoe UI, Noto Sans, sans-serif; margin:0; padding:14px;">'
            f'<div style="color:{QT_ACCENTO}; font-size:17px; font-weight:700; '
            f'margin:2px 2px 15px 2px;">{_html.escape(titolo)}</div>'
            + contenuto
            + "</body></html>"
        )

    def _html_scaletta_giardino(self, metadati: dict) -> str:
        """Mostra la scaletta e collegamenti verificati ai passaggi del manoscritto."""
        import html as _html

        manoscritto = str(getattr(self, "_manoscritto_giardino_testo", "") or "")
        impronta_attesa = str(metadati.get("blocchi_sezione_impronta_manoscritto") or "")
        impronta_corrente = hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
        grezzi = metadati.get("blocchi_sezione_manoscritto")
        blocchi_validi = []
        if (
            metadati.get("blocchi_sezione_invalidati") is not True
            and impronta_attesa == impronta_corrente
            and isinstance(grezzi, list)
        ):
            for voce in grezzi:
                if not isinstance(voce, dict):
                    continue
                inizio, fine = voce.get("inizio"), voce.get("fine")
                testo_blocco = (
                    manoscritto[inizio:fine]
                    if type(inizio) is int and type(fine) is int
                    and 0 <= inizio < fine <= len(manoscritto) else ""
                )
                impronta_blocco = str(voce.get("impronta") or "")
                if (
                    testo_blocco
                    and impronta_blocco
                    and hashlib.sha256(testo_blocco.encode("utf-8")).hexdigest() == impronta_blocco
                    and str(voce.get("id") or "").strip()
                ):
                    blocchi_validi.append(dict(voce))
        self._blocchi_scaletta_giardino = blocchi_validi
        if not blocchi_validi:
            if metadati.get("blocchi_sezione_invalidati") is True:
                testo_avviso = (
                    "I collegamenti precedenti sono stati invalidati perché il manoscritto "
                    "è stato modificato o revisionato integralmente. I nuovi collegamenti "
                    "verranno creati con i prossimi passaggi salvati."
                )
            else:
                testo_avviso = (
                    "I collegamenti si creano per i passaggi salvati da questa versione in poi. "
                    "Le parti già presenti nel manoscritto restano consultabili, ma non vengono "
                    "associate a una posizione se non esiste un riferimento verificabile."
                )
        else:
            testo_avviso = "Seleziona «Apri nel manoscritto» per raggiungere un passaggio salvato."
        avviso_collegamenti = (
            f'<p style="color:{QT_MUTED}; font-size:11px; line-height:140%; '
            f'margin:12px 2px 0 2px;">ⓘ&nbsp; {_esc_giardino(testo_avviso)}</p>'
        )

        scaletta = metadati.get("scaletta_narrativa")
        totale = completate = 0
        barra = ""
        if not isinstance(scaletta, list) or not scaletta:
            contenuto = _html_vuoto_giardino(
                "Scaletta non ancora definita",
                "Isola non ha ancora definito una scaletta persistente per questo racconto. "
                "Potrà ricavarla dal dossier di ideazione e dal manoscritto quando riprenderà "
                "la scrittura. La struttura resta una sua scelta autoriale.",
            )
        else:
            colori = {
                "DA_SCRIVERE": ("Da scrivere", "#9aa8b8"),
                "BOZZA": ("Bozza", "#e0a84e"),
                "RIVISTA": ("Rivista", "#83b9e8"),
                "COMPLETATA": ("Completata", "#7cd4a0"),
            }
            schede = []
            voci = [x for x in scaletta if isinstance(x, dict)]
            for indice, voce in enumerate(voci, 1):
                stato = str(voce.get("stato") or "DA_SCRIVERE").upper()
                etichetta, colore = colori.get(stato, (stato.replace("_", " "), QT_MUTED))
                if stato == "COMPLETATA":
                    completate += 1
                voce_id = str(voce.get("id") or "")
                titolo = _esc_giardino(str(voce.get("titolo") or f"Parte {indice}"))
                sintesi = str(voce.get("sintesi") or "").strip()
                sintesi_html = (
                    _html_paragrafi_giardino(sintesi, dimensione=12)
                    if sintesi else
                    f'<p style="color:{QT_MUTED}; font-size:11px; font-style:italic; '
                    'margin:0;">Non ancora sviluppata.</p>'
                )
                collegamenti = []
                for indice_blocco, blocco in enumerate(blocchi_validi):
                    if str(blocco.get("id") or "") != voce_id:
                        continue
                    progressivo = str(blocco.get("progressivo") or indice_blocco + 1)
                    collegamenti.append(
                        f'<a href="sezione:{indice_blocco}" style="color:{QT_ACCENTO}; '
                        'text-decoration:none; font-size:11px; font-weight:600;">'
                        f'↗ Apri nel manoscritto · passaggio {_esc_giardino(progressivo)}</a>'
                    )
                if collegamenti:
                    link_html = ('<p style="margin:2px 0 0 0;">'
                                 + "&nbsp;&nbsp;&nbsp;".join(collegamenti) + "</p>")
                elif stato != "DA_SCRIVERE":
                    link_html = (
                        f'<p style="color:{QT_MUTED}; font-size:10px; font-style:italic; '
                        'margin:2px 0 0 0;">Posizione non ancora collegata o riferimenti '
                        'invalidati da una revisione integrale.</p>'
                    )
                else:
                    link_html = ""
                intestazione = _html_riga_giardino(
                    f'<span style="color:{QT_MUTED}; font-family:{_FONT_HTML_MONO}; '
                    f'font-size:11px;">{indice:02d}</span>&nbsp;&nbsp;'
                    f'<span style="color:{QT_TESTO}; font-size:13px; font-weight:700;">{titolo}</span>',
                    _html_pillola_giardino(etichetta, colore),
                )
                schede.append(_html_scheda_giardino(
                    intestazione + '<p style="margin:0; font-size:5px;">&nbsp;</p>'
                    + sintesi_html + link_html,
                    accento=colore,
                ))
            totale = len(voci)
            contenuto = "".join(schede) or (
                f'<p style="color:{QT_MUTED};">La scaletta non contiene ancora parti leggibili.</p>'
            )
            if totale:
                quota = int(round(100 * completate / totale))
                celle = ""
                if quota > 0:
                    celle += f'<td width="{quota}%" bgcolor="#7cd4a0"></td>'
                if quota < 100:
                    celle += f'<td bgcolor="{QT_BORDO}"></td>'
                barra = (
                    '<table width="100%" height="4" cellspacing="0" cellpadding="0" '
                    f'style="margin:0 0 14px 0;"><tr>{celle}</tr></table>'
                )
        aggiornamento = _data_leggibile(metadati.get("scaletta_aggiornata_il"))
        riepilogo = (
            f"{completate} di {totale} parti completate"
            if totale else "In attesa della prima scaletta"
        )
        if aggiornamento != "—":
            riepilogo += f" · Aggiornata: {aggiornamento}"
        destra = f"{completate}/{totale}" if totale else ""
        return _html_pagina_giardino(
            "Struttura del racconto", _esc_giardino(riepilogo),
            barra + contenuto + avviso_collegamenti, destra=destra,
        )

    def _aggiorna_scaletta_giardino(self, metadati: dict, manoscritto: str = "") -> None:
        """Aggiorna testo e collegamenti solo quando cambia la sorgente persistente."""
        widget = getattr(self, "scaletta_giardino", None)
        if widget is None:
            return
        testo = str(manoscritto or "")
        if testo != getattr(self, "_manoscritto_giardino_testo", ""):
            self._manoscritto_giardino_testo = testo
            self.manoscritto_giardino.setPlainText(testo)
            self._stile_manoscritto_giardino()
        scaletta = metadati.get("scaletta_narrativa")
        firma = repr((
            scaletta, metadati.get("scaletta_aggiornata_il"),
            metadati.get("blocchi_sezione_manoscritto"),
            metadati.get("blocchi_sezione_impronta_manoscritto"),
            metadati.get("blocchi_sezione_invalidati"),
            hashlib.sha256(testo.encode("utf-8")).hexdigest(),
        ))
        if firma == getattr(self, "_firma_scaletta_giardino", None):
            return
        widget.setHtml(self._html_scaletta_giardino(metadati))
        self._firma_scaletta_giardino = firma

    def _apri_blocco_scaletta_giardino(self, url) -> None:
        """Porta il cursore al passaggio verificato selezionato nella scaletta."""
        try:
            indirizzo = url.toString() if hasattr(url, "toString") else str(url)
            if not indirizzo.startswith("sezione:"):
                return
            indice = int(indirizzo.split(":", 1)[1])
            blocchi = getattr(self, "_blocchi_scaletta_giardino", [])
            if not 0 <= indice < len(blocchi):
                return
            blocco = blocchi[indice]
            testo = str(getattr(self, "_manoscritto_giardino_testo", "") or "")
            inizio, fine = int(blocco["inizio"]), int(blocco["fine"])
            segmento = testo[inizio:fine]
            if (
                not segmento
                or hashlib.sha256(segmento.encode("utf-8")).hexdigest()
                != str(blocco.get("impronta") or "")
            ):
                return
            inizio_qt = len(testo[:inizio].encode("utf-16-le")) // 2
            fine_qt = len(testo[:fine].encode("utf-16-le")) // 2
            cursore = QTextCursor(self.manoscritto_giardino.document())
            cursore.setPosition(inizio_qt)
            cursore.setPosition(fine_qt, QTextCursor.MoveMode.KeepAnchor)
            self.manoscritto_giardino.setTextCursor(cursore)
            self.manoscritto_giardino.ensureCursorVisible()
            self.manoscritto_giardino.setFocus()
        except (KeyError, TypeError, ValueError, IndexError, UnicodeEncodeError):
            LOGGER.exception("Apertura del passaggio dalla scaletta non riuscita")

    def _html_note_emi_giardino(self, testo: str, registro: list) -> str:
        """Mostra note originali e valutazioni di Isola senza alterare i dati."""
        import html as _html

        def _testo_html(valore: str) -> str:
            blocchi = re.split(r"\n\s*\n", str(valore or "").strip())
            resi = []
            for blocco in blocchi:
                if not blocco.strip():
                    continue
                sicuro = _html.escape(blocco.strip())
                sicuro = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", sicuro, flags=re.DOTALL)
                sicuro = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", sicuro)
                resi.append(
                    '<div style="margin:0 0 9px 0; white-space:pre-wrap;">'
                    + sicuro + "</div>"
                )
            return "".join(resi) or '<span style="color:#8792a0;">Nessun testo disponibile.</span>'

        stati = {
            "DA_ESAMINARE": ("DA ESAMINARE", "#e0a84e", "#3a2e1a"),
            "ACCOGLI": ("ACCOLTA DA ISOLA", "#7cd4a0", "#20382e"),
            "DISCUTI_CON_EMI": ("VUOLE DISCUTERNE · NON BLOCCA IL LAVORO", "#e0a84e", "#3a2e1a"),
            "MANTIENI_IN_SOSPESO": ("MANTENUTA IN SOSPESO", "#9aa8b8", "#2a323c"),
            "CONFRONTO_COMPLETATO": ("CONFRONTO CONCLUSO", "#7cd4a0", "#20382e"),
        }
        schede = []
        note = [x for x in registro if isinstance(x, dict)] if isinstance(registro, list) else []
        if note:
            for indice, nota in enumerate(note, 1):
                stato = str(nota.get("stato") or "DA_ESAMINARE").upper()
                etichetta, colore, sfondo = stati.get(
                    stato, (stato.replace("_", " "), QT_MUTED, QT_AREA)
                )
                timestamp = _html.escape(_data_leggibile(nota.get("timestamp")))
                originale = _testo_html(str(nota.get("testo") or ""))
                motivazione = str(nota.get("motivazione") or "").strip()
                valutata_il = _data_leggibile(nota.get("valutata_il"))
                valutazione = ""
                if motivazione:
                    decisione = str(nota.get("decisione") or "").replace("_", " ").strip()
                    intestazione = (
                        f'<div style="color:{QT_ACCENTO}; font-size:11px; '
                        'font-weight:700; letter-spacing:0.7px; margin-bottom:7px;">'
                        'VALUTAZIONE DI ISOLA'
                        + (f' · {_html.escape(decisione.upper())}' if decisione else "")
                        + "</div>"
                    )
                    data_valutazione = (
                        f'<div style="color:{QT_MUTED}; font-size:10px; margin-bottom:8px;">'
                        f'{_html.escape(valutata_il)}</div>'
                        if valutata_il != "—" else ""
                    )
                    valutazione = (
                        '<div style="background:#19232c; border-left:3px solid '
                        f'{QT_ACCENTO}; border-radius:5px; padding:11px 12px; margin-top:12px;">'
                        + intestazione + data_valutazione
                        + '<div style="color:#dce4eb; font-size:12px; line-height:1.5;">'
                        + _testo_html(motivazione) + "</div></div>"
                    )
                else:
                    stato_valutazione = str(nota.get("valutazione_stato") or "").upper()
                    letta_il = _data_leggibile(nota.get("letta_il"))
                    dettaglio = _testo_html(str(nota.get("dettaglio_valutazione") or ""))
                    if stato_valutazione == "IN_CORSO":
                        messaggio = "Isola ha letto la nota e la sta valutando rispetto al racconto."
                        colore_stato = QT_ACCENTO
                    elif stato_valutazione == "NON_DISPONIBILE":
                        messaggio = "Isola ha letto la nota, ma non è riuscita a completare la valutazione. La nota resta in attesa e non viene usata come istruzione."
                        colore_stato = "#e0a84e"
                    elif stato_valutazione == "INTERROTTA":
                        messaggio = "Isola aveva iniziato a leggere la nota, ma la consultazione è stata interrotta. Potrà riprendere la valutazione."
                        colore_stato = "#e0a84e"
                    elif letta_il != "—":
                        messaggio = "Isola ha letto la nota. La valutazione autoriale non è ancora stata completata."
                        colore_stato = QT_MUTED
                    else:
                        messaggio = "Isola non ha ancora letto questa nota. La esaminerà quando riprenderà il lavoro sul racconto."
                        colore_stato = QT_MUTED
                    valutazione = (
                        f'<div style="color:{colore_stato}; font-size:11px; '
                        'font-style:italic; margin-top:12px;">'
                        + _html.escape(messaggio)
                        + (f'<div style="color:{QT_MUTED}; font-size:10px; margin-top:5px;">Lettura: {_html.escape(letta_il)}</div>' if letta_il != "—" else "")
                        + (f'<div style="color:#dce4eb; font-size:11px; margin-top:6px;">{dettaglio}</div>' if str(nota.get("dettaglio_valutazione") or "").strip() else "")
                        + "</div>"
                    )
                schede.append(
                    '<table width="100%" cellspacing="0" cellpadding="0" '
                    'style="background:#202a34; border:1px solid #34414d; '
                    'border-radius:9px; margin:0 0 13px 0;"><tr><td style="padding:14px;">'
                    '<div style="margin-bottom:10px;">'
                    '<span style="color:#e9eef3; font-size:13px; font-weight:700;">'
                    f'NOTA DI EMI · {indice}</span>'
                    f'<span style="color:{QT_MUTED}; font-size:10px; margin-left:9px;">{timestamp}</span>'
                    '</div>'
                    f'<div style="display:inline-block; background:{sfondo}; color:{colore}; '
                    'font-size:10px; font-weight:700; padding:4px 7px; '
                    'border-radius:4px; margin-bottom:11px;">'
                    + _html.escape(etichetta) + "</div>"
                    '<div style="color:#e9eef3; font-size:13px; line-height:1.55;">'
                    + originale + "</div>" + valutazione
                    + "</td></tr></table>"
                )
        else:
            archivio = str(testo or "").strip()
            archivio = re.sub(r"^#\s*Appunti di Emi[^\n]*\n?", "", archivio).strip()
            if archivio:
                schede.append(
                    '<table width="100%" cellspacing="0" cellpadding="0" '
                    'style="background:#202a34; border:1px solid #34414d; '
                    'border-radius:9px; margin:0 0 13px 0;"><tr><td style="padding:14px;">'
                    '<div style="color:#e0a84e; font-size:12px; font-weight:700; '
                    'margin-bottom:10px;">APPUNTI PRECEDENTI</div>'
                    '<div style="color:#e9eef3; font-size:13px; line-height:1.55;">'
                    + _testo_html(archivio) + "</div></td></tr></table>"
                )

        contenuto = "".join(schede)
        if not contenuto:
            contenuto = (
                '<div style="background:#202a34; border:1px dashed #47515d; '
                'border-radius:9px; color:#8792a0; padding:22px; text-align:center;">'
                '<div style="color:#e0a84e; font-size:13px; font-weight:700; '
                'margin-bottom:7px;">NESSUNA NOTA PER QUESTO RACCONTO</div>'
                'Quando lascerai un messaggio, apparirà qui insieme alla valutazione di Isola.'
                '</div>'
            )
        return (
            '<html><head><meta charset="utf-8"></head>'
            '<body style="background:#161b21; color:#e9eef3; '
            'font-family:Segoe UI, Noto Sans, sans-serif; margin:0; padding:14px;">'
            f'<div style="color:{QT_ACCENTO}; font-size:17px; font-weight:700; '
            'margin:2px 2px 5px 2px;">Le note di Emi</div>'
            '<div style="color:#8792a0; font-size:11px; margin:0 2px 15px 2px;">'
            'I tuoi appunti e le decisioni autoriali di Isola, conservati separatamente.</div>'
            + contenuto
            + "</body></html>"
        )

    def _aggiorna_note_emi_giardino(self) -> None:
        """Aggiorna solo le note selezionate quando cambia il registro persistente."""
        rid = getattr(self, "_racconto_corrente", None)
        widget = getattr(self, "note_giardino", None)
        archivio = getattr(self, "_archivio_giardino", None)
        if not rid or widget is None or archivio is None:
            return
        try:
            firma_prima = archivio.firma_racconto(rid)
            chiave_firma = (str(rid), firma_prima)
            if chiave_firma == getattr(self, "_firma_note_emi_giardino", None):
                return
            racconto = archivio.leggi_racconto(rid)
            firma_dopo = archivio.firma_racconto(rid)
            # Se un writer ha modificato il progetto durante la lettura,
            # il prossimo tick riproverà con uno snapshot stabile.
            if firma_dopo != firma_prima:
                return
            meta = racconto.get("metadati") or {}
            self._aggiorna_scaletta_giardino(meta, racconto.get("manoscritto", ""))
            registro = meta.get("note_emi") if isinstance(meta.get("note_emi"), list) else []
            testo = str(racconto.get("note_emi") or "")
            widget.setHtml(self._html_note_emi_giardino(testo, registro))
            self._firma_note_emi_giardino = (str(rid), firma_dopo)
            confronto_aperto = any(
                isinstance(x, dict) and x.get("stato") == "DISCUTI_CON_EMI"
                for x in registro
            )
            self.concludi_confronto_note_btn.setVisible(confronto_aperto)
        except (OSError, ValueError, TypeError, ErroreGiardino):
            LOGGER.exception("Aggiornamento delle note di Emi non riuscito")

    def _mostra_racconto_giardino(self, rid) -> None:
        if not rid:
            if hasattr(self, "cancella_racconto_btn"):
                self.cancella_racconto_btn.setEnabled(False)
            self.titolo_racconto_giardino.setText("TELA BIANCA")
            self.fase_racconto_giardino.setText("Nessun manoscritto selezionato")
            self.descrizione_racconto_giardino.clear()
            for w in (
                self.manoscritto_giardino, self.diario_giardino,
                self.scaletta_giardino, self.note_giardino,
            ):
                w.clear()
            self._firma_scaletta_giardino = None
            self._blocchi_scaletta_giardino = []
            self._manoscritto_giardino_testo = ""
            self.concludi_confronto_note_btn.setVisible(False)
            self._aggiorna_controlli_lavoro_racconto()
            return
        try:
            racconto = self._archivio_giardino.leggi_racconto(rid)
            meta = racconto["metadati"]
            if hasattr(self, "cancella_racconto_btn"):
                self.cancella_racconto_btn.setEnabled(True)
            self.titolo_racconto_giardino.setText(str(meta.get("titolo", "Senza titolo")))
            fase_letta = str(meta.get('fase', meta.get('stato', '')) or '—')
            self.fase_racconto_giardino.setText(
                f"{fase_letta.replace('_', ' ').capitalize()}  ·  "
                f"aggiornato {_data_leggibile(meta.get('aggiornato_il'))}")
            self.descrizione_racconto_giardino.setText(
                str(meta.get("descrizione") or "").strip()
            )
            self._manoscritto_giardino_testo = ""
            self._firma_scaletta_giardino = None
            self._aggiorna_scaletta_giardino(meta, racconto["manoscritto"])
            self.diario_giardino.setHtml(self._html_diario_giardino(racconto["diario"]))
            registro_note = meta.get("note_emi") if isinstance(meta.get("note_emi"), list) else []
            testo_note = str(racconto.get("note_emi") or "")
            self.note_giardino.setHtml(
                self._html_note_emi_giardino(testo_note, registro_note)
            )
            self._firma_note_emi_giardino = repr((testo_note, registro_note))
            confronto_aperto = any(
                isinstance(x, dict) and x.get("stato") == "DISCUTI_CON_EMI"
                for x in registro_note
            )
            self.concludi_confronto_note_btn.setVisible(confronto_aperto)
            self._aggiorna_controlli_lavoro_racconto(meta)
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Giardino", f"Lettura non riuscita: {errore}")

    def _concludi_confronto_note_giardino(self) -> None:
        rid = self._racconto_corrente
        if not rid:
            return
        risposta = QMessageBox.question(
            self, "Confronto concluso",
            "Confermi che hai affrontato con Isola il confronto sulle note? "
            "Questa registrazione aggiorna soltanto lo stato della nota: Isola continua "
            "a lavorare anche senza questa conferma.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if risposta != QMessageBox.StandardButton.Yes:
            return
        try:
            self._archivio_giardino.concludi_confronto_note_emi(rid)
            self._mostra_racconto_giardino(rid)
            self._aggiorna_giardino()
            QMessageBox.information(
                self, "Confronto registrato",
                "Confronto registrato. L'aggiornamento riguarda soltanto lo stato della nota; "
                "non era necessario per la ripresa del lavoro di Isola.",
            )
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Confronto con Emi", f"Operazione non riuscita: {errore}")

    def _metti_in_pausa_racconto_giardino(self) -> None:
        """Chiede il punto di ripresa e usa l'API persistente dell'archivio."""
        rid = self._racconto_corrente
        if not rid:
            return
        try:
            racconto = self._archivio_giardino.leggi_racconto(rid)
            meta = racconto["metadati"]
            fase = str(meta.get("fase") or meta.get("stato") or "IDEAZIONE").upper()
            ultima_riflessione = meta.get("ultima_riflessione_autoriale")
            if not isinstance(ultima_riflessione, dict):
                ultima_riflessione = {}
            suggerimento = str(
                ultima_riflessione.get("motivazione")
                or ultima_riflessione.get("punto_ripresa")
                or meta.get("punto_ripresa")
                or meta.get("ultima_ripresa")
                or f"Riprendere il lavoro nella fase {fase}, rileggendo il manoscritto e il Diario."
            ).strip()
            punto, ok = QInputDialog.getMultiLineText(
                self, "Metti in pausa il racconto",
                "Indica il punto preciso da cui Isola dovrà riprendere:",
                suggerimento,
            )
            if not ok or not punto.strip():
                return
            risultato = self._archivio_giardino.metti_racconto_in_pausa(
                rid, punto.strip(), motivo="Pausa richiesta da Emi dal TAB Giardino delle Possibilità."
            )
            self._mostra_racconto_giardino(rid)
            self._aggiorna_giardino()
            QMessageBox.information(
                self, "Racconto in pausa",
                "Il lavoro è stato sospeso. Il manoscritto è rimasto invariato.\n\n"
                f"Punto di ripresa: {risultato.get('punto_ripresa', '')}",
            )
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Giardino", f"Pausa non riuscita: {errore}")

    def _riprendi_racconto_giardino(self) -> None:
        """Ripristina la fase precedente senza avviare direttamente la scrittura."""
        rid = self._racconto_corrente
        if not rid:
            return
        try:
            risultato = self._archivio_giardino.riprendi_racconto(
                rid, nota="Ripresa richiesta da Emi dal TAB Giardino delle Possibilità."
            )
            self._mostra_racconto_giardino(rid)
            self._aggiorna_giardino()
            punto = str(risultato.get("punto_ripresa") or "").strip()
            messaggio = (
                f"Il racconto è tornato in fase {risultato.get('fase', '')}. "
                "La ripresa non avvia da sola una nuova generazione."
            )
            if punto:
                messaggio += f"\n\nPunto da cui ripartire: {punto}"
            QMessageBox.information(self, "Lavoro ripreso", messaggio)
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Giardino", f"Ripresa non riuscita: {errore}")

    def _seleziona_racconto_giardino(self, corrente, precedente=None) -> None:
        if corrente is None:
            return
        self._racconto_corrente = corrente.data(Qt.ItemDataRole.UserRole)
        self._mostra_racconto_giardino(self._racconto_corrente)

    def _crea_racconto_giardino(self) -> None:
        dialogo = QInputDialog(self)
        dialogo.setWindowTitle("Nuovo racconto")
        dialogo.setLabelText("Titolo provvisorio:")
        dialogo.setStyleSheet(QSS)
        if dialogo.exec() != QInputDialog.DialogCode.Accepted:
            return
        titolo = dialogo.textValue()
        if not titolo.strip():
            return
        try:
            creato = self._archivio_giardino.crea_racconto(titolo.strip())
            self._racconto_corrente = creato["id"]
            self._aggiorna_giardino()
            self._mostra_racconto_giardino(creato["id"])
        except Exception as errore:
            QMessageBox.warning(self, "Giardino", f"Creazione non riuscita: {errore}")

    def _cancella_racconto_giardino(self) -> None:
        """Elimina soltanto il progetto selezionato, dopo conferma esplicita."""
        rid = str(self._racconto_corrente or "").strip()
        if not rid:
            QMessageBox.information(
                self, "Giardino", "Seleziona prima un racconto da cancellare."
            )
            return
        try:
            stato_afk = self.ctrl.stato_afk()
            if isinstance(stato_afk, dict) and stato_afk.get("abilitato"):
                QMessageBox.warning(
                    self, "Giardino",
                    "Disattiva AFK prima di cancellare un racconto. "
                    "Isola deve poter concludere o interrompere le proprie attività."
                )
                return
            racconto = self._archivio_giardino.leggi_racconto(rid)
            meta = racconto["metadati"]
            titolo = str(meta.get("titolo") or "Racconto senza titolo").strip()
            fase = str(meta.get("fase") or meta.get("stato") or "—").strip()
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(
                self, "Giardino", f"Impossibile verificare il racconto: {errore}"
            )
            return
        risposta = QMessageBox.question(
            self,
            "Cancella racconto",
            f"Vuoi eliminare definitivamente «{titolo}»?\n\n"
            f"Fase: {fase} · ID: {rid}\n\n"
            "Saranno eliminati manoscritto, diario, scaletta, note, metadati "
            "e tutte le versioni. L'operazione non è reversibile.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if risposta != QMessageBox.StandardButton.Yes:
            return
        try:
            self._archivio_giardino.elimina_racconto(rid)
            self._racconto_corrente = None
            self.cancella_racconto_btn.setEnabled(False)
            self._aggiorna_giardino()
            QMessageBox.information(
                self, "Racconto cancellato",
                f"«{titolo}» è stato eliminato dall'archivio del Giardino."
            )
        except (OSError, ValueError, TypeError, ErroreGiardino) as errore:
            QMessageBox.warning(
                self, "Giardino", f"Cancellazione non riuscita: {errore}"
            )

    def _salva_nota_giardino(self) -> None:
        testo = self.nuova_nota_giardino.toPlainText().strip()
        if not testo or not self._racconto_corrente:
            QMessageBox.information(self, "Nota per Isola",
                                    "Seleziona un racconto e scrivi una nota.")
            return
        try:
            self._archivio_giardino.aggiungi_nota_emi(
                self._racconto_corrente, testo
            )
            self.nuova_nota_giardino.clear()
            self._mostra_racconto_giardino(self._racconto_corrente)
            self._aggiorna_giardino()
            self.tabs_giardino.setCurrentWidget(self.note_giardino)
        except (OSError, ValueError, ErroreGiardino) as errore:
            QMessageBox.warning(self, "Nota per Isola", f"Salvataggio non riuscito: {errore}")

    def _pagina_ricerca_web(self) -> QWidget:
        """Tre pannelli: pensieri autentici, esplorazione verificata e fonti."""
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        intestazione = QHBoxLayout()
        titolo = QLabel("RICERCA WEB · BIBLIOTECA")
        titolo.setStyleSheet(
            f"font-size: 22px; font-weight: 700; color: {QT_ACCENTO};")
        intestazione.addWidget(titolo)
        intestazione.addStretch()
        self.selettore_storico_web = QComboBox()
        self.selettore_storico_web.setMinimumWidth(260)
        self.selettore_storico_web.setToolTip(
            "Attuale oppure una delle ultime 15 ricerche Web salvate.")
        self.selettore_storico_web.currentIndexChanged.connect(
            lambda _indice: self._aggiorna_ricerca_web())
        intestazione.addWidget(self.selettore_storico_web)
        self.cancella_ricerca_web_btn = QPushButton("Cancella ricerca")
        self.cancella_ricerca_web_btn.setToolTip(
            "Elimina definitivamente la ricerca storica selezionata.")
        self.cancella_ricerca_web_btn.setEnabled(False)
        self.cancella_ricerca_web_btn.clicked.connect(self._elimina_ricerca_web)
        intestazione.addWidget(self.cancella_ricerca_web_btn)
        self.stato_ricerca_web = QLabel("In attesa di una ricerca")
        self.stato_ricerca_web.setObjectName("nota_card")
        intestazione.addWidget(self.stato_ricerca_web)
        layout.addLayout(intestazione)

        self.titolo_ricerca_web = QLabel("TITOLO DELLA RICERCA · In attesa di una ricerca")
        self.titolo_ricerca_web.setWordWrap(True)
        self.titolo_ricerca_web.setStyleSheet(
            "color:#e5ad55;font-size:15px;font-weight:600;"
            "padding:9px 12px;background:#263442;"
            "border:1px solid #394957;border-radius:8px;"
        )
        self.titolo_ricerca_web.setToolTip(
            "Titolo ricavato dalla motivazione iniziale registrata nell'archivio.")
        layout.addWidget(self.titolo_ricerca_web)

        colonne = QSplitter(Qt.Orientation.Horizontal)
        colonne.setChildrenCollapsible(False)

        sinistra = QFrame()
        sinistra.setObjectName("card")
        sl = QVBoxLayout(sinistra)
        etichetta = QLabel("DIARIO DI RICERCA · PENSIERI DI ISOLA")
        etichetta.setObjectName("titolo_card")
        sl.addWidget(etichetta)
        self.ricerca_pensieri = QTextBrowser()
        self.ricerca_pensieri.setOpenExternalLinks(False)
        self.ricerca_pensieri.setOpenLinks(False)
        self.ricerca_pensieri.anchorClicked.connect(
            self._toggle_pensiero_ricerca_web)
        self.ricerca_pensieri.setPlaceholderText(
            "Qui vedrai svilupparsi il pensiero di Isola mentre esplora il Web.")
        sl.addWidget(self.ricerca_pensieri, 1)

        centro = QFrame()
        centro.setObjectName("card")
        cl = QVBoxLayout(centro)
        etichetta = QLabel("ESPLORAZIONE")
        etichetta.setObjectName("titolo_card")
        cl.addWidget(etichetta)
        self.ricerca_esplorazione = QTextBrowser()
        self.ricerca_esplorazione.setOpenExternalLinks(True)
        self.ricerca_esplorazione.setPlaceholderText(
            "Qui comparirà la cronologia delle pagine visitate, con il motivo "
            "della visita e le informazioni che Isola avrà valutato come valide.")
        cl.addWidget(self.ricerca_esplorazione, 1)

        destra = QFrame()
        destra.setObjectName("card")
        dl = QVBoxLayout(destra)
        etichetta = QLabel("FONTI E RIFERIMENTI")
        etichetta.setObjectName("titolo_card")
        dl.addWidget(etichetta)
        self.ricerca_fonti = QTextBrowser()
        self.ricerca_fonti.setOpenExternalLinks(False)
        self.ricerca_fonti.setOpenLinks(False)
        self.ricerca_fonti.anchorClicked.connect(self._gestisci_link_fonti_web)
        self.ricerca_fonti.setPlaceholderText(
            "Le fonti trovate e consultate appariranno qui come link "
            "apribili nel browser.")
        dl.addWidget(self.ricerca_fonti, 3)
        etichetta_immagini = QLabel("IMMAGINI")
        etichetta_immagini.setObjectName("titolo_card")
        dl.addWidget(etichetta_immagini)
        self.ricerca_immagini = QTextBrowser()
        self.ricerca_immagini.setOpenExternalLinks(True)
        self.ricerca_immagini.setPlaceholderText(
            "Le immagini individuate appariranno qui con anteprima e link.")
        dl.addWidget(self.ricerca_immagini, 2)

        etichetta_preferiti = QLabel("SITI PREFERITI")
        etichetta_preferiti.setObjectName("titolo_card")
        dl.addWidget(etichetta_preferiti)
        self.lista_preferiti_web = QListWidget()
        self.lista_preferiti_web.setMaximumHeight(118)
        self.lista_preferiti_web.setToolTip(
            "Siti conservati da Emi e da Isola. Doppio clic per aprire.")
        self.lista_preferiti_web.itemDoubleClicked.connect(
            lambda _item: self._apri_preferito_web())
        self.lista_preferiti_web.currentItemChanged.connect(
            lambda _corrente, _precedente: self._aggiorna_comandi_preferiti_web())
        dl.addWidget(self.lista_preferiti_web)
        comandi_preferiti = QHBoxLayout()
        self.aggiungi_preferito_web_btn = QPushButton("＋ Aggiungi")
        self.aggiungi_preferito_web_btn.clicked.connect(
            lambda: self._dialogo_preferito_web())
        comandi_preferiti.addWidget(self.aggiungi_preferito_web_btn)
        self.modifica_preferito_web_btn = QPushButton("Modifica")
        self.modifica_preferito_web_btn.clicked.connect(
            self._modifica_preferito_web)
        comandi_preferiti.addWidget(self.modifica_preferito_web_btn)
        self.elimina_preferito_web_btn = QPushButton("Elimina")
        self.elimina_preferito_web_btn.clicked.connect(
            self._elimina_preferito_web)
        self.modifica_preferito_web_btn.setEnabled(False)
        self.elimina_preferito_web_btn.setEnabled(False)
        comandi_preferiti.addWidget(self.elimina_preferito_web_btn)
        dl.addLayout(comandi_preferiti)

        colonne.addWidget(sinistra)
        colonne.addWidget(centro)
        colonne.addWidget(destra)
        colonne.setStretchFactor(0, 2)
        colonne.setStretchFactor(1, 5)
        colonne.setStretchFactor(2, 2)
        layout.addWidget(colonne, 1)
        return pagina

    def _aggiorna_comandi_preferiti_web(self) -> None:
        """Abilita i comandi che richiedono una voce selezionata."""
        selezionato = (
            hasattr(self, "lista_preferiti_web")
            and self.lista_preferiti_web.currentItem() is not None
        )
        self.modifica_preferito_web_btn.setEnabled(selezionato)
        self.elimina_preferito_web_btn.setEnabled(selezionato)

    def _aggiorna_preferiti_web(self) -> None:
        """Aggiorna l'elenco indipendente dallo stato delle ricerche."""
        archivio = getattr(self, "preferiti_web", None)
        if archivio is None or not hasattr(self, "lista_preferiti_web"):
            return
        try:
            firma = archivio.firma()
            if firma == self._firma_preferiti_web:
                return
            voci = archivio.elenca()
            self.lista_preferiti_web.clear()
            self._preferiti_vista_web = voci
            for voce in voci:
                nome = str(voce.get("nome") or voce.get("url") or "Sito")
                categoria = str(voce.get("categoria") or "").strip()
                etichetta = f"{nome}  ·  {categoria}" if categoria else nome
                elemento = QListWidgetItem(etichetta)
                elemento.setData(Qt.ItemDataRole.UserRole, voce.get("id"))
                elemento.setToolTip(
                    str(voce.get("url") or "") + (
                        "\n" + str(voce.get("descrizione") or "")
                        if voce.get("descrizione") else ""
                    )
                )
                self.lista_preferiti_web.addItem(elemento)
            self._firma_preferiti_web = firma
        except Exception as errore:
            LOGGER.warning("Aggiornamento siti preferiti non riuscito: %s", errore)
            self.lista_preferiti_web.clear()
            self._preferiti_vista_web = []
            self._firma_preferiti_web = firma
        self._aggiorna_comandi_preferiti_web()

    def _dialogo_preferito_web(self, voce: dict[str, Any] | None = None) -> None:
        """Dialogo condiviso per aggiungere o modificare un sito preferito."""
        archivio = getattr(self, "preferiti_web", None)
        if archivio is None:
            QMessageBox.warning(self, "Siti preferiti", "Archivio dei preferiti non disponibile.")
            return
        modifica = bool(isinstance(voce, dict) and voce.get("id"))
        dialogo = QDialog(self)
        dialogo.setWindowTitle("Modifica sito preferito" if modifica else "Aggiungi sito preferito")
        dialogo.setMinimumWidth(440)
        layout = QVBoxLayout(dialogo)
        modulo = QFormLayout()
        nome = QLineEdit(str((voce or {}).get("nome") or ""))
        url = QLineEdit(str((voce or {}).get("url") or ""))
        categoria = QLineEdit(str((voce or {}).get("categoria") or ""))
        descrizione = QPlainTextEdit(str((voce or {}).get("descrizione") or ""))
        descrizione.setMaximumHeight(90)
        nome.setPlaceholderText("Nome del sito")
        url.setPlaceholderText("https://...")
        categoria.setPlaceholderText("Es. Enciclopedia, Ricerca, Cultura")
        modulo.addRow("Nome", nome)
        modulo.addRow("URL", url)
        pulsante_compila = QPushButton("COMPILA CON ISOLA")
        pulsante_compila.setToolTip(
            "Legge la pagina e chiede a Gemma4 di proporre i metadati. Non salva il sito."
        )
        modulo.addRow("", pulsante_compila)
        modulo.addRow("Categoria", categoria)
        modulo.addRow("Descrizione", descrizione)
        layout.addLayout(modulo)
        def avvia_compilazione() -> None:
            indirizzo = url.text().strip()
            if not indirizzo:
                QMessageBox.information(dialogo, "Siti preferiti", "Inserisci prima l'URL.")
                return
            if self.llm is None or self.visione_web is None:
                QMessageBox.warning(dialogo, "Siti preferiti", "Gemma4 o la lettura Web non sono disponibili.")
                return
            snapshot = (indirizzo, nome.text(), categoria.text(), descrizione.toPlainText())
            pulsante_compila.setEnabled(False)
            pulsante_compila.setText("LETTURA E ANALISI…")

            def lavoro() -> None:
                try:
                    from isola_preferiti_metadati import compila_metadati_sito
                    esito = compila_metadati_sito(indirizzo, self.visione_web, self.llm, self.ricercatore_web)
                except Exception as errore:
                    esito = {"ok": False, "messaggio": f"Compilazione non riuscita: {type(errore).__name__}."}
                self.segnale_preferito_metadati.emit(
                    (dialogo, url, nome, categoria, descrizione, pulsante_compila, snapshot),
                    esito,
                )

            threading.Thread(
                target=lavoro, name="isola-metadati-preferito", daemon=True
            ).start()

        pulsante_compila.clicked.connect(avvia_compilazione)
        pulsanti = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel
        )
        pulsanti.accepted.connect(dialogo.accept)
        pulsanti.rejected.connect(dialogo.reject)
        layout.addWidget(pulsanti)
        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return
        try:
            if modifica:
                archivio.modifica(
                    str(voce.get("id") or ""), nome.text(), url.text(),
                    descrizione.toPlainText(), categoria.text(),
                )
            else:
                archivio.aggiungi(
                    nome.text(), url.text(), descrizione.toPlainText(), categoria.text()
                )
            self._firma_preferiti_web = None
            self._firma_ricerca_web = None
            self._aggiorna_preferiti_web()
            self._aggiorna_ricerca_web()
        except Exception as errore:
            QMessageBox.warning(self, "Siti preferiti", f"Salvataggio non riuscito: {errore}")

    def _su_metadati_preferito_web(self, riferimenti: object, esito: object) -> None:
        """Applica i suggerimenti sul thread GUI senza sovrascrivere modifiche di Emi."""
        try:
            dialogo, url, nome, categoria, descrizione, pulsante, snapshot = riferimenti
            if not dialogo.isVisible():
                return
            if url.text().strip() != snapshot[0]:
                pulsante.setEnabled(True)
                pulsante.setText("COMPILA CON ISOLA")
                QMessageBox.information(dialogo, "Siti preferiti", "L'URL è cambiato durante la lettura. Avvia nuovamente la compilazione per questo indirizzo.")
                return
            pulsante.setEnabled(True)
            pulsante.setText("COMPILA CON ISOLA")
            if not isinstance(esito, dict) or not esito.get("ok"):
                messaggio = (
                    esito.get("messaggio", "Metadati non disponibili.")
                    if isinstance(esito, dict) else "Metadati non disponibili."
                )
                QMessageBox.information(dialogo, "Compilazione non disponibile", str(messaggio))
                return
            campi = (
                (nome, snapshot[1], str(esito.get("nome") or "")),
                (categoria, snapshot[2], str(esito.get("categoria") or "")),
                (descrizione, snapshot[3], str(esito.get("descrizione") or "")),
            )
            for widget, valore_iniziale, suggerimento in campi:
                if not suggerimento:
                    continue
                valore_attuale = (
                    widget.toPlainText()
                    if isinstance(widget, QPlainTextEdit) else widget.text()
                )
                if valore_attuale == valore_iniziale:
                    if isinstance(widget, QPlainTextEdit):
                        widget.setPlainText(suggerimento)
                    else:
                        widget.setText(suggerimento)
            QMessageBox.information(
                dialogo, "Siti preferiti",
                "Gemma4 ha preparato i suggerimenti sulla base della pagina letta. "
                "Controlla i campi e modifica ciò che desideri prima di salvare.",
            )
        except RuntimeError:
            # Il dialogo può essere stato chiuso mentre il worker terminava.
            return
        except Exception:
            LOGGER.exception("Applicazione dei metadati suggeriti non riuscita")

    def _id_preferito_selezionato(self) -> str:
        elemento = self.lista_preferiti_web.currentItem()
        return str(elemento.data(Qt.ItemDataRole.UserRole) or "") if elemento else ""

    def _modifica_preferito_web(self) -> None:
        identificativo = self._id_preferito_selezionato()
        voce = next(
            (v for v in self._preferiti_vista_web if str(v.get("id")) == identificativo),
            None,
        )
        if voce is not None:
            self._dialogo_preferito_web(voce)

    def _elimina_preferito_web(self) -> None:
        archivio = getattr(self, "preferiti_web", None)
        identificativo = self._id_preferito_selezionato()
        if archivio is None or not identificativo:
            return
        risposta = QMessageBox.question(
            self, "Elimina sito preferito",
            "Vuoi eliminare questo sito dall'archivio dei preferiti?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if risposta != QMessageBox.StandardButton.Yes:
            return
        try:
            archivio.elimina(identificativo)
            self._firma_preferiti_web = None
            self._firma_ricerca_web = None
            self._aggiorna_preferiti_web()
            self._aggiorna_ricerca_web()
        except Exception as errore:
            QMessageBox.warning(self, "Siti preferiti", f"Eliminazione non riuscita: {errore}")

    def _apri_preferito_web(self) -> None:
        identificativo = self._id_preferito_selezionato()
        voce = next(
            (v for v in self._preferiti_vista_web if str(v.get("id")) == identificativo),
            None,
        )
        if voce is None:
            return
        indirizzo = QUrl(str(voce.get("url") or ""))
        if indirizzo.scheme().casefold() not in {"http", "https"} or not indirizzo.host():
            QMessageBox.warning(self, "Siti preferiti", "L'indirizzo non è un URL HTTP/HTTPS valido.")
            return
        QDesktopServices.openUrl(indirizzo)

    def _gestisci_link_fonti_web(self, indirizzo: QUrl) -> None:
        """Gestisce i link interni per il salvataggio e apre solo URL HTTP/HTTPS."""
        testo = indirizzo.toString()
        prefisso = "isola-preferito-aggiungi:"
        if testo.startswith(prefisso):
            try:
                indice = int(testo[len(prefisso):])
                voce = self._fonti_vista_ricerca_web[indice]
            except (ValueError, IndexError):
                return
            self._dialogo_preferito_web({
                "nome": voce.get("titolo") or voce.get("url") or "",
                "url": voce.get("url") or "",
                "categoria": "Ricerca Web",
                "descrizione": voce.get("snippet") or "",
            })
            return
        if indirizzo.scheme().casefold() in {"http", "https"} and indirizzo.host():
            QDesktopServices.openUrl(indirizzo)

    def _elimina_ricerca_web(self) -> None:
        """Elimina una ricerca storica selezionata dopo conferma esplicita."""
        ricercatore = getattr(self, "ricercatore_web", None)
        selezione = self.selettore_storico_web.currentData()
        if ricercatore is None or selezione is None:
            return
        identificativo = str(selezione)
        try:
            attuale = ricercatore.snapshot()
            id_attiva = str(
                attuale.get("ricerca_id") or attuale.get("id") or ""
            ) if attuale.get("stato") == "IN_CORSO" else ""
            if identificativo == id_attiva:
                QMessageBox.warning(
                    self, "Ricerca Web",
                    "Una ricerca in corso non può essere eliminata.",
                )
                return
            etichetta = self.selettore_storico_web.currentText()
            risposta = QMessageBox.question(
                self,
                "Cancella ricerca Web",
                "Vuoi eliminare definitivamente questa ricerca e tutti i dati "
                "che le appartengono?\n\n"
                f"{etichetta}\n\n"
                "Le regole persistenti dei siti che hanno negato l'accesso "
                "resteranno conservate.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if risposta != QMessageBox.StandardButton.Yes:
                return
            risultato = ricercatore.elimina_ricerca(identificativo)
            self._firma_elenco_ricerca_web = None
            self._firma_ricerca_web = None
            self._aggiorna_ricerca_web()
            QMessageBox.information(
                self, "Ricerca Web",
                "Ricerca eliminata. "
                f"Eventi rimossi: {risultato.get('eventi_eliminati', 0)}.",
            )
        except Exception as errore:
            LOGGER.exception("Cancellazione della ricerca Web non riuscita")
            QMessageBox.warning(
                self, "Cancellazione non riuscita", str(errore)
            )

    def _toggle_pensiero_ricerca_web(self, url: Any) -> None:
        """Espande o richiude il pensiero selezionato nel Diario Web."""
        try:
            riferimento = url.toString()
            schema, separatore, indice_testo = riferimento.partition(":")
            if schema != "isola-pensiero" or not separatore:
                return
            indice = int(indice_testo)
            vista_id = str(getattr(self, "_vista_pensieri_ricerca_web", ""))
            if not vista_id or indice < 0:
                return
            aperti = getattr(self, "_pensieri_ricerca_web_aperti", set())
            chiave = (vista_id, indice)
            if chiave in aperti:
                aperti.remove(chiave)
            else:
                aperti.add(chiave)
            self._pensieri_ricerca_web_aperti = aperti
            self._firma_ricerca_web = None
            self._aggiorna_ricerca_web()
        except (AttributeError, TypeError, ValueError):
            return

    def _richiedi_anteprima_immagine_web(self, url_testo: str) -> bool:
        """Scarica una miniatura in background senza bloccare la finestra."""
        url_testo = str(url_testo or "").strip()
        url = QUrl(url_testo)
        if url.scheme().lower() not in {"http", "https"} or not url.host():
            return False
        cache = getattr(self, "_cache_anteprime_ricerca_web", None)
        if cache is None:
            cache = {}
            self._cache_anteprime_ricerca_web = cache
        if url_testo in cache:
            cache[url_testo] = cache.pop(url_testo)
            return False
        errori = getattr(self, "_errori_anteprime_ricerca_web", None)
        if not isinstance(errori, set):
            errori = set()
            self._errori_anteprime_ricerca_web = errori
        if url_testo in errori:
            return False
        richieste = getattr(self, "_richieste_anteprime_ricerca_web", None)
        if richieste is None:
            richieste = set()
            self._richieste_anteprime_ricerca_web = richieste
        chiave = url.toString()
        if chiave in richieste or len(richieste) >= 24:
            return False
        manager = getattr(self, "_rete_anteprime_ricerca_web", None)
        if manager is None:
            manager = QNetworkAccessManager(self)
            self._rete_anteprime_ricerca_web = manager
        richiesta = QNetworkRequest(url)
        richiesta.setRawHeader(b"User-Agent", b"Mozilla/5.0 Isola/1.0")
        richiesta.setTransferTimeout(10000)
        richieste.add(chiave)
        reply = manager.get(richiesta)

        def completa(reply=reply, chiave=chiave, url_testo=url_testo):
            riuscita = False
            try:
                if reply.error() != QNetworkReply.NetworkError.NoError:
                    return
                tipo = reply.header(QNetworkRequest.KnownHeaders.ContentTypeHeader)
                tipo = str(tipo or "").split(";", 1)[0].strip().lower()
                if tipo not in {"image/jpeg", "image/png", "image/webp", "image/gif"}:
                    return
                dimensione = reply.header(QNetworkRequest.KnownHeaders.ContentLengthHeader)
                if dimensione is not None and int(dimensione) > 2 * 1024 * 1024:
                    return
                dati = bytes(reply.readAll())
                if not dati or len(dati) > 2 * 1024 * 1024:
                    return
                pixmap = QPixmap()
                if not pixmap.loadFromData(dati) or pixmap.width() <= 0 or pixmap.height() <= 0:
                    return
                miniatura = pixmap.scaled(
                    QSize(256, 256),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
                buffer = QBuffer()
                buffer.open(QIODevice.OpenModeFlag.WriteOnly)
                if not miniatura.save(buffer, "PNG"):
                    buffer.close()
                    return
                miniatura_png = bytes(buffer.data())
                buffer.close()
                if not miniatura_png:
                    return
                cache = getattr(self, "_cache_anteprime_ricerca_web", {})
                if url_testo in cache:
                    cache.pop(url_testo, None)
                while len(cache) >= 24:
                    cache.pop(next(iter(cache)))
                cache[url_testo] = (
                    "data:image/png;base64,"
                    + base64.b64encode(miniatura_png).decode("ascii"),
                    miniatura.width(),
                    miniatura.height(),
                )
                caricate = getattr(self, "_anteprime_caricate_ricerca_web", None)
                if caricate is None:
                    caricate = set()
                    self._anteprime_caricate_ricerca_web = caricate
                caricate.add(url_testo)
                riuscita = True
            except Exception:
                LOGGER.debug(
                    "Anteprima immagine Web non disponibile: %s",
                    url_testo, exc_info=True,
                )
            finally:
                getattr(self, "_richieste_anteprime_ricerca_web", set()).discard(chiave)
                if not riuscita:
                    errori = getattr(self, "_errori_anteprime_ricerca_web", None)
                    if not isinstance(errori, set):
                        errori = set()
                        self._errori_anteprime_ricerca_web = errori
                    errori.add(url_testo)
                reply.deleteLater()
                self._aggiorna_immagini_ricerca_web(
                    getattr(self, "_pagine_vista_ricerca_web", [])
                )

        reply.finished.connect(completa)
        return True

    def _aggiorna_immagini_ricerca_web(self, pagine: list[dict[str, Any]]) -> None:
        """Aggiorna solo le miniature, senza ricostruire Diario ed Esplorazione."""
        immagini = []
        viste = set()
        for pagina in pagine or []:
            if not isinstance(pagina, dict):
                continue
            for immagine in (pagina.get("immagini_individuate") or pagina.get("immagini") or []):
                if not isinstance(immagine, dict):
                    continue
                url_testo = str(immagine.get("url") or "").strip()
                chiave = url_testo.split("#", 1)[0].rstrip("/").casefold()
                if not chiave or chiave in viste:
                    continue
                viste.add(chiave)
                immagini.append((url_testo, immagine))
        righe = []
        cache = getattr(self, "_cache_anteprime_ricerca_web", {})
        errori = getattr(self, "_errori_anteprime_ricerca_web", None)
        if not isinstance(errori, set):
            errori = set()
            self._errori_anteprime_ricerca_web = errori
        caricate = getattr(self, "_anteprime_caricate_ricerca_web", set())
        richieste = getattr(self, "_richieste_anteprime_ricerca_web", set())
        celle = []
        for url_testo, immagine in immagini:
            url_obj = QUrl(url_testo)
            if url_obj.scheme().lower() not in {"http", "https"} or not url_obj.host():
                continue
            descrizione_testo = str(
                immagine.get("caption") or immagine.get("alt") or url_testo
            )
            descrizione = html.escape(descrizione_testo)
            url = html.escape(url_testo, quote=True)
            osservata = str(immagine.get("stato") or "").upper() == "OSSERVATA"
            etichetta = "Osservata" if osservata else "Non osservata"
            anteprima = cache.get(url_testo)
            if anteprima:
                # La cache contiene solo PNG già ridimensionati a 256 px.
                sorgente, larghezza, altezza = anteprima
                altezza_visibile = max(1, round(112 * altezza / max(1, larghezza)))
                immagine_html = (
                    f"<img src='{sorgente}' width='112' height='{altezza_visibile}' "
                    "style='vertical-align:middle'>"
                )
            elif url_testo in errori:
                immagine_html = (
                    "<div style='color:#e08a8a'>Anteprima non disponibile</div>"
                )
            elif url_testo in caricate:
                immagine_html = (
                    "<div style='color:#aab4bd'>Miniatura fuori dalla cache</div>"
                )
            else:
                avviata = self._richiedi_anteprima_immagine_web(url_testo)
                if avviata or url_obj.toString() in richieste:
                    stato_caricamento = "Caricamento anteprima…"
                elif len(richieste) >= 24:
                    stato_caricamento = "In attesa di caricamento…"
                else:
                    stato_caricamento = "Anteprima in attesa…"
                immagine_html = (
                    f"<div style='color:#aab4bd'>{stato_caricamento}</div>"
                )
            celle.append(
                "<td width='50%' valign='top' style='padding:6px'>"
                "<table width='100%' cellspacing='0' cellpadding='5' "
                "style='background-color:#263442'>"
                f"<tr><td align='center'>{immagine_html}</td></tr>"
                f"<tr><td><a href='{url}' style='color:#d7a34a'>{descrizione}</a></td></tr>"
                f"<tr><td style='color:#aab4bd;font-size:small'>{etichetta} · "
                f"<a href='{url}' style='color:#d7a34a'>Apri originale</a></td></tr>"
                "</table></td>"
            )
            if len(celle) == 2:
                righe.append("<tr>" + "".join(celle) + "</tr>")
                celle = []
        if celle:
            celle.append("<td width='50%'></td>")
            righe.append("<tr>" + "".join(celle) + "</tr>")
        contenuto = (
            "<html><body style='margin:0;padding:8px'>"
            "<table width='100%' cellspacing='0' cellpadding='0'>"
            + "".join(righe) +
            "</table></body></html>"
            if righe else
            "<html><body style='margin:0;padding:10px;color:#aab4bd'>"
            "Nessun riferimento immagine registrato.</body></html>"
        )
        self.ricerca_immagini.setHtml(contenuto)

    def _aggiorna_ricerca_web(self) -> None:
        """Mostra la sessione selezionata senza confonderla con quella attiva."""
        self._aggiorna_preferiti_web()
        ricercatore = getattr(self, "ricercatore_web", None)
        if ricercatore is None:
            return
        try:
            attuale = ricercatore.snapshot()
            storico = ricercatore.storico(15)
            id_attuale = str(attuale.get("ricerca_id") or attuale.get("id") or "") if attuale.get("stato") != "INATTIVA" else ""
            if id_attuale:
                storico = [voce for voce in storico if str(voce.get("ricerca_id") or voce.get("id") or "") != id_attuale]
            mappa = {
                str(voce.get("id")): voce for voce in storico
                if isinstance(voce, dict) and voce.get("id")
            }
            identita_elenco = tuple(
                (identificativo, voce.get("stato"), voce.get("ultimo_aggiornamento"), voce.get("titolo"))
                for identificativo, voce in mappa.items()
            )
            selezione_precedente = self.selettore_storico_web.currentData()
            if identita_elenco != self._firma_elenco_ricerca_web:
                self.selettore_storico_web.blockSignals(True)
                self.selettore_storico_web.clear()
                titolo_attuale = str(
                    attuale.get("titolo") or attuale.get("motivazione_iniziale")
                    or attuale.get("motivazione") or ""
                ).replace("\n", " ").strip()
                etichetta_attuale = "Attuale" if id_attuale else "Nessuna ricerca attiva"
                if id_attuale and titolo_attuale:
                    breve_attuale = titolo_attuale if len(titolo_attuale) <= 64 else titolo_attuale[:61].rstrip() + "…"
                    etichetta_attuale += f" · {breve_attuale}"
                self.selettore_storico_web.addItem(etichetta_attuale, None)
                for sessione in storico:
                    timestamp = str(sessione.get("ultimo_aggiornamento") or sessione.get("iniziata_il") or "")
                    data_ora = timestamp
                    if timestamp:
                        try:
                            dt = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
                            if dt.tzinfo is not None:
                                dt = dt.astimezone()
                            data_ora = dt.strftime("%d/%m · %H:%M")
                        except (TypeError, ValueError, OverflowError):
                            pass
                    stato_voce = str(sessione.get("stato") or "INTERROTTA")
                    etichetta_stato = {
                        "CONCLUSA": "conclusa", "INTERROTTA": "interrotta"
                    }.get(stato_voce, stato_voce.lower())
                    pensieri_titolo = sessione.get("pensieri") or []
                    motivazione_completa = str(
                        sessione.get("motivazione_iniziale")
                        or (pensieri_titolo[0].get("motivazione") if pensieri_titolo else "")
                        or sessione.get("motivazione") or ""
                    ).replace("\n", " ").strip()
                    titolo_completo = str(sessione.get("titolo") or motivazione_completa).replace("\n", " ").strip()
                    titolo_breve = titolo_completo
                    if len(titolo_breve) > 64:
                        titolo_breve = titolo_breve[:61].rstrip() + "…"
                    etichetta = f"{data_ora} · {etichetta_stato}"
                    if titolo_breve:
                        etichetta += f" · {titolo_breve}"
                    indice_voce = self.selettore_storico_web.count()
                    self.selettore_storico_web.addItem(etichetta, str(sessione["id"]))
                    self.selettore_storico_web.setItemData(
                        indice_voce,
                        titolo_completo + ("\n\n" + motivazione_completa if motivazione_completa and motivazione_completa != titolo_completo else ""),
                        Qt.ItemDataRole.ToolTipRole,
                    )
                indice = self.selettore_storico_web.findData(selezione_precedente)
                if indice < 0:
                    indice = 0 if id_attuale else (
                        1 if self.selettore_storico_web.count() > 1 else 0
                    )
                self.selettore_storico_web.setCurrentIndex(indice)
                self.selettore_storico_web.blockSignals(False)
                self._firma_elenco_ricerca_web = identita_elenco
            selezione = self.selettore_storico_web.currentData()
            if hasattr(self, "cancella_ricerca_web_btn"):
                self.cancella_ricerca_web_btn.setEnabled(
                    selezione is not None and str(selezione) in mappa
                    and mappa[str(selezione)].get("stato") != "IN_CORSO"
                )
            if selezione is None:
                stato = attuale
                vista_id = str(attuale.get("id") or "ATTUALE")
            else:
                stato = mappa.get(str(selezione), {"stato": "INATTIVA"})
                vista_id = str(selezione)
            pensieri_titolo = stato.get("pensieri") or []
            motivazione_ricerca = str(
                stato.get("motivazione_iniziale")
                or (pensieri_titolo[0].get("motivazione") if pensieri_titolo else "")
                or stato.get("motivazione") or ""
            ).replace("\n", " ").strip()
            titolo_ricerca = str(stato.get("titolo") or motivazione_ricerca).replace("\n", " ").strip()
            # Firma strutturale compatta: evita di serializzare tutti i testi.
            firma = (
                vista_id,
                titolo_ricerca,
                stato.get("stato"), stato.get("ultimo_aggiornamento"),
                self.preferiti_web.firma() if getattr(self, "preferiti_web", None) is not None else None,
                stato.get("id"), stato.get("stato"), stato.get("ultimo_evento"),
                tuple(
                    (p.get("timestamp"), p.get("motivazione"),
                     p.get("domande"), p.get("utilizzo"))
                    for p in (stato.get("pensieri") or [])
                ),
                tuple(
                    (r.get("timestamp"), r.get("query"),
                     len(str(r.get("risultato") or "")))
                    for r in (stato.get("ricerche") or [])
                ),
                tuple(
                    (p.get("url"), p.get("stato"), p.get("motivo_visita"),
                     p.get("informazione_valida"), p.get("valutazione"),
                     len(str(p.get("contenuto") or "")),
                     tuple((i.get("url"), i.get("stato"))
                           for i in (p.get("immagini_individuate") or [])))
                    for p in (stato.get("pagine") or [])
                ),
                tuple(
                    (o.get("url"), o.get("descrizione"))
                    for o in (stato.get("osservazioni") or [])
                ),
                tuple(
                    (v.get("url"), v.get("stato"))
                    for v in (stato.get("risultati") or [])
                ),
            )
        except Exception:
            return
        if firma == self._firma_ricerca_web:
            return
        self._firma_ricerca_web = firma
        stato_sessione = str(stato.get("stato") or "INATTIVA")
        self.titolo_ricerca_web.setText(
            "TITOLO DELLA RICERCA · " + (titolo_ricerca or "Titolo non registrato")
        )
        self.stato_ricerca_web.setText(
            "RICERCA IN CORSO" if stato_sessione == "IN_CORSO"
            else "RICERCA CONCLUSA" if stato_sessione == "CONCLUSA"
            else "RICERCA INTERROTTA" if stato_sessione == "INTERROTTA"
            else "In attesa di una ricerca"
        )
        if stato_sessione == "INATTIVA":
            self.ricerca_pensieri.setHtml(
                "<p>Isola non ha ancora avviato una sessione di ricerca.</p>"
                "<p>Quando sarà in Biblioteca e deciderà di approfondire "
                "qualcosa, qui compariranno le sue motivazioni e le sue domande.</p>"
            )
            self.ricerca_esplorazione.clear()
            self.ricerca_fonti.clear()
            self._pagine_vista_ricerca_web = []
            self.ricerca_immagini.clear()
            return

        import html
        pensieri_html = []
        self._vista_pensieri_ricerca_web = vista_id
        aperti = getattr(self, "_pensieri_ricerca_web_aperti", set())
        pensieri = stato.get("pensieri") or [{
            "timestamp": stato.get("iniziata_il", ""),
            "motivazione": stato.get("motivazione", ""),
            "domande": stato.get("domande", ""),
            "utilizzo": stato.get("utilizzo", ""),
        }]
        for indice, pensiero in enumerate(pensieri):
            timestamp = str(pensiero.get("timestamp") or "").strip()
            ora = timestamp
            if timestamp:
                try:
                    data_ora = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
                    if data_ora.tzinfo is not None:
                        data_ora = data_ora.astimezone()
                    ora = data_ora.strftime("%d/%m/%Y · %H:%M")
                except (TypeError, ValueError, OverflowError):
                    ora = timestamp
            testo = "\n".join(
                str(pensiero.get(campo) or "").strip()
                for campo in ("motivazione", "domande", "utilizzo")
                if str(pensiero.get(campo) or "").strip()
            )
            if not testo:
                continue
            testo_html = html.escape(testo).replace("\n", "<br>")
            chiave = (vista_id, indice)
            aperto = chiave in aperti
            anteprima = " ".join(testo.split())
            if len(anteprima) > 150:
                anteprima = anteprima[:147].rstrip() + "…"
            freccia = "▾" if aperto else "▸"
            numero_sessione = pensiero.get("sessione_numero")
            etichetta_sessione = (
                f" · SESSIONE {html.escape(str(numero_sessione))}"
                if pensiero.get("inizio_sessione") and numero_sessione else ""
            )
            contenuto = (
                f"<div style='padding:9px 11px;color:#e3e7ea;line-height:1.3'>"
                f"{testo_html}</div>"
                if aperto else
                f"<div style='padding:7px 11px;color:#aab5c0;line-height:1.3'>"
                f"{html.escape(anteprima)}</div>"
            )
            pensieri_html.append(
                "<table width='100%' cellspacing='0' cellpadding='0' "
                "style='background:#263442;border:1px solid #394957;"
                "border-radius:8px;margin:0 0 8px 0;'>"
                "<tr><td style='padding:8px 11px;border-bottom:1px solid #394957;'>"
                f"<a href='isola-pensiero:{indice}' "
                "style='color:#e5ad55;text-decoration:none;font-weight:600;'>"
                f"{freccia} &nbsp; {html.escape(ora)}{etichetta_sessione}</a>"
                "</td></tr><tr><td>"
                f"{contenuto}</td></tr></table>"
            )
        barra_pensieri = self.ricerca_pensieri.verticalScrollBar()
        posizione_precedente = barra_pensieri.value()
        era_in_fondo = barra_pensieri.maximum() - posizione_precedente <= 24
        self.ricerca_pensieri.setHtml(
            "".join(pensieri_html) if pensieri_html else
            "<p style='color:#aab4bd'>La sessione è iniziata. Isola non ha ancora registrato una riflessione.</p>"
        )
        if era_in_fondo:
            barra_pensieri.setValue(barra_pensieri.maximum())
        else:
            barra_pensieri.setValue(posizione_precedente)

        # Esplorazione: schede editoriali compatte, con dati e associazioni invariati.
        parti = ["<html><body style='margin:0;padding:10px 12px;background:#1d252e'>"]
        osservazioni = list(stato.get("osservazioni") or [])
        osservazioni_usate = set()

        def _chiave_url_esplorazione(valore: Any) -> str:
            return str(valore or "").strip().rstrip("/").casefold()

        def _testo_esplorazione(valore: Any) -> str:
            return html.escape(str(valore or "")).replace("\n", "<br>")

        esiti_esplorazione = {
            "TROVATA": ("INFORMAZIONE TROVATA", "#7cd4a0", "#20392f"),
            "PARZIALE": ("RISCONTRO PARZIALE", "#d7a34a", "#3b3020"),
            "NON_TROVATA": ("NON TROVATA", "#aab4bd", "#303943"),
            "IN_ATTESA": ("IN ATTESA", "#aab4bd", "#303943"),
            "NON_CONSULTABILE": ("NON CONSULTABILE", "#e08a8a", "#422b30"),
        }
        pagine_esplorate = list(stato.get("pagine") or [])
        if pagine_esplorate:
            parti.append(
                "<p style='margin:2px 2px 12px;color:#aab4bd;font-size:small'>"
                f"{len(pagine_esplorate)} PAGINE NEL PERCORSO DI RICERCA"
                "</p>"
            )
        for indice, pagina in enumerate(pagine_esplorate, 1):
            url_testo = str(pagina.get("url") or pagina.get("url_richiesto") or "").strip()
            url = html.escape(url_testo, quote=True)
            titolo_testo = str(pagina.get("titolo") or f"Pagina {indice}").strip()
            titolo = html.escape(titolo_testo)
            dominio_match = re.match(r"^https?://([^/:?#]+)", url_testo, re.I)
            dominio = dominio_match.group(1).lower().removeprefix("www.") if dominio_match else "Sito web"
            stato_pagina = str(pagina.get("stato") or "NON_CONSULTATA").upper()
            valutazione = str(pagina.get("valutazione") or "IN_ATTESA").upper()
            if stato_pagina != "CONSULTATA":
                esito, colore_esito, sfondo_esito = esiti_esplorazione["NON_CONSULTABILE"]
            else:
                esito, colore_esito, sfondo_esito = esiti_esplorazione.get(
                    valutazione, esiti_esplorazione["IN_ATTESA"]
                )
            timestamp = str(
                pagina.get("consultata_il") or pagina.get("timestamp")
                or pagina.get("visitata_il") or ""
            ).strip()
            ora = ""
            if timestamp:
                try:
                    data_ora = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
                    if data_ora.tzinfo is not None:
                        data_ora = data_ora.astimezone()
                    ora = data_ora.strftime("%d/%m · %H:%M")
                except (TypeError, ValueError, OverflowError):
                    ora = timestamp
            intestazione = (
                f"<span style='color:#d7a34a;font-weight:600'>PAGINA {indice:02d}</span>"
                f" &nbsp; <span style='color:#aab4bd'>{html.escape(dominio)}</span>"
                + (f" &nbsp; <span style='color:#7f8b96'>{html.escape(ora)}</span>" if ora else "")
            )
            titolo_link = (
                f"<a href='{url}' style='color:#edf0f2;text-decoration:none'>{titolo}</a>"
                if url else f"<span style='color:#edf0f2'>{titolo}</span>"
            )
            motivo = _testo_esplorazione(pagina.get("motivo_visita") or "Motivo non registrato.")
            informazione_testo = str(pagina.get("informazione_valida") or "").strip()
            if stato_pagina != "CONSULTATA":
                titolo_informazione = "ESITO DELLA CONSULTAZIONE"
                if not informazione_testo:
                    informazione_testo = "La pagina non è stata consultabile."
                colore_informazione = "#e08a8a"
                bordo_informazione = "#e08a8a"
            else:
                titolo_informazione = "INFORMAZIONE VALIDA"
                if not informazione_testo:
                    informazione_testo = "Non è stata registrata un'informazione valida."
                    titolo_informazione = "NESSUNA INFORMAZIONE VALIDA REGISTRATA"
                colore_informazione = "#d7a34a"
                bordo_informazione = "#d7a34a"
            informazione = _testo_esplorazione(informazione_testo)
            parti.append(
                "<table width='100%' cellspacing='0' cellpadding='0' "
                "style='margin:0 0 13px;background-color:#26323d'>"
                "<tr><td style='padding:11px 13px 9px;border-bottom:1px solid #35424e'>"
                f"<p style='margin:0 0 7px;font-size:small'>{intestazione}</p>"
                f"<p style='margin:0;font-size:medium;font-weight:600;line-height:1.4'>{titolo_link}</p>"
                "</td></tr>"
                "<tr><td style='padding:10px 13px 4px'>"
                f"<table cellspacing='0' cellpadding='4'><tr><td bgcolor='{sfondo_esito}'>"
                f"<span style='color:{colore_esito};font-size:small;font-weight:600'>{esito}</span>"
                "</td></tr></table>"
                "<p style='margin:9px 0 4px;color:#d7a34a;font-size:small;font-weight:600'>PERCHÉ È STATA VISITATA</p>"
                f"<p style='margin:0 0 11px;color:#b9c2ca;font-size:small;line-height:1.5'>{motivo}</p>"
                "</td></tr>"
                "<tr><td style='padding:0 13px 13px'>"
                "<table width='100%' cellspacing='0' cellpadding='8' "
                f"style='background-color:#202a33;border-left:3px solid {bordo_informazione}'>"
                "<tr><td>"
                f"<p style='margin:0 0 5px;color:{colore_informazione};font-size:small;font-weight:600'>{titolo_informazione}</p>"
                f"<p style='margin:0;color:#edf0f2;line-height:1.55'>{informazione}</p>"
                "</td></tr></table>"
                "</td></tr>"
            )
            elementi_secondari = []
            for immagine in pagina.get("immagini_individuate") or []:
                if not isinstance(immagine, dict):
                    continue
                url_immagine_testo = str(immagine.get("url") or "").strip()
                url_immagine = html.escape(url_immagine_testo, quote=True)
                descrizione_testo = str(
                    immagine.get("caption") or immagine.get("alt")
                    or url_immagine_testo or "Immagine della pagina"
                ).strip()
                descrizione = _testo_esplorazione(descrizione_testo)
                stato_img = str(immagine.get("stato") or "").upper()
                etichetta_img = "Osservata" if stato_img == "OSSERVATA" else "Non osservata"
                colore_img = "#7cd4a0" if stato_img == "OSSERVATA" else "#aab4bd"
                link_immagine = (
                    f"<a href='{url_immagine}' style='color:#d7a34a;text-decoration:none'>{descrizione}</a>"
                    if url_immagine else descrizione
                )
                elementi_secondari.append(
                    f"<p style='margin:3px 0;color:#b9c2ca;font-size:small'>"
                    f"▸ {link_immagine} <span style='color:{colore_img}'>· {etichetta_img}</span></p>"
                )
                chiave_immagine = _chiave_url_esplorazione(url_immagine_testo)
                for indice_osservazione, osservazione in enumerate(osservazioni):
                    if indice_osservazione in osservazioni_usate:
                        continue
                    if _chiave_url_esplorazione(osservazione.get("url")) != chiave_immagine or not chiave_immagine:
                        continue
                    descrizione_osservazione = _testo_esplorazione(osservazione.get("descrizione") or "")
                    if descrizione_osservazione:
                        elementi_secondari.append(
                            f"<p style='margin:4px 0 7px 12px;color:#aab4bd;font-size:small;line-height:1.5'>"
                            f"{descrizione_osservazione}</p>"
                        )
                    osservazioni_usate.add(indice_osservazione)
            if elementi_secondari:
                parti.append(
                    "<tr><td style='padding:8px 13px 11px;border-top:1px solid #35424e'>"
                    "<p style='margin:0 0 5px;color:#aab4bd;font-size:small;font-weight:600'>"
                    "IMMAGINI E OSSERVAZIONI</p>"
                    + "".join(elementi_secondari) +
                    "</td></tr>"
                )
            parti.append("</table>")

        osservazioni_orfane = [
            (indice, voce) for indice, voce in enumerate(osservazioni)
            if indice not in osservazioni_usate
        ]
        if osservazioni_orfane:
            parti.append(
                "<table width='100%' cellspacing='0' cellpadding='9' "
                "style='margin:3px 0 12px;background-color:#26323d'>"
                "<tr><td><p style='margin:0 0 7px;color:#d7a34a;font-size:small;font-weight:600'>"
                "ALTRE OSSERVAZIONI VISIVE</p>"
            )
            for indice, osservazione in osservazioni_orfane:
                url_testo = str(osservazione.get("url") or "").strip()
                url = html.escape(url_testo, quote=True)
                descrizione = _testo_esplorazione(osservazione.get("descrizione") or "")
                riferimento = f"<a href='{url}' style='color:#d7a34a'>Apri immagine originale</a>" if url else "Osservazione visiva"
                parti.append(
                    f"<p style='margin:0 0 8px;color:#b9c2ca;font-size:small;line-height:1.5'>"
                    f"{riferimento}<br>{descrizione}</p>"
                )
            parti.append("</td></tr></table>")
        parti.append("</body></html>")
        self.ricerca_esplorazione.setHtml(
            "".join(parti) if len(parti) > 2 else
            "<html><body style='margin:0;padding:16px;color:#aab4bd'>"
            "<p style='font-size:medium;color:#d7a34a'>L'esplorazione sta prendendo forma.</p>"
            "<p>La sessione è iniziata. Isola non ha ancora registrato pagine o osservazioni.</p>"
            "</body></html>"
        )

        # Fonti e riferimenti: aggrega i risultati di ricerca, distingue le
        # pagine realmente consultate e conserva i riferimenti alle immagini.
        def _chiave_fonte(valore: Any) -> str:
            testo = str(valore or "").strip()
            testo = re.sub(r"#.*$", "", testo)
            return testo.rstrip("/").casefold()

        pagine = list(stato.get("pagine") or [])
        fonti = list(stato.get("risultati") or stato.get("fonti") or [])
        stati_pagine = {}
        for pagina in pagine:
            if not isinstance(pagina, dict):
                continue
            stato_pagina = str(pagina.get("stato") or "").upper()
            for campo in ("url", "url_richiesto"):
                chiave = _chiave_fonte(pagina.get(campo))
                if chiave:
                    stati_pagine[chiave] = stato_pagina
        fonti_uniche = {}
        for fonte in fonti:
            if not isinstance(fonte, dict):
                continue
            url_fonte = str(fonte.get("url") or "").strip()
            chiave = _chiave_fonte(url_fonte)
            if not chiave:
                continue
            precedente = fonti_uniche.get(chiave)
            if precedente is None:
                fonti_uniche[chiave] = dict(fonte)
            else:
                for campo in ("titolo", "snippet", "query"):
                    if not precedente.get(campo) and fonte.get(campo):
                        precedente[campo] = fonte[campo]
        # Le pagine lette sono fonti a tutti gli effetti, anche quando il
        # motore di ricerca non aveva restituito una voce corrispondente.
        for pagina in pagine:
            if not isinstance(pagina, dict):
                continue
            url_pagina = str(pagina.get("url") or pagina.get("url_richiesto") or "").strip()
            chiave = _chiave_fonte(url_pagina)
            if not chiave:
                continue
            fonte = fonti_uniche.setdefault(chiave, {})
            for campo_pagina, campo_fonte in (("titolo", "titolo"),):
                if pagina.get(campo_pagina) and not fonte.get(campo_fonte):
                    fonte[campo_fonte] = pagina[campo_pagina]
            if not fonte.get("snippet"):
                fonte["snippet"] = (
                    pagina.get("informazione_valida")
                    or pagina.get("motivo_visita")
                    or ""
                )
            fonte.setdefault("url", url_pagina)
            fonte["stato_pagina"] = str(pagina.get("stato") or "").upper()

        consultate_html = []
        trovate_html = []
        non_consultabili_html = []
        self._fonti_vista_ricerca_web = []
        for chiave, fonte in fonti_uniche.items():
            url_testo = str(fonte.get("url") or "").strip()
            url = html.escape(url_testo, quote=True)
            titolo_testo = str(fonte.get("titolo") or url_testo).strip()
            titolo = html.escape(titolo_testo)
            snippet = _testo_esplorazione(fonte.get("snippet") or "")
            query = _testo_esplorazione(fonte.get("query") or "")
            indice_fonte = len(self._fonti_vista_ricerca_web)
            self._fonti_vista_ricerca_web.append({
                "url": url_testo, "titolo": titolo_testo,
                "snippet": str(fonte.get("snippet") or ""),
            })
            try:
                gia_preferito = bool(
                    self.preferiti_web is not None
                    and self.preferiti_web.contiene_url(url_testo)
                )
            except Exception as errore:
                LOGGER.warning("Verifica preferito per una fonte non riuscita: %s", errore)
                gia_preferito = False
            azione_preferito = (
                "<span style='color:#7cd4a0'>★ Nei preferiti</span>"
                if gia_preferito else
                f"<a href='isola-preferito-aggiungi:{indice_fonte}' "
                "style='color:#d7a34a;text-decoration:none'>＋ Aggiungi ai preferiti</a>"
            )
            stato_pagina = stati_pagine.get(chiave) or str(fonte.get("stato_pagina") or "").upper()
            if stato_pagina:
                stato_fonte = "CONSULTATA" if stato_pagina == "CONSULTATA" else "TROVATA_NON_APERTA"
            else:
                stato_fonte = (
                    "CONSULTATA"
                    if str(fonte.get("stato") or "").upper() == "CONSULTATA"
                    else "TROVATA_NON_APERTA"
                )
            voce_html = (
                f"<div style='margin:0 0 12px;padding:0 0 10px;border-bottom:1px solid #2a323c'>"
                f"<a href='{url}' style='color:#e3e7ea;text-decoration:none;font-weight:600'>{titolo}</a>"
                + (f"<p style='margin:4px 0;color:#aab4bd;font-size:small'>{query}</p>" if query else "")
                + (f"<p style='margin:4px 0;color:#aab4bd;font-size:small;line-height:1.45'>{snippet}</p>" if snippet else "")
                + f"<p style='margin:5px 0;font-size:small'>{azione_preferito}</p>"
                + "</div>"
            )
            if stato_fonte == "CONSULTATA":
                consultate_html.append(voce_html)
            elif stato_pagina in {"NON_CONSULTATA", "NON_CONSULTABILE"}:
                non_consultabili_html.append(voce_html)
            else:
                trovate_html.append(voce_html)
        sezioni_fonti = ["<html><body style='margin:0;padding:14px 16px'>"]
        sezioni_fonti.append("<h3 style='margin:0 0 12px;color:#d7a34a'>Consultate</h3>")
        sezioni_fonti.extend(consultate_html or ["<p style='color:#aab4bd'>Nessuna pagina consultata registrata.</p>"])
        sezioni_fonti.append("<h3 style='margin:18px 0 12px;color:#d7a34a'>Trovate non aperte</h3>")
        sezioni_fonti.extend(trovate_html or ["<p style='color:#aab4bd'>Nessun altro risultato trovato.</p>"])
        sezioni_fonti.append("<h3 style='margin:18px 0 12px;color:#d7a34a'>Non consultabili</h3>")
        sezioni_fonti.extend(non_consultabili_html or ["<p style='color:#aab4bd'>Nessuna pagina non consultabile registrata.</p>"])
        sezioni_fonti.append("</body></html>")
        self.ricerca_fonti.setHtml("".join(sezioni_fonti))
        self._pagine_vista_ricerca_web = pagine
        self._aggiorna_preferiti_web()
        self._aggiorna_immagini_ricerca_web(pagine)


    def _pagina_attivita(self, titolo: str, stanza: str,
                         descrizione: str) -> QWidget:
        """Contenitore iniziale di un'attività autonoma, senza worker."""
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        card = QFrame()
        card.setObjectName("card")
        contenuto = QVBoxLayout(card)
        contenuto.setContentsMargins(24, 24, 24, 24)
        contenuto.setSpacing(12)

        intestazione = QLabel(titolo)
        intestazione.setStyleSheet(
            f"font-size: 24px; font-weight: 700; color: {QT_ACCENTO};")
        luogo = QLabel(f"AMBIENTE: {stanza.upper()}")
        luogo.setObjectName("titolo_card")
        testo = QLabel(descrizione)
        testo.setWordWrap(True)
        testo.setObjectName("valore")
        attesa = QLabel(
            "Pagina pronta. Le funzionalità di questa attività "
            "verranno sviluppate in una fase successiva.")
        attesa.setWordWrap(True)
        attesa.setObjectName("nota_card")

        contenuto.addWidget(intestazione)
        contenuto.addWidget(luogo)
        contenuto.addWidget(testo)
        contenuto.addSpacing(12)
        contenuto.addWidget(attesa)
        contenuto.addStretch()
        layout.addWidget(card, 1)
        return pagina

    def _cambia_pagina_principale(self, indice: int) -> None:
        """Mostra Chat o una delle tre pagine autonome."""
        if not 0 <= int(indice) < self.pagine_principali.count():
            return
        self.pagine_principali.setCurrentIndex(int(indice))
        self.setWindowTitle(
            "Isola // " + ("Motore Cognitivo" if indice == 0 else
                           ("Giardino delle Possibilità", "Codice", "Web")[indice - 1])
            + " (Qt)"
        )

    def _sezione(self, titolo: str, contenuto: QWidget,
                 espandi: bool = False,
                 nota: Optional[QLabel] = None,
                 controllo: Optional[QWidget] = None) -> QFrame:
        """Card con titolo ambra in maiuscolo (le SEZ-* della CTk)."""
        box = QFrame()
        box.setObjectName("card")
        lay = QVBoxLayout(box)
        lay.setContentsMargins(16, 14, 16, 14)
        lay.setSpacing(10)
        riga = QHBoxLayout()
        et = QLabel(titolo)
        et.setObjectName("titolo_card")
        riga.addWidget(et)
        riga.addStretch()
        if nota is not None:
            riga.addWidget(nota)
        if controllo is not None:
            riga.addWidget(controllo)
        lay.addLayout(riga)
        lay.addWidget(contenuto, 1 if espandi else 0)
        return box

    def _lista(self) -> QScrollArea:
        """Pagina scorrevole per una tab; il layout sta in widget()._lay."""
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        w = QWidget()
        w.setObjectName("fondo_lista")
        lay = QVBoxLayout(w)
        lay.setContentsMargins(2, 4, 6, 4)
        lay.setSpacing(8)
        lay.addStretch()
        w._lay = lay
        area.setWidget(w)
        return area

    @staticmethod
    def _svuota(lay) -> None:
        while lay.count():
            item = lay.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

    def _scheda(self, testo: str, striscia: str, date: str = "",
                spenta: bool = False,
                selezionabile: bool = False) -> QFrame:
        """Scheda scura con striscia colorata a sinistra."""
        f = QFrame()
        f.setObjectName("scheda")
        h = QHBoxLayout(f)
        h.setContentsMargins(0, 0, 12, 0)
        h.setSpacing(11)
        barra = QFrame()
        barra.setFixedWidth(3)
        barra.setStyleSheet(f"background: {striscia}; border-radius: 1px;")
        h.addWidget(barra)
        v = QVBoxLayout()
        v.setContentsMargins(0, 10, 0, 10)
        v.setSpacing(4)
        t = QLabel(testo)
        t.setObjectName("scheda_testo")
        t.setWordWrap(True)
        # In una QScrollArea il testo lungo deve potersi restringere alla
        # larghezza disponibile, altrimenti il sizeHint puo' tagliare
        # il contenuto sul bordo destro invece di mandarlo a capo.
        t.setMinimumWidth(0)
        t.setSizePolicy(QSizePolicy.Policy.Ignored,
                        QSizePolicy.Policy.Preferred)
        t.setTextFormat(Qt.TextFormat.PlainText)
        if selezionabile:
            t.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse)
        if spenta:
            t.setProperty("spenta", "true")
        v.addWidget(t)
        if date:
            d = QLabel(date)
            d.setObjectName("scheda_date")
            d.setWordWrap(True)
            if selezionabile:
                d.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse)
            v.addWidget(d)
        h.addLayout(v, 1)
        return f

    def _titolo_gruppo(self, testo: str, colore: str) -> QLabel:
        et = QLabel(testo)
        et.setObjectName("gruppo")
        et.setStyleSheet(f"color: {colore};")
        return et

    def _costruisci_pillole(self) -> None:
        """Le stanze per riga: ISOLA (sola lettura) e EMI (cliccabile)."""
        for chi, etichetta in (("isola", "Isola"), ("emi", "Emi")):
            riga = QHBoxLayout()
            riga.setSpacing(10)
            et = QLabel(etichetta)
            et.setObjectName("chi")
            et.setFixedWidth(40)
            et.setAlignment(Qt.AlignmentFlag.AlignLeft
                            | Qt.AlignmentFlag.AlignTop)
            et.setContentsMargins(0, 3, 0, 0)
            riga.addWidget(et)
            contenitore = QWidget()
            flow = FlowLayout(contenitore, 6, 6)
            for room_id, room_label, _kw in HOUSE_ROOMS:
                p = Pillola(room_label, cliccabile=(chi == "emi"))
                if chi == "emi":     # Isola si muove col motore azioni
                    p.cliccata.connect(
                        lambda r=room_id: self._set_stanza("emi", r))
                self._pillole[chi][room_id] = p
                flow.addWidget(p)
            riga.addWidget(contenitore, 1)
            self._righe_casa.addLayout(riga)

    # ------------------------------------------------------------------
    # chat a fumetti + indicatore + scrittura progressiva
    # ------------------------------------------------------------------
    @staticmethod
    def _aggiorna_testo_fumetto(f: QLabel) -> None:
        """Applica il testo visibile finora al fumetto (con eventuale markup)."""
        if getattr(f, "_usa_html", False):
            f.setText(_html_da_segmenti(getattr(f, "_segmenti_visibili", [])))
        else:
            f.setText(getattr(f, "_testo_visibile", ""))

    def _percorso_avatar_locale(
        self, nome: str, origine: str = "non_specificata"
    ) -> Optional[Path]:
        """Abbina la descrizione ai nomi immagine con caratteristiche distinte."""
        caratteri_input = len(nome) if isinstance(nome, str) else 0
        parole_input = len(nome.split()) if isinstance(nome, str) else 0
        self._avatar_tag_riconosciuti = []
        self._avatar_fallback = True
        try:
            if (
                not isinstance(nome, str) or not nome.strip()
                or "\n" in nome or "\r" in nome or "]]" in nome
            ):
                LOGGER.info(
                    "Ritratto Isola diagnostica: origine=%s input_caratteri=%d "
                    "input_parole=%d esito=descrizione_non_valida",
                    origine, caratteri_input, parole_input,
                )
                return None

            cartella = Path(self.ctrl.cognizione.uploads_dir) / "volto"
            estensioni = {".jpg", ".jpeg", ".png"}
            richiesto = nome.strip()

            # Compatibilità con i vecchi marcatori che contenevano un nome file.
            if Path(richiesto).suffix.lower() in estensioni:
                diretto = cartella / richiesto
                if (Path(richiesto).name == richiesto
                        and diretto.is_file() and diretto.parent == cartella):
                    if diretto.stem.casefold() == "base":
                        self._avatar_tag_riconosciuti = []
                        self._avatar_fallback = True
                    else:
                        campi_avatar = {
                            "occhi", "bocca", "mano", "oggetto", "azione", "capelli"
                        }
                        self._avatar_tag_riconosciuti = [
                            segmento
                            for segmento in diretto.stem.split("_")
                            if segmento.partition("-")[0].casefold() in campi_avatar
                            and "-" in segmento
                        ]
                        self._avatar_ultimi_tag = list(
                            self._avatar_tag_riconosciuti
                        )
                        self._avatar_ultimo_file_tag = diretto.name
                        self._avatar_fallback = False
                    return diretto
                return None

            stop = {
                "una", "uno", "un", "con", "che", "per", "del", "della",
                "delle", "degli", "dei", "nel", "nella", "nello", "sul",
                "sulla", "sulle", "il", "lo", "la", "i", "gli", "le",
                "e", "o", "di", "da", "in", "a", "al", "alla", "alle",
                "come", "molto", "proprio", "viso", "volto", "espressione",
                "ritratto", "persona", "aspetto", "postura", "gesto",
            }

            def parole(testo: str) -> list[str]:
                normalizzato = unicodedata.normalize("NFKD", testo.casefold())
                normalizzato = "".join(
                    carattere for carattere in normalizzato
                    if not unicodedata.combining(carattere)
                )
                return [
                    parola for parola in re.findall(r"[a-z]+", normalizzato)
                    if len(parola) >= 3 and parola not in stop
                ]

            # Riduce flessioni italiane comuni senza introdurre sinonimi
            # o un vocabolario semantico prefissato.
            suffissi = (
                "amente", "emente", "issime", "issimi", "issimo", "issima",
                "azioni", "azione", "imenti", "imento",
                "ando", "endo", "are", "ere", "ire",
                "ati", "ate", "ato", "ata", "uti", "ute", "uto", "uta",
                "iti", "ite", "ito", "ita", "anti", "ante", "enti", "ente",
                "ose", "osi", "osa", "oso", "mente", "i", "e", "o", "a",
            )

            def radice(parola: str) -> str:
                for suffisso in suffissi:
                    residuo = len(parola) - len(suffisso)
                    minimo = 3 if len(suffisso) == 1 else 4
                    if parola.endswith(suffisso) and residuo >= minimo:
                        return parola[:-len(suffisso)]
                return parola

            termini = list(dict.fromkeys(parole(richiesto)))
            if not termini:
                LOGGER.info(
                    "Ritratto Isola diagnostica: origine=%s input_caratteri=%d "
                    "input_parole=%d termini_utili=0 esito=nessun_termine",
                    origine, caratteri_input, parole_input,
                )
                return None

            basi = (
                cartella / "base.jpg",
                cartella / "base.jpeg",
                cartella / "base.png",
            )
            candidati = sorted(
                (
                    p for p in cartella.iterdir()
                    if p.is_file() and p.suffix.lower() in estensioni
                    and p.stem.casefold() != "base"
                ),
                key=lambda p: p.name.casefold(),
            )

            # La rarità aumenta il peso informativo, ma non elimina da sola
            # un candidato che condivide caratteristiche pertinenti.
            frequenze = {}
            termini_per_file = {}
            for percorso in candidati:
                termini_file = set(parole(re.sub(r"\d+", " ", percorso.stem)))
                if not termini_file:
                    continue
                termini_per_file[percorso] = termini_file
                for termine in termini_file:
                    frequenze[termine] = frequenze.get(termine, 0) + 1

            numero_file = max(1, len(termini_per_file))
            pesi = {
                termine: 1.0 + (
                    (numero_file + 1) / (frequenza + 1)
                ) ** 0.5
                for termine, frequenza in frequenze.items()
            }

            classifiche = []
            match_grezzi = 0
            candidati_con_match = 0
            candidati_scartati_soglia = 0

            for percorso, termini_file in termini_per_file.items():
                # Ogni radice del nome file può contribuire una sola volta,
                # anche se più parole della descrizione la intercettano.
                migliori_per_radice = {}
                for candidato in termini_file:
                    migliore = 0.0
                    for termine in termini:
                        if termine == candidato:
                            qualita = 1.0
                        elif radice(termine) == radice(candidato):
                            qualita = 0.94
                        else:
                            # Nessun matching per prefisso o somiglianza fuzzy.
                            qualita = 0.0
                        if qualita > migliore:
                            migliore = qualita
                    if migliore > 0:
                        chiave_radice = radice(candidato)
                        precedente = migliori_per_radice.get(chiave_radice)
                        if precedente is None or migliore > precedente[0]:
                            migliori_per_radice[chiave_radice] = (
                                migliore, candidato
                            )

                if migliori_per_radice:
                    candidati_con_match += 1
                    match_grezzi += len(migliori_per_radice)

                radici_file = {radice(termine) for termine in termini_file}
                radici_riconosciute = set(migliori_per_radice)
                caratteristiche = len(radici_riconosciute)
                if not caratteristiche:
                    continue

                punteggio_match = 0.0
                forti = 0
                esatte = 0
                riconosciuti = set()
                for qualita, termine_file in migliori_per_radice.values():
                    riconosciuti.add(termine_file)
                    peso = pesi.get(termine_file, 1.0)
                    punteggio_match += peso * qualita
                    if qualita >= 0.90:
                        forti += 1
                    if qualita == 1.0:
                        esatte += 1

                # I dettagli distintivi non confermati abbassano il ranking,
                # ma non cancellano a priori un candidato altrimenti pertinente.
                pesi_per_radice = {}
                for termine_file in termini_file:
                    radice_file = radice(termine_file)
                    pesi_per_radice[radice_file] = max(
                        pesi_per_radice.get(radice_file, 0.0),
                        pesi.get(termine_file, 1.0),
                    )
                peso_totale_file = sum(pesi_per_radice.values())
                penalita = sum(
                    min(2.0, (peso - 1.0) * 0.20)
                    for radice_file, peso in pesi_per_radice.items()
                    if peso >= 5.0 and radice_file not in radici_riconosciute
                )
                punteggio_netto = max(0.0, punteggio_match - penalita)
                copertura_pesata = (
                    punteggio_match / peso_totale_file
                    if peso_totale_file else 0.0
                )

                # Nel fallback narrativo servono sempre due caratteristiche.
                # Nel marker/tool, i file composti ne richiedono due; un file
                # mono-termine può essere selezionato con un solo riscontro.
                minimo_caratteristiche = (
                    2 if origine == "fallback_risposta"
                    or len(radici_file) > 1 else 1
                )
                if caratteristiche < minimo_caratteristiche:
                    candidati_scartati_soglia += 1
                    continue

                classifiche.append((
                    punteggio_netto, caratteristiche, copertura_pesata,
                    forti, esatte, percorso, frozenset(termini_file),
                    frozenset(riconosciuti), punteggio_match, penalita,
                ))

            if not classifiche:
                scelto = next((p for p in basi if p.is_file()), None)
                LOGGER.info(
                    "Ritratto Isola diagnostica: origine=%s input_caratteri=%d "
                    "input_parole=%d termini_utili=%d match_grezzi=%d "
                    "candidati_con_match=%d candidati_scartati_soglia=%d "
                    "esito=nessuna_corrispondenza fallback=%s candidati=%d",
                    origine, caratteri_input, parole_input, len(termini),
                    match_grezzi, candidati_con_match,
                    candidati_scartati_soglia,
                    scelto.name if scelto else "assente", len(candidati),
                )
                self._avatar_fallback = True
                return scelto

            classifiche.sort(
                key=lambda voce: (
                    voce[0], voce[1], voce[2], voce[3], voce[4],
                    voce[5].name.casefold(),
                ),
                reverse=True,
            )
            punteggio_netto, caratteristiche, quota_pesata, forti, esatte, migliore, _, _, punteggio_match, penalita = classifiche[0]
            if punteggio_netto < 2.0:
                scelto = next((p for p in basi if p.is_file()), None)
                parole_riconosciute = sorted(classifiche[0][7])
                LOGGER.info(
                    "Ritratto Isola diagnostica: origine=%s input_caratteri=%d "
                    "input_parole=%d termini_utili=%d caratteristiche=%d "
                    "parole_archivio=%s punteggio_netto=%.2f penalita=%.2f "
                    "esito=riscontro_insufficiente fallback=%s candidati=%d",
                    origine, caratteri_input, parole_input, len(termini),
                    caratteristiche,
                    ",".join(parole_riconosciute) or "nessuna",
                    punteggio_netto, penalita,
                    scelto.name if scelto else "assente", len(candidati),
                )
                self._avatar_fallback = True
                return scelto

            chiave_classifica = classifiche[0][:5]
            pari = sorted(
                (
                    voce for voce in classifiche
                    if voce[:5] == chiave_classifica
                ),
                key=lambda voce: voce[5].name.casefold(),
            )
            if len(pari) == 1:
                scelto = migliore
            else:
                # La chiave dipende dalla famiglia di immagini in parità,
                # non dalle parole esatte usate da Gemma in questo turno.
                comuni = set(pari[0][6])
                for voce in pari[1:]:
                    comuni.intersection_update(voce[6])
                chiave = (
                    " ".join(sorted(comuni))
                    or "|".join(voce[5].stem.casefold() for voce in pari)
                )
                precedente = self._avatar_ultima_variante.get(chiave)
                indice = next(
                    (i for i, voce in enumerate(pari)
                     if voce[5].name.casefold() == str(precedente or "").casefold()),
                    -1,
                )
                scelto = pari[(indice + 1) % len(pari)][5]

            if len(pari) == 1:
                chiave = " ".join(sorted(termini_per_file.get(scelto, set())))
            self._avatar_ultima_variante[chiave] = scelto.name
            voce_scelta = next(
                voce for voce in pari
                if voce[5].name.casefold() == scelto.name.casefold()
            ) if len(pari) > 1 else classifiche[0]
            # Espone le parole effettivamente estratte dalla risposta che
            # hanno trovato riscontro nel nome del file selezionato. I TAG
            # descrittivi del JPG restano consultabili dal nome file stesso.
            termini_riconosciuti = sorted({
                termine for termine in termini
                if any(
                    termine == candidato or radice(termine) == radice(candidato)
                    for candidato in voce_scelta[6]
                )
            })
            self._avatar_tag_riconosciuti = termini_riconosciuti
            self._avatar_ultimi_tag = list(termini_riconosciuti)
            self._avatar_ultimo_file_tag = scelto.name
            self._avatar_fallback = False
            LOGGER.info(
                "Ritratto Isola diagnostica: origine=%s input_caratteri=%d "
                "input_parole=%d termini_utili=%d termini_riconosciuti=%d "
                "caratteristiche=%d match_grezzi=%d parole_archivio=%s "
                "scelto=%s corrispondenze=%d termini_forti=%d "
                "punteggio_match=%.2f penalita=%.2f punteggio_netto=%.2f "
                "copertura_pesata=%.2f candidati=%d",
                origine, caratteri_input, parole_input, len(termini),
                len(termini_riconosciuti), caratteristiche, match_grezzi,
                ",".join(termini_riconosciuti) or "nessuna",
                scelto.name, caratteristiche, forti, punteggio_match,
                penalita, punteggio_netto, quota_pesata, len(candidati),
            )
            return scelto
        except Exception:  # noqa: BLE001 — un ritratto non valido non blocca la chat
            LOGGER.exception("Risoluzione del ritratto Isola non riuscita")
            return None

    @staticmethod
    def _tag_avatar_da_nome_file(nome: str) -> list:
        """Recupera i cinque parametri dal filename per marker legacy/fallback."""
        stem = Path(str(nome or "")).stem.casefold()
        valori = {}
        for segmento in stem.split("_"):
            campo, separatore, valore = segmento.partition("-")
            if separatore and campo in {
                "occhi", "bocca", "mano", "oggetto", "azione"
            } and valore:
                valori[campo] = valore.replace("-", " ").strip()
        return [
            f"{etichetta}: {valori.get(campo, 'non specificato')}"
            for campo, etichetta in (
                ("occhi", "Occhi"), ("bocca", "Bocca"),
                ("mano", "Mano"), ("oggetto", "Oggetto"),
                ("azione", "Azione"),
            )
        ]

    def _avatar_isola(
        self, nome: Optional[str] = None, tag_chat: Optional[list] = None,
        tag_fallback: bool = False,
    ) -> Optional[QLabel]:
        """Carica il ritratto e i TAG conversazionali o il fallback dal filename."""
        try:
            richiesto = str(nome or self._avatar_selezionato_turno or "base.jpg")
            percorso = self._percorso_avatar_locale(richiesto)
            if percorso is None:
                self._avatar_tag_riconosciuti = []
                self._avatar_fallback = True
                percorso = self._percorso_avatar_locale("base.jpg")
            if percorso is None:
                return None
            if percorso.stem.casefold() == "base":
                self._avatar_tag_riconosciuti = []
                self._avatar_fallback = True
            chiave = percorso.name.casefold()
            pixmap = self._avatar_pixmap_cache.get(chiave)
            if pixmap is None:
                pixmap = QPixmap(str(percorso))
                if pixmap.isNull():
                    return None
                self._avatar_pixmap_cache[chiave] = pixmap
        except Exception:  # noqa: BLE001 — un ritratto non deve bloccare la chat
            return None

        avatar = QLabel()
        avatar.setObjectName("avatar_isola")
        avatar.setFixedSize(CHAT_AVATAR_SIZE, CHAT_AVATAR_SIZE)
        avatar.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        avatar.setPixmap(pixmap.scaled(
            QSize(CHAT_AVATAR_SIZE, CHAT_AVATAR_SIZE),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        ))
        avatar._avatar_nome_file = percorso.name
        avatar._avatar_tag_riconosciuti = list(
            tag_chat if tag_chat is not None
            else getattr(self, "_avatar_tag_chat_turno", [])
        )
        avatar._avatar_fallback = bool(
            getattr(self, "_avatar_fallback", False)
        )
        avatar._avatar_tag_fallback = bool(
            tag_fallback
            or getattr(self, "_avatar_origine_selezione", "") == "marker"
        )
        return avatar

    @staticmethod
    def _riempi_tag_avatar(layout: QVBoxLayout, termini: list,
                           fallback: bool = False) -> None:
        """Mostra i termini della risposta associati al ritratto selezionato."""
        while layout.count():
            elemento = layout.takeAt(0)
            widget = elemento.widget() if elemento is not None else None
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()
        valori = (["fallback"] if fallback else []) + list(termini or [])
        for termine in valori:
            etichetta = QLabel(str(termine))
            etichetta.setWordWrap(True)
            etichetta.setFixedWidth(CHAT_AVATAR_SIZE - 8)
            etichetta.setStyleSheet(
                f"color: {QT_VERDE}; border: 1px solid {QT_VERDE}; "
                "border-radius: 5px; padding: 1px 5px; "
                "font-size: 10px; background: transparent;"
            )
            layout.addWidget(etichetta)

    def _colonna_avatar(self, avatar: Optional[QLabel]) -> QWidget:
        """Ritratto e dettagli leggibili, senza modificare il matching."""
        colonna = QWidget()
        colonna.setObjectName("colonna_avatar_isola")
        colonna.setFixedWidth(CHAT_AVATAR_SIZE)
        layout = QVBoxLayout(colonna)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        immagine = avatar or QLabel()
        immagine.setObjectName("avatar_isola")
        immagine.setFixedSize(CHAT_AVATAR_SIZE, CHAT_AVATAR_SIZE)
        immagine.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        layout.addWidget(immagine, alignment=Qt.AlignmentFlag.AlignLeft)

        nome = QLabel(str(getattr(avatar, "_avatar_nome_file", "")))
        nome.setObjectName("avatar_nome_file")
        nome.setWordWrap(True)
        nome.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse)
        nome.setStyleSheet(
            f"color: {QT_VERDE}; font-family: 'Consolas'; font-size: 11px; "
            "font-weight: 600; background: transparent;"
        )
        layout.addWidget(nome)

        origine_tag = QLabel("CHAT · PAROLE RICONOSCIUTE")
        origine_tag.setObjectName("avatar_tag_origine")
        origine_tag.setStyleSheet(
            f"color: {QT_VERDE}; font-size: 9px; "
            "font-weight: 600; background: transparent;"
        )
        layout.addWidget(origine_tag)

        tags = QWidget()
        tags.setObjectName("avatar_tag_riconosciuti")
        tags.setFixedWidth(CHAT_AVATAR_SIZE)
        tags_layout = QVBoxLayout(tags)
        tags_layout.setContentsMargins(0, 0, 0, 0)
        tags_layout.setSpacing(3)
        self._riempi_tag_avatar(
            tags_layout,
            getattr(avatar, "_avatar_tag_riconosciuti", []),
            bool(
                getattr(avatar, "_avatar_fallback", False)
                or getattr(avatar, "_avatar_tag_fallback", False)
            ),
        )
        layout.addWidget(tags)

        colonna._avatar_immagine = immagine
        colonna._avatar_nome = nome
        colonna._avatar_tag_origine = origine_tag
        colonna._avatar_tags = tags
        colonna._avatar_tags_layout = tags_layout
        return colonna

    def _aggiorna_colonna_avatar(self, colonna: QWidget, nuovo: QLabel) -> None:
        """Aggiorna immagine, nome e tag nel fumetto già in streaming."""
        if colonna is None:
            return
        immagine = getattr(colonna, "_avatar_immagine", None)
        if immagine is not None:
            immagine.setPixmap(nuovo.pixmap())
        nome = getattr(colonna, "_avatar_nome", None)
        if nome is not None:
            nome.setText(getattr(nuovo, "_avatar_nome_file", ""))
        tags_layout = getattr(colonna, "_avatar_tags_layout", None)
        if tags_layout is not None:
            self._riempi_tag_avatar(
                tags_layout,
                getattr(nuovo, "_avatar_tag_riconosciuti", []),
                bool(
                    getattr(nuovo, "_avatar_fallback", False)
                    or getattr(nuovo, "_avatar_tag_fallback", False)
                ),
            )
        tags = getattr(colonna, "_avatar_tags", None)
        if tags is not None:
            tags.adjustSize()
            tags.updateGeometry()
        layout_colonna = colonna.layout()
        if layout_colonna is not None:
            layout_colonna.activate()
        colonna.adjustSize()
        colonna.updateGeometry()
        self._lay_chat.activate()
        area = self.area_chat.widget()
        if area is not None:
            area.updateGeometry()

    def _aggiungi_fumetto(
        self, testo: str, tu: bool, anima: bool = False,
        tag_chat: Optional[list] = None,
    ) -> Optional[QLabel]:
        if not testo:
            return None
        self._etichetta_vuota.hide()
        f = QLabel()
        f.setObjectName("fumetto_tu" if tu else "fumetto_isola")
        f.setWordWrap(True)
        f.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse)

        # Il markup si risolve QUI, una volta sola: da qui in poi il
        # fumetto non contiene piu' delimitatori, nemmeno durante
        # l'animazione (si rivelano segmenti gia' senza * e __).
        blocchi = _blocchi_markup(testo)
        usa_html = any(tag is not None for b in blocchi for _, tag in b)
        # 0.9.1 — i blocchi contengono gia' i separatori originali:
        # concatenarli con "" ricostruisce il testo di Gemma per intero.
        testo_pieno = "".join(t for b in blocchi for t, _ in b) or testo
        f._testo_pieno = testo_pieno
        f._usa_html = usa_html
        f._segmenti_visibili = []
        f._testo_visibile = ""
        f.setTextFormat(
            Qt.TextFormat.RichText if usa_html else Qt.TextFormat.PlainText)
        if not anima:
            # 0.9.1 — come sopra: nessun "\n\n" artificiale fra blocchi.
            for b in blocchi:
                for pezzo, tag in b:
                    f._segmenti_visibili.append((pezzo, tag))
                    f._testo_visibile += pezzo
            if not f._segmenti_visibili:
                f._segmenti_visibili.append((testo, None))
                f._testo_visibile = testo
            self._aggiorna_testo_fumetto(f)

        riga = QHBoxLayout()
        riga.setContentsMargins(0, 0, 0, 0)
        if tu:
            riga.addStretch()
            riga.addWidget(f)
        else:
            avatar = self._avatar_isola(tag_chat=tag_chat)
            if avatar is not None:
                colonna_avatar = self._colonna_avatar(avatar)
                f._avatar_widget = avatar
                f._avatar_colonna = colonna_avatar
                f._con_avatar = True
                riga.addWidget(
                    colonna_avatar, alignment=Qt.AlignmentFlag.AlignTop)
            else:
                f._con_avatar = False
            riga.addWidget(f)
            riga.addStretch()
        # inserito prima dell'eventuale indicatore e dello stretch finale
        coda = 2 if self._indicatore is not None else 1
        pos_ins = max(0, self._lay_chat.count() - coda)
        self._lay_chat.insertLayout(pos_ins, riga)
        self._fumetti.append(f)
        self._dimensiona_fumetto(f)      # ora eredita il QSS della finestra
        self._scorri_in_fondo()
        return f

    def _dimensiona_fumetto(self, f: QLabel) -> None:
        """Larghezza = testo pieno su una riga, al massimo il 72% della chat.
        Altezza = testo visibile finora, cresce man mano che si scrive."""
        f.ensurePolished()               # metrica con il font del QSS
        testo_largo = getattr(f, "_testo_pieno", None) or f.text() or " "
        testo_alto = getattr(f, "_testo_visibile", None)
        if testo_alto is None:
            testo_alto = f.text()
        righe = (testo_largo or " ").split("\n")
        metrica = f.fontMetrics()
        ideale = max(metrica.horizontalAdvance(r) for r in righe) + 28 + 6
        largo = max(
            60, min(ideale, self._larghezza_fumetto(
                con_avatar=bool(getattr(f, "_con_avatar", False)))))
        f.setFixedWidth(largo)
        testo = metrica.boundingRect(
            QRect(0, 0, max(20, largo - 28 - 6), 100000),
            int(Qt.TextFlag.TextWordWrap), testo_alto or " ")
        f.setFixedHeight(testo.height() + 20 + 10)  # padding + margine anti-clipping

    def _stabilizza_fumetto(self, fumetto: QLabel) -> None:
        """Ricalcola layout e scroll dopo che Qt ha assestato il contenuto."""
        if self._chiuso or fumetto not in self._fumetti:
            return
        self._dimensiona_fumetto(fumetto)
        colonna = getattr(fumetto, "_avatar_colonna", None)
        if colonna is not None:
            tags = getattr(colonna, "_avatar_tags", None)
            if tags is not None:
                tags.adjustSize()
                tags.updateGeometry()
            layout_colonna = colonna.layout()
            if layout_colonna is not None:
                layout_colonna.activate()
            colonna.adjustSize()
            colonna.updateGeometry()
        self._lay_chat.activate()
        fumetto.updateGeometry()
        area = self.area_chat.widget()
        if area is not None:
            area.updateGeometry()
        self._scorri_in_fondo()

    def _larghezza_fumetto(self, con_avatar: bool = False) -> int:
        larghezza = self.area_chat.viewport().width()
        if con_avatar:
            larghezza -= CHAT_AVATAR_SIZE + 8
        return max(120, int(max(120, larghezza) * FUMETTO_LARGHEZZA))

    def _scorri_in_fondo(self, _min: int = 0,
                         massimo: Optional[int] = None) -> None:
        barra = self.area_chat.verticalScrollBar()
        barra.setValue(barra.maximum() if massimo is None else massimo)

    def eventFilter(self, oggetto, evento) -> bool:  # noqa: N802 (Qt)
        if (oggetto is self.area_chat.viewport()
                and evento.type() == QEvent.Type.Resize):
            for f in self._fumetti:
                self._dimensiona_fumetto(f)
        return super().eventFilter(oggetto, evento)

    # ---------- indicatore "Isola sta scrivendo" ----------
    def _mostra_indicatore(self) -> None:
        if self._indicatore is not None:
            return
        self._etichetta_vuota.hide()
        ind = QLabel("Isola sta scrivendo")
        ind.setObjectName("nota_card")
        ind.passo = 0
        self._lay_chat.insertWidget(max(0, self._lay_chat.count() - 1), ind)
        self._indicatore = ind
        self._anima_indicatore()
        self._scorri_in_fondo()

    def _anima_indicatore(self) -> None:
        ind = self._indicatore
        if ind is None or self._chiuso or self.ctrl._chiuso.is_set():
            return
        ind.passo = (getattr(ind, "passo", 0) + 1) % 4
        ind.setText("Isola sta scrivendo" + " ·" * ind.passo)
        self.after(400, self._anima_indicatore)

    def _togli_indicatore(self) -> None:
        if self._indicatore is not None:
            try:
                self._lay_chat.removeWidget(self._indicatore)
                self._indicatore.deleteLater()
            except Exception:  # noqa: BLE001
                pass
            self._indicatore = None

    # ---------- animazione delle risposte in chat ----------
    def _prossima_risposta(self) -> None:
        if self._chiuso or self.ctrl._chiuso.is_set():
            self._chat_animando = False
            return
        if not self._coda_chat:
            self._chat_animando = False
            return
        self._chat_animando = True
        elemento = self._coda_chat.pop(0)
        if isinstance(elemento, tuple) and len(elemento) == 3:
            testo, avatar_turno, tag_chat_turno = elemento
        elif isinstance(elemento, tuple) and len(elemento) == 2:
            testo, avatar_turno = elemento
            tag_chat_turno = []
        else:  # compatibilità difensiva con eventuali voci legacy
            testo, avatar_turno, tag_chat_turno = elemento, "base.jpg", []
        self._avatar_selezionato_turno = avatar_turno
        # stessi blocchi segmentati del fumetto: l'animazione rivela
        # pezzi senza delimitatori, mai la stringa grezza
        blocchi = _blocchi_markup(testo)
        if not blocchi:
            self._prossima_risposta()
            return
        fumetto = self._aggiungi_fumetto(
            testo, tu=False, anima=True, tag_chat=tag_chat_turno
        )
        self._avatar_selezionato_turno = "base.jpg"
        if fumetto is None:
            self._chat_animando = False
            return
        self._scrivi_fumetto(fumetto, blocchi, 0, 0)

    def _scrivi_fumetto(self, fumetto: QLabel, blocchi: list,
                        indice: int, pos: int) -> None:
        if self._chiuso or self.ctrl._chiuso.is_set():
            self._chat_animando = False
            return
        if indice >= len(blocchi):
            self.after(ANIM_PAUSA_MS, self._prossima_risposta)
            return
        segmenti = blocchi[indice]
        totale = LUNGHEZZA(segmenti)
        fine = min(totale, pos + ANIM_PASSO)
        try:
            # 0.9.1 — NESSUN separatore artificiale fra blocchi: i paragrafi
            # e gli a capo originali viaggiano dentro i blocchi (vedi
            # _blocchi_markup), quindi qui si scrive solo il testo.
            for pezzo, tag in _fetta_segmenti(segmenti, pos, fine):
                fumetto._segmenti_visibili.append((pezzo, tag))
                fumetto._testo_visibile += pezzo
            self._aggiorna_testo_fumetto(fumetto)
            prima = fumetto.height()
            self._dimensiona_fumetto(fumetto)
            if fumetto.height() != prima:
                self._scorri_in_fondo()
        except Exception:  # noqa: BLE001 — fumetto distrutto, finestra chiusa
            self._chat_animando = False
            return
        if fine >= totale:
            self.after(ANIM_PAUSA_MS,
                       lambda: self._scrivi_fumetto(fumetto, blocchi,
                                                    indice + 1, 0))
        else:
            self.after(ANIM_VEL_MS,
                       lambda: self._scrivi_fumetto(fumetto, blocchi,
                                                    indice, fine))

    # ------------------------------------------------------------------
    # posizione (regole identiche a isola_ui: nessun default)
    # ------------------------------------------------------------------
    def _set_stanza(self, chi: str, room_id: str) -> None:
        """Click su EMI: dichiara la posizione, con le regole FASE 2/3.

        `room_id` e' l'ID della stanza (chiave di HOUSE_ROOMS). Nel file
        di posizione va l'ETICHETTA CANONICA (HOUSE_ROOM_NAMES): per
        "camera" e "giardino" i due valori differiscono, e senza la
        conversione il file finirebbe con un nome non valido.
        """
        etichetta = HOUSE_ROOM_NAMES.get(room_id, "")
        if not etichetta:
            return                      # id sconosciuto: nessuna scrittura
        try:
            uploads = Path(self.ctrl.cognizione.uploads_dir)
            precedente_emi = ""
            if str(chi or "").strip().lower() == "emi":
                precedente_emi = leggi_presenza(uploads).emi or ""
            scrivi_posizione(uploads, chi, etichetta)
            if str(chi or "").strip().lower() == "emi":
                registra_spostamento_emi(precedente_emi, etichetta)
        except Exception:  # noqa: BLE001
            return
        self._aggiorna_pannelli(forza=True)

    def _invia(self) -> None:
        # returnPressed può arrivare anche con il pulsante disabilitato:
        # ricontrolla lo stato e conserva il testo durante AFK.
        try:
            if self.ctrl.stato_afk().get("abilitato"):
                self._aggiorna_afk()
                self.barra.setText(
                    "AFK attivo: la chat è riservata a Isola. "
                    "Disattiva AFK per inviare.")
                return
        except Exception:  # noqa: BLE001 — il backend applica comunque il gate
            pass
        testo = self.campo.text().strip()
        if not testo:
            return
        self.campo.clear()
        self._aggiungi_fumetto(testo, tu=True)
        self._mostra_indicatore()
        self.ctrl.invia_in_thread(testo)

    # ------------------------------------------------------------------
    # ANIMAZIONE DEL PENSIERO (SEZ-03) — frase per frase + pausa_lettura
    # ------------------------------------------------------------------
    def _inserisci_testo_pensiero(self, pezzo: str,
                                  tag: Optional[str] = None) -> None:
        if not pezzo:
            return
        cur = self.area_pensieri.textCursor()
        cur.movePosition(QTextCursor.MoveOperation.End)
        fmt = QTextCharFormat()
        fmt.setForeground(QColor(self._anim_colore))
        if tag in ("mB", "mBI"):
            fmt.setFontWeight(QFont.Weight.Bold)
        if tag in ("mI", "mBI"):
            fmt.setFontItalic(True)
        cur.insertText(pezzo, fmt)
        self.area_pensieri.setTextCursor(cur)

    def _inserisci_intervallo_pensiero(self, segmenti: list,
                                       pos: int, fine: int) -> None:
        for pezzo, tag in _fetta_segmenti(segmenti, pos, fine):
            self._inserisci_testo_pensiero(pezzo, tag)

    def _aggiungi_pensiero(
        self, emozione: str, colore: str, testo: str,
        categoria: str = "", provenienza: Any = None,
    ) -> None:
        """Accoda il pensiero spezzato in frasi (come in isola_ui).

        SOLO IL PENSIERO PRESENTE: eventuali pendenti vengono scartati
        dalla finestra cosi' non si accumula una coda storica.
        """
        blocchi = [SEGMENTI(f) for f in SPEZZA_FRASI(testo or "")]
        if not blocchi:
            return
        ora = datetime.now().strftime("%H:%M")
        intestazione = (ora, emozione)
        self._coda_mostra.clear()
        self._coda_mostra.append(
            (intestazione, blocchi, colore or QT_TESTO, provenienza))
        self._ultima_categoria = categoria or ""
        if not self._animando and not self._attesa_pensiero:
            self._prossimo_pensiero()

    def _prossimo_pensiero(self) -> None:
        """Preleva il pensiero dalla coda e ne avvia la rivelazione."""
        self._attesa_pensiero = False
        if self._chiuso or self.ctrl._chiuso.is_set():
            self._animando = False
            return
        if not self._coda_mostra:
            self._animando = False
            # Nessun pensiero presente: non mostrare i metadati
            # dell'ultimo record storico come se fossero ancora attivi.
            self._assini = {}
            self._firma_assi = None
            self._ultima_categoria = ""
            self._provenienza_mostrata = None
            self._aggiorna_pannelli()      # azzera assi, modalita' e provenienza
            return
        # COORDINAMENTO: se Isola sta scrivendo in chat (thread), se la
        # chat e' attiva o se una risposta sta ancora scorrendo nel
        # fumetto (_chat_animando), il pensiero attende in coda senza
        # andare perduto.
        if (self.ctrl.sta_scrivendo
                or self.ctrl.cognizione.chat_attiva
                or self._chat_animando):
            self._attesa_pensiero = True
            self.after(ATTESA_SCRITTURA_MS, self._prossimo_pensiero)
            return
        self._animando = True
        (ora, emozione), blocchi, colore, provenienza = (
            self._coda_mostra.pop(0))
        self._provenienza_mostrata = provenienza
        categoria = getattr(self, "_ultima_categoria", "")
        self._assini = {
            "emozione": emozione or "",
            "categoria": categoria or "",
            "colore": colore or QT_TESTO,
        }
        self._firma_assi = None
        try:
            # SEZ-03 senza cronologia: il pensiero precedente sparisce
            # e resta solo quello presente.
            self.area_pensieri.clear()
            cur = self.area_pensieri.textCursor()
            fmt_ora = QTextCharFormat()
            fmt_ora.setFontFamilies(FONT_MONO)
            fmt_ora.setForeground(QColor(QT_OFF))
            cur.insertText(f"{ora}   ", fmt_ora)
            if MOSTRA_TONALITA_PENSIERI and emozione:
                tono = QTextCharFormat()
                tono.setForeground(QColor(colore or QT_MUTED))
                tono.setFontWeight(QFont.Weight.DemiBold)
                cur.insertText(f"{emozione} · ", tono)
            self.area_pensieri.setTextCursor(cur)
            self._anim_colore = QT_TESTO
            self._aggiorna_assi(emozione, categoria, colore)
            self._aggiorna_provenienza()
            self._imposta_spia()
        except Exception:  # noqa: BLE001
            self._animando = False
            return
        self.after(ANIM_PAUSA_MS,
                   lambda: self._rivela_blocco(blocchi, 0, 0))

    def _rivela_blocco(self, blocchi: list, indice: int, pos: int) -> None:
        if self._chiuso or self.ctrl._chiuso.is_set():
            self._animando = False
            return
        # COORDINAMENTO: se inizia una chat durante il pensiero, ci si
        # ferma DOVE SI E' (blocchi, indice, pos invariati) e si
        # riprende appena la chat ha finito davvero. Nessun testo perso.
        if (self.ctrl.sta_scrivendo
                or self.ctrl.cognizione.chat_attiva
                or self._chat_animando):
            self.after(ATTESA_SCRITTURA_MS,
                       lambda: self._rivela_blocco(blocchi, indice, pos))
            return
        if indice >= len(blocchi):
            try:
                self.area_pensieri.moveCursor(QTextCursor.MoveOperation.End)
            except Exception:  # noqa: BLE001
                pass
            self.after(ANIM_PAUSA_MS, self._prossimo_pensiero)
            return

        segmenti = blocchi[indice]
        totale = LUNGHEZZA(segmenti)
        fine = min(totale, pos + ANIM_PASSO)
        try:
            self._inserisci_intervallo_pensiero(segmenti, pos, fine)
        except Exception:  # noqa: BLE001
            self._animando = False
            return

        if fine >= totale:
            try:
                self._inserisci_testo_pensiero("\n", None)
            except Exception:  # noqa: BLE001
                self._animando = False
                return
            # Frase completata: resta visibile e leggibile a colore
            # pieno per pausa_lettura(totale), poi la frase successiva
            # viene aggiunta sotto con lo stesso effetto macchina da scrivere.
            self.after(
                PAUSA_LETTURA(totale),
                lambda: self._rivela_blocco(blocchi, indice + 1, 0))
        else:
            self.after(ANIM_VEL_MS,
                       lambda: self._rivela_blocco(blocchi, indice, fine))

    def _tick(self) -> None:
        try:
            self.ctrl.tick()
            self._aggiorna_afk()
            for pacco in self.ctrl.svuota_pensieri():
                try:
                    emozione, colore, testo, categoria, provenienza = pacco
                except (TypeError, ValueError):
                    continue
                self._cb_pensiero(emozione, colore, testo, categoria,
                                  provenienza)
            # se il thread di invio e' terminato senza risposta, toglie
            # l'indicatore "Isola sta scrivendo"
            invio = getattr(self.ctrl, "_thread_invio", None)
            if (self._indicatore is not None
                    and not (invio and invio.is_alive())
                    and not self._chat_animando):
                self._togli_indicatore()
        except Exception:  # noqa: BLE001 — il ciclo della finestra vive
            if not getattr(self, "_errore_tick_loggato", False):
                LOGGER.exception("Errore nel ciclo periodico della finestra Qt")
            self._errore_tick_loggato = True
        else:
            self._errore_tick_loggato = False
        self._tick_n += 1
        if self._tick_n % TICK_PANNELLI == 0:
            self._aggiorna_pannelli()

    # ------------------------------------------------------------------
    # pannelli: stessi dati e stesse regole della versione CTk
    # ------------------------------------------------------------------
    @staticmethod
    def _firma_file(percorso: Any) -> Any:
        try:
            stat = Path(percorso).stat()
            return (stat.st_mtime_ns, stat.st_size)
        except (OSError, TypeError, ValueError):
            return None

    def _cambia_tab(self, indice: int) -> None:
        self.tab.setCurrentIndex(indice)
        # Il tab rimasto nascosto non ha consumato cicli di rendering:
        # al cambio viene riallineato subito alla sorgente corrente.
        self._aggiorna_pannelli(forza=False)

    def _aggiorna_pannelli(self, forza: bool = False) -> None:
        passaggi = (
            (self._aggiorna_stato, {}),
            (self._aggiorna_assi, {}),
            (self._aggiorna_provenienza, {}),
            (self._aggiorna_azione, {"forza": forza}),
            (self._aggiorna_casa, {"forza": forza}),
        )
        errori_attivi = getattr(self, "_errori_pannelli_attivi", set())
        for passo, kwargs in passaggi:
            nome_pannello = getattr(passo, "__name__", repr(passo))
            try:
                passo(**kwargs)
            except Exception:  # noqa: BLE001 — un pannello non blocca gli altri
                if nome_pannello not in errori_attivi:
                    LOGGER.exception("Aggiornamento pannello Qt non riuscito: %s", nome_pannello)
                errori_attivi.add(nome_pannello)
            else:
                errori_attivi.discard(nome_pannello)
        self._errori_pannelli_attivi = errori_attivi

        # I tab cognitivi condividono una sola lettura per ciclo. Se il
        # JSONL non cambia, si riusa la lista in memoria senza riaprire il
        # file né acquisire nuovamente LOCK_INTUIZIONI.
        indice = self.tab.currentIndex()
        if indice not in (0, 1, 2, 3):
            return
        try:
            percorso = self.ctrl.cognizione.intuitions_file
            firma_file = self._firma_file(percorso)
            if forza or firma_file != self._firma_file_intuizioni:
                records = self.ctrl.intuizioni()
                if records is None:
                    return  # errore I/O: conserva lista e vista precedenti
                self._records_intuizioni = records
                self._firma_file_intuizioni = firma_file
            else:
                records = self._records_intuizioni
            if records is None:
                return
            if indice == 0:
                self._aggiorna_intuizioni(records, forza=forza)
            elif indice == 1:
                self._aggiorna_desideri(records, forza=forza)
            elif indice == 2:
                self._aggiorna_dubbi(records, forza=forza)
            else:
                self._aggiorna_memoria(records, forza=forza)
        except Exception:  # noqa: BLE001 — un pannello non blocca gli altri
            return

    def _imposta_spia(self) -> None:
        """Pallino dell'header: pensando / in chat / in ascolto."""
        try:
            s = self.ctrl.stato()
        except Exception:  # noqa: BLE001
            s = {}
        if s.get("pensiero_in_corso"):
            colore, testo = QT_ACCENTO, "pensando"
        elif s.get("chat_attiva"):
            colore, testo = QT_ON, "in chat"
        else:
            colore, testo = QT_VERDE, "in ascolto"
        self.spia.setStyleSheet(f"color: {colore}; font-size: 12px;")
        self.etichetta_versione.setText(testo)

    def _aggiorna_stato(self) -> None:
        try:
            s = self.ctrl.stato()
        except Exception:  # noqa: BLE001
            return
        self._sincronizza_interruttore_pensieri(s)
        self._aggiorna_ricerca_web()
        parti = []
        if s.get("ricerca_web_operativa"):
            parti.append("ricerca web in Biblioteca")
        if s.get("chat_attiva"):
            parti.append("chat attiva")
        if s.get("pensiero_in_corso"):
            parti.append("pensiero in corso")
        parti.append(f"in coda {s.get('in_coda', 0)}")
        if s.get("proiezione_attiva"):
            parti.append("proiezione attiva")
        self.etichetta_stato.setText("  ·  ".join(parti) or "—")
        self._imposta_spia()
        # SEZ-02: la modalita' appartiene al solo pensiero visualizzato.
        # Non recuperare la modalita' dell'ultimo record quando Isola e' a riposo.
        if self._animando:
            try:
                modalita = self.ctrl.ultima_modalita()
            except Exception:  # noqa: BLE001
                modalita = ""
        else:
            modalita = ""
        self.etichetta_modalita.setText(modalita or "—")

    def _aggiorna_provenienza(self) -> None:
        prov = self._provenienza_mostrata
        for chiave in CHIAVI_PROVENIENZA:
            pillola = self._dot.get(chiave)
            if pillola is None:
                continue
            valore = str((prov or {}).get(chiave, "off")) if isinstance(
                prov, dict) else "off"
            pillola.imposta(valore if valore in ("on", "warn") else "off")

    # ------------------------------------------------------------------
    # SEZ-07 TAB AZIONE (richieste di Emi + attivita' autonome di Isola)
    # ------------------------------------------------------------------
    def _abilita_selezione_tab_azioni(self) -> None:
        """Rende selezionabile con il mouse ogni testo mostrato nel TAB."""
        pagina = getattr(self, "lista_azione", None)
        if pagina is None:
            return
        for etichetta in pagina.findChildren(QLabel):
            etichetta.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse
                | Qt.TextInteractionFlag.TextSelectableByKeyboard)
            etichetta.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

    def _aggiorna_azione(self, forza: bool = False) -> None:
        """Aggiorna il TAB AZIONE (SEZ-07) e le etichette di stato.

        Legge in sola lettura da self.ctrl.azioni (current_view + episode)
        senza duplicare il motore delle azioni ne' alterarne la logica.
        Mostra sia le azioni richieste da Emi sia le attivita' autonome
        di Isola, con obiettivo, stato e l'elenco completo dei passaggi.
        """
        azioni = getattr(self.ctrl, "azioni", None)
        lay = (self.lista_azione.widget()._lay
               if getattr(self, "lista_azione", None) is not None else None)
        if azioni is None:
            self.etichetta_azione_stato.setText("modulo assente")
            self.etichetta_azione.setText("Nessuna azione fisica in corso.")
            if lay is not None and (forza or getattr(self, "_firma_azione", None) != ("assente",)):
                self._firma_azione = ("assente",)
                self._svuota(lay)
                lay.addWidget(self._titolo_gruppo("STATO ATTIVITÀ", QT_OFF))
                lay.addWidget(self._riga_memoria(
                    "Modulo azioni non collegato",
                    "Nessuna azione fisica in corso.",
                    "modulo assente", QT_OFF))
                lay.addStretch()
                self._abilita_selezione_tab_azioni()
            return
        try:
            vista = azioni.current_view()
        except Exception:  # noqa: BLE001
            self.etichetta_azione_stato.setText("errore")
            if lay is not None and (forza or getattr(self, "_firma_azione", None) != ("errore",)):
                self._firma_azione = ("errore",)
                self._svuota(lay)
                lay.addWidget(self._titolo_gruppo("STATO ATTIVITÀ", QT_WARN))
                lay.addWidget(self._riga_memoria(
                    "Errore di lettura",
                    "impossibile interrogare il motore delle azioni",
                    "errore", QT_WARN))
                lay.addStretch()
                self._abilita_selezione_tab_azioni()
            return

        stato = str(vista.get("status") or "NESSUNA_AZIONE")
        display_raw = str(vista.get("display")
                          or "Nessuna azione fisica in corso.")
        corrente = int(vista.get("progress_current") or 0)
        totale = int(vista.get("progress_total") or 0)
        display = (f"[{corrente}/{totale}]  {display_raw}"
                   if totale else display_raw)
        stato_leggibile = stato.replace("_", " ").lower()
        self.etichetta_azione_stato.setText(stato_leggibile)
        self.etichetta_azione.setText(display)

        if lay is None:
            return

        episodio = getattr(azioni, "episode", None)
        episodio = episodio if isinstance(episodio, dict) else {}
        requester = str(episodio.get("requester") or "emi").strip().lower()

        # RIORGANIZZAZIONE AFK (0.9.0) — blocco compatto che SOSTITUISCE
        # la decisione precedente: nessun accumulo di passi o cronologie.
        # Le azioni richieste da Emi non entrano in questo ramo e
        # mantengono la vista attuale.
        afk = getattr(self.ctrl, "afk", None)
        episodio_afk = str(episodio.get("type") or "") == "AFK"
        try:
            timer_afk = self.ctrl.stato_afk()
            afk_abilitato = bool(timer_afk.get("abilitato"))
            secondi_prossima_decisione = int(timer_afk.get("secondi_rimanenti") or 0)
            decisioni_per_categoria = timer_afk.get("decisioni_per_categoria") or {}
        except Exception:
            timer_afk = {}
            afk_abilitato = False
            secondi_prossima_decisione = 0
            decisioni_per_categoria = {}
        decisione_afk_su_episodio_precedente = bool(
            isinstance(afk, dict)
            and afk.get("precedente_episode_id")
            and str(afk.get("precedente_episode_id"))
                == str(episodio.get("id") or "")
            and str(episodio.get("status") or "")
                in ("COMPLETATO", "ANNULLATO")
        )
        episodio_terminato = str(episodio.get("status") or "") in (
            "COMPLETATO", "ANNULLATO"
        )
        mostra_pannello_afk = (
            isinstance(afk, dict) and (
                episodio_afk or not episodio
                or decisione_afk_su_episodio_precedente
            )
        ) or (
            afk_abilitato and (
                not episodio or episodio_afk or episodio_terminato
            )
        )
        if mostra_pannello_afk:
            afk = afk if isinstance(afk, dict) else {}
            stato_decisione = str(afk.get("stato") or "")
            if stato_decisione == "attività condivisa mantenuta":
                decisione = "attività condivisa mantenuta"
            elif stato_decisione == "riposo scelto":
                decisione = "riposo scelto"
            elif stato_decisione == "nessuna iniziativa":
                decisione = "nessuna iniziativa"
            elif not stato_decisione:
                decisione = "in attesa della prima decisione"
            else:
                decisione = "scelta autonoma"
            etichette_senza_attivita = {
                "riposo scelto": "Pausa scelta",
                "nessuna iniziativa": "Nessuna nuova iniziativa",
                "attività condivisa mantenuta": "Attività condivisa mantenuta",
            }
            attivita_afk = str(
                afk.get("attivita")
                or etichette_senza_attivita.get(
                    stato_decisione, "Nessuna attività selezionata"
                )
            )
            frase_afk = str(afk.get("frase") or "").strip()
            stato_afk = str(afk.get("stato") or ("AFK attivo" if afk_abilitato else stato_leggibile))
            luogo_afk = str(afk.get("luogo") or "").strip()
            categoria_afk = str(afk.get("categoria") or "").strip() or "non ancora selezionata"
            self.etichetta_azione_stato.setText(stato_afk)
            self.etichetta_azione.setText(frase_afk or attivita_afk)
            uploads = getattr(getattr(self.ctrl, "cognizione", None),
                              "uploads_dir", None)
            if not luogo_afk:
                try:
                    presenza = leggi_presenza(uploads) if uploads else None
                    luogo_afk = str(getattr(presenza, "isola", "") or "").strip()
                except Exception:  # noqa: BLE001
                    luogo_afk = ""
            luogo_afk = luogo_afk or "non specificato"
            percorso_corporeo = (Path(uploads) / "isola_stato_corporeo.txt"
                                 if uploads else None)
            try:
                stat = percorso_corporeo.stat() if percorso_corporeo else None
                firma_corporeo = (stat.st_mtime_ns, stat.st_size) if stat else None
                if (not forza and firma_corporeo == self._firma_corporeo):
                    corporeo = self._cache_corporeo
                else:
                    corporeo = leggi_interazione_corporea(uploads)
                    self._firma_corporeo = firma_corporeo
                    self._cache_corporeo = corporeo
            except Exception:
                corporeo = {"attiva": False}
            firma_afk = (
                "afk", decisione, attivita_afk, frase_afk, stato_afk,
                luogo_afk, categoria_afk, secondi_prossima_decisione,
                tuple(sorted((str(k), int(v)) for k, v in decisioni_per_categoria.items())),
                afk_abilitato,
                bool(corporeo.get("attiva")), str(corporeo.get("descrizione") or ""),
            )
            if forza or getattr(self, "_firma_azione", None) != firma_afk:
                self._firma_azione = firma_afk
                self._svuota(lay)
                lay.addWidget(self._titolo_gruppo(
                    "DECISIONE AUTONOMA (AFK)", QT_ON))
                lay.addWidget(self._riga_memoria(
                    "Decisione", decisione, stato_afk, QT_OFF,
                    selezionabile=True))
                lay.addWidget(self._riga_memoria(
                    "Prossima decisione possibile",
                    f"tra {secondi_prossima_decisione} secondi",
                    "30 secondi iniziali, poi intervalli di 60 secondi",
                    QT_ACCENTO, selezionabile=True))
                lay.addWidget(self._riga_memoria(
                    "Luogo scelto", luogo_afk, categoria_afk,
                    QT_OFF, selezionabile=True))
                lay.addWidget(self._riga_memoria(
                    "Attività scelta", attivita_afk,
                    str(afk.get("quando") or ""), QT_OFF,
                    selezionabile=True))
                lay.addWidget(self._scheda_frase_afk(
                    frase_afk or "—", QT_ACCENTO))
                lay.addWidget(self._titolo_gruppo("CATEGORIE DELLE INIZIATIVE AFK", QT_OFF))
                categorie_afk = (
                    ("attivita_generica", "Attività generica"),
                    ("riposo", "Riposo"),
                    ("mantenimento_attivita_condivisa", "Mantenimento attività condivisa"),
                    ("creazione_suggestione", "Creazione suggestione"),
                    ("annotazione_sensazione", "Annotazione sensazione"),
                    ("osservazione_immagine_gdp", "Osservazione immagine GdP"),
                    ("creazione_racconto", "Creazione racconto"),
                    ("consultazione_gdp", "Consultazione GdP"),
                    ("ricerca_web", "Ricerca Web in Biblioteca"),
                    ("memoryvision", "MemoryVision"),
                    ("nessuna_iniziativa", "Nessuna iniziativa"),
                )
                conteggi_afk = {
                    codice: max(0, int(decisioni_per_categoria.get(codice, 0) or 0))
                    for codice, _ in categorie_afk
                }
                massimo_categoria = max(conteggi_afk.values(), default=0)
                for codice_categoria, nome_categoria in categorie_afk:
                    selezionata = bool(categoria_afk) and categoria_afk == codice_categoria
                    lay.addWidget(self._riga_categoria_afk(
                        nome_categoria,
                        conteggi_afk[codice_categoria],
                        massimo_categoria,
                        selezionata=selezionata,
                        abilitata=afk_abilitato,
                    ))
                if corporeo.get("attiva"):
                    descrizione_corporea = str(corporeo.get("descrizione") or "Attività corporea in corso")
                    partecipanti = ", ".join(corporeo.get("partecipanti") or [])
                    lay.addWidget(self._riga_memoria(
                        "Stato corporeo effettivo",
                        descrizione_corporea,
                        partecipanti or str(corporeo.get("tipo") or ""),
                        QT_ON, selezionabile=True))
                lay.addStretch()
                self._abilita_selezione_tab_azioni()
            return

        # TAB AZIONI a decisione singola: mostra soltanto l'attività
        # scelta da Gemma. I passi restano nel motore per l'esecuzione,
        # ma non diventano una cronologia o una lista di fasi nella UI.
        obiettivo = str(vista.get("goal") or episodio.get("goal") or "").strip()
        frase = str(episodio.get("frase") or "").strip()
        if stato in ("COMPLETATO", "ANNULLATO"):
            frase = str(episodio.get("final_display") or frase or obiettivo).strip()
        if not frase:
            frase = obiettivo or display_raw
        autonoma = requester != "emi"
        origine = "Iniziativa autonoma di Isola" if autonoma else "Richiesta di Emi"
        self.etichetta_azione.setText(frase)
        firma_unica = (
            "decisione_unica", vista.get("episode_id"), stato,
            obiettivo, frase, origine,
        )
        if not forza and getattr(self, "_firma_azione", None) == firma_unica:
            return
        self._firma_azione = firma_unica
        self._svuota(lay)
        if stato == "IN_CORSO":
            col_stato = QT_ACCENTO
        elif stato == "IN_ATTESA_DI_EMI":
            col_stato = QT_WARN
        elif stato == "COMPLETATO":
            col_stato = QT_VERDE
        elif stato == "ANNULLATO":
            col_stato = QT_OFF
        else:
            col_stato = QT_OFF
        lay.addWidget(self._titolo_gruppo("ATTIVITÀ", col_stato))
        if stato == "NESSUNA_AZIONE" and not obiettivo:
            lay.addWidget(self._scheda(
                "Nessuna attività fisica in corso.", QT_OFF,
                "In attesa di Emi o di una decisione autonoma di Isola.",
                spenta=True, selezionabile=True))
        else:
            lay.addWidget(self._riga_memoria(
                obiettivo or origine, origine, stato_leggibile, col_stato,
                selezionabile=True))
            lay.addWidget(self._scheda(
                frase, col_stato,
                "Decisione di Isola" if autonoma else "Attività scelta da Isola",
                selezionabile=True))
        lay.addStretch()
        self._abilita_selezione_tab_azioni()
        return

    def _aggiorna_casa(self, forza: bool = False) -> None:
        uploads = self.ctrl.cognizione.uploads_dir
        percorso = Path(uploads) / "isola_stato_corporeo.txt"
        try:
            try:
                stat = percorso.stat()
                firma = (stat.st_mtime_ns, stat.st_size)
            except OSError:
                firma = None
            if not forza and firma == self._firma_casa:
                return
            p = leggi_presenza(uploads)
            self._firma_casa = firma
        except Exception:  # noqa: BLE001
            return
        # nessuna posizione ignota evidenziata (regola FASE 7)
        for chi, valore in (("isola", p.isola), ("emi", p.emi)):
            id_stanza = HOUSE_ROOM_ID_BY_LABEL.get(str(valore or "").strip().lower())
            for room_id, pillola in self._pillole.get(chi, {}).items():
                attivo = id_stanza is not None and room_id == id_stanza
                pillola.imposta("casa" if attivo else "off")

    # ------------------------------------------------------------------
    # SEZ-08 INTUIZIONI — stesse regole della CTk
    # ------------------------------------------------------------------
    @staticmethod
    def _timestamp_record(record: dict) -> float:
        valore = record.get("updated_at") or record.get("timestamp")
        if isinstance(valore, (int, float)):
            return float(valore)
        try:
            return datetime.fromisoformat(
                str(valore).replace("Z", "+00:00")
            ).timestamp()
        except (TypeError, ValueError, OverflowError):
            return 0.0

    @staticmethod
    def _e_desiderio(record: dict) -> bool:
        tipo = str(record.get("trace_type") or "").strip().upper()
        if tipo in ("INTUIZIONE", "DESIDERIO", "DUBBIO"):
            return tipo == "DESIDERIO"
        categoria = str(record.get("category") or "").strip().upper()
        libero = str(record.get("category_free") or "").strip().upper()
        return categoria == "DESIDERIO" or libero == "DESIDERIO"

    @staticmethod
    def _e_dubbio(record: dict) -> bool:
        tipo = str(record.get("trace_type") or "").strip().upper()
        if tipo in ("INTUIZIONE", "DESIDERIO", "DUBBIO"):
            return tipo == "DUBBIO"
        categoria = str(record.get("category") or "").strip().upper()
        libero = str(record.get("category_free") or "").strip().upper()
        return categoria == "DUBBIO" or libero == "DUBBIO"

    def _aggiorna_intuizioni(
        self, records: Optional[list[dict]] = None, forza: bool = False
    ) -> None:
        """Mostra le tracce non-desiderio per stato, con limiti per gruppo."""
        if records is None:
            records = self._records_intuizioni
        if records is None:
            return
        self._records_intuizioni = records
        firma = self._firma_file(self.ctrl.cognizione.intuitions_file)
        if not forza and firma == self._firma_intuizioni:
            return
        self._firma_intuizioni = firma

        lay = self.lista_intuizioni.widget()._lay
        self._svuota(lay)
        gruppi: dict[str, list] = {s: [] for s in STATI_INTUIZIONE}
        visti: set[str] = set()
        ordinati = sorted(
            records,
            key=lambda item: (
                str(item.get("status") or "AVAILABLE").strip().upper()
                    in ("ARCHIVED", "EXPLORED"),
                -self._timestamp_record(item),
            ),
        )
        for r in ordinati:
            if self._e_desiderio(r) or self._e_dubbio(r):
                continue
            stato = str(r.get("status") or "AVAILABLE").strip().upper()
            if stato not in gruppi:
                gruppi[stato] = []
            testo = " ".join(str(r.get("intuition_desire") or "").split())
            chiave = testo.casefold()
            if chiave and chiave in visti:
                continue
            if chiave:
                visti.add(chiave)
            gruppi[stato].append(r)

        if not any(gruppi.values()):
            vuoto = QLabel("(nessuna intuizione)")
            vuoto.setObjectName("nota_lista")
            lay.addWidget(vuoto)
            lay.addStretch()
            return

        primo = True
        for stato, voci in gruppi.items():
            if not voci:
                continue
            colore, titolo = STILE_STATO_QT.get(stato, (QT_MUTED, stato))
            chiuso = stato in ("ARCHIVED", "EXPLORED")
            espanso = (
                self._mostra_archiviate if stato == "ARCHIVED"
                else self._mostra_esplorate if stato == "EXPLORED"
                else True
            )
            testo_titolo = f"{titolo}  ·  {len(voci)}"
            if chiuso:
                testo_titolo += "   ▾" if espanso else "   ▸"
            if not primo:
                lay.addSpacing(8)
            primo = False
            et = self._titolo_gruppo(testo_titolo, colore)
            if chiuso:
                et.setCursor(Qt.CursorShape.PointingHandCursor)
                et.mousePressEvent = (
                    self._alterna_archiviate if stato == "ARCHIVED"
                    else self._alterna_esplorate
                )
            lay.addWidget(et)
            if chiuso and not espanso:
                continue

            mostrate = voci[:MAX_SCHEDE_INTUIZIONI]
            for r in mostrate:
                tid = str(r.get("id") or "")
                originale = " ".join(
                    str(r.get("intuition_desire") or "").split())
                testo = originale
                categoria = str(r.get("category") or "INTUIZIONE").strip()
                categoria_libera = str(r.get("category_free") or "").strip()
                if categoria_libera and categoria_libera.casefold() != categoria.casefold():
                    categoria = f"{categoria} · {categoria_libera}"
                data = DATA_LEGGIBILE(
                    r.get("updated_at") or r.get("timestamp")
                )
                dettagli = [categoria, data]
                try:
                    rinforzi = int(r.get("reinforcement_count") or 0)
                except (TypeError, ValueError):
                    rinforzi = 0
                if rinforzi > 1:
                    dettagli.append(f"{rinforzi} rinforzi")
                lay.addWidget(self._scheda(
                    testo or "(senza testo)", colore,
                    "  ·  ".join(dettagli), spenta=chiuso,
                    selezionabile=True))
            omesse = len(voci) - len(mostrate)
            if omesse:
                nota = QLabel(f"...e altre {omesse} non mostrate")
                nota.setObjectName("nota_lista")
                lay.addWidget(nota)
        lay.addStretch()

    def _aggiorna_dubbi(
        self, records: Optional[list[dict]] = None, forza: bool = False
    ) -> None:
        """Mostra i dubbi aperti e archiviati, separati dalle altre tracce."""
        if records is None:
            records = self._records_intuizioni
        if records is None:
            return
        self._records_intuizioni = records
        firma = self._firma_file(self.ctrl.cognizione.intuitions_file)
        if not forza and firma == self._firma_dubbi:
            return
        self._firma_dubbi = firma

        lay = self.lista_dubbi.widget()._lay
        self._svuota(lay)
        gruppi: dict[str, list] = {s: [] for s in STATI_INTUIZIONE}
        visti: set[str] = set()
        ordinati = sorted(
            records,
            key=lambda item: (
                str(item.get("status") or "AVAILABLE").strip().upper()
                    in ("ARCHIVED", "EXPLORED"),
                -self._timestamp_record(item),
            ),
        )
        for record in ordinati:
            if not self._e_dubbio(record):
                continue
            stato = str(record.get("status") or "AVAILABLE").strip().upper()
            if str(record.get("archived_at") or "").strip():
                stato = "ARCHIVED"
            if stato not in gruppi:
                gruppi[stato] = []
            testo = " ".join(str(record.get("intuition_desire") or "").split())
            chiave = testo.casefold()
            if chiave and chiave in visti:
                continue
            if chiave:
                visti.add(chiave)
            gruppi[stato].append(record)

        aperti = sum(
            len(voci) for stato, voci in gruppi.items()
            if stato not in ("ARCHIVED", "EXPLORED")
        )
        lay.addWidget(self._titolo_gruppo(
            f"APERTI  ·  {aperti}/{MAX_DUBBI_APERTI}", QT_ACCENTO
        ))
        if not any(gruppi.values()):
            vuoto = QLabel("(nessun dubbio aperto)")
            vuoto.setObjectName("nota_lista")
            lay.addWidget(vuoto)
            lay.addStretch()
            return

        primo = True
        for stato, voci in gruppi.items():
            if not voci:
                continue
            colore, titolo = STILE_STATO_QT.get(stato, (QT_MUTED, stato))
            chiuso = stato in ("ARCHIVED", "EXPLORED")
            espanso = (
                self._mostra_archiviate if stato == "ARCHIVED"
                else self._mostra_esplorate if stato == "EXPLORED"
                else True
            )
            testo_titolo = f"{titolo}  ·  {len(voci)}"
            if chiuso:
                testo_titolo += "   ▾" if espanso else "   ▸"
            if not primo:
                lay.addSpacing(8)
            primo = False
            et = self._titolo_gruppo(testo_titolo, colore)
            if chiuso:
                et.setCursor(Qt.CursorShape.PointingHandCursor)
                et.mousePressEvent = (
                    self._alterna_archiviate if stato == "ARCHIVED"
                    else self._alterna_esplorate
                )
            lay.addWidget(et)
            if chiuso and not espanso:
                continue
            mostrate = voci[:MAX_SCHEDE_INTUIZIONI]
            for record in mostrate:
                testo = " ".join(
                    str(record.get("intuition_desire") or "").split()
                )
                categoria = str(record.get("category_free") or "DUBBIO").strip()
                data = DATA_LEGGIBILE(
                    record.get("updated_at") or record.get("timestamp")
                )
                dettagli = [categoria, data]
                try:
                    rinforzi = int(record.get("reinforcement_count") or 0)
                except (TypeError, ValueError):
                    rinforzi = 0
                if rinforzi > 1:
                    dettagli.append(f"{rinforzi} rinforzi")
                lay.addWidget(self._scheda(
                    testo or "(senza testo)", colore,
                    "  ·  ".join(dettagli), spenta=chiuso,
                    selezionabile=True
                ))
            omesse = len(voci) - len(mostrate)
            if omesse:
                nota = QLabel(f"...e altri {omesse} non mostrati")
                nota.setObjectName("nota_lista")
                lay.addWidget(nota)
        lay.addStretch()

    def _alterna_archiviate(self, _event=None) -> None:
        self._mostra_archiviate = not self._mostra_archiviate
        aggiorna = (
            self._aggiorna_dubbi if self.tab.currentIndex() == 2
            else self._aggiorna_intuizioni
        )
        aggiorna(self._records_intuizioni, forza=True)

    def _alterna_esplorate(self, _event=None) -> None:
        self._mostra_esplorate = not self._mostra_esplorate
        aggiorna = (
            self._aggiorna_dubbi if self.tab.currentIndex() == 2
            else self._aggiorna_intuizioni
        )
        aggiorna(self._records_intuizioni, forza=True)

    # ------------------------------------------------------------------
    # SEZ-09 DESIDERI — stesse regole della CTk
    # ------------------------------------------------------------------
    def _aggiorna_desideri(
        self, records: Optional[list[dict]] = None, forza: bool = False
    ) -> None:
        """Sintesi e dedup dei desideri; il rendering segue le firme file."""
        if records is None:
            records = self._records_intuizioni
        if records is None:
            return
        self._records_intuizioni = records
        firma_sorgente = self._firma_file(self.ctrl.cognizione.intuitions_file)
        try:
            percorso_sintesi = self.ctrl._percorso_sintesi()
        except Exception:  # noqa: BLE001
            percorso_sintesi = Path(self.ctrl.memoria.uploads) / "isola_desideri_sintesi.json"
        firma = (firma_sorgente, self._firma_file(percorso_sintesi))
        if not forza and firma == self._firma_desideri:
            return
        self._firma_desideri = firma

        lay = self.lista_desideri.widget()._lay
        self._svuota(lay)
        in_attesa = 0
        esclusi = 0
        fallite = 0
        accodati: list = []
        fonti_viste = set()
        visti: set = set()
        voci: list = []
        desideri = [
            r for r in records
            if self._e_desiderio(r)
            and str(r.get("status") or "AVAILABLE").strip().upper()
                not in ("ARCHIVED", "EXPLORED")
            and not r.get("archived_at")
        ]
        desideri.sort(key=self._timestamp_record, reverse=True)
        for r in desideri:
            tid = str(r.get("id") or "")
            fonte = " ".join(str(r.get("intuition_desire") or "").split())
            chiave_fonte = fonte.casefold()
            if chiave_fonte and chiave_fonte in fonti_viste:
                continue
            if chiave_fonte:
                fonti_viste.add(chiave_fonte)
            try:
                sintesi = self.ctrl.sintesi_di(tid, fonte) if tid else ""
            except Exception:  # noqa: BLE001
                sintesi = ""
            if not sintesi and tid:
                try:
                    if self.ctrl.desiderio_escluso(tid, fonte):
                        esclusi += 1
                        continue
                except Exception:  # noqa: BLE001
                    LOGGER.debug("Verifica desiderio escluso non riuscita: %s", tid, exc_info=True)
                try:
                    if self.ctrl.sintesi_fallita(tid, fonte):
                        fallite += 1
                        continue
                except Exception:  # noqa: BLE001
                    LOGGER.debug("Verifica stato sintesi fallita non riuscita: %s", tid, exc_info=True)
                if fonte:
                    accodati.append((tid, fonte))
                in_attesa += 1
                continue
            if not sintesi:
                in_attesa += 1
                continue
            chiave = sintesi.casefold()
            if chiave in visti:
                continue
            visti.add(chiave)
            date = [
                (ICONA_NASCITA, f"nata {DATA_LEGGIBILE(r.get('timestamp'))}"),
                (ICONA_AGGIORNATA,
                 "aggiornata " + DATA_LEGGIBILE(
                     r.get("updated_at") or r.get("last_used_at"))),
            ]
            if r.get("voiced_at"):
                date.append((ICONA_DETTA,
                             f"detta {DATA_LEGGIBILE(r.get('voiced_at'))}"))
            voci.append((sintesi, date))
        if accodati:
            try:
                self.ctrl.chiedi_sintesi(accodati)
            except Exception:  # noqa: BLE001
                LOGGER.exception("Accodamento delle sintesi dei desideri non riuscito")

        if not voci and not in_attesa and not esclusi:
            nessuno = QLabel("(nessun desiderio aperto)")
            nessuno.setObjectName("nota_lista")
            lay.addWidget(nessuno)
            lay.addStretch()
            return

        if voci:
            lay.addWidget(self._titolo_gruppo(
                f"APERTI  ·  {len(voci)}", QT_ACCENTO))
        limite = len(voci) if self._mostra_tutti_desideri else SINTESI_RIGHE
        for testo, date in voci[:limite]:
            riga_date = "   ".join(f"{ic} {txt}" for ic, txt in date)
            lay.addWidget(self._scheda(
                testo, QT_ACCENTO, riga_date, selezionabile=True))
        omessi = len(voci) - min(len(voci), limite)
        if len(voci) > SINTESI_RIGHE:
            testo_toggle = (
                f"Mostra altri {omessi} ▸"
                if not self._mostra_tutti_desideri else "Mostra meno ▾"
            )
            nota = QLabel(testo_toggle)
            nota.setObjectName("nota_lista")
            nota.setCursor(Qt.CursorShape.PointingHandCursor)
            nota.mousePressEvent = self._alterna_desideri
            lay.addWidget(nota)
        if in_attesa or esclusi or fallite:
            parti = []
            if in_attesa:
                parti.append(f"sintesi in elaborazione ({in_attesa})")
            if fallite:
                parti.append(f"sintesi non riuscite ({fallite})")
            if esclusi:
                parti.append(f"esclusi dal modello ({esclusi})")
            nota = QLabel("  ·  ".join(parti))
            nota.setObjectName("nota_lista")
            nota.setWordWrap(True)
            lay.addWidget(nota)
        lay.addStretch()

    def _alterna_desideri(self, _event=None) -> None:
        self._mostra_tutti_desideri = not self._mostra_tutti_desideri
        self._aggiorna_desideri(self._records_intuizioni, forza=True)

    # ------------------------------------------------------------------
    # SEZ-10 MEMORIA
    # ------------------------------------------------------------------
    def _riga_categoria_afk(
        self, nome: str, conteggio: int, massimo: int, *,
        selezionata: bool = False, abilitata: bool = False,
    ) -> QFrame:
        """Categoria AFK con conteggio e barra proporzionale alla più usata."""
        scheda = QFrame()
        scheda.setObjectName("scheda")
        layout = QVBoxLayout(scheda)
        layout.setContentsMargins(10, 7, 10, 8)
        layout.setSpacing(5)

        riga = QHBoxLayout()
        riga.setContentsMargins(0, 0, 0, 0)
        etichetta = QLabel(str(nome))
        etichetta.setObjectName("scheda_testo")
        etichetta.setWordWrap(True)
        riga.addWidget(etichetta, 1)
        if selezionata:
            stato = QLabel("ULTIMA SCELTA")
            stato.setStyleSheet(f"color: {QT_ON}; font-size: 9px; font-weight: 700;")
            riga.addWidget(stato)
        numero = QLabel(str(conteggio))
        numero.setObjectName("mem_valore")
        numero.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        riga.addWidget(numero)
        layout.addLayout(riga)

        barra = QProgressBar()
        barra.setTextVisible(False)
        barra.setRange(0, max(1, int(massimo)))
        barra.setValue(max(0, min(int(conteggio), int(massimo))))
        barra.setFixedHeight(6)
        barra.setStyleSheet(
            f"QProgressBar {{ background: {QT_AREA}; border: 0; "
            f"border-radius: 3px; }} "
            f"QProgressBar::chunk {{ background: "
            f"{QT_ACCENTO if abilitata else QT_BORDO}; border-radius: 3px; }}"
        )
        layout.addWidget(barra)
        return scheda

    def _riga_memoria(self, nome: str, descrizione: str, valore: Any,
                      striscia: str = QT_BORDO,
                      selezionabile: bool = False) -> QFrame:
        """Una riga del pannello MEMORIA: nome, descrizione, conteggio.

        Nessun dizionario Python a schermo: solo testo leggibile e un
        numero a destra, nello stile gia' usato dalle schede.
        """
        f = QFrame()
        f.setObjectName("scheda")
        h = QHBoxLayout(f)
        h.setContentsMargins(0, 0, 12, 0)
        h.setSpacing(10)
        banda = QFrame()
        banda.setFixedWidth(3)
        banda.setStyleSheet(f"background: {striscia}; border-radius: 2px;")
        h.addWidget(banda)
        colonna = QVBoxLayout()
        colonna.setSpacing(1)
        et = QLabel(str(nome))
        et.setObjectName("scheda_testo")
        et.setWordWrap(True)
        et.setMinimumWidth(0)
        et.setSizePolicy(QSizePolicy.Policy.Ignored,
                         QSizePolicy.Policy.Preferred)
        if selezionabile:
            et.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse)
        colonna.addWidget(et)
        if descrizione:
            ds = QLabel(str(descrizione))
            ds.setObjectName("scheda_date")
            ds.setWordWrap(True)
            ds.setMinimumWidth(0)
            ds.setSizePolicy(QSizePolicy.Policy.Ignored,
                             QSizePolicy.Policy.Preferred)
            if selezionabile:
                ds.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse)
            colonna.addWidget(ds)
        h.addLayout(colonna, 1)
        num = QLabel(str(valore))
        num.setObjectName("mem_valore")
        num.setAlignment(Qt.AlignmentFlag.AlignRight
                         | Qt.AlignmentFlag.AlignVCenter)
        if selezionabile:
            num.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse)
        h.addWidget(num)
        return f

    def _scheda_frase_afk(
        self, testo: str, striscia: str = QT_ACCENTO
    ) -> QFrame:
        """Scheda estesa per la frase di Isola nel pannello Azione AFK.

        La QLabel occupa direttamente la riga, senza colonna numerica o
        layout verticale annidato. Preferred orizzontale mantiene attivo
        il calcolo height-for-width del testo a capo nella QScrollArea.
        """
        frame = QFrame()
        frame.setObjectName("scheda")
        frame.setSizePolicy(
            QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum
        )
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(0, 8, 12, 8)
        layout.setSpacing(10)
        banda = QFrame()
        banda.setFixedWidth(3)
        banda.setStyleSheet(
            f"background: {striscia}; border-radius: 2px;"
        )
        layout.addWidget(banda)
        etichetta = QLabel(str(testo))
        etichetta.setObjectName("scheda_testo")
        etichetta.setWordWrap(True)
        etichetta.setMinimumWidth(0)
        etichetta.setSizePolicy(
            QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred
        )
        etichetta.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        layout.addWidget(etichetta, 1)
        return frame

    def _genera_rapporto_afk(self) -> None:
        """Confronta decisioni AFK, resoconti e statistiche senza scrivere negli archivi."""
        categorie = (
            ("attivita_generica", "Attività generica"),
            ("riposo", "Riposo"),
            ("mantenimento_attivita_condivisa", "Mantenimento attività condivisa"),
            ("creazione_suggestione", "Creazione suggestione"),
            ("annotazione_sensazione", "Annotazione sensazione"),
            ("osservazione_immagine_gdp", "Osservazione immagine GdP"),
            ("creazione_racconto", "Creazione racconto"),
            ("consultazione_gdp", "Consultazione GdP"),
            ("ricerca_web", "Ricerca Web"),
            ("memoryvision", "MemoryVision"),
            ("nessuna_iniziativa", "Nessuna iniziativa"),
        )
        chiavi_valide = {k for k, _ in categorie}

        def campo(testo: str, nome: str) -> str:
            prefisso = nome.casefold() + ":"
            for riga in str(testo or "").splitlines():
                pulita = riga.strip()
                if pulita.casefold().startswith(prefisso):
                    return pulita.split(":", 1)[1].strip()
            return ""

        def normalizza(testo: str) -> str:
            return unicodedata.normalize("NFKD", str(testo or "")).encode(
                "ascii", "ignore"
            ).decode("ascii").casefold()

        def inferisci_categoria(testo: str) -> tuple[str, str]:
            esplicita = campo(testo, "Categoria").strip().casefold()
            if esplicita in chiavi_valide:
                return esplicita, "esplicita"
            attivita = campo(testo, "Attivita'")
            frase = campo(testo, "Isola")
            decisione = campo(testo, "Decisione AFK")
            avvio = campo(testo, "Avvio")
            unito = normalizza(" ".join((attivita, frase, decisione, avvio)))
            if "nessuna iniziativa" in unito or attivita.casefold() == "nessuna":
                return "nessuna_iniziativa", "inferita"
            if ("mantenut" in unito and "condivis" in unito) or (
                "attivita condivisa" in normalizza(decisione)
                and "mantenut" in normalizza(avvio)
            ):
                return "mantenimento_attivita_condivisa", "inferita"
            if any(x in unito for x in ("memoryvision", "memoria visiva", "ricordi visivi", "check visual memories")):
                return "memoryvision", "inferita"
            if any(x in unito for x in ("ricerca web", "cercare sul web", "navigare sul web", "browser web")):
                return "ricerca_web", "inferita"
            if "immagin" in unito and any(x in unito for x in ("osserv", "guard", "analizz", "gdp", "giardino")):
                return "osservazione_immagine_gdp", "inferita"
            if any(x in unito for x in ("consult", "sfogliare", "esplorare")) and any(
                x in unito for x in ("giardino", "gdp", "suggestion", "manoscritt", "immagin")
            ):
                return "consultazione_gdp", "inferita"
            if "suggestion" in unito:
                return "creazione_suggestione", "inferita"
            if any(x in unito for x in ("sensazion", "registro delle sensazioni", "annotare la sensazione")):
                return "annotazione_sensazione", "inferita"
            if any(x in unito for x in ("racconto", "manoscritto", "scrivere una storia", "scrittura narrativa")):
                return "creazione_racconto", "inferita"
            if any(x in unito for x in ("riposo", "riposare", "dormire", "sdraiarsi", "rilassarsi")):
                return "riposo", "inferita"
            if attivita and attivita.casefold() not in ("nessuna", "non specificata"):
                return "attivita_generica", "inferita"
            return "", "non classificata"

        try:
            memoria = getattr(self.ctrl, "memoria", None)
            if memoria is None:
                raise RuntimeError("Archivio SQLite non collegato al Controllore.")
            decisioni = memoria.messaggi(origine="decisione_afk")
            resoconti = memoria.messaggi(origine="azione")
            uploads = getattr(getattr(self.ctrl, "cognizione", None), "uploads_dir", None)
            if not uploads:
                raise RuntimeError("Percorso della cartella uploads non disponibile.")
            percorso_stats = Path(uploads) / "isola_statistiche_afk.jsonl"
            dati_stats = json.loads(percorso_stats.read_text(encoding="utf-8"))
            if not isinstance(dati_stats, dict):
                raise ValueError("Il file delle statistiche non contiene un oggetto JSON.")
            statistiche = dati_stats.get("azioni", {})
            if not isinstance(statistiche, dict):
                statistiche = {}
            dettagli_memoryvision = {
                "pixel": max(0, int(dati_stats.get("memoryvision_osservazioni_pixel", 0) or 0)),
                "note": max(0, int(dati_stats.get("memoryvision_note_testuali_consultate", 0) or 0)),
            }
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, "Rapporto AFK non disponibile", str(exc))
            return

        per_categoria = {
            k: {"decisioni": 0, "avviate": 0, "non_avviate": 0,
                "completate": 0, "interrotte": 0, "senza_esito": 0,
                "cumulative": max(0, int(statistiche.get(k, 0) or 0)),
                "inferite": 0}
            for k, _ in categorie
        }
        decisioni_per_id = {}
        non_classificate = []
        totale_inferite = 0

        for record in decisioni:
            testo = str(record.get("testo") or "")
            categoria, fonte_categoria = inferisci_categoria(testo)
            episode_id = campo(testo, "ID episodio")
            avvio = normalizza(campo(testo, "Avvio"))
            if not categoria:
                non_classificate.append({
                    "ts": str(record.get("ts") or ""),
                    "attivita": campo(testo, "Attivita'") or "(attività non specificata)",
                    "id": episode_id or "—",
                })
                continue
            riga = per_categoria[categoria]
            riga["decisioni"] += 1
            if fonte_categoria == "inferita":
                riga["inferite"] += 1
                totale_inferite += 1
            if avvio.startswith("si") or avvio == "mantenuta":
                riga["avviate"] += 1
            else:
                riga["non_avviate"] += 1
            if episode_id:
                decisioni_per_id[episode_id] = categoria

        esiti_per_id = {}
        for record in resoconti:
            testo = str(record.get("testo") or "")
            episode_id = campo(testo, "ID episodio")
            if not episode_id or episode_id not in decisioni_per_id:
                continue
            if "Origine: iniziativa autonoma di Isola" not in testo:
                continue
            esito = normalizza(campo(testo, "Esito verificato dal motore"))
            if "completato" in esito:
                esiti_per_id[episode_id] = "completate"
            elif "annullato" in esito:
                esiti_per_id[episode_id] = "interrotte"

        for episode_id, categoria in decisioni_per_id.items():
            esito = esiti_per_id.get(episode_id)
            if esito:
                per_categoria[categoria][esito] += 1
            else:
                per_categoria[categoria]["senza_esito"] += 1

        conteggio_a_decisione = {
            "riposo", "mantenimento_attivita_condivisa", "nessuna_iniziativa"
        }
        righe_csv = []
        righe_testo = [
            "RAPPORTO DI CONFRONTO AFK",
            f"Generato: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            "",
            f"Decisioni SQLite: {len(decisioni)}",
            f"Resoconti SQLite letti: {len(resoconti)}",
            f"Decisioni classificate: {sum(v['decisioni'] for v in per_categoria.values())}",
            f"Decisioni non classificate: {len(non_classificate)}",
            f"Categorie inferite da record storici: {totale_inferite}",
            f"MemoryVision, nuove osservazioni sui pixel: {dettagli_memoryvision['pixel']}",
            f"MemoryVision, note testuali consultate: {dettagli_memoryvision['note']}",
            "",
            "Categoria | Decisioni | Avviate | Non avviate | Completate collegate | Interrotte collegate | Senza esito collegato | Statistiche cumulative | Atteso | Scarto",
        ]
        for codice, nome in categorie:
            v = per_categoria[codice]
            atteso = (v["decisioni"] if codice in conteggio_a_decisione
                      else v["completate"])
            scarto = v["cumulative"] - atteso
            righe_testo.append(
                f"{nome} | {v['decisioni']} | {v['avviate']} | "
                f"{v['non_avviate']} | {v['completate']} | "
                f"{v['interrotte']} | {v['senza_esito']} | "
                f"{v['cumulative']} | {atteso} | {scarto:+d}"
            )
            righe_csv.append([
                codice, nome, v["decisioni"], v["avviate"], v["non_avviate"],
                v["completate"], v["interrotte"], v["senza_esito"],
                v["cumulative"], atteso, scarto, v["inferite"],
                dettagli_memoryvision["pixel"] if codice == "memoryvision" else 0,
                dettagli_memoryvision["note"] if codice == "memoryvision" else 0,
            ])
        righe_testo.extend([
            "",
            "NOTE DI LETTURA",
            "- Le categorie esplicite sono state lette dal campo Categoria dei record AFK.",
            "- Le decisioni storiche prive del campo Categoria sono state inferite dal testo; sono conteggiate separatamente.",
            "- Gli esiti completato/interrotto sono associati soltanto quando ID episodio coincide tra decisione AFK e resoconto SQLite.",
            "- Le decisioni senza ID episodio non possono essere collegate a un resoconto con certezza.",
            "- Le statistiche cumulative contano le attività operative al completamento; riposo, mantenimento condiviso e nessuna iniziativa sono conteggiati alla decisione.",
            "- Lo scarto è diagnostico, non prova automatica di errore: alcuni percorsi digitali possono non produrre un resoconto azione associabile.",
            "",
            f"Decisioni storiche inferite: {totale_inferite}",
            f"Decisioni non classificate: {len(non_classificate)}",
        ])
        if non_classificate:
            righe_testo.extend(["", "DECISIONI NON CLASSIFICATE"])
            for voce in non_classificate:
                righe_testo.append(
                    f"{voce['ts']} | ID {voce['id']} | {voce['attivita']}"
                )

        output_csv = io.StringIO(newline="")
        writer = csv.writer(output_csv, delimiter=";")
        writer.writerow([
            "categoria", "nome", "decisioni", "avviate", "non_avviate",
            "completate_collegate", "interrotte_collegate", "senza_esito_collegato",
            "statistiche_cumulative", "atteso_secondo_regola", "scarto", "decisioni_inferite",
            "memoryvision_nuove_osservazioni_pixel", "memoryvision_note_testuali_consultate",
        ])
        writer.writerows(righe_csv)
        self._rapporto_afk_txt = "\n".join(righe_testo)
        self._rapporto_afk_csv = output_csv.getvalue()

        intestazione = (
            "<h3 style='color:" + QT_ACCENTO + "'>Confronto delle categorie AFK</h3>"
            "<p style='color:" + QT_MUTED + "'>Decisioni SQLite: "
            + str(len(decisioni)) + " · Resoconti letti: " + str(len(resoconti))
            + " · Non classificate: " + str(len(non_classificate))
            + " · Inferite: " + str(totale_inferite)
            + " · MemoryVision pixel: " + str(dettagli_memoryvision["pixel"])
            + " · note: " + str(dettagli_memoryvision["note"]) + "</p>"
        )
        tabella = (
            "<table width='100%' cellspacing='0' cellpadding='5' "
            "style='border-collapse:collapse;color:" + QT_TESTO + "'>"
            "<tr style='color:" + QT_ACCENTO + "'><th align='left'>Categoria</th>"
            "<th>Dec.</th><th>Avv.</th><th>Comp.</th><th>Int.</th><th>Stat.</th></tr>"
        )
        for codice, nome in categorie:
            v = per_categoria[codice]
            tabella += (
                "<tr><td>" + html.escape(nome) + "</td>"
                "<td align='center'>" + str(v["decisioni"]) + "</td>"
                "<td align='center'>" + str(v["avviate"]) + "</td>"
                "<td align='center'>" + str(v["completate"]) + "</td>"
                "<td align='center'>" + str(v["interrotte"]) + "</td>"
                "<td align='center'>" + str(v["cumulative"]) + "</td></tr>"
            )
        tabella += "</table>"
        dettagli = (
            "<p style='color:" + QT_MUTED + "'>Non avviate: "
            + str(sum(v["non_avviate"] for v in per_categoria.values()))
            + " · Senza esito collegato: "
            + str(sum(v["senza_esito"] for v in per_categoria.values()))
            + "</p><p style='color:" + QT_MUTED + "'>Le categorie storiche inferite "
            "sono distinguibili nel TXT/CSV. Gli esiti sono collegati solo tramite "
            "ID episodio; le statistiche cumulative hanno regole di conteggio diverse. "
            "MemoryVision separa nuove osservazioni dei pixel e note testuali consultate.</p>"
        )
        elenco_incerto = ""
        if non_classificate:
            elenco_incerto = "<h4 style='color:" + QT_WARN + "'>Decisioni non classificate</h4><ul>"
            for voce in non_classificate[:30]:
                elenco_incerto += (
                    "<li>" + html.escape(voce["ts"] + " · " + voce["attivita"])
                    + "</li>"
                )
            elenco_incerto += "</ul>"
        self.area_rapporto_afk.setHtml(
            "<html><body style='background:" + QT_PANEL + ";color:" + QT_TESTO
            + ";font-family:Segoe UI;font-size:10pt'>"
            + intestazione + tabella + dettagli + elenco_incerto
            + "</body></html>"
        )
        self.btn_salva_rapporto_afk.setEnabled(True)
        self.btn_salva_rapporto_afk_csv.setEnabled(True)

    def _salva_rapporto_afk_txt(self) -> None:
        if not self._rapporto_afk_txt:
            return
        percorso, _ = QFileDialog.getSaveFileName(
            self, "Salva rapporto AFK", "rapporto_afk.txt", "File di testo (*.txt)"
        )
        if not percorso:
            return
        try:
            Path(percorso).write_text(self._rapporto_afk_txt + "\n", encoding="utf-8")
        except OSError as exc:
            QMessageBox.warning(self, "Salvataggio non riuscito", str(exc))

    def _salva_rapporto_afk_csv(self) -> None:
        if not self._rapporto_afk_csv:
            return
        percorso, _ = QFileDialog.getSaveFileName(
            self, "Salva tabella AFK", "rapporto_afk.csv", "File CSV (*.csv)"
        )
        if not percorso:
            return
        try:
            Path(percorso).write_text(self._rapporto_afk_csv, encoding="utf-8-sig")
        except OSError as exc:
            QMessageBox.warning(self, "Salvataggio non riuscito", str(exc))

    def _conteggi_autobiografia_recente(self) -> Optional[dict[str, int]]:
        """Conta in sola lettura i ricordi disponibili tra ieri e oggi.

        La revisione SQLite evita di rileggere i record a ogni aggiornamento
        grafico. Questi conteggi descrivono ciò che è disponibile in archivio,
        non garantiscono che ogni record entri nel singolo prompt.
        """
        memoria = getattr(self.ctrl, "memoria", None)
        if memoria is None:
            return None
        try:
            revisione = memoria.revisione()
        except Exception:  # noqa: BLE001
            revisione = None
        cache = getattr(self, "_cache_autobiografia_memoria", None)
        if (revisione is not None and cache
                and cache[0] == revisione):
            return dict(cache[1])

        oggi = datetime.now().date()
        giorni = ((oggi - timedelta(days=1)).isoformat(), oggi.isoformat())
        conversazioni = 0
        eventi = 0
        try:
            for giorno in giorni:
                for record in memoria.messaggi(data=giorno):
                    origine = str(record.get("origine") or "chat").strip().lower()
                    ruolo = str(record.get("ruolo") or "").strip().lower()
                    if origine in ("azione", "decisione_afk"):
                        eventi += 1
                    elif ruolo in ("emi", "isola"):
                        conversazioni += 1
        except Exception:  # noqa: BLE001
            return None

        risultato = {
            "conversazioni": conversazioni,
            "eventi": eventi,
            "totale": conversazioni + eventi,
        }
        if revisione is not None:
            self._cache_autobiografia_memoria = (revisione, risultato)
        return risultato

    def _aggiorna_memoria(
        self, intuizioni: Optional[list[dict]] = None, forza: bool = False
    ) -> None:
        """MEMORIA in gruppi leggibili: nessuna chiave tecnica, nessun
        dizionario a schermo, e gli stati a zero restano visibili.

        I valori vengono TUTTI da statistiche_memoria(): qui si traducono
        soltanto in nomi e descrizioni. Una chiave che il Controllore
        aggiunge e che non ha nome noto viene comunque mostrata, col suo
        nome tecnico — mai nascosta.
        """
        try:
            stats = self.ctrl.statistiche_memoria(intuizioni=intuizioni)
        except Exception:  # noqa: BLE001
            return
        lay = self.lista_memoria.widget()._lay
        self._svuota(lay)
        if not stats:
            vuoto = QLabel("(nessun dato)")
            vuoto.setObjectName("nota_lista")
            lay.addWidget(vuoto)
            lay.addStretch()
            return

        mostrate = set()
        for titolo, voci in GRUPPI_MEMORIA:
            lay.addWidget(self._titolo_gruppo(titolo, QT_ACCENTO))
            for chiave, nome, descrizione in voci:
                if chiave not in stats:
                    continue          # assente: non si inventa un 0
                mostrate.add(chiave)
                lay.addWidget(self._riga_memoria(nome, descrizione,
                                                 stats.get(chiave)))

        # MEMORIA AUTOBIOGRAFICA: disponibilità dei record di ieri e oggi.
        # Non viene ricostruito né mostrato il prompt effettivamente inviato.
        lay.addSpacing(4)
        lay.addWidget(self._titolo_gruppo(
            "MEMORIA AUTOBIOGRAFICA RECENTE", QT_ACCENTO))
        recenti = self._conteggi_autobiografia_recente()
        if recenti is None:
            lay.addWidget(self._riga_memoria(
                "Archivio recente", "conteggi non disponibili", "—",
                QT_WARN))
        else:
            lay.addWidget(self._riga_memoria(
                "Conversazioni", "messaggi di Emi e Isola · ieri e oggi",
                recenti["conversazioni"], QT_OFF))
            lay.addWidget(self._riga_memoria(
                "Eventi interni", "azioni concluse e decisioni AFK · ieri e oggi",
                recenti["eventi"], QT_OFF))
            lay.addWidget(self._riga_memoria(
                "Record disponibili", "totale nella finestra autobiografica",
                recenti["totale"], QT_ACCENTO))
        lay.addWidget(self._riga_memoria(
            "Criterio di selezione",
            "i record più recenti hanno precedenza; se sono presenti entrambi "
            "i gruppi, il budget riserva spazio a conversazioni ed eventi. "
            "Il contesto completo è limitato a 2.000 caratteri.",
            "recenti prima", QT_MUTED))

        # INTUIZIONI PER STATO: tre righe distinte, colore del gruppo
        per_stato = stats.get("per_stato")
        mostrate.add("per_stato")
        if isinstance(per_stato, dict):
            lay.addSpacing(4)
            lay.addWidget(self._titolo_gruppo("INTUZIONI PER STATO",
                                              QT_MUTED))
            visti = set()
            for stato, nome, colore in STATI_MEMORIA:
                visti.add(stato)
                lay.addWidget(self._riga_memoria(
                    nome, "intuizioni in questo stato",
                    per_stato.get(stato, 0), colore))
            # stati presenti nell'archivio ma non previsti: mostrati,
            # non nascosti ne' trasformati in stati inventati
            for stato in sorted(k for k in per_stato if k not in visti):
                lay.addWidget(self._riga_memoria(
                    str(stato), "stato non previsto nell'interfaccia",
                    per_stato.get(stato, 0), QT_OFF))
        elif per_stato is not None:
            # una forma inattesa non finisce in un dizionario a schermo
            lay.addWidget(self._riga_memoria("per_stato",
                                             "valore non riconosciuto",
                                             "—"))

        # chiavi aggiunte dal Controllore dopo questa versione: visibili
        altre = [k for k in stats if k not in mostrate]
        if altre:
            lay.addSpacing(4)
            lay.addWidget(self._titolo_gruppo("ALTRI CONTEGGI", QT_MUTED))
            for k in altre:
                valore = stats.get(k)
                if isinstance(valore, (dict, list, tuple, set)):
                    valore = len(valore)      # mai un contenitore a schermo
                lay.addWidget(self._riga_memoria(
                    str(k).replace("_", " ").capitalize(),
                    "chiave non etichettata", valore))
        lay.addStretch()

# =====================================================================
# AVVIO — stessa chiusura della shell CustomTkinter
# =====================================================================
def spegni_rieppilogo(pezzi: dict, controllore: Any) -> bool:
    """Arresta i worker entro limiti finiti, poi chiude le risorse.

    Ponte e Controllore vengono fermati prima dei servizi che possono
    usare. Un False indica un worker ancora vivo e viene ritentato entro
    45 secondi; un'eccezione interrompe subito i tentativi. Se un worker
    non termina, Conversazione, Memoria e LLM restano aperti.
    """
    def attendi_worker(
        nome: str,
        oggetto: Any,
        metodo: str,
        timeout_totale: float = 45.0,
    ) -> bool:
        scadenza = time.monotonic() + timeout_totale
        while True:
            residuo = scadenza - time.monotonic()
            if residuo <= 0:
                print(
                    f"ARRESTO INCOMPLETO: timeout di {nome}; "
                    "uno o più worker potrebbero essere ancora attivi."
                )
                return False
            try:
                esito = getattr(oggetto, metodo)(
                    timeout=min(15.0, residuo)
                )
            except Exception as errore:  # noqa: BLE001
                print(
                    f"ARRESTO INCOMPLETO: eccezione durante l'arresto "
                    f"di {nome}: {errore}. Non riprovo."
                )
                return False
            if esito is not False:
                return True
            print(
                f"ATTENZIONE: {nome} ha ancora worker attivi; "
                "attendo prima di chiudere le risorse."
            )
            time.sleep(min(1.0, max(0.0, scadenza - time.monotonic())))

    arresto_worker_completo = True
    for nome, oggetto, metodo in (
        ("Ponte", pezzi.get("ciclo_ponte"), "chiudi"),
        ("Controllore", controllore, "chiudi"),
    ):
        if oggetto is None:
            continue
        if not attendi_worker(nome, oggetto, metodo):
            arresto_worker_completo = False

    if not arresto_worker_completo:
        print(
            "ARRESTO INCOMPLETO: Conversazione, Memoria e LLM restano "
            "aperti per non interrompere worker ancora attivi."
        )
        return False

    chiusura_completa = True
    conversazione = pezzi.get("conversazione")
    conversazione_chiusa = True
    if conversazione is not None:
        try:
            esito = conversazione.chiudi()
            if esito is False:
                conversazione_chiusa = False
                chiusura_completa = False
                print("ARRESTO INCOMPLETO: Conversazione non conferma la chiusura.")
        except Exception as errore:  # noqa: BLE001
            conversazione_chiusa = False
            chiusura_completa = False
            print(f"ARRESTO INCOMPLETO: errore chiudendo Conversazione: {errore}")

    # La Visione Web usa una requests.Session propria. Si chiude solo
    # dopo la conferma che i worker della Conversazione sono terminati:
    # in caso contrario potrebbe interrompere una risposta ancora letta.
    visione_web = pezzi.get("visione_web")
    if visione_web is not None and conversazione_chiusa:
        try:
            visione_web.chiudi()
        except Exception as errore:  # noqa: BLE001
            chiusura_completa = False
            print(f"ARRESTO INCOMPLETO: errore chiudendo Visione Web: {errore}")

    # Conversazione.chiudi() chiude gia' la Memoria che le e' stata
    # passata da costruisci(). Chiudiamo a parte solo un'eventuale istanza
    # distinta, per mantenere compatibilita' con wiring alternativi.
    memoria = pezzi.get("memoria")
    memoria_conversazione = getattr(conversazione, "memoria", None)
    if memoria is not None and memoria is not memoria_conversazione:
        try:
            esito = memoria.chiudi()
            if esito is False:
                chiusura_completa = False
                print("ARRESTO INCOMPLETO: Memoria non conferma la chiusura.")
        except Exception as errore:  # noqa: BLE001
            chiusura_completa = False
            print(f"ARRESTO INCOMPLETO: errore chiudendo Memoria: {errore}")

    llm = pezzi.get("llm")
    if llm is not None and not attendi_worker(
        "LLM", llm, "stop", timeout_totale=30.0
    ):
        chiusura_completa = False

    return chiusura_completa


def avvia_applicazione(pezzi: dict, argv: Optional[list] = None) -> int:
    """Apre la finestra Qt SUI PEZZI GIA' COSTRUITI dalla shell.

    Non costruisce nessun servizio: `costruisci()` di
    isola_customtkinter.pyw resta l'UNICO punto di creazione, quindi di
    Controllore, memoria, conversazione, LLM e ponte esiste UNA sola
    istanza. L'entry point di Isola e' isola_customtkinter.pyw.
    """
    argv = list(argv if argv is not None else [sys.argv[0]])
    app = QApplication.instance() or QApplication(argv)
    # Fusion rende coerenti palette e controlli standard anche su Windows.
    app.setStyle("Fusion")
    app.setApplicationName("Isola")
    controllore = pezzi["controllore"]
    finestra = FinestraQt(
        controllore,
        ricercatore_web=pezzi.get("ricercatore_web"),
        preferiti_web=pezzi.get("preferiti_web"),
        llm=pezzi.get("llm"),
        visione_web=pezzi.get("visione_web"),
    )      # installa i callback _mostra_*
    finestra.show()

    try:
        controllore.avvia()
    except Exception:  # noqa: BLE001
        LOGGER.exception("Avvio del Controllore non riuscito")
    ciclo = pezzi.get("ciclo_ponte")
    if ciclo is not None:
        try:
            ciclo.avvia()
        except Exception:  # noqa: BLE001
            LOGGER.exception("Avvio del ciclo del ponte chat non riuscito")

    codice = 0
    try:
        # exec() torna quando l'ultima finestra e' chiusa (anche in
        # modo anomalo): da qui in poi si chiude tutto, come la shell.
        codice = app.exec()
    finally:
        try:
            finestra.spegni()               # soltanto timer UI
        except Exception:  # noqa: BLE001
            LOGGER.exception("Chiusura della finestra Qt non riuscita")
        if spegni_rieppilogo(pezzi, controllore):
            print("Isola arrestata.")
        else:
            print(
                "ARRESTO INCOMPLETO: alcune risorse restano aperte per "
                "non interrompere worker ancora attivi."
            )
            codice = int(codice or 1)
    return int(codice or 0)


# Nessuna entrada propria: Isola si avvia con
#     python isola_customtkinter.pyw
# che costruisce i servizi e chiama avvia_applicazione(pezzi).
