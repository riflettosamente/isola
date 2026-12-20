"""
isola_controllore.py — il Controllore di Isola (separato dalla UI)
version: 1.3.3

1.3.3 — SINCRONIZZAZIONE CACHE DESIDERI
  Letture, scritture e prenotazioni delle sintesi sono protette da lock;
  un ID resta prenotato durante l'elaborazione per evitare richieste duplicate.

1.3.2 — SINCRONIZZAZIONE REPORT E VOCI
  Lock dedicati proteggono la prenotazione delle voci e la coda dei report.
  Chat e voce autonoma condividono le prenotazioni dei report: un report
  non può essere consegnato due volte o perso in caso di errore.


1.3.0 — PROTEZIONE DELLE INTERAZIONI CORPOREE DURANTE AFK
  Il Controllore non consuma un tentativo AFK e non richiede una nuova
  iniziativa finché il file corporeo registra un contatto attivo con Emi.

1.1.4 — CONSEGNA AFFIDABILE DEL REPORT TEMPO LIBERO
  Un report AFK resta pendente fino al completamento effettivo della
  risposta di Conversazione. Gli invii in corso non vengono duplicati
  né inclusi contemporaneamente in un turno chat di Emi; in caso di
  errore il report resta disponibile per un nuovo tentativo.

1.1.3 — RESOCONTO COLLOQUIALE DEL TEMPO LIBERO
  Al termine di un’iniziativa AFK non condivisa, Isola racconta a Emi
  cosa aveva scelto di fare e cosa il motore ha effettivamente registrato.
  Se l’iniziativa viene interrotta mentre Emi sta scrivendo, il resoconto
  resta in attesa e viene integrato nella risposta successiva. Le iniziative
  condivise e le azioni richieste da Emi restano escluse.

1.1.2 — RISPOSTA UNICA PER L'INTERO EPISODIO
  Se _inoltra() ha già generato la risposta iniziale dopo l'avvio,
  _avanza_azioni() sopprime sia STEP_COMPLETED sia EPISODE_COMPLETED
  per lo stesso episodio. Il TAB AZIONI e il resoconto conservano
  l'esito; WAITING_EMI continua a poter formulare la domanda necessaria.

1.1.1 — RIMOZIONE DEL PARAMETRO PROGRESSIVO RESIDUO
  La chiamata a plan_action() non passa più fase_progressiva: il
  Pianificatore non espone più quel parametro né il relativo ramo.

1.1.0 — VERIFICA E ALLINEAMENTO DELLA REGISTRAZIONE AFK
  Confermata la definizione globale ORIGINE_AFK = "decisione_afk",
  usata sia in registra_decisione_afk() sia nel recupero delle
  decisioni AFK. La costante è collocata a livello modulo, dopo
  LOGGER, così è disponibile a entrambe le funzioni.

1.0.9 — RIMOZIONE DEL RITORNO AUTOMATICO INUTILIZZATO
  Rimossa la funzione e le relative euristiche: non avevano
  chiamanti nel repository e il ritorno automatico non appartiene
  al flusso operativo attuale.

1.0.8 — INTERRUZIONE ESPLICITA E CONTESTUALE
  Il riconoscimento dello stop viene eseguito solo se esiste un episodio
  aperto. Le frasi ordinarie e le negazioni passano alla valutazione normale.

1.0.7 — RISPOSTA UNICA PER LE OPERAZIONI MEMORYVISION
  Se una risposta iniziale usa check_visual_memories, save_visual_note
  o rename_visual_memory, l'episodio eventualmente avviato per errore
  non genera una seconda battuta in chat. Gli episodi fisici normali
  conservano il loro annuncio finale.

1.0.6 — CONCLUSIONE DELL'ATTIVITÀ CONDIVISA DELEGATA A GEMMA
  Il residuo è passato separatamente dalla cronologia al Pianificatore.
  Il Controllore chiude solo sul booleano validato restituito da Gemma.
1.0.5 — DECISIONE SULL'ATTIVITÀ CONDIVISA DELEGATA A GEMMA
  Rimosso il correttore euristico basato su prefissi lessicali:
  il campo condivisa resta quello deciso da plan_action(). Il contesto
  dell'attività aperta e le istruzioni di prosecuzione continuano a
  essere passati a Gemma. La conclusione resta esplicita, dichiarata da Emi.

1.0.1 — CONTESTO DI PRESENZA AL PIANIFICATORE
  Le decisioni ricevono lo stato di presenza verificato: stessa stanza,
  stanza diversa senza rivelare quale, oppure posizione non verificabile.
  Il Controllore trasmette il fatto senza scegliere o suggerire l'azione.

1.0.0 — AZIONI A DECISIONE SINGOLA
  Le richieste di Emi usano una sola plan_action() e start_generated().
  Una nuova richiesta operativa sostituisce l'episodio attivo; una battuta
  conversazionale lascia proseguire l'attività. Durante la classificazione
  il passo corrente viene sospeso, così la posizione di Isola non cambia
  mentre Gemma prepara il nuovo piano. Se è conversazione, il passo riprende.
  Nessuna nuova fase o rivalutazione automatica; la posizione di Isola
  viene riletta dopo Gemma, senza calcolare un rientro automatico.

0.9.1 — STATO DELLA DECISIONE: MAI ANTICIPATO
  registra_decisione_afk(..., avviata, motivo): la riga 'Avvio:'
  dice 'si' SOLO dopo event.ok, 'non partita (motivo)' se il motore
  ha rifiutato, 'nessuna attivita' se Gemma non ha scelto nulla.
  Formato della memoria INVARIATO (stesse quattro etichette).
0.9.0 — MEMORIA DELLE DECISIONI AFK
  ORIGINE_AFK = "decisione_afk" + registra_decisione_afk():
  decisione, attivita', frase di Gemma, data e ora. Stato corrente
  per il TAB AZIONI in self.afk (ogni decisione sostituisce la
  precedente). contesto_assenza() ricorda anche le DECISIONI, non
  solo i resoconti eseguiti. Nessun cambi ad H24, Pensieri, chat.
0.8.4 — DOPPIA RISPOSTA IN CHAT (tre problemi reali, test 3)
  _inoltra registra l'episodio in _risposte_chat quando la chat
  risponde all'avvio; _avanza_azioni NON invia piu' l'eco di
  STEP_COMPLETED/EPISODE_COMPLETED per quegli episodi: una sola
  risposta a Emi, il TAB AZIONE resta la fonte di stato/esito.
  WAITING_EMI resta parlando (e' una domanda). _salva_resoconto
  svuota la memoria in un solo punto. Nessun cambi ad H24,
  ai Pensieri, alla memoria o al worker.


0.8.3 — FALSI POSITIVI DELLA CONCLUSIONE (correzione mirata)
  dichiara_conclusione() perdeva frasi che NON dichiarano conclusa
  l'attivita'. FRASI_CONCLUSIONE e' diventata una tupla (pattern, tipo)
  con tre guardie nuove, nessuna regola in piu':
    - "intera"       «ci siamo» vale SOLO come frase intera:
                     «ci siamo capiti», «ci siamo intesi» non chiudono,
                     «Ci siamo.» chiude;
    - "con_oggetto"  «abbiamo chiuso / abbiamo finito» seguiti da un
                     oggetto estraneo (finestra, porta, gas, gelato,
                     cena, ...) non chiudono: «abbiamo chiuso il libro»
                     e «abbiamo finito» restano conclusioni;
    - "con_soggetto" «è finita» vale solo con un soggetto d'attivita'
                     (partita, lettura, serata, ...) o in principio di
                     frase: «la partita è finita» chiude,
                     «la batteria è finita» no.
  In caso di dubbio l'attivita' resta aperta. Nessun altro modulo e'
  toccato.

0.8.2 — CONTINUITA' E CHIUSURA SICURA (correzione mirata)
  (1) PROSECUZIONE: istruzione_proseguimento() viene aggiunta al
      contesto del Pianificatore quando un'attivita' condivisa e' gia'
      aperta: il messaggio di Emi va interpretato IN QUEL CONTESTO e una
      prosecuzione/ampliamento («continuiamo a leggere», «andiamo avanti
      con la partita», «guardiamo il film fino alla fine») va segnalato
      con condivisa=true ANCHE SENZA ripetere «insieme».
      Rete di sicurezza: coerente_con_attivita_aperta() confronta
      obiettivo + intent del residuo con l'obiettivo nuovo (prefissi di
      4 caratteri, parole comuni escluse). Se il messaggio e' coerente
      il piano viene promosso a condivisa anche quando il modello ha
      omesso il campo: NON viene marcato come cambio di attivita'.
      Restano distinti: prosecuzione (stesso obiettivo), ampliamento
      (obiettivo esteso, condivisa=true) e cambio effettivo (nessuna
      corrispondenza -> passaggio marcato).
  (2) CONCLUSIONE SICURA: dichiara_conclusione() non e' piu' una
      corrispondenza di sottostringa. Un match vale SOLO se cade in una
      frase dichiarativa (nessun "?"), non e' negato nelle 4 parole
      precedenti e non e' accompagnato da un'intenzione di continuare.
      «Non abbiamo finito», «Hai finito?», «Non credo che abbiamo
      finito», «Possiamo continuare?» NON chiudono. In caso di dubbio
      l'attivita' resta aperta.
  (3) La chiusura resta UNA sola via: dichiarazione esplicita. Nessuna
      nuova via, nessun nuovo stato, nessun file.

0.8.1 — CICLO DI VITA: TRE CASI, LA CHIUSURA SOLO ESPLICITA
  Chiarimento di Emi sul ciclo di vita: una NUOVA AZIONE nel suo
  messaggio NON chiude piu' l'attivita' condivisa. Distinzione in
  _inoltra():
    (1) PROSECUZIONE/AMPLIAMENTO — il piano arriva con condivisa=true:
        l'attivita' resta aperta, nessun segnale; il residuo lo
        riscrive il motore al completamento;
    (2) CAMBIO DI ATTIVITA' — il piano arriva con condivisa=false:
        _segna_passaggio_attivita() aggiunge "passaggio" al residuo
        CONSERVANDO tutto il contesto precedente (segna_passaggio_
        attivita in isola_azioni). L'attivita' resta aperta e la riga
        di contesto lo dice a Emi, in chat e al Pianificatore;
    (3) CONCLUSIONE — solo dichiarazione esplicita di Emi
        (dichiara_conclusione, all'inizio di _inoltra): li' e solo li'
        la chiave viene rimossa e H24 torna libera.
  Rimossa la regola precedente "nuova azione non condivisa -> chiusura":
  era una chiusura silenziosa. Nessun altro cambi: contesto in
  `conversation`, registro_azioni(), contesto_assenza(), H24.

0.8.0 — ATTIVITA' CONDIVISA: CONTESTO E CONCLUSIONE (docs/VERIFICA.md, sez. 2.4)
  Legge (sola lettura) la chiave "attivita_condivisa" di
  isola_azione_stato.json — scritta dal motore alla fine di un episodio
  condiviso — tramite isola_azioni.leggi_attivita_condivisa().
  - _inoltra(): se un'attivita' condivisa e' aperta, il messaggio di Emi
    arriva a plan_action CON IL CONTESTO dell'attivita' (obiettivo +
    avanzamento): il Pianificatore prosegue quella invece di aprirne un
   'altra. Contesto passato in `conversation`, nessun nuovo parametro.
  - Chiusura (l'UNICA via: chiave rimossa, nessun altro stato toccato):
    (a) Emi dichiara esplicitamente la conclusione (frasi conservative,
    nessun tentativo di interpretazione), oppure (b) Emi avvia una NUOVA
    azione esplicita che NON e' a sua volta condivisa: quella vecchia e'
    superata. Un'attivita' condivisa che prosegue (condivisa=true) non si
    chiude — la riscrive il motore al prossimo completamento.
  - registro_azioni() e contesto_assenza() menzionano l'attivita' aperta
    -> al ritorno Emi ritrova il filo.
  NESSUNA azione o mossa viene attribuita a Emi: il residuo contiene
  soltanto passi realmente eseguiti dal motore.

0.7.1 — PASSO 5: due correzioni (A e B)
  A — _attivita_autonoma_in_corso(dal_orologio) verifica ORA che
    l'episodio sia INIZIATO DURANTE l'assenza: legge created_at (ISO
    UTC, scritto da utc_now() sia in start_generated sia in
    start_generated), lo converte su epoch (mai stringa UTC contro orario
    locale) e lo confronta con la finestra locale. Prima di inizio
    assenza -> fuori; created_at mancante o illeggibile -> fuori.
  B — _salva_resoconto(): "autonoma" non e' piu' requester != "emi" ma
    requester == "isola". Tre etichette distinte: iniziativa autonoma di
    Isola / richiesta di Emi / richiedente non specificato. Un requester
    sconosciuto non entra piu' nel contesto dell'assenza.
  Compatibilita': i percorsi reali passano SOLO "isola" (rumore,
  iniziativa) o "emi" (ponte) — verificato sui percorsi attivi. I resoconti gia' registrati non vengono
  riscritti: resta valida l'etichetta con cui sono stati salvati.
  Invariati: motore azioni, sospensione/riprresa, cronologia e storia(),
  UI Qt, prompt esterni, H24, ricongiungimento.

0.7.0 — CONTESTO DELL'ASSENZA (H24 Fase 2, passo 5)
  - NUOVO contesto_assenza(dal_orologio, dal_monotonic): costruisce un
    BLOCCO di contesto con le attivita' AUTONOME (requester="isola")
    registrate fra l'ultimo messaggio di Emi e adesso. Esclude le
    richieste di Emi e le righe senza origine dichiarata, distingue
    completata / annullata / ancora in corso, e dichiara che si tratta
    di avanzamento narrativo, non di un riscontro fisico.
  - _inoltra() cattura la FINESTRA PRIMA di segnala_attivita_chat():
    orologio di parete (stesso formato di ts in SQLite) piu' il
    contatore di monotonia per il confronto con ATTESA_RIPRESA_S. I
    due non si mescolano mai.
  - Nessuna attivita' autonoma -> contesto VUOTO: il turno e' identico
    a prima. Nessun silenzio >= ATTESA_RIPRESA_S -> contesto VUOTO
    (piu' messaggi consecutivi non confondono la finestra).
  - _chat() lo passa a Conversazione.rispondi(contesto_assenza=...) SOLO
    per il turno normale (mai con contesto_decisione).
  INVARIAIT: storia() (R-D1), filtri origine="azione", memoria salvo il
  nuovo da_ts di lettura, motore azioni, sospensione/riprresa, 60 s,
  H24, ricongiungimento, UI Qt, prompt esterni.

0.6.2 — CONTROLLO FINALE ATOMICO SULLA RIPRESA (Parte A, chiusura race)
  _libera_sospensione() accetta ora verifica_messaggio. Il controllo dei
  60 s (e di chat_attiva) stava FUORI dal lock, prima dell'acquisizione:
  fra i 60 s rilevati e l'acquisizione poteva arrivare un messaggio di
  Emi, che aggiornava _ultimo_messaggio e _messaggio_arrivato, e
  _libera_sospensione() azzerava comunque il latch, riattivando
  l'attivita' a meta' conversazione.
  Ora il controllo e la liberazione stanno ENTRAMBI dentro
  _mx_avanzamento, nella stessa sezione critica: se il messaggio e'
  arrivato si esce senza toccare nessun campo (resta sospeso, latch
  intatto) e si rivaluta al prossimo riposo.
  Usato dal percorso "riprendi" di _applica_esito_ripresa() e dal ramo
  "pianificatore assente" di _valuta_ripresa_autonoma().
  "abbandona" resta IMMEDIATO (verifica_messaggio=False, invariato).
  Nessun nuovo lock, nessun nuovo ordine: solo _mx_avanzamento, gia'
  usato in altri tre punti.

0.6.1 — PARTE A (verdetto) + PARTE B (punto unico dell'attivita' di Emi)
  A — _applica_esito_ripresa(): con "ripendi" NON basta piu'
    chat_attiva (che si spegne a 8 s anche fra due messaggi): servono
    ATTESA_RIPRESA_S secondi CONSECUTIVI dall'ultimo messaggio. Se Emi
    ha scritto durante la valutazione, l'episodio RESTA SOSPESO e si
    rivaluta solo a 60 s nuovi. Nessuna nuova valutazione parte prima
    (lo stesso gate c'e' in _valuta_ripresa_autonoma): niente cicli a
    vuoto. "abbandona" resta IMMEDIATO (C-4), anche con silenzio corto.
  B — nuova emi_attivo(): PUNTO UNICO per "Emi sta (o ha appena finito
    di) scrivere", soglia 60 s. La usano solo le iniziative autonome
    del CicloPonte. Non tocca rumori, ricongiungimento, R-P5.

0.6.0 — H24 Fase 2: CONCORRENZA (2c) + RIPRESA (3)
  2c — Finestra rimasta aperta dal passo 2b: se il thread Qt aveva gia'
    il lock quando Emi scriveva, l'invio aspettava la fine di
    complete_current_step() e il passo finiva DOPO l'arrivo del
    messaggio. Ora:
      * segnala_attivita_chat() scrive _messaggio_arrivato PRIMA di
        prendere qualsiasi lock (latch lock-free, visibile subito);
      * _avanza_azioni() controlla il latch PRIMA di ogni
        begin/complete_current_step, a filo, dentro la sezione critica;
      * se non c'e' un'attivita' autonoma viva e la conversazione e'
        finita, il latch viene azzerato (non resta appeso per ore).
    Residuo, non eliminabile senza toccare il motore: un passo GIA'
    dentro complete_current_step() quando il messaggio arriva viene
    concluso (interromperlo a meta' corromperebbe current_index e la
    posizione). La finestra scende da "tutta la sezione critica" a
    qualche bytecode.
  3 — RIPRESA: dopo ATTESA_RIPRESA_S (60 s) di silenzio continuo, il
    thread "isola-ripresa" chiede al Pianificatore valuta_ripresa().
      * "riprendi"    -> si riparte da current_index, scadenza
                        compensata, nessun passo ripetuto;
      * "abbandona"   -> azioni.cancel() SUBITO (C-4), resoconto
                        ANNULLATO, mai COMPLETATO;
      * errore/None   -> default "riprendi" (R-P1);
      * Emi ricomincia durante il verdetto con "riprendi" ->
                        RESTA SOSPESO, si rivaluta al prossimo riposo;
      * _ripresa_in_corso azzerato in finally: nessun blocco permanente.
    Solo requester == "isola" (R-P5). Episodi di Emi intatti.
  Invariati: motore azioni, UI Qt, prompt esterni, Fase 1, Fase 3,
  resoconti, TAB Azioni, saluto di ricongiungimento, gate.

0.5.1 — SEZIONE CRITICA TRA INVIO E AVANZAMENTO (H24 Fase 2, passo 2b)
  Race corretta: il thread di invio (segnala_attivita_chat) e il thread
  Qt (_avanza_azioni) leggevano/scrivevano _sospeso senza sincronia, con
  la finestra fra "if self._sospeso" e begin/complete_current_step().
  In quel varco un passo poteva cominciare o finire DOCHE il messaggio
  di Emi era gia' arrivato.
  - NUOVO _mx_avanzamento (threading.Lock), condiviso fra
    _sospendi_se_autonomo() e la sezione di _avanza_azioni() che
    contiene il controllo del flag PIU' begin/complete_current_step.
  - Sezione critica (dentro il lock): controllo di _sospeso, compenso
    della scadenza, lettura di episodio/plan/indice, begin e complete.
  - FUORI il lock, prima: current_view() e
    FUORI, dopo: gestione degli
    eventi, _salva_resoconto (SQLite + proiezione) e _voce_isola.
  - Nessun lock preso WHILE se ne tiene un altro: dentro
    _mx_avanzamento si chiama solo il motore azioni, che non richiama
    indietro il Controllore. E _mx_avanzamento viene preso solo da
    _sospendi_se_autonomo (nessun lock gia' in mano) e da
    _avanza_azioni (chiamato dal tick, nessun lock in mano). Lock non
    rientrante, due soli punti: niente deadlock, niente inversione.
  - Durate: dall'invio microseconds (solo letture dict + un bool),
    dal tick al massimo il tempo di un complete_current_step (scrittura
    atomica con fsync) piu' un _salva_resoconto, una volta per episodio.
  Invariati: R-P5 (requester=="isola"), conservazione dei progressi,
  motore azioni, UI, prompt, H24.

0.5.0 — SOSPENSIONE IMMEDIATA DELLE ATTIVITA' AUTONOME (H24 Fase 2, passo 2)
  - segnala_attivita_chat() alza _sospeso AL ARRIVO del messaggio di Emi,
    non al riposo: e' il messaggio a fermare l'attivita', e la resta
    ferma per TUTTA la conversazione, anche quando chat_attiva si spegne
    dopo 8 s fra due messaggi consecutivi.
  - Solo requester == "isola" (vincolo R-P5): gli episodi richiesti da
    Emi avanzano esattamente come prima.
  - _avanza_azioni() tiene conto di _sospeso DOPO il ramo
    PRIMA di IN_CORSO: begin_current_step/complete_current_step non
    partono piu'. Il motore NON viene toccato: plan e current_index
    restano dov'erano, quindi nessun progresso perduto e nessun passo
    ripetuto.
  - Alla prima ripresa _azione_scadenza viene spostato in avanti della
    durata della sospensione: altrimenti il passo in corso si
    completerebbe al primo tick senza aver durato.
  - ATTENZIONE (stato intermedio, risolto dal passo 3): finche' non
    esiste la valutazione di ripresa, un'attivita' sospesa resta
    sospesa. Il passo 3 la fa riprendere o la abbandona.
  - Invariati: segnala_riposo_chat, pensieri, iniziativa H24, saluto di
    ricongiungimento, resoconti, TAB Azioni.

0.4.9 — REGISTRO AZIONI: RIEPILOGO SINTETICO (docs/VERIFICA.md)
  registro_azioni() inserisce nel prompt solo ID, stato e numero di
  passi di ogni resoconto archiviato. Prima incolava il testo completo
  (fino a 900 caratteri, con i display narrativi dei passi): quel
  blocco finiva nel system prompt e Isola lo riscriveva in chat come
  se fosse una sua battuta.
  INVARIATI: _salva_resoconto (resoconti completi in SQLite con label
  "Isola"), _parla_in_chat, TAB Azione, autonomia H24.

0.4.8 — SALUTO DI RICONGIUNGIMENTO (docs/VERIFICA.md)
  Isola parla quando entra nella stanza di Emi dopo un movimento.
  - _saluta_ricongiungimento(): fronte (stato != CONSENTITA) ->
    CONSENTITA con la STANZA DI ISOLA cambiata, quindi e' lei che e'
    arrivata. Letto in tick() DOPO _avanza_azioni(), cioe' dopo che
    complete_current_step() ha scritto la posizione: nessun saluto
    prematuro. Prima lettura della sessione inizializza e tace.
  - Il testo lo scrive Gemma via _voce_isola -> Conversazione (DNA):
    qui passa solo un contesto fattuale. Il Pianificatore non c'e'.
  - _voce_in_corso: una voce alla volta. Se una e' gia' in corso il
    fronte NON viene consumato e si riprova al tick successivo.
  - Invariati: _parla_in_chat, memoria, autonomia H24, azioni, prompt.

0.4.7 — GATE DI PRESENZA ESPONIBILE + RICONGIUNGIMENTO
  (docs/VERIFICA.md, intervento approvato P1 + P3 + P4 + P2')
  - gate_presenza() pubblico: ritorna (bloccato, avviso, stato) con
    stato in {consentita, stanze_diverse, posizione_sconosciuta}.
    _gate_presenza() ora lo riusa: stessa semantica di prima.
  - invia() E invia_in_thread(): con il gate chiuso su stanze_diverse
    chiamano l'hook rinnova_percipione (iniettato dalla shell, stesso
    schema di rivalutatore/prenota_pianificatore). ENTRAMBI, perche' la
    finestra Qt passa da invia_in_thread() e invia() non ha chiamanti
    nel runtime attuale: un solo ramo avrebbe lasciato P4 spento.
    IL MESSAGGIO NON PASSA:
    il gate resta esattamente dov'era. L'unico fatto utilizzabile e'
    "Emi ha cercato di parlare", e serve a riaprire la finestra del
    rumore, che e' l'unica via di ricongiungimento.
  - Nessun cambi a memoria, azioni, H24 o prompt.

Contiene SOLO la logica di coordinazione: ciclo di pensieri, gate di
presenza, sintesi in cache, avanzamento delle azioni. Nessun widget,
nessun import di Tk/CustomTkinter: e' la parte che deve poter girare
sotto un altro toolkit (preparazione alla migrazione PySide6).

La Finestra resta in isola_ui.py, che importa da QUI (senza cicli). I
nomi condivisi (costanti, STATI_INTUIZIONE, _leggi_jsonl) vivono qui e
vengono reimportati da isola_ui.

COMPATIBILITA': isola_ui.Controllore continua a esistere (re-export),
quindi `from isola_ui import Controllore` e `isola_ui.Controllore(...)`
funzionano come prima.
"""

from __future__ import annotations

import json
import logging
import queue
import random
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Optional

from isola_cognizione import Cognizione
from isola_conversazione import Conversazione
from isola_llm import PRIORITA_INTERPRETE
from isola_memoria import Memoria
from isola_posizioni import (
    CONSENTITA,
    DIVERSE,
    avviso_blocco,
    leggi_presenza,
)
# 0.8.0 — stato residuo dell'attivita' condivisa: il file e' scritto dal
# motore azioni, qui si legge e si toglie la chiave. Un solo
# implementatore del formato (isola_azioni), nessuna duplicazione.
from isola_azioni import (
    chiudi_attivita_condivisa,
    leggi_attivita_condivisa,
    segna_passaggio_attivita,
)

LOGGER = logging.getLogger(__name__)

# Origine dedicata alle decisioni autonome registrate durante H24.
ORIGINE_AFK = "decisione_afk"

# ---------------------------------------------------------------------
# ATTIVITA' CONDIVISA (docs/VERIFICA.md sez. 2.4)
# ---------------------------------------------------------------------
# La conclusione non viene più riconosciuta con regole lessicali:
# il Pianificatore la valuta insieme al messaggio e al residuo condiviso.
# Qui restano soltanto la costruzione del contesto e l'applicazione
# tecnica del booleano validato.
def istruzione_proseguimento(residuo: dict) -> str:
    """Istruzione al Pianificatore quando un'attivita' e' gia' aperta.

    Viene passato separatamente dalla cronologia a plan_action, così
    il residuo non viene perso quando la cronologia supera il limite.
    """
    if not isinstance(residuo, dict) or not residuo:
        return ""
    obiettivo = str(residuo.get("obiettivo") or "").strip()
    return (
        "\nATTIVITA' CONDIVISA APERTA (obiettivo: "
        + (obiettivo or "non dichiarato")
        + "). Interpreta questo messaggio IN QUESTO CONTESTO: se lo fa "
          "proseguire, riprendere o ampliare QUESTA attività — anche "
          "SENZA ripetere la parola «insieme», per esempio «continuiamo "
          "a leggere il prossimo capitolo», «andiamo avanti con la "
          "partita», «guardiamo il film fino alla fine» — rispondi con "
          '"condivisa": true. Cambio effettivo di attività (altro '
          "argomento, altro obiettivo) → "
          '"condivisa": false. Se il messaggio è anche solo in parte '
          "una ripresa di questa attività, scegli true: tenerla aperta "
          "è la scelta prudente."
    )


def riga_attivita_condivisa(residuo: dict) -> str:
    """Riga di contesto (per il system prompt) sull'attivita' aperta.

    Contiene SOLO cio' che e' scritto nel residuo: nessun passo, nessuna
    mossa e nessuna decisione vengono attribuiti a Emi qui.
    """
    if not isinstance(residuo, dict) or not residuo:
        return ""
    obiettivo = str(residuo.get("obiettivo") or "").strip()
    fatti = [str(x) for x in (residuo.get("passi_fatti") or [])
             if str(x or "").strip()]
    rimanenti = [str(x) for x in (residuo.get("passi_rimanenti") or [])
                 if str(x or "").strip()]
    riga = ("ATTIVITA' CONDIVISA CON EMI, APERTA (non conclusa): "
            + (obiettivo or "obiettivo non dichiarato"))
    if fatti:
        riga += f"; gia' fatti {len(fatti)} passi"
    if rimanenti:
        riga += f"; ne restano {len(rimanenti)}"
    elif fatti:
        riga += "; nessun passo residuo registrato"
    if residuo.get("ultimo"):
        riga += f"; ultimo aggiornamento {residuo.get('ultimo')}"
    passaggio = residuo.get("passaggio")
    if isinstance(passaggio, dict) and str(passaggio.get("nuova") or "").strip():
        # Caso (2): Emi ha proposto un'attivita' diversa, ma NON ha
        # concluso questa. Il contesto precedente resta, e va detto.
        riga += (". Emi ha nel frattempo avviato un'ATTIVITA' DIVERSA ("
                 + str(passaggio.get("nuova"))[:160]
                 + f", da {passaggio.get('dal') or 'momento non indicato'})"
                 + ": quello NON e' una conclusione, questa attivita' "
                 "resta APERTA. Non confondere le due, non dare per "
                 "conclusa questa attivita' e non attribuire a Emi la "
                 "decisione di chiuderla.")
    riga += (". Se il messaggio di Emi riguarda questa attivita', "
             "prosegui QUELLA: non aprirne un'altra. Non inventare passi "
             "o decisioni di Emi: i passi sono quelli del motore.")
    return riga

def json_loads(testo: str) -> dict:
    import json

    return json.loads(testo)


# Stati che il motore scrive davvero nelle intuizioni.
STATI_INTUIZIONE = ("AVAILABLE", "RESTING", "ARCHIVED")

# Stessa finestra del motore originale (_schedule_next_thought).
PAUSA_PENSIERO_MS = (90_000, 180_000)

ATTESA_RIPOSO_MS = 8_000

# ---------------------------------------------------------------------
# FASE H24-1 — INIZIATIVA AUTONOMA (il "quando", non il "come")
# ---------------------------------------------------------------------
# Quanto deve stare ferma Emi prima che Isola possa pensare a qualcosa
# di proprio. Molto piu' lunga dell'attesa del riposo della chat (8 s):
# qui si aspetta che la conversazione sia davvero finita.
INIZIATIVA_RIPOSO_S = 300
# Minimo fra due richieste: evita di interpellare il pianificatore a
# ogni tick (il tick gira ogni 500 ms).
INIZIATIVA_INTERVALLO_S = 240

# H24 Fase 2, passo 3 — silenzio continuo di Emi prima di valutare la
# ripresa di un'attivita' autonoma sospesa. 60 s e' un valore INIZIALE,
# da tarare sui test di PC: deve restare maggiore del gap tipico fra due
# messaggi, altrimenti l'attivita' riattiverebbe in mezzo alla chat.
ATTESA_RIPRESA_S = 60.0

# --- SINTESI DEI DESIDERI (opzione B, provata a v1.19.0) ---
# Il modello esprime in PRIMA PERSONA cio' che Isola vuole, non cio' che
# ha capito: la nota di progresso (traccia_nota) descrive il lavoro
# cognitivo, non il desiderio. Una chiamata per traccia, poi cache.
SINTESI_FILE = "isola_desideri_sintesi.json"   # {id: {sintesi, data}}

SINTESI_TEMPERATURE = 0.2

SINTESI_MAX_TOKEN = 80

SINTESI_TENTATIVI = 3                          # max prove per traccia, a sessione

SINTESI_PROMPT = """Sei un editor fedele. Ricevi un pensiero scritto in prima persona da Isola ed estrarre UNA SOLA frase che esprima cio' che Isola DESIDERA in quel momento.
REGOLE
- Prima persona, come Isola: "Vorrei...", "Voglio...", "Mi piacerebbe..."
- Esprimi il DESIDERIO, non cio' che ha capito, non il progresso cognitivo, non una descrizione della scena.
- Massimo 30 parole. Niente virgolette, niente markdown, niente spiegazioni.
- Se nel testo non emerge un desiderio identificabile, rispondi esattamente: NESSUN DESIDERIO
Rispondi solo con la frase."""

def _leggi_jsonl(percorso: Path) -> list[dict]:
    """Lettura in sola di un JSONL del motore. Nessuna scrittura."""
    try:
        if not percorso.exists():
            return []
        out = []
        for riga in percorso.read_text(
            encoding="utf-8", errors="replace"
        ).splitlines():
            riga = riga.strip()
            if riga:
                try:
                    out.append(json_loads(riga))
                except Exception:  # noqa: BLE001
                    continue
        return out
    except OSError:
        return []

# ---------------------------------------------------------------------
# RIEPILOGO DEI RESOCONTI per il prompt (docs/VERIFICA.md)
# Il resoconto COMPLETO resta in SQLite con label "Isola" ed e' letto
# da _salva_resoconto(). Qui non deve mai entrare il testo narrativo:
# finiva nel system prompt e Isola lo riscriveva in chat come battuta.
# ---------------------------------------------------------------------
def _epoch_da_iso(valore: Any) -> Optional[float]:
    """created_at (ISO, UTC) -> secondi epoch assoluti. None se illeggibile.

    NON si confronta mai una stringa UTC con un orario locale: qui si
    converte tutto su epoch, che non dipende dal fuso. Se il motore non
    ha dichiarato il fuso (naive), si assume UTC: e' quello che scrive
    utc_now() in isola_azioni.py.
    """
    testo = str(valore or "").strip()
    if not testo:
        return None
    try:
        momento = datetime.fromisoformat(testo.replace("Z", "+00:00"))
    except ValueError:
        return None
    if momento.tzinfo is None:
        momento = momento.replace(tzinfo=timezone.utc)
    try:
        return momento.timestamp()
    except (OverflowError, OSError, ValueError):
        return None


def _epoch_da_locale(testo: Any) -> Optional[float]:
    """"%Y-%m-%d %H:%M:%S" (locale, come time.strftime) -> epoch.

    datetime.strptime restituisce un datetime NAIVE, e .timestamp() lo
    interpreta come ora LOCALE: e' esattamente il formato con cui
    _ultimo_messaggio_orologio viene scritto, quindi il confronto e'
    corretto.
    """
    try:
        return datetime.strptime(
            str(testo or "").strip(), "%Y-%m-%d %H:%M:%S").timestamp()
    except (ValueError, TypeError):
        return None


def _clip_testo(valore: Any, limite: int = 160) -> str:
    """Una riga compatta, spazi compattati. Nessuna inventione."""
    return " ".join(str(valore or "").split())[:limite].strip()


def _voce_assenza(testo: str) -> str:
    """Riga narrativa per un resoconto, oppure "" se non e' pertinente.

    Legge SOLO cio' che il resoconto contiene: obiettivo ed esito. Non
    copia i passi, gli ID o le etichette tecniche — il blocco dell'assenza
    non deve diventare un rapporto.
    Ritorna "" per le richieste di Emi e per le righe senza "Origine:"
    (sono i NON_AVVIATO, che riguardano Emi): mai mescolare.
    """
    if not testo:
        return ""
    righe = [r.strip() for r in testo.replace("\r\n", "\n").split("\n")]
    origine = next((r for r in righe if r.startswith("Origine:")), "")
    if "iniziativa autonoma" not in origine.lower():
        return ""                            # richiesta di Emi / ignoto
    obiettivo = next((r.split(":", 1)[1].strip()
                      for r in righe if r.startswith("Obiettivo:")), "")
    if not obiettivo:
        return ""                            # niente da dire, niente inventato
    esito = next((r.split(":", 1)[1].strip()
                  for r in righe if r.startswith("Esito verificato")), "")
    if "ANNULLATO" in esito.upper():
        stato = "annullata, non portata a termine"
    elif "COMPLETATO" in esito.upper():
        stato = "completata"
    else:
        stato = "registrata, esito non concluso"
    return f"«{_clip_testo(obiettivo, 160)}»: {stato}."


def _riepilogo_resoconto(testo: str) -> str:
    """ID, stato e numero di passi — mai il contenuto dei passi.

    Conserva cio' che serve alla regola anti-illusionismo (stato
    COMPLETATO / ANNULLATO / NON_AVVIATO) senza lasciare un blocco
    pronto da rileggere in chat.

    Si legge RIGA PER RIGA sul testo ORIGINALE: registro_azioni()
    normalizza gli spazi in una riga sola, e con le ancore ^...$ su
    quella riga il campo "ID episodio" avrebbe inghiottito tutto il
    resto (errore trovato in prova). Se il formato non e' riconosciuto
    restituisce "": meglio non esporre che esporre mezzo testo.
    """
    if not testo:
        return ""
    id_ep = esito = None
    n_p = n_c = None
    for riga in testo.replace("\r\n", "\n").split("\n"):
        r = riga.strip()
        if r.startswith("ID episodio:"):
            valore = r.split(":", 1)[1].strip()
            # difesa: se il testo e' arrivato normalizzato in una riga
            # sola, il campo finisce al campo successivo
            for fine in (" Origine:", " Richiesta", " Obiettivo:", " Passi "):
                if fine in valore:
                    valore = valore.split(fine, 1)[0].strip()
                    break
            id_ep = valore or id_ep
        elif r.startswith("Esito verificato dal motore:"):
            for stato in ("COMPLETATO", "ANNULLATO", "NON_AVVIATO"):
                if stato in r:
                    esito = stato
                    break
        elif r.startswith("Passi pianificati ("):
            m = re.match(r"Passi pianificati \((\d+)\)", r)
            if m:
                n_p = m.group(1)
        elif r.startswith("Passi completati ("):
            m = re.match(r"Passi completati \((\d+)\)", r)
            if m:
                n_c = m.group(1)
    if not id_ep and not esito:
        return ""
    parti: list[str] = []
    if id_ep:
        parti.append(f"id={id_ep}")
    if esito:
        parti.append(f"stato={esito}")
    if n_p or n_c:
        parti.append(
            "passi completati=" + (n_c if n_c else "0") + "/" + (n_p or "?")
        )
    return "; ".join(parti)


class Controllore:
    """Coordinazione dei motori + lettura degli archivi. Nessun widget."""

    def __init__(
        self,
        cognizione: Cognizione,
        conversazione: Conversazione,
        memoria: Memoria,
        *,
        azioni: Optional[Any] = None,
        mostra_pensiero: Optional[Callable[..., None]] = None,
        mostra_risposta: Optional[Callable[..., None]] = None,
        mostra_stato: Optional[Callable[[str], None]] = None,
        pausa_ms: tuple[int, int] = PAUSA_PENSIERO_MS,
        attesa_riposo_ms: int = ATTESA_RIPOSO_MS,
        rand: Optional[random.Random] = None,
    ) -> None:
        self.cognizione = cognizione
        self.conversazione = conversazione
        self.memoria = memoria
        # Il motore delle azioni (fase 6). Opzionale: se manca, SEZ-07
        # mostra "modulo assente" invece di esplodere (isola_azioni.py
        # e' un componente opzionale anche nello shell).
        self.azioni = azioni
        # La chat riceve il registro direttamente dalla fonte autorevole:
        # Controllore + episodio del motore + resoconti SQLite.
        self.conversazione.fonte_azioni = self.registro_azioni

        self._mostra_pensiero = mostra_pensiero or (lambda *a, **k: None)
        self._mostra_risposta = mostra_risposta or (lambda *a, **k: None)
        self._mostra_stato = mostra_stato or (lambda *a: None)
        self._mostra_tool = lambda *a, **k: None

        self._pausa = pausa_ms
        self._attesa_riposo = attesa_riposo_ms / 1000.0
        self._rand = rand or random.Random()

        self._chiuso = threading.Event()
        self._in_corso = threading.Event()
        # Interruttore indipendente per il flusso dei pensieri autonomi.
        # Non governa iniziative H24, azioni, chat o strumenti.
        self._pensieri_abilitati = threading.Event()
        self._pensieri_abilitati.set()
        self._coda_pensieri: "queue.Queue[tuple]" = queue.Queue()

        self._ultimo_messaggio = 0.0
        # H24 Fase 2, passo 5 — FINESTRA DELL'ASSENZA.
        # _ultimo_messaggio e' monotonic (serve per ATTESA_RIPRESA_S);
        # _ultimo_messaggio_orologio e' l'OROLOGIO DI PARETE, formato
        # "%Y-%m-%d %H:%M:%S", cioe' lo stesso di ts in SQLite: e' lui
        # che va in Memoria.messaggi(da_ts=...). Non si mescolano.
        self._ultimo_messaggio_orologio = time.strftime("%Y-%m-%d %H:%M:%S")
        self._finestra_assenza: tuple[str, float] = ("", 0.0)
        self._prossimo_pensiero = 0.0
        # --- FASE H24-1: iniziativa autonoma ---
        # Il "come" non sta qui: viene eseguito dal CicloPonte, che possiede
        # gia' pianificatore, motore azioni e mutex. Senza callback, nessuna
        # iniziativa viene mai richiesta.
        self.iniziativa: Optional[Callable[[], bool]] = None
        self._ultima_iniziativa = 0.0
        # AFK manuale: resta disattivato all'avvio. ON concede 30 s
        # prima della prima iniziativa; OFF non interrompe episodi avviati.
        self._afk_lock = threading.Lock()
        self._afk_abilitato = threading.Event()
        self._afk_attivo_da = 0.0
        self._riposo_da = 0.0
        self._thread: Optional[threading.Thread] = None
        self._thread_invio: Optional[threading.Thread] = None

        # --- da dove parte il prossimo pensiero (vedi _prossimo_trigger) ---
        self._primo_pensiero = True      # primo della sessione -> CONTESTO CORPOREO
        self._ripresa_dopo_chat = False  # dopo che Emi ha finito -> CONTESTO CORPOREO

        # --- avanzamento azioni (PARTE AC sez.89): scadenza del passo ---
        self._azione_scadenza = 0.0

        # --- H24 Fase 2: sospensione immediata di un'attivita' autonoma ---
        # _sospeso si alza al ARRIVO del messaggio di Emi (vedi
        # segnala_attivita_chat) e si abbassa SOLO con il verdetto di
        # ripresa (passo 3): mai in mezzo alla conversazione.
        # _sospeso_da e' l'istante della sospensione, usato unicamente
        # per compensare _azione_scadenza alla ripresa.
        self._sospeso = False
        self._sospeso_da = 0.0
        # 2c — latch dell'ARRIVO del messaggio: scritto SENZA lock in
        # segnala_attivita_chat(), cosi' e' visibile al thread Qt anche
        # quando il thread Qt ha gia' _mx_avanzamento in mano. Azzerato
        # alla fine della conversazione e alla ripresa.
        self._messaggio_arrivato = 0.0
        # 3 — un solo verdetto di ripresa alla volta; azzerato in finally.
        self._ripresa_in_corso = False
        # Sezione critica condivisa fra il thread di invio (che alza
        # _sospeso) e il thread Qt (che legge il flag e fa begin/complete).
        # NON rientrante: va presa solo da questi due punti, e _avanza_azioni
        # non la richiama mai mentre la possiede.
        self._mx_avanzamento = threading.Lock()

        # --- SALUTO DI RICONGIUNGIMENTO ---
        # Ultima lettura di presenza AGITA (stato, stanza di Isola).
        # Il fronte scatta solo passando a CONSENTITA con la stanza di
        # ISOLA cambiata: se e' Emi a entrare, la sua stanza non cambia
        # e nessun saluto parte. None = prima lettura della sessione:
        # si inizializza senza salutare all'avvio.
        self._ricongiungimento_prev: Optional[tuple[str, str]] = None
        # Una sola voce alla volta: controllo e prenotazione atomici.
        self._mx_voce = threading.Lock()
        self._voce_in_corso = threading.Event()
        # Coda e prenotazioni condivise fra tick, thread chat e worker voce.
        self._mx_report = threading.Lock()
        self._report_tempo_libero_pendenti: dict[str, str] = {}
        self._report_tempo_libero_in_corso: set[str] = set()
        self.prenota_pianificatore: Optional[Callable[[], bool]] = None
        self.rilascia_pianificatore: Optional[Callable[[], None]] = None
        # RISPOSTA UNICA (1.1.2): episodi per cui la chat ha GIA'
        # risposto all'avvio (ramo azione di _inoltra). Sono soppressi
        # gli echi dei passi e del completamento; stato ed esito restano
        # nel TAB AZIONI e nel resoconto. Svuotato a fine resoconto.
        self._risposte_chat: set[str] = set()

        # --- sintesi dei desideri (opzione B): cache + coda in background ---
        self._mx_sintesi = threading.Lock()
        self._sintesi: Optional[dict] = None          # {id: {sintesi, data}}
        self._sintesi_fila: list[tuple[str, str]] = []  # [(id, testo)]
        self._sintesi_in_corso: set[str] = set()      # prenotazioni per ID
        self._thread_sintesi: Optional[threading.Thread] = None
        self._tentativi: dict[str, int] = {}     # id -> prove fatte (max3)

    # ------------------------------------------------------------------
    # Stato della chat — chat_attiva e' l'unica fonte di verita'
    # ------------------------------------------------------------------
    @property
    def chat_attiva(self) -> bool:
        return self.cognizione.chat_attiva

    @property
    def sta_scrivendo(self) -> bool:
        """True finche' la risposta di Isola e' in produzione.

        E' la condizione dell'indicatore "Isola sta scrivendo" in chat:
        mentre e' vera, il flusso dei PENSIERI resta fermo (generazione
        e animazione). Thread-safe: is_alive() non tocca la UI.
        """
        thread = self._thread_invio
        return bool(thread and thread.is_alive())

    # ------------------------------------------------------------------
    # SINTESI DEI DESIDERI — una chiamata per traccia, poi cache.
    # Tutta la logica sta qui (Controllore = coordinazione): il modulo
    # non tocca il motore, non tocca i JSONL originali e non blocca mai
    # il thread della UI.
    # ------------------------------------------------------------------
    def _percorso_sintesi(self) -> Path:
        return Path(self.memoria.uploads) / SINTESI_FILE

    def carica_sintesi(self) -> dict:
        """Cache {id -> {sintesi, data}}. Letta una volta, poi in memoria."""
        if self._sintesi is None:
            try:
                dati = json.loads(self._percorso_sintesi().read_text(encoding="utf-8"))
                self._sintesi = dati if isinstance(dati, dict) else {}
            except (OSError, ValueError):
                self._sintesi = {}
        return self._sintesi

    def sintesi_di(self, traccia_id: str) -> str:
        """La sintesi gia' calcolata, oppure '' (nessuna).

        Un record {"nessuno": True} (il modello ha dichiarato NESSUN
        DESIDERIO) NON e' una sintesi: qui ritorna '' e la traccia viene
        esclusa dal pannello con desiderio_escluso().
        """
        voce = self.carica_sintesi().get(str(traccia_id))
        if not isinstance(voce, dict):
            return ""
        return str(voce.get("sintesi") or "")

    def desiderio_escluso(self, traccia_id: str) -> bool:
        """True se il modello ha dichiarato NESSUN DESIDERIO per questa
        traccia: non la si mostra e non la si riprova (il testo non
        cambia)."""
        voce = self.carica_sintesi().get(str(traccia_id))
        return bool(isinstance(voce, dict) and voce.get("nessuno"))

    def _salva_sintesi(self) -> None:
        try:
            percorso = self._percorso_sintesi()
            percorso.parent.mkdir(parents=True, exist_ok=True)
            tmp = percorso.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(self.carica_sintesi(), ensure_ascii=False,
                                      indent=2), encoding="utf-8")
            tmp.replace(percorso)
        except OSError:
            LOGGER.exception("Cache sintesi non scritta")

    def chiedi_sintesi(self, coppie: list[tuple[str, str]]) -> None:
        """Accoda le sintesi mancanti e le calcola in background.

        Mai bloccante: e' chiamata dal tick della finestra. Un id gia'
        nella cache o gia' in fila non viene riaccodato (anche se il
        tentativo e' fallito: una sola prova per traccia, per non
        martellare il modello).
        """
        if not coppie:
            return
        cache = self.carica_sintesi()
        with self._mx_sintesi:
            in_fila = {i for i, _ in self._sintesi_fila}
            for tid, testo in coppie:
                if (not tid or not testo or tid in cache or tid in in_fila
                        or self._tentativi.get(tid, 0) >= SINTESI_TENTATIVI):
                    continue
                in_fila.add(tid)
                self._sintesi_fila.append((tid, testo))
            if not self._sintesi_fila:
                return
            if self._thread_sintesi and self._thread_sintesi.is_alive():
                return
            self._thread_sintesi = threading.Thread(
                target=self._lavora_sintesi, daemon=True, name="isola-sintesi")
            self._thread_sintesi.start()

    def _lavora_sintesi(self) -> None:
        """Worker: una richiesta alla volta, priorita' la piu' bassa.

        PRIORITA_INTERPRETE: se Emi scrive, la chat la annulla da sola.
        """
        while True:
            with self._mx_sintesi:
                if not self._sintesi_fila:
                    self._thread_sintesi = None
                    return
                tid, testo = self._sintesi_fila.pop(0)
            try:
                payload = {
                    "model": self.cognizione.llm.model,
                    "temperature": SINTESI_TEMPERATURE,
                    "max_tokens": SINTESI_MAX_TOKEN,
                    "stream": False,
                    "messages": [
                        {"role": "system", "content": SINTESI_PROMPT},
                        {"role": "user", "content": testo},
                    ],
                }
                esito = self.cognizione.llm.esegui(
                    payload, PRIORITA_INTERPRETE, stream=False)
                contenuto = str(
                    ((esito or {}).get("message") or {}).get("content") or ""
                ).strip()
                if not contenuto:
                    # nessuna risposta: si riprova, ma al massimo
                    # SINTESI_TENTATIVI volte per non martellare il modello
                    with self._mx_sintesi:
                        self._tentativi[tid] = self._tentativi.get(tid, 0) + 1
                    continue
                risposta = " ".join(contenuto.split())
                # NESSUN DESIDERIO: il modello dichiara che nel testo non
                # c'e' un desiderio identificabile. NON si salva come
                # sintesi, NON si mostra nel pannello, e non si riprova
                # (intuition_desire non cambia): si registra la decisione.
                if risposta.strip(".!? ").upper() == "NESSUN DESIDERIO":
                    with self._mx_sintesi:
                        self.carica_sintesi()[tid] = {
                            "nessuno": True,
                            "data": time.strftime("%Y-%m-%d %H:%M:%S"),
                        }
                        self._salva_sintesi()
                        self._tentativi[tid] = SINTESI_TENTATIVI
                    LOGGER.info("Desiderio %s: NESSUN DESIDERIO dichiarato",
                                tid[:12])
                    continue
                with self._mx_sintesi:
                    self.carica_sintesi()[tid] = {
                        "sintesi": risposta,
                        "data": time.strftime("%Y-%m-%d %H:%M:%S"),
                    }
                    self._salva_sintesi()
                LOGGER.info("Sintesi desiderio %s: %s", tid[:12],
                            risposta[:70])
            except Exception:      # noqa: BLE001 — il ciclo non muore
                with self._mx_sintesi:
                    self._tentativi[tid] = self._tentativi.get(tid, 0) + 1
                LOGGER.exception("Sintesi desiderio %s fallita", tid[:12])

    def segnala_attivita_chat(self, motivo: str = "chat in corso") -> None:
        self.cognizione.segnala_attivita(motivo)
        self._ultimo_messaggio = time.monotonic()
        # H24 Fase 2, passo 5: l'orologio di parete va aggiornato qui,
        # ma la FINESTRA dell'assenza si legge prima (vedi _inoltra).
        self._ultimo_messaggio_orologio = time.strftime("%Y-%m-%d %H:%M:%S")
        self._mostra_stato(f"Chat attiva — {motivo}")
        # H24 Fase 2, passo 2: il SOSPENSIONE avviene QUI, al messaggio,
        # non al riposo. Ogni messaggio successivo rinfresca solo
        # _ultimo_messaggio (il contatore del silenzio): _sospeso resta
        # gia' True e _sospeso_da NON viene azzerato, cosi' la durata
        # della sospensione conta dall'INIZIO della conversazione.
        #
        # 2c — LATCH PRIMA DI OGNI LOCK: _sospendi_se_autonomo() deve
        # attendere _mx_avanzamento, e se il thread Qt sta gia'
        # completando un passo l'attesa farebbe finire il passo DOPO
        # l'arrivo del messaggio. Il latch e' un float: scrittura
        # atomica, visibile subito, senza attendere nessuno.
        self._messaggio_arrivato = time.monotonic()
        self._sospendi_se_autonomo()

    def _sospendi_se_autonomo(self) -> None:
        """Ferma un'attivita' autonoma quando Emi torna a scrivere.

        Vale SOLO per requester == "isola" (vincolo R-P5): gli episodi
        richiesti da Emi mantengono il comportamento di sempre e non
        vengono toccati. Nessuna modifica al motore: si alza solo un
        flag, e l'episodio resta IN_CORSO con i passi dov'erano.
        """
        # Sezione critica (passo 2b): la lettura dell'episodio e la
        # scrittura del flag devono stare nella stessa sezione di
        # _avanza_azioni, altrimenti il thread Qt potrebbe iniziare o
        # completare un passo fra le due.
        with self._mx_avanzamento:
            if self._sospeso:
                return                  # gia' sospeso: nessun cambi
            azioni = getattr(self, "azioni", None)
            if azioni is None:
                return
            try:
                episodio = getattr(azioni, "episode", None)
            except Exception:  # noqa: BLE001 — meglio non sospendere che indovinare
                return
            if not isinstance(episodio, dict):
                return
            if str(episodio.get("requester") or "emi") != "isola":
                return                  # R-P5: richieste di Emi, intatte
            # Si sospende ogni stato NON terminale: se l'episodio esce da
            # un'attesa (imprevisto, decisione) e torna IN_CORSO mentre Emi
            # sta ancora scrivendo, il hold deve gia' essere al posto giusto.
            # Gli episodi terminali non hanno nulla da fermare.
            if str(episodio.get("status") or "") in ("COMPLETATO", "ANNULLATO"):
                return
            self._sospeso = True
            self._sospeso_da = time.monotonic()
        LOGGER.info("attivita' autonoma sospesa (%s)",
                    str(episodio.get("id") or "?")[:12])

    def emi_attivo(self) -> bool:
        """True se Emi è (ancora) in conversazione — PUNTO UNICO.

        chat_attiva (un messaggio è passato dal gate da <= ATTESA_RIPOSO)
        OPPURE silenzio < ATTESA_RIPRESA_S dall'ultimo messaggio.

        60 s è il riferimento della Fase 2 e NON il timer di 8 s: con un
        messaggio ogni 10 s la conversazione resta aperta per tutto il
        blocco, invece di aprirsi e richiudersi a ogni pausa.

        Chi la usa: CicloPonte, per le iniziative autonome
        (richiedi_iniziativa e _iniziativa). Nessun secondo calcolo
        altrove: la soglia sta qui, una volta sola.

        I RUMORI non la usano: vedi docs/VERIFICA.md (Passo 4) — il loro
        stimolo va riconvalidato, non temporizzato, per non ritardare il
        ricongiungimento.
        """
        if self.cognizione.chat_attiva:
            return True
        return (time.monotonic() - self._ultimo_messaggio) < ATTESA_RIPRESA_S

    def segnala_riposo_chat(self) -> None:
        if not self.cognizione.chat_attiva:
            return
        self.cognizione.segnala_riposo()
        # il pensiero che seguira' riparte dal corpo, come nel motore
        # originale ("RIPRESA DOPO ATTIVITA")
        self._ripresa_dopo_chat = True
        self._mostra_stato("A riposo — il flusso di pensiero riprende")

    # ------------------------------------------------------------------
    # LETTURA DEGLI ARCHIVI (sola lettura, nessuna scrittura)
    # ------------------------------------------------------------------
    def pensieri(self, limite: int = 40) -> list[dict]:
        """Ultimi pensieri da isola_thoughts.jsonl, dal piu' recente."""
        try:
            records = _leggi_jsonl(Path(self.cognizione.thoughts_file))
        except Exception:  # noqa: BLE001
            return []
        return records[-limite:][::-1] if limite else records[::-1]

    def ultima_modalita(self) -> str:
        """La modalita' (flash | normale | profondo) dell'ultimo pensiero.

        NON e' nel tuple di generate_thought_via_lm_studio: sta solo
        nel record JSONL, quindi si legge dal file.
        """
        records = self.pensieri(limite=1)
        return str(records[0].get("modalita") or "") if records else ""

    def intuizioni(self) -> list[dict]:
        """Tutte le intuizioni con il loro STATO REALE."""
        try:
            return _leggi_jsonl(Path(self.cognizione.intuitions_file))
        except Exception:  # noqa: BLE001
            return []

    def stato_interiore(self) -> list[str]:
        """Le tracce aperte che il motore scrive in isola_stato_interiore.txt.

        Formato: "[CATEGORIA] testo" — una riga per traccia.
        """
        try:
            percorso = Path(self.cognizione.interior_state_file)
            if not percorso.exists():
                return []
            return [
                riga.strip()
                for riga in percorso.read_text(
                    encoding="utf-8", errors="replace"
                ).splitlines()
                if riga.strip()
            ]
        except OSError:
            return []

    def desideri(self) -> list[dict]:
        """Desideri e impulsi: tracce con categoria DESIDERIO.

        Le lette da isola_stato_interiore.txt sono gia' pronte; qui si
        integrano con le tracce archiviate di categoria DESIDERIO, che
        sono la fonte completa.
        """
        fuori = []
        for record in self.intuizioni():
            if record.get("status") == "ARCHIVED":
                continue
            categoria = str(record.get("category") or "")
            libero = str(record.get("category_free") or "")
            if categoria == "DESIDERIO" or libero.upper() == "DESIDERIO":
                fuori.append(record)
        return fuori

    def statistiche_memoria(self) -> dict:
        """Conteggi per il pannello MEMORIA. Nessun contenuto."""
        try:
            rapporto = self.memoria.rapporto()
            messaggi = rapporto.get("messaggi", {})
        except Exception:  # noqa: BLE001
            messaggi = {}
        pensieri = len(_leggi_jsonl(Path(self.cognizione.thoughts_file)))
        intuizioni = self.intuizioni()
        per_stato = {s: 0 for s in STATI_INTUIZIONE}
        for record in intuizioni:
            stato = str(record.get("status") or "AVAILABLE")
            per_stato[stato] = per_stato.get(stato, 0) + 1
        return {
            "messaggi": int(messaggi.get("totale", 0)),
            "pensieri": pensieri,
            "intuizioni": len(intuizioni),
            "per_stato": per_stato,
            "desideri": len(self.desideri()),
            "tracce_aperte": len(self.stato_interiore()),
        }

    # ------------------------------------------------------------------
    # Ciclo
    # ------------------------------------------------------------------
    def _avanza_azioni(self) -> None:
        """Fa avanzare l'episodio di azione (PARTE AC, sez.89).

        Pilota begin_current_step() / complete_current_step() con le
        DURATE REALI del motore (duration / time_scale). NESSUN thread
        nuovo: gira nel tick, in main thread.

        - episodio non in corso          -> niente
        - passo non iniziato             -> begin + scadenza reale
        - scadenza raggiunta             -> complete (che aggiorna la
          stanza e, se il piano e' finito, chiama da solo
          _complete_episode)
        - eventi in cronologia           -> passo concluso, attesa di Emi,
          azione conclusa (l'avvio lo mostra gia' _applica_esito)
        """
        azioni = getattr(self, "azioni", None)
        if azioni is None:
            return
        try:
            vista = azioni.current_view()
        except Exception:  # noqa: BLE001
            LOGGER.exception("current_view fallito")
            return
        # H24 Fase 2, passo 2 — SOSPENSIONE. Il motore NON viene toccato:
        # plan e current_index restano dov'erano, quindi alla ripresa non
        # si perde nulla e non si ripete nessun passo.
        #
        # SEZIONE CRITICA (passo 2b): il controllo del flag E l'esecuzione
        # del passo stanno qui dentro, condivise con
        # segnala_attivita_chat(). Senza, il thread di invio poteva alzare
        # _sospeso fra "if self._sospeso" e begin/complete: un passo
        # avrebbe cominciato o finito DOCHE il messaggio di Emi era
        # gia' arrivato. Ora segnala_attivita_chat() attende la fine del
        # passo in corso, e da quando torna nessun passo parte piu'.
        evento = None
        with self._mx_avanzamento:
            # Lettura dell'episodio PRIMA di tutto: serve per capire se
            # e' un'attivita' autonoma (R-P5) e resta consistente perche'
            # il solo thread Qt lo muta.
            letto = getattr(azioni, "episode", None)
            autonomo = (
                isinstance(letto, dict)
                and str(letto.get("requester") or "emi") == "isola"
                and str(letto.get("status") or "")
                not in ("COMPLETATO", "ANNULLATO")
            )
            if not autonomo and not self.cognizione.chat_attiva:
                # Nessuna attivita' autonoma da fermare e conversazione
                # finita: il latch non deve restare appeso per ore, o il
                # prossimo episodio partirebbe gia' sospeso a distanza.
                self._messaggio_arrivato = 0.0
            # 2c — CONTROLLO A FILO: se il messaggio e' ARRIVATO mentre
            # stavamo dentro questa sezione, non si comincia e non si
            # completa. E' il latch, non _sospeso: _sospeso puo' non
            # essere ancora scritto perche' l'invio attende il lock.
            if autonomo and self._messaggio_arrivato and not self._sospeso:
                self._sospeso = True
                self._sospeso_da = self._messaggio_arrivato
                LOGGER.info("attivita' autonoma sospesa al messaggio (latch)")
                return
            if self._sospeso:
                return
            if self._sospeso_da:
                # Prima ripresa dopo una sospensione: il tempo passato a
                # conversare non deve essere sottratto al passo in corso,
                # altrimenti complete_current_step() scatterebbe subito.
                # (Fallback: _libera_sospensione() compensa gia' in
                # fretta; questo ramo copre i percorsi che non passano
                # di li, come una ripresa impostata a mano.)
                scarto = time.monotonic() - self._sospeso_da
                if self._azione_scadenza:
                    self._azione_scadenza += scarto
                LOGGER.info("ripresa dopo %.0f s di sospensione", scarto)
                self._sospeso_da = 0.0
            if vista.get("status") != "IN_CORSO":
                return
            episodio = letto or {}
            indice = int(episodio.get("current_index", 0))
            piano = episodio.get("plan") or []
            if not (0 <= indice < len(piano)):
                return
            passo = piano[indice]

            if not episodio.get("step_started"):
                # 2c — ultimo controllo, a filo con la chiamata
                if autonomo and self._messaggio_arrivato:
                    return
                try:
                    evento = azioni.begin_current_step()
                except Exception:  # noqa: BLE001
                    LOGGER.exception("begin_current_step fallito")
                    return
                if not evento.ok:
                    return                  # es. attesa di Emi: non avanza
                durata = float(passo.get("duration", 0.0))
                self._azione_scadenza = (
                    time.monotonic()
                    + max(0.0, float(azioni.real_seconds_for(durata)))
                )
                return

            if time.monotonic() < self._azione_scadenza:
                return                      # il passo sta ancora durando
            # 2c — ultimo controllo, a filo con la chiamata
            if autonomo and self._messaggio_arrivato:
                return
            try:
                evento = azioni.complete_current_step()
            except Exception:  # noqa: BLE001
                LOGGER.exception("complete_current_step fallito")
                return
        # --- fine sezione critica: la gestione degli eventi resta fuori,
        #     cosi' il lock non copre _salva_resoconto (SQLite + proiezione)
        #     ne' la generazione della voce.
        if evento is None or not evento.ok:
            return
        # eventi significativi nella cronologia di Isola. La chat e'
        # riservata agli episodi chiesti da Emi: le attivita' di Isola
        # (requester="isola") restano silenti e finiscono nel log.
        parla = self._parla_in_chat(episodio)
        episode_id = str((episodio or {}).get("id") or "")
        episodi_memoryvision = self.__dict__.get("_episodi_memoryvision", set())
        if episode_id and episode_id in episodi_memoryvision:
            parla = False
            LOGGER.info(
                "risposta Azioni soppressa: MemoryVision ha già gestito la richiesta (%s)",
                episode_id,
            )
        # La risposta iniziale generata da _inoltra() copre l'intero
        # episodio: avvio, passi intermedi e completamento. Il TAB AZIONI
        # e il resoconto registrano comunque l'esito reale del motore.
        # WAITING_EMI resta parlante: e' una domanda, non un'eco.
        if (
            parla
            and evento.event_type in ("STEP_COMPLETED", "EPISODE_COMPLETED")
            and episode_id in self._risposte()
        ):
            parla = False
            LOGGER.info(
                "eco %s non inviato in chat (risposta gia' data all'avvio)",
                evento.event_type,
            )
        if evento.event_type == "EPISODE_COMPLETED":
            if parla:
                self._voce_isola(
                    "L'attività richiesta da Emi è stata completata e il motore "
                    "lo conferma. Esito registrato: " + str(evento.display)
                    + ". Comunica il risultato con parole tue, senza aggiungere "
                      "dettagli non verificati."
                )
            else:
                LOGGER.info("episodio di Isola completato (silente): %s",
                            evento.display)
            # FASE 7: il resoconto FEDELE dell'episodio entra in SQLite.
            # Deriva solo dai dati reali (richiesta, obiettivo, passi
            # previsti/completati, esito): non lo inventa Gemma. UNA
            # scrittura per episodio — questo ramo scatta una volta
            # sola, perche' poi lo stato non e' piu' IN_CORSO e il tick
            # esce prima (nessuna duplicazione).
            self._salva_resoconto(episodio)
        elif evento.event_type == "WAITING_EMI":
            if parla:
                self._voce_isola(
                    "L'attività è in attesa di un'informazione o di un intervento "
                    "di Emi. Dettaglio necessario: " + str(evento.display)
                    + ". Formula tu una sola domanda naturale e breve per "
                      "chiedere ciò che serve."
                )
            else:
                LOGGER.info("episodio di Isola in attesa (silente): %s",
                            evento.display)
        elif evento.event_type == "STEP_COMPLETED":
            if parla:
                self._voce_isola(
                    "Hai appena completato questo singolo passaggio: "
                    + str(evento.display)
                    + ". Aggiorna Emi con una breve frase spontanea nella tua "
                      "voce. Non dire che l'intera attività è conclusa."
                )
            else:
                LOGGER.info("passo di Isola completato (silente): %s",
                            evento.display)

    # ------------------------------------------------------------------
    # FASE H24 — silenzio in chat per le attivita' di Isola
    # ------------------------------------------------------------------
    def registra_decisione_afk(self, decisione: str, attivita: str,
                               frase: str, avviata: bool = False,
                               motivo: str = "", mantenuta: bool = False) -> None:
        """Memoria breve della decisione AFK (0.9.0), origine propria.

        Conserva: decisione (condivisa | tempo libero), attivita' scelta,
        frase formulata da Gemma, data e ora (ts). NON e' una battuta di
        chat e NON e' un resoconto di azione: resta fuori da storia() e
        da rigenera_proiezione(). Un'attività non avviata NON viene
        registrata come eseguita: il resoconto lo scrive solo il motore.
        """
        etichetta = ("attivita' condivisa" if str(decisione) == "condivisa"
                     else "tempo libero")
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        # STATO coerente con il motore, mai anticipato: "si" SOLO dopo
        # event.ok. Se l'avvio e' stato rifiutato lo si DICE.
        if mantenuta:
            stato, riga_avvio = "attività condivisa mantenuta", "mantenuta"
        elif avviata:
            stato, riga_avvio = "attività avviata", "si"
        elif motivo:
            stato, riga_avvio = ("attività non partita",
                                 f"non partita ({str(motivo)[:60]})")
        else:
            stato, riga_avvio = "nessuna attività", "nessuna attivita"
        testo = (f"Decisione AFK: {etichetta}\n"
                 f"Attivita': {str(attivita or 'nessuna').strip()}\n"
                 f"Isola: {str(frase or '').strip()}\n"
                 f"Avvio: {riga_avvio}")
        try:
            self.memoria.aggiungi(ts=ts, label="Isola", testo=testo,
                                  origine=ORIGINE_AFK, riga=None)
        except Exception:  # noqa: BLE001 — la memoria non blocca H24
            LOGGER.exception("Decisione AFK non salvata")
        # Stato corrente per il TAB AZIONI: ogni decisione SOSTITUISCE
        # la precedente (nessun accumulo).
        self.afk = {
            "decisione": str(decisione or "tempo_libero"),
            "attivita": str(attivita or ""),
            "frase": str(frase or ""),
            "stato": stato,
            "quando": ts,
        }

    def _risposte(self) -> set:
        """Episodi per cui la chat ha GIA' risposto all'avvio (lazy).

        Accesso difensivo: le sottoclassi di test costruiscono il
        Controllore senza passare da __init__, quindi il campo puo'
        mancare. Lo si crea al primo uso, senza mai farlo fallire.
        """
        valore = self.__dict__.get("_risposte_chat")
        if valore is None:
            valore = set()
            self.__dict__["_risposte_chat"] = valore
        return valore

    @staticmethod
    def _parla_in_chat(episodio: Any) -> bool:
        """True se gli eventi di QUESTO episodio possono parlare a Emi.

        L'origine e' il campo `requester` dell'episodio, non il testo del
        messaggio: le attivita' con requester="isola" (iniziativa autonoma
        H24 e reazioni ai rumori) restano completamente silenziose nella
        chat, ne' all'avvio, ne' ai singoli passi, ne' alla conclusione o
        all'annullamento. L'avanzamento resta visibile nel TAB AZIONE, che
        legge il motore, e il resoconto fedele finisce comunque in SQLite.
        Gli episodi con requester="emi" (richieste di Emi) e quelli senza
        campo (casi precedenti) mantengono il comportamento di sempre.
        """
        try:
            return str((episodio or {}).get("requester") or "emi") == "emi"
        except Exception:  # noqa: BLE001 — mai zittire Emi per un dubbio
            return True

    # -----------------------------------------------------------------
    # ATTIVITA' CONDIVISA (0.8.0) — sola lettura + chiusura per rimozione
    # -----------------------------------------------------------------
    def _attivita_condivisa(self) -> dict:
        """Residuo dell'attivita' condivisa aperta, oppure {}.

        Nessuna scrittura, nessuna interpretazione: un file mancante o
        corrotto torna {} e il comportamento resta identico a prima.
        """
        try:
            uploads = getattr(getattr(self, "cognizione", None),
                              "uploads_dir", None)
            return leggi_attivita_condivisa(uploads)
        except Exception:  # noqa: BLE001 — il residuo e' opzionale
            LOGGER.exception("Lettura attivita' condivisa fallita")
            return {}

    def _chiudi_attivita_condivisa(self, motivo: str = "") -> bool:
        """Rimuove la chiave: l'unica via di chiusura (docs/VERIFICA.md)."""
        try:
            uploads = getattr(getattr(self, "cognizione", None),
                              "uploads_dir", None)
            return chiudi_attivita_condivisa(uploads, motivo)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Chiusura attivita' condivisa fallita")
            return False

    def _segna_passaggio_attivita(self, nuova: str) -> bool:
        """Caso (2): Emi ha proposto un'attivita' DIVERSA (0.8.1).

        Conserva il contesto precedente e segna il passaggio: NON e' una
        chiusura, l'attivita' condivisa resta aperta finche' Emi non la
        dichiara conclusa.
        """
        try:
            uploads = getattr(getattr(self, "cognizione", None),
                              "uploads_dir", None)
            return segna_passaggio_attivita(uploads, nuova)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Passaggio attivita' condivisa non registrato")
            return False

    def registro_azioni(self) -> str:
        """Vista breve e verificabile delle azioni per il prompt chat.

        Lo stato corrente arriva dall'episodio del motore; gli episodi
        terminali arrivano dai resoconti salvati in SQLite. Nessun testo
        generato dal modello viene promosso a prova di esecuzione.
        """
        righe: list[str] = []
        episodio = getattr(self.azioni, "episode", None) if self.azioni else None
        if isinstance(episodio, dict):
            stato = str(episodio.get("status") or "SCONOSCIUTO")
            richiesta = str(episodio.get("richiesta") or "").strip()
            obiettivo = str(episodio.get("goal") or "").strip()
            piano = list(episodio.get("plan") or [])
            indice = max(0, min(int(episodio.get("current_index", 0)), len(piano)))
            completati = indice
            totale_noto = len(piano)
            if stato in (
                "IN_CORSO", "IN_ATTESA_DI_EMI"
            ):
                riga = f"EPISODIO ATTUALE: {stato}; id={episodio.get('id', '')}"
                if richiesta:
                    riga += f"; richiesta={richiesta}"
                if obiettivo:
                    riga += f"; obiettivo={obiettivo}"
                riga += f"; passi completati={completati}; passi pianificati finora={totale_noto}"
                righe.append(riga)
            elif stato in ("COMPLETATO", "ANNULLATO"):
                riga = f"ULTIMO EPISODIO: {stato}; id={episodio.get('id', '')}"
                if richiesta:
                    riga += f"; richiesta={richiesta}"
                if obiettivo:
                    riga += f"; obiettivo={obiettivo}"
                riga += f"; passi completati={completati}; passi pianificati finora={totale_noto}"
                righe.append(riga)

        try:
            archivio = self.memoria.messaggi(
                origine="azione", limite=5, recenti=True)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Registro azioni SQLite non leggibile")
            archivio = []
        for record in archivio:
            # Il testo ORIGINALE, riga per riga: la normalizzazione in
            # una riga sola serve solo a capire se c'e' qualcosa.
            grezzo = str(record.get("testo") or "")
            if not grezzo.strip():
                continue
            # RIEPILOGO SINTETICO, mai il testo narrativo: ID, stato e
            # passi bastano alla regola qui sotto, mentre il resoconto
            # completo (con i display dei passi) finiva riletto in chat
            # come una battuta di Isola (docs/VERIFICA.md).
            riepilogo = _riepilogo_resoconto(grezzo)
            if riepilogo:
                righe.append(f"RESOCONTO ARCHIVIATO: {riepilogo}")
        # 0.8.0 — l'attivita' condivisa aperta NON e' un episodio: non ha
        # piu' un episodio in RAM ma non e' conclusa. Va detta al
        # Pianificatore, altrimenti Emi al ritorno non ritrova il filo.
        riga_condivisa = riga_attivita_condivisa(self._attivita_condivisa())
        if riga_condivisa:
            righe.append(riga_condivisa)
        if not righe:
            return ("Nessun episodio di azione registrato. Non affermare di "
                    "aver eseguito azioni fisiche non documentate.")
        return "\n".join(righe)[:5000]

    def _salva_azione_non_avviata(self, richiesta: str,
                                   motivo: str = "") -> None:
        """Registra che il motore NON ha avviato l'azione richiesta."""
        try:
            testo = (
                f"Richiesta di Emi: {str(richiesta or '').strip()}\n"
                "Esito verificato dal motore: NON_AVVIATO. "
                "Nessun episodio e nessun passo sono stati eseguiti."
            )
            if motivo:
                testo += f" Motivo: {str(motivo).strip()}"
            self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"),
                label="Isola", testo=testo, origine="azione", riga=None,
            )
        except Exception:  # noqa: BLE001
            LOGGER.exception("Esito azione non avviata non salvato")

    def _salva_resoconto(self, episodio: dict) -> None:
        """Resoconto verificabile dell'episodio -> SQLite.

        Vengono archiviati soltanto episodi terminali realmente gestiti
        dal motore. COMPLETATO e ANNULLATO restano distinti; i passi
        completati non vengono confusi con quelli soltanto pianificati.
        """
        if not isinstance(episodio, dict):
            return
        # DOPPIA RISPOSTA (0.8.4): episodio terminale -> la memoria di
        # "gia' risposto" si svuota qui, in un solo punto.
        episode_id = str((episodio or {}).get("id") or "")
        self._risposte().discard(episode_id)
        self.__dict__.get("_episodi_memoryvision", set()).discard(episode_id)
        if episodio.get("_resoconto_salvato"):
            return
        stato = str(episodio.get("status") or "")
        if stato not in ("COMPLETATO", "ANNULLATO"):
            return
        try:
            piano_corrente = list(episodio.get("plan") or [])
            indice_corrente = max(0, min(
                int(episodio.get("current_index", 0)), len(piano_corrente)))
            piano = piano_corrente
            completati = indice_corrente
            # Passo 5, correzione B — autonoma SOLO requester=="isola".
            # Prima era requester != "emi": qualsiasi altro valore veniva
            # etichettato "iniziativa autonoma di Isola" ed entrava nel
            # contesto dell'assenza. Ora i tre casi sono distinti.
            richiedente = str(episodio.get("requester") or "").strip().lower()
            autonomo = richiedente == "isola"
            richiesta = str(episodio.get("richiesta") or "").strip()
            if not richiesta and richiedente == "emi":
                for r in reversed(self.memoria.messaggi()):
                    if str(r.get("ruolo") or "") == "emi":
                        richiesta = str(r.get("testo") or "")
                        break

            righe = [f"ID episodio: {episodio.get('id') or 'non disponibile'}"]
            # Tre etichette, non due: un requester sconosciuto (o assente)
            # NON diventa un'iniziativa autonoma di Isola.
            if autonomo:
                righe.append("Origine: iniziativa autonoma di Isola")
            elif richiedente == "emi":
                righe.append("Origine: richiesta di Emi")
            else:
                righe.append("Origine: richiedente non specificato")
            if richiesta:
                righe.append(f"Richiesta di Emi: {richiesta}")
            obiettivo = str(episodio.get("goal") or "").strip()
            if obiettivo:
                righe.append(f"Obiettivo: {obiettivo}")

            if piano:
                previsti = "; ".join(
                    f"{i + 1}) {(p.get('meta') or {}).get('intent') or 'altro'}"
                    + (f" -> {(p.get('meta') or {}).get('luogo')}"
                       if (p.get('meta') or {}).get('luogo') else "")
                    for i, p in enumerate(piano))
                righe.append(f"Passi pianificati ({len(piano)}): {previsti}")

            fatti = [
                str(p.get("display") or "").strip()
                for p in piano[:completati]
                if str(p.get("display") or "").strip()
            ]
            if fatti:
                righe.append(f"Passi completati ({len(fatti)}): " + "; ".join(fatti))

            non_fatti = [
                str(p.get("display") or "").strip()
                for p in piano[completati:]
                if str(p.get("display") or "").strip()
            ]
            if stato == "ANNULLATO" and non_fatti:
                righe.append(
                    f"Passi non eseguiti ({len(non_fatti)}): " + "; ".join(non_fatti))

            esito = str(episodio.get("final_display") or "").strip()
            if stato == "COMPLETATO":
                righe.append(f"Esito verificato dal motore: COMPLETATO"
                             + (f" — {esito}" if esito else ""))
            else:
                righe.append(f"Esito verificato dal motore: ANNULLATO"
                             + (f" — {esito}" if esito else ""))

            testo = "\n".join(righe)
            salvato = self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"),
                label="Isola", testo=testo, origine="azione", riga=None,
            )
            # La chiamata e' idempotente per la vita dell'episodio:
            # anche se SQLite segnala un duplicato, non si ritenta a ogni tick.
            episodio["_resoconto_salvato"] = True
            if salvato and getattr(self.conversazione, "proiezione_attiva", False):
                self.memoria.rigenera_proiezione()
            LOGGER.info("resoconto episodio %s salvato: %s",
                        str(episodio.get("id") or "")[:12], stato)
            self._pubblica_report_tempo_libero(episodio)
        except Exception:  # noqa: BLE001 — mai bloccare il ciclo azioni
            LOGGER.exception("Resoconto azione non salvato")

    def _pubblica_report_tempo_libero(self, episodio: dict) -> None:
        """Racconta la decisione AFK e il suo esito, senza inventare fatti.

        Si applica a tutte le iniziative AFK di Isola, condivise o
        individuali. Il piano AFK corrente contiene un solo passo:
        il confronto usa goal, display del passo e current_index.
        """
        if not isinstance(episodio, dict):
            return
        if (str(episodio.get("type") or "").upper() != "AFK"
                or str(episodio.get("requester") or "").lower() != "isola"):
            return
        stato = str(episodio.get("status") or "")
        if stato not in ("COMPLETATO", "ANNULLATO"):
            return
        episode_id = str(episodio.get("id") or "")
        if not episode_id or episodio.get("_report_tempo_libero_avviato"):
            return
        piano = [p for p in (episodio.get("plan") or [])
                 if isinstance(p, dict)]
        try:
            indice = max(0, min(int(episodio.get("current_index", 0)),
                                len(piano)))
        except (TypeError, ValueError):
            indice = 0
        obiettivo = _clip_testo(episodio.get("goal"), 240)
        if not obiettivo:
            return
        descrizione = _clip_testo(
            piano[0].get("display") if piano else "", 300)
        fatti = [_clip_testo(p.get("display"), 240)
                 for p in piano[:indice] if _clip_testo(p.get("display"), 240)]
        non_fatti = [_clip_testo(p.get("display"), 240)
                     for p in piano[indice:]
                     if _clip_testo(p.get("display"), 240)]
        esito = "completata" if stato == "COMPLETATO" else "interrotta"
        parti = [
            "[Esperienza autonoma di Isola da raccontare a Emi]",
            f"Scelta iniziale: {obiettivo}.",
        ]
        if descrizione:
            parti.append(f"Come Isola aveva pensato di farlo: {descrizione}.")
        if fatti:
            parti.append("Il motore ha registrato come svolto: "
                         + "; ".join(fatti) + ".")
        else:
            parti.append("Il motore non ha registrato passi completati.")
        if non_fatti:
            parti.append("Era ancora da fare: " + "; ".join(non_fatti) + ".")
        parti.append(f"Esito registrato dal motore: {esito}.")
        parti.append(
            "Racconta a Emi in prima persona, con tono spontaneo e "
            "colloquiale, cosa volevi fare e cosa è successo davvero. "
            "Niente intestazioni o formule come 'durante il mio tempo "
            "libero' o 'ecco il resoconto'. Se qualcosa è rimasto da fare, "
            "dillo con naturalezza. Non inventare altre attività, luoghi, "
            "sensazioni o motivazioni. Si tratta dell'avanzamento narrativo "
            "del mondo simulato, non di una verifica fisica esterna."
        )
        contesto = "\n".join(parti)
        with self._mx_report:
            self._report_tempo_libero_pendenti[episode_id] = contesto
        try:
            chat_attiva = bool(
                getattr(getattr(self, "cognizione", None), "chat_attiva", False)
                or self.sta_scrivendo
            )
        except Exception:  # noqa: BLE001 — in caso di dubbio non sovrapporre voci
            chat_attiva = True
        voce = getattr(self, "_voce_in_corso", None)
        if voce is not None and voce.is_set():
            chat_attiva = True
        if chat_attiva:
            LOGGER.info("report Tempo Libero in attesa della chat: %s",
                        episode_id[:12])
            return
        if self._invia_report_tempo_libero_pendenti():
            episodio["_report_tempo_libero_avviato"] = True

    def _invia_report_tempo_libero_pendenti(self) -> bool:
        """Prenota un report e avvia una sola voce; resta pendente se fallisce."""
        # I controlli esterni evitano lavoro inutile; la prenotazione sotto
        # _mx_report decide atomicamente chi può usare il report.
        voce = getattr(self, "_voce_in_corso", None)
        if (self.sta_scrivendo or self.cognizione.chat_attiva
                or (voce is not None and voce.is_set())):
            return False
        with self._mx_report:
            pendenti = self._report_tempo_libero_pendenti
            in_corso = self._report_tempo_libero_in_corso
            episode_id = next(
                (key for key in pendenti if key not in in_corso), None)
            if episode_id is None:
                return False
            contesto = pendenti.get(episode_id) or ""
            if not contesto:
                pendenti.pop(episode_id, None)
                return False
            in_corso.add(episode_id)

        def concluso(riuscito: bool) -> None:
            with self._mx_report:
                self._report_tempo_libero_in_corso.discard(episode_id)
                if riuscito:
                    self._report_tempo_libero_pendenti.pop(episode_id, None)
            if riuscito:
                LOGGER.info("report Tempo Libero consegnato: %s",
                            episode_id[:12])
            else:
                LOGGER.warning(
                    "report Tempo Libero non generato; resta in coda: %s",
                    episode_id[:12])

        try:
            avvio = self._voce_isola(contesto, on_complete=concluso)
        except Exception:  # noqa: BLE001 — il resoconto non blocca il motore
            LOGGER.exception("Avvio report Tempo Libero fallito")
            concluso(False)
            return False
        if not avvio.get("eseguito"):
            concluso(False)
            return False
        return True

    # ------------------------------------------------------------------
    # H24 FASE 2, PASSO 3 — RIPRESA / ABBANDONO DI UN'ATTIVITA' SOSPESA
    # ------------------------------------------------------------------
    def _libera_sospensione(
        self, *, verifica_messaggio: bool = False,
        episodio_id: Optional[str] = None,
    ) -> bool:
        """Riavvia l'avanzamento solo se l'episodio atteso e' ancora corrente.

        episodio_id protegge il verdetto asincrono da una sostituzione
        dell'episodio mentre il Pianificatore stava lavorando. Il controllo
        dell'identita', quello del silenzio e la liberazione avvengono
        nella stessa sezione critica usata da _avanza_azioni().
        """
        with self._mx_avanzamento:
            if episodio_id is not None:
                azioni = getattr(self, "azioni", None)
                corrente = getattr(azioni, "episode", None) if azioni else None
                if (not isinstance(corrente, dict)
                        or str(corrente.get("id") or "") != str(episodio_id)):
                    LOGGER.info(
                        "ripresa ignorata: episodio atteso %s non piu' corrente",
                        str(episodio_id)[:12],
                    )
                    return False
            if verifica_messaggio and (
                    self.cognizione.chat_attiva
                    or time.monotonic() - self._ultimo_messaggio
                    < ATTESA_RIPRESA_S):
                LOGGER.info("ripresa rimandata: e' arrivato un messaggio "
                            "di Emi durante la valutazione")
                return False
            if self._sospeso_da:
                scarto = time.monotonic() - self._sospeso_da
                if self._azione_scadenza:
                    self._azione_scadenza += scarto
                LOGGER.info("ripresa dopo %.0f s di sospensione", scarto)
                self._sospeso_da = 0.0
            self._messaggio_arrivato = 0.0
            self._sospeso = False
            return True

    def _valuta_ripresa_autonoma(self) -> None:
        """Al riposo, decide se riprendere o abbandonare (una volta).

        Condizioni, in ordine: sospeso · nessuna valutazione gia' in
        corso · Isola non sta scrivendo · ATTESA_RIPRESA_S di silenzio
        continuo (un messaggio rinfresca _ultimo_messaggio) · episodio
        autonomo ancora vivo. requester != "isola" -> R-P5, fuori.
        """
        if not self._sospeso or self._ripresa_in_corso:
            return
        if self.sta_scrivendo:
            return
        if time.monotonic() - self._ultimo_messaggio < ATTESA_RIPRESA_S:
            return
        azioni = getattr(self, "azioni", None)
        if azioni is None:
            return
        episodio = getattr(azioni, "episode", None)
        if not isinstance(episodio, dict):
            self._libera_sospensione()
            return
        if str(episodio.get("requester") or "emi") != "isola":
            self._libera_sospensione()      # R-P5: non e' nostro caso
            return
        if str(episodio.get("status") or "") in ("COMPLETATO", "ANNULLATO"):
            self._libera_sospensione()      # niente da riprendere
            return
        pianificatore = getattr(self, "pianificatore", None)
        prenota = getattr(self, "prenota_pianificatore", None)
        if (pianificatore is None or not callable(prenota)
                or not hasattr(pianificatore, "valuta_ripresa")):
            # Nessun modo di decidere -> default "riprendi": un errore
            # non deve mai bloccare l'autonomia (R-P1). Stesso controllo
            # finale atomico del verdetto "riprendi".
            LOGGER.info("ripresa senza valutazione: pianificatore assente")
            self._libera_sospensione(
                verifica_messaggio=True,
                episodio_id=str(episodio.get("id") or ""),
            )
            return
        self._ripresa_in_corso = True
        threading.Thread(
            target=self._esegui_valutazione, args=(dict(episodio),),
            daemon=True, name="isola-ripresa",
        ).start()

    def _esegui_valutazione(self, episodio: dict) -> None:
        """Thread: chiede al Pianificatore e applica l'esito.

        Il planner viene prenotato e rilasciato qui (mai mentre Emi
        scrive: la priorita' 0 della chat lo annullerebbe comunque), e
        _ripresa_in_corso viene azzerato in un finally annidato: un
        errore non deve mai lasciare la ripresa bloccata.
        """
        esito = None
        prenotato = False
        try:
            prenota = getattr(self, "prenota_pianificatore", None)
            try:
                if callable(prenota):
                    prenotato = bool(prenota())
            except Exception:  # noqa: BLE001
                LOGGER.exception("Prenotazione del pianificatore fallita")
                prenotato = False
            if prenotato:
                try:
                    esito = self._chiedi_ripresa(episodio)
                except Exception:  # noqa: BLE001
                    LOGGER.exception("valuta_ripresa fallita")
                    esito = None
        finally:
            if prenotato:
                rilascia = getattr(self, "rilascia_pianificatore", None)
                if callable(rilascia):
                    try:
                        rilascia()
                    except Exception:  # noqa: BLE001
                        LOGGER.exception("Rilascio del pianificatore fallito")
            try:
                self._applica_esito_ripresa(esito, episodio)
            finally:
                self._ripresa_in_corso = False

    def _chiedi_ripresa(self, episodio: dict):
        """Costruisce gli argomenti e chiama IsolaPlanner.valuta_ripresa."""
        piano = list(episodio.get("plan") or [])
        indice = max(0, min(int(episodio.get("current_index", 0)), len(piano)))

        def display(p: Any) -> str:
            return str((p or {}).get("display") or "").strip()

        fatti = [x for x in (display(p) for p in piano[:indice]) if x]
        mancanti = [x for x in (display(p) for p in piano[indice:]) if x]
        conversazione = ""
        try:
            conv = getattr(self, "conversazione", None)
            if conv is not None:
                conversazione = "\n".join(
                    ("Emi: " if m.get("role") == "user" else "Isola: ")
                    + str(m.get("content") or "")
                    for m in conv.storia()
                )
        except Exception:  # noqa: BLE001 — la conversazione e' contesto, non vincolo
            LOGGER.debug("Cronologia non leggibile per la ripresa", exc_info=True)
        try:
            from isola_posizioni import contesto_presenza, leggi_presenza
            presenza = leggi_presenza(
                getattr(getattr(self, "cognizione", None), "uploads_dir", None))
            contesto_posizioni = contesto_presenza(presenza)
        except Exception:  # noqa: BLE001 — l'incertezza resta esplicita
            from isola_posizioni import contesto_presenza
            contesto_posizioni = contesto_presenza(None)
        return self.pianificatore.valuta_ripresa(
            obiettivo=str(episodio.get("goal") or episodio.get("obiettivo") or ""),
            passi_fatti=fatti,
            passi_mancanti=mancanti,
            conversazione=conversazione,
            positions=contesto_posizioni,
        )

    def _applica_esito_ripresa(self, esito: Any, episodio: dict) -> None:
        """Riprende, abbandona o rimanda senza agire su episodi sostituiti."""
        scelta, motivo = "riprendi", ""
        if isinstance(esito, dict):
            valore = str(esito.get("esito") or "").strip().lower()
            if valore in ("riprendi", "abbandona"):
                scelta = valore
            motivo = str(esito.get("motivo") or "").strip()
        # esito None / invalido -> "riprendi" (default concordato, R-P1)
        episodio_id = str(episodio.get("id") or "")
        if not episodio_id:
            LOGGER.warning("ripresa ignorata: episodio valutato senza ID")
            return

        if scelta == "abbandona":
            # Verifica e cancel sono atomici rispetto alla sostituzione
            # dell'episodio e all'avanzamento del thread Qt.
            annullamento = None
            attuale = None
            with self._mx_avanzamento:
                corrente = getattr(self.azioni, "episode", None) if self.azioni else None
                if (not isinstance(corrente, dict)
                        or str(corrente.get("id") or "") != episodio_id):
                    LOGGER.info("ripresa: episodio cambiato, nessuna azione")
                    return
                try:
                    annullamento = self.azioni.cancel(
                        ("Attivita' autonoma non piu' pertinente: " + motivo)[:200])
                except Exception:  # noqa: BLE001
                    LOGGER.exception("Annullamento dell'attivita' autonoma fallito")
                # Copia lo stato DOPO cancel: il resoconto deve vedere
                # status=ANNULLATO, non la fotografia IN_CORSO precedente.
                corrente_dopo = getattr(self.azioni, "episode", None)
                if (annullamento is not None and annullamento.ok
                        and isinstance(corrente_dopo, dict)
                        and str(corrente_dopo.get("id") or "") == episodio_id):
                    attuale = dict(corrente_dopo)
                # Se il cancel non riesce, si rimuove comunque la sospensione
                # dell'episodio ancora corrente, come nel comportamento storico.
                if (isinstance(corrente_dopo, dict)
                        and str(corrente_dopo.get("id") or "") == episodio_id):
                    if self._sospeso_da:
                        scarto = time.monotonic() - self._sospeso_da
                        if self._azione_scadenza:
                            self._azione_scadenza += scarto
                    self._sospeso_da = 0.0
                    self._messaggio_arrivato = 0.0
                    self._sospeso = False
            if annullamento is not None and annullamento.ok:
                LOGGER.info("attivita' autonoma abbandonata: %s",
                            motivo or "nessun motivo")
                self._salva_resoconto(attuale)
            return

        # Il controllo dei 60 s e la verifica dell'identita' dell'episodio
        # sono eseguiti insieme alla liberazione, sotto _mx_avanzamento.
        self._libera_sospensione(
            verifica_messaggio=True, episodio_id=episodio_id,
        )

    # ------------------------------------------------------------------
    # SALUTO DI RICONGIUNGIMENTO — Isola entra nella stanza di Emi
    # ------------------------------------------------------------------
    def _saluta_ricongiungimento(self) -> None:
        """Fronte di arrivo: Isola e'entrata dove si trova Emi.

        CHIAMA: tick(), subito dopo _avanza_azioni().
        NON simula nulla: il grilletto e' la lettura del file che
        _aggiorna_stanza() scrive davvero in complete_current_step(),
        quindi la posizione cambia SOLO a movimento compiuto.
        Il testo lo scrive Gemma via _voce_isola -> Conversazione (DNA):
        qui passa un solo contesto fattuale, il Pianificatore non c'e'.
        Se la voce e' gia' in corso o Emi sta scrivendo, il fronte NON
        viene consumato: si riprova al tick successivo.
        """
        try:
            esito = leggi_presenza(
                getattr(self.cognizione, "uploads_dir", None))
        except Exception:  # noqa: BLE001 — lettura fallita: nessun saluto
            return
        if esito is None:
            return
        chiave = (str(esito.stato or ""),
                  str(esito.isola or "").strip().lower())
        precedente = self._ricongiungimento_prev
        self._ricongiungimento_prev = chiave

        if precedente is None:
            return                      # prima lettura: si inizializza
        if chiave[0] != CONSENTITA:
            return                      # ancora separati o ignoti
        if precedente[0] == CONSENTITA:
            return                      # gia' insieme: nessun fronte
        if chiave[1] == precedente[1]:
            # la stanza di ISOLA non e' cambiata: e' Emi entrato da lei.
            # Lei non si e' mossa, quindi non "ritrova" nessuno.
            return
        # --- ORIGINE DEL MOVIMENTO (0.9.2): due casi, un solo saluto ---
        # (a) lo spostamento e' la risposta a una richiesta ESPRESSA di
        #     Emi (episodio con requester="emi" o con `richiesta`): la
        #     chat ha GIA' risposto in _inoltra -> nessun secondo saluto
        #     automatico per lo STESSO movimento;
        # (b) spostamento autonomo (rumore, iniziativa: requester="isola",
        #     richiesta vuota) -> saluto spontaneo come prima.
        # Il fronte e' gia' stato consumato sopra: qui si sceglie solo se
        # parlare. NON si disattiva nulla globalmente.
        episodio = (getattr(self.azioni, "episode", None)
                    if self.azioni else None)
        if isinstance(episodio, dict):
            origine = str(episodio.get("requester") or "").strip().lower()
            richiesta = str(episodio.get("richiesta") or "").strip()
            if origine == "emi" or richiesta:
                LOGGER.info(
                    "ricongiungimento: spostamento richiesto da Emi -> "
                    "nessun saluto automatico (risposta gia' data)")
                return
        # --- fronte positivo: nessuna interruzione, nessuna perdita ---
        if (self.sta_scrivendo
                or self.cognizione.chat_attiva
                or self._voce_in_corso.is_set()):
            self._ricongiungimento_prev = precedente   # si riprova dopo
            return
        LOGGER.info("ricongiungimento: Isola in %s con Emi", esito.isola)
        self._voce_isola(
            "Sei appena entrata nella stanza dove si trova Emi, dopo aver "
            "seguito un rumore. E' un incontro spontaneo: non c'e' una "
            "domanda da cui rispondere. Salutalo brevemente e con le tue "
            "parole, una o due frasi. Non dire di aver compiuto altro e "
            "non inventare dettagli."
        )

    def tick(self) -> bool:
        if self._chiuso.is_set():
            return False
        # --- AZIONI: avanzano SEMPRE, anche mentre Isola scrive ---
        try:
            self._avanza_azioni()
        except Exception:  # noqa: BLE001
            LOGGER.exception("Avanzamento azioni fallito")
        # --- SALUTO DI RICONGIUNGIMENTO: subito dopo l'avanzamento, cosi'
        # il fronte e' letto DOPO che complete_current_step() ha scritto
        # la posizione, e PRIMA del ritorno per "Isola sta scrivendo"
        # (altrimenti il fronte andrebbe perso). Non tocca H24.
        try:
            self._saluta_ricongiungimento()
        except Exception:  # noqa: BLE001 — mai fermare il tick
            LOGGER.exception("Saluto di ricongiungimento fallito")
        # --- ISOLA STA SCRIVENDO: niente pensieri.
        # Prima dei controlli di riposo, perche' chat_attiva si spegne
        # dopo 8 s anche se la risposta e' ancora in corso.
        if self.sta_scrivendo:
            return False
        # FASE 4c: la pubblicazione AUTOMATICA dei desideri in chat e'
        # stata rimossa. I desideri restano nella vita cognitiva di
        # Isola (categoria DESIDERIO, pannello SEZ-11, intuizioni,
        # archivi): nessun percorso li pubblica piu' da solo.
        if self.cognizione.chat_attiva:
            if time.monotonic() - self._ultimo_messaggio >= self._attesa_riposo:
                self.segnala_riposo_chat()
            return False
        # I report AFK in coda vengono inviati appena la chat e le
        # altre voci sono libere; non restano in attesa del prossimo
        # messaggio di Emi.
        try:
            if self._invia_report_tempo_libero_pendenti():
                return False
        except Exception:  # noqa: BLE001 — il report non deve fermare H24
            LOGGER.exception("Invio report Tempo Libero pendente fallito")
        # H24 Fase 2, passo 3 — RIPRESA. Si entra qui solo con
        # chat_attiva False (cioe' almeno ATTESA_RIPOSO dall'ultimo
        # messaggio): la soglia vera e' ATTESA_RIPRESA_S, dentro.
        try:
            self._valuta_ripresa_autonoma()
        except Exception:  # noqa: BLE001 — mai fermare il tick
            LOGGER.exception("Valutazione di ripresa fallita")
        # FASE H24-1 — iniziativa AFK indipendente dal ciclo dei Pensieri.
        # La chat e' gia' stata esclusa sopra (sta_scrivendo/chat_attiva).
        # Non subordinare questa decisione a _in_corso o al focus finestra:
        # il worker LLM serializza comunque le richieste a Gemma.
        self._iniziativa_autonoma()
        # --- PENSIERO AUTONOMO ---
        # Questi due gate riguardano SOLO la generazione dei Pensieri.
        if self._in_corso.is_set():
            return False
        if self.cognizione.is_locked_by_webui():
            return False
        # OFF sospende soltanto il flusso dei pensieri: le iniziative
        # autonome sono gia' state valutate e restano indipendenti.
        if not self._pensieri_abilitati.is_set():
            return False
        if time.monotonic() < self._prossimo_pensiero:
            return False
        self._in_corso.set()
        self._thread = threading.Thread(
            target=self._genera, daemon=True, name="isola-pensiero"
        )
        self._thread.start()
        return True

    # ------------------------------------------------------------------
    # FASE H24-1 — INIZIATIVA AUTONOMA: solo il "quando"
    # ------------------------------------------------------------------
    def imposta_afk_abilitato(self, abilitato: bool) -> None:
        """Abilita AFK manuale; OFF blocca solo le iniziative future."""
        with self._afk_lock:
            if abilitato:
                if not self._afk_abilitato.is_set():
                    self._afk_attivo_da = time.monotonic()
                    # Il primo tentativo è ammesso appena scadono i 30 s,
                    # senza dipendere dal tempo trascorso dall'avvio di Windows.
                    self._ultima_iniziativa = (
                        self._afk_attivo_da - INIZIATIVA_INTERVALLO_S
                    )
                    self._afk_abilitato.set()
            else:
                if self._afk_abilitato.is_set():
                    self._accoda_report_contatto_afk()
                self._afk_abilitato.clear()
                self._afk_attivo_da = 0.0

    def _accoda_report_contatto_afk(self) -> None:
        """Accoda una sola sintesi se AFK termina mentre il contatto è ancora attivo."""
        decisione = getattr(self, "afk", None)
        if not isinstance(decisione, dict) or decisione.get("decisione") != "condivisa":
            return
        try:
            from isola_posizioni import leggi_interazione_corporea
            uploads = getattr(getattr(self, "cognizione", None), "uploads_dir", None)
            stato = leggi_interazione_corporea(uploads)
        except Exception:
            LOGGER.debug("Stato corporeo non leggibile al termine AFK", exc_info=True)
            return
        if not stato.get("attiva"):
            return
        descrizione = str(stato.get("descrizione") or decisione.get("attivita") or "").strip()
        frase = str(decisione.get("frase") or "").strip()
        quando = str(decisione.get("quando") or time.strftime("%Y-%m-%d %H:%M:%S"))
        chiave = "contatto-afk-" + quando.replace(":", "").replace(" ", "-")
        with self._mx_report:
            pendenti = self._report_tempo_libero_pendenti
            if chiave in pendenti:
                return
        parti = [
            "[Esperienza condivisa da raccontare a Emi]",
            f"Durante AFK hai scelto di mantenere questa attività: {descrizione or 'il contatto già in corso'}.",
        ]
        if frase:
            parti.append("La tua decisione: " + frase)
        parti.append(
            "Racconta in prima persona, con naturalezza e senza formule introduttive, "
            "che hai scelto di restare in questa attività fino alla disattivazione di AFK. "
            "Non inventare gesti, durata precisa, sensazioni o dettagli non registrati."
        )
        with self._mx_report:
            pendenti = self._report_tempo_libero_pendenti
            if chiave not in pendenti:
                pendenti[chiave] = "\n".join(parti)

    def afk_abilitato(self) -> bool:
        return self._afk_abilitato.is_set()

    def stato_afk(self) -> dict:
        """Stato per il pulsante Qt, incluso il conto alla rovescia iniziale."""
        with self._afk_lock:
            abilitato = self._afk_abilitato.is_set()
            trascorsi = (time.monotonic() - self._afk_attivo_da
                         if abilitato and self._afk_attivo_da else 0.0)
        rimanenti = max(0.0, 30.0 - trascorsi) if abilitato else 0.0
        return {
            "abilitato": abilitato,
            "secondi_rimanenti": int(rimanenti + 0.999),
        }

    def avvia_afk_se_abilitato(self, avvio: Callable[[], Any]) -> Any:
        """Serializza OFF con l'avvio: se OFF arriva prima, non parte."""
        with self._afk_lock:
            if not self._afk_abilitato.is_set():
                return None
            return avvio()

    def _iniziativa_autonoma(self) -> bool:
        """Richiede iniziative solo quando AFK manuale è ON da 30 secondi.

        Dopo il primo via, mantiene l'intervallo esistente fra i tentativi.
        La chat e gli altri gate del Controllore restano invariati.
        """
        richiesta = getattr(self, "iniziativa", None)
        if richiesta is None or not self._afk_abilitato.is_set():
            return False
        adesso = time.monotonic()
        if not self._afk_attivo_da or adesso - self._afk_attivo_da < 30.0:
            return False
        # Se Emi è tornata, l'AFK resta armato ma aspetta che la
        # conversazione sia davvero terminata prima di consumare un tentativo.
        if self.emi_attivo():
            return False
        if adesso - self._ultima_iniziativa < INIZIATIVA_INTERVALLO_S:
            return False
        # Lo stato corporeo viene valutato da Gemma: la decisione AFK
        # può mantenere il contatto già in corso senza avviare un'azione nuova.
        # Si segna il tentativo anche se il CicloPonte è occupato:
        # niente richieste ripetute a ogni tick.
        self._ultima_iniziativa = adesso
        try:
            return bool(richiesta())
        except Exception:  # noqa: BLE001 — mai fermare il ciclo dei pensieri
            LOGGER.debug("iniziativa autonoma non richiesta", exc_info=True)
            return False

    def imposta_pensieri_abilitati(self, abilitati: bool) -> None:
        """Attiva o sospende solo la generazione dei pensieri autonomi."""
        if not abilitati:
            self._pensieri_abilitati.clear()
            # Scarta eventuali pensieri pronti ma non ancora mostrati.
            while True:
                try:
                    self._coda_pensieri.get_nowait()
                except queue.Empty:
                    break
            return
        if not self._pensieri_abilitati.is_set():
            self._pensieri_abilitati.set()
            pausa = self._rand.randint(self._pausa[0], self._pausa[1])
            self._prossimo_pensiero = time.monotonic() + pausa / 1000.0

    def _annulla(self) -> bool:
        return (
            not self._pensieri_abilitati.is_set()
            or self.cognizione.chat_attiva
        )

    def _prossimo_trigger(self) -> str:
        """Da dove parte il prossimo pensiero.

        Il motore aggiunge il CONTESTO CORPOREO solo per "AVVIO SISTEMA"
        e "RIPRESA DOPO ATTIVITA" (isola_cognitive_engine, riga1741):
        con un trigger sempre uguale ("FLUSSO INTERIORE") il primo
        pensiero della sessione non riceveva MAI il corpo.
        """
        if self._primo_pensiero:
            self._primo_pensiero = False
            return "AVVIO SISTEMA"
        if self._ripresa_dopo_chat:
            self._ripresa_dopo_chat = False
            return "RIPRESA DOPO ATTIVITA"
        return "FLUSSO INTERIORE"

    def _genera(self) -> None:
        try:
            esito = self.cognizione.generate_thought_via_lm_studio(
                trigger_source=self._prossimo_trigger(),
                cancel_check=self._annulla,
            )
            if esito and self._pensieri_abilitati.is_set():
                self._coda_pensieri.put(esito)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Generazione del pensiero fallita")
        finally:
            self._in_corso.clear()
            pausa = self._rand.randint(self._pausa[0], self._pausa[1])
            self._prossimo_pensiero = time.monotonic() + pausa / 1000.0

    def svuota_pensieri(self, limite: int = 20) -> list[tuple]:
        presi: list[tuple] = []
        if not self._pensieri_abilitati.is_set():
            while True:
                try:
                    self._coda_pensieri.get_nowait()
                except queue.Empty:
                    break
            return presi
        while len(presi) < limite:
            try:
                presi.append(self._coda_pensieri.get_nowait())
            except queue.Empty:
                break
        return presi

    @property
    def pensiero_in_corso(self) -> bool:
        return self._in_corso.is_set()

    # ------------------------------------------------------------------
    # Chat
    # ------------------------------------------------------------------
    # ------------------------------------------------------------------
    # FASE 1 — GATE DI PRESENZA (docs/VERIFICA.md sez.12 e 13)
    # Un solo controllo, PRIMA di ogni chiamata a conversazione.rispondi:
    # il messaggio bloccato non entra nello storico e quindi non arriva
    # nemmeno al ponte (che legge la proiezione della cronologia).
    # Entrambi i percorsi sono coperti e nessuno e' aggirabile:
    #   sincrono  -> invia()
    #   asincrono -> invia_in_thread() -> _invia_sotto(), che e'
    #                raggiungibile SOLO da invia_in_thread()
    # ------------------------------------------------------------------
    def gate_presenza(self) -> tuple[bool, str, str]:
        """Esito del gate di presenza, per i chiamanti esterni (P1).

        Ritorna (bloccato, avviso, stato), con stato in
        {consentita, stanze_diverse, posizione_sconosciuta}.
        Nessuna posizione di default: un errore di lettura vale ignoto,
        come prima — qui non si sblocca inventando una stanza.
        """
        try:
            esito = leggi_presenza(
                getattr(self.cognizione, "uploads_dir", None))
        except Exception:  # noqa: BLE001 — nessuna lettura: resta ignoto
            esito = None
        # nessuna posizione -> non si sblocca inventando una stanza
        if esito is None:
            return True, avviso_blocco(None), "posizione_sconosciuta"
        if not esito.consentita:
            stato = str(esito.stato or "posizione_schiusa")
            # l'unico stato che apre il ricongiungimento e' DIVERSE:
            # tutto il resto (mancato, etichetta non riconosciuta) resta
            # posizione sconosciuta, come da regola FASE 2.
            if stato != DIVERSE:
                stato = "posizione_sconosciuta"
            return True, avviso_blocco(esito), stato
        return False, "", "consentita"

    def _gate_presenza(self) -> Optional[str]:
        """Avviso da mostrare, oppure None se la comunicazione e' permessa."""
        bloccato, avviso, _stato = self.gate_presenza()
        return avviso if bloccato else None

    def _prova_ricongiungimento(self, stato: str) -> None:
        """P4 — un tentativo di Emi con il gate chiuso riapre la finestra.

        Vale SOLO per stanze_diverse: e' l'unico stato in cui lo stimolo
        del rumore esiste gia' (percezione_sonora). Qui NON si passa il
        messaggio, NON si chiama il pianificatore e NON si crea stimoli:
        si accorcia solo il backoff, e solo se e' attivo.
        """
        if stato != DIVERSE:
            return
        rinforza = getattr(self, "rinnova_percipione", None)
        if not callable(rinforza):
            return                      # shell vecchia: niente hook
        try:
            rinforza()
        except Exception:  # noqa: BLE001 — mai fermare l'invio
            LOGGER.debug("ricongiungimento non rinnovato", exc_info=True)

    def invia(self, testo: str) -> dict[str, Any]:
        testo = (testo or "").strip()
        if not testo:
            return {"eseguito": False, "motivo": "messaggio vuoto"}
        # FASE 1: qui si decide se il messaggio entra o no.
        # Prima di segnala_attivita_chat(): nessun turno comincia.
        bloccato, blocco, stato = self.gate_presenza()
        if bloccato:
            # P4 — IL MESSAGGIO NON PASSA: il gate resta dov'e'.
            self._prova_ricongiungimento(stato)
            self._mostra_risposta(blocco)
            return {
                "eseguito": False,
                "motivo": "comunicazione non possibile",
                "avviso": blocco,
            }
        return self._inoltra(testo)

    # ------------------------------------------------------------------
    # FASE 4 — INGRESSO UNICO: chat e azioni nello stesso punto
    # (docs/VERIFICA.md sez.22)
    # Il messaggio di Emi viene valutato UNA SOLA volta, dal
    # pianificatore:
    #   AZIONE   -> battuta di Isola + start_generated, SENZA una seconda
    #               chiamata a Gemma
    #   RIFIUTO  -> motivazione in chat, nessun movimento
    #   NESSUNA  -> Conversazione.rispondi (strumenti e memoria)
    # In ogni caso il messaggio e' registrato UNA volta e marcato per il
    # ponte, che non lo rielabora piu'. Il gate di presenza resta il
    # primo controllo, invariato, e il ciclo autonomo dei rumori non
    # passa da qui.
    # ------------------------------------------------------------------
    def contesto_assenza(self, dal_orologio: str, dal_monotonic: float) -> str:
        """Blocco di contesto con le attivita' AUTONOME fatte durante
        l'assenza di Emi (H24 Fase 2, passo 5).

        Ritorna una STRINGA per il system prompt: nessun testo viene
        mostrato in chat da qui, la decisione di raccontare resta a
        Isola. Ritorna "" quando non c'e' nulla di raccontabile, quindi
        il turno resta identico a prima.

        REGOLE:
          - finestra: almeno ATTESA_RIPRESA_S di silenzio, altrimenti
            non e' un'assenza (e i messaggi consecutivi non confondono
            l'intervallo);
          - SOLO attivita' autonome: la riga "Origine:" deve dire
            "iniziativa autonoma". Le richieste di Emi e le righe senza
            origine dichiarata restano fuori;
          - non si inventa nulla: obiettivo ed esito vengono soltanto
            letti dai resoconti gia' in SQLite;
          - distingue completata / annullata / ancora in corso;
          - dichiara che e' avanzamento narrativo, non un riscontro
            fisico (vincolo del passo 5).
        """
        if not dal_orologio or dal_monotonic <= 0:
            return ""
        if time.monotonic() - dal_monotonic < ATTESA_RIPRESA_S:
            return ""                       # non e' un'assenza
        memoria = getattr(self, "memoria", None)
        if memoria is None:
            return ""
        # 0.9.0 — DECISIONI AFK interrogate PRIMA: l'ultima chiamata che
        # resta in memoria resta quella dei resoconti (origine="azione"),
        # esattamente come prima di questa modifica.
        voci_afk: list = []
        try:
            decisioni = memoria.messaggi(
                origine=ORIGINE_AFK, da_ts=dal_orologio, limite=10,
                recenti=True)
        except Exception:  # noqa: BLE001 — fonte opzionale
            decisioni = []
        # Solo le NOSTRE etichette: mai testo grezzo (che puo' contenere
        # ID o righe tecniche) — il blocco dell'assenza non deve mai
        # diventare un rapporto con identificativi.
        etichette = ("Decisione AFK:", "Attivita':", "Isola:", "Avvio:")
        for record in (decisioni or []):
            righe_dec = [riga.strip()
                         for riga in str(record.get("testo") or "").split("\n")
                         if riga.strip().startswith(etichette)]
            if not righe_dec:
                continue
            voce = "Isola ha deciso: " + " · ".join(righe_dec)
            if voce not in voci_afk:
                voci_afk.append(voce)

        try:
            righe = memoria.messaggi(
                origine="azione", da_ts=dal_orologio, limite=40, recenti=True)
        except Exception:  # noqa: BLE001 — il contesto e' opzionale
            LOGGER.exception("Resoconti dell'assenza non leggibili")
            return ""
        voci = [v for v in (_voce_assenza(str(r.get("testo") or ""))
                            for r in righe) if v]
        troncato = len(righe) >= 40
        corso = self._attivita_autonoma_in_corso(dal_orologio)
        if corso:
            voci.append(corso)
        # 0.8.0 — l'attivita' condivisa non finisce con l'episodio: se e'
        # ancora aperta va detta qui (anche da sola), cosi' al ritorno
        # Emi ritrova il filo senza che si inventi nulla.
        riga_condivisa = riga_attivita_condivisa(self._attivita_condivisa())
        if riga_condivisa:
            voci.append(riga_condivisa)
        # 0.9.0 — le DECISIONI AFK si aggiungono al blocco: al ritorno
        # Emi ritrova anche ciò che Isola ha SCELTO, non solo ciò che ha
        # eseguito. Deduplicate, mai duplicate.
        for voce in voci_afk:
            if voce not in voci:
                voci.append(voce)
        if not voci:
            return ""
        adesso = time.strftime("%Y-%m-%d %H:%M:%S")
        righe_blocco = [
            "[Cosa hai fatto mentre Emi non scriveva — CONTESTO INTERNO, "
            "non un messaggio]",
            "Intervallo: da " + dal_orologio + " a " + adesso + ".",
            "Questo e' cio' che il motore registra: avanzamento di un "
            "attivita' narrativa, NON un riscontro fisico. Non e' un "
            "avvenimento accertato.",
        ] + ["- " + v for v in voci]
        if troncato:
            righe_blocco.append(
                "- …e altre attivita' dell'assenza non elencate qui.")
        righe_blocco += [
            "Se e' naturale puoi raccontargliene qualcosa con le tue "
            "parole, in prima persona e brevemente — oppure no: non sei "
            "tenuto a raccontare tutto, ne' a raccontare qualcosa, e la "
            "conversazione puo' benissimo riprendere su altro. Non citare "
            "ID, stati tecnici, numeri di passo, log o rapporti, non "
            "inventare dettagli che qui non compaiono e non ripetere "
            "questo testo cosi' com'e'.",
        ]
        return "\n".join(righe_blocco)

    def _attivita_autonoma_in_corso(self, dal_orologio: str) -> str:
        """Riga per l'attivita' autonoma ancora in corso (nessun resoconto).

        Un episodio non terminato non ha ancora un resoconto in SQLite:
        qui lo si descrive SENZA presentarlo come concluso.

        Passo 5, correzione A: deve essere INIZIATO DURANTE l'assenza.
        Il motore registra created_at in ISO UTC (utc_now() in
        isola_azioni.py, per start_generated):
        qui si converte su epoch e si confronta con la finestra locale,
        mai stringa UTC contro orario locale. Se created_at manca o non
        e' interpretabile, l'attivita' NON viene inclusa: meglio un
        silenzio che un'affermazione non verificata.
        """
        if not dal_orologio:
            return ""                        # finestra ignota: non si indovina
        inizio_assenza = _epoch_da_locale(dal_orologio)
        if inizio_assenza is None:
            return ""                        # finestra illeggibile: nessun rischio
        azioni = getattr(self, "azioni", None)
        if azioni is None:
            return ""
        try:
            episodio = getattr(azioni, "episode", None)
        except Exception:  # noqa: BLE001
            return ""
        if not isinstance(episodio, dict):
            return ""
        if str(episodio.get("requester") or "") != "isola":
            return ""                        # solo autonomo (R-P5 + correz. B)
        if str(episodio.get("status") or "") in ("COMPLETATO", "ANNULLATO"):
            return ""                        # gia' nel resoconto
        creato = _epoch_da_iso(episodio.get("created_at"))
        if creato is None:
            return ""                        # mancante o illeggibile: fuori
        if creato < inizio_assenza:
            return ""                        # iniziata PRIMA dell'assenza
        obiettivo = str(episodio.get("goal") or "").strip()
        if not obiettivo:
            return ""                        # niente da dire senza inventare
        return f"«{_clip_testo(obiettivo, 160)}»: ancora in corso."

    def _chat(
        self, testo: str, *, contesto_decisione: str = "", episode_id: str = ""
    ) -> dict[str, Any]:
        """Turno ordinario: Isola formula la risposta usando il contesto interno."""
        # H24 Fase 2, passo 5 — il contesto dell'assenza entra SOLO nel
        # turno normale: con contesto_decisione (messaggi di servizio,
        # planner occupato, errore) non ha senso e non va inquinato.
        assenza = ""
        if not contesto_decisione.strip():
            try:
                assenza = self.contesto_assenza(*self._finestra_assenza)
            except Exception:  # noqa: BLE001 — il contesto e' opzionale
                LOGGER.exception("Contesto dell'assenza non disponibile")
                assenza = ""
        # Un report maturato mentre Emi scriveva viene incorporato nel
        # prossimo turno, senza avviare una seconda voce concorrente.
        report_ids = []
        with self._mx_report:
            report_pendenti = self._report_tempo_libero_pendenti
            report_in_corso = self._report_tempo_libero_in_corso
            report_ids = [
                key for key in report_pendenti if key not in report_in_corso
            ]
            # La chat prenota gli stessi ID usati dalla voce autonoma:
            # nessun altro percorso può selezionarli durante la generazione.
            report_in_corso.update(report_ids)
            report_testi = [report_pendenti[key] for key in report_ids]
        if report_ids:
            blocco_report = (
                "[Esperienza di Isola da raccontare a Emi in questo turno]\n"
                + "\n\n".join(report_testi)
                + "\nRaccontala brevemente e in modo colloquiale, senza "
                  "formule da relazione; poi rispondi al messaggio di Emi."
            )
            base = contesto_decisione.strip()
            if not base and assenza:
                base = "[Contesto dell'assenza]\n" + assenza
            contesto_decisione = (base + "\n\n" + blocco_report).strip()

        callback_tool = None
        if episode_id:
            def registra_tool_memoryvision(nome: str) -> None:
                if nome not in {
                    "check_visual_memories", "save_visual_note",
                    "rename_visual_memory",
                }:
                    return
                self.__dict__.setdefault("_episodi_memoryvision", set()).add(
                    str(episode_id)
                )
                LOGGER.info(
                    "episodio %s associato allo strumento MemoryVision %s",
                    episode_id, nome,
                )
            callback_tool = registra_tool_memoryvision

        callback_eventi_tool = self._mostra_tool
        try:
            if contesto_decisione.strip():
                esito = self.conversazione.rispondi(
                    testo, contesto_decisione=contesto_decisione,
                    tool_call_callback=callback_tool,
                    tool_event_callback=callback_eventi_tool,
                )
            else:
                esito = self.conversazione.rispondi(
                    testo, contesto_assenza=assenza,
                    tool_call_callback=callback_tool,
                    tool_event_callback=callback_eventi_tool,
                )
        except Exception:
            # Se la generazione solleva un'eccezione, i report restano
            # pendenti e tornano selezionabili al prossimo tentativo.
            if report_ids:
                with self._mx_report:
                    self._report_tempo_libero_in_corso.difference_update(report_ids)
            raise
        if report_ids:
            with self._mx_report:
                if esito.get("eseguito"):
                    for report_id in report_ids:
                        self._report_tempo_libero_pendenti.pop(report_id, None)
                self._report_tempo_libero_in_corso.difference_update(report_ids)
        if esito.get("eseguito"):
            self._mostra_risposta(esito.get("risposta", ""))
        else:
            self._mostra_stato(f"Chat: {esito.get('motivo', 'errore')}")
        return esito

    def _voce_isola(
        self, contesto_decisione: str, *,
        on_complete: Optional[Callable[[bool], None]] = None,
    ) -> dict[str, Any]:
        """Genera una battuta in background e notifica l'esito reale."""
        # Il controllo e il set sono una sola operazione: due chiamanti
        # concorrenti non possono avviare due worker vocali.
        with self._mx_voce:
            if self._voce_in_corso.is_set():
                return {"eseguito": False, "motivo": "voce in corso",
                        "in_corso": True}
            self._voce_in_corso.set()

        def genera() -> None:
            riuscito = False
            try:
                esito = self.conversazione.rispondi(
                    "", contesto_decisione=contesto_decisione, solo_isola=True,
                    tool_event_callback=self._mostra_tool,
                )
                riuscito = bool(esito.get("eseguito"))
                if riuscito:
                    self._mostra_risposta(esito.get("risposta", ""))
                else:
                    self._mostra_stato(
                        f"Chat: {esito.get('motivo', 'errore')}"
                    )
            except Exception:  # noqa: BLE001
                LOGGER.exception("Generazione della voce di Isola fallita")
            finally:
                with self._mx_voce:
                    self._voce_in_corso.clear()
                if on_complete is not None:
                    try:
                        on_complete(riuscito)
                    except Exception:  # noqa: BLE001 — callback non blocca la voce
                        LOGGER.exception("Callback completamento voce fallita")

        worker = threading.Thread(
            target=genera, name="Isola-voce-decisione", daemon=True
        )
        try:
            worker.start()
        except Exception:
            with self._mx_voce:
                self._voce_in_corso.clear()
            raise
        return {"eseguito": True, "in_corso": True}

    def _registra_turno(self, testo: str, risposta: str) -> None:
        """Emi + Isola nello storico SENZA chiamare Gemma (una volta)."""
        try:
            self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"), label="Utente",
                testo=testo, origine="chat", riga=None,
            )
            self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"), label="Isola",
                testo=risposta, origine="chat", riga=None,
            )
        except Exception:  # noqa: BLE001
            LOGGER.exception("Registrazione del turno fallita")
            return
        try:
            if getattr(self.conversazione, "proiezione_attiva", False):
                self.memoria.rigenera_proiezione()
        except Exception:  # noqa: BLE001
            LOGGER.debug("Proiezione non rigenerata", exc_info=True)

    def _segna_ponte(self, testo: str) -> None:
        """Il ponte non deve rielaborare un messaggio gia' gestito qui."""
        ponte = getattr(self, "ponte", None)
        if ponte is None:
            return
        try:
            ponte.segna_gestito(testo)
        except Exception:  # noqa: BLE001
            LOGGER.debug("messaggio non marcato per il ponte", exc_info=True)

    def _e_interrupt(self, testo: str) -> bool:
        ponte = getattr(self, "ponte", None)
        if ponte is None:
            return False
        try:
            return bool(ponte.e_interrupt(testo))
        except Exception:  # noqa: BLE001
            return False

    def _inoltra(self, testo: str) -> dict[str, Any]:
        """Unica valutazione del messaggio di Emi (gate gia' fatto)."""
        # H24 Fase 2, passo 5 — FINESTRA DELL'ASSENZA. Va letta PRIMA di
        # segnala_attivita_chat(), che aggiorna l'orologio: altrimenti la
        # finestra partirebbe da questo messaggio e non da quello
        # precedente. Orologio di parete per SQLite + monotonic per la
        # soglia: due valori, due usi, nessuna confusione.
        self._finestra_assenza = (
            self._ultimo_messaggio_orologio, self._ultimo_messaggio)
        self.segnala_attivita_chat()

        # MARCATURA PRIMA DI TUTTO (FASE 4b): va fatta PRIMA di
        # plan_action, che richiede decine di secondi, cosi' il polling
        # di CicloPonte.tick() non puo' intercettare il messaggio durante
        # l'elaborazione — e va fatta ANCHE quando si cade sulla chat
        # normale (pianificatore assente o irraggiungibile).
        # Stesso oggetto ponte -> stesso dict di stato: nessuna corsa
        # con il thread del ponte (docs/VERIFICA.md sez.23).
        self._segna_ponte(testo)

        # Stato dell'episodio corrente: una conversazione non deve essere
        # assorbita automaticamente da un'attività già in corso.
        episodio_attivo = getattr(self.azioni, "episode", None) if self.azioni else None
        episodio_aperto = (
            isinstance(episodio_attivo, dict)
            and str(episodio_attivo.get("status") or "")
            not in ("COMPLETATO", "ANNULLATO")
        )

        # (0) ANNULLAMENTO: deterministico, solo con episodio aperto e
        # soltanto per comandi espliciti riconosciuti dal Ponte.
        if episodio_aperto and self._e_interrupt(testo):
            event = None
            if self.azioni is not None:
                try:
                    event = self.azioni.cancel("Richiesta di Emi dalla chat")
                except Exception:  # noqa: BLE001
                    LOGGER.exception("Annullamento fallito")
            frase = (event.display if event is not None and event.ok
                     else "Non sto facendo nulla da annullare.")
            if (event is not None and event.ok
                    and event.event_type == "EPISODE_CANCELLED"):
                # Anche un episodio interrotto lascia un resoconto fedele:
                # i passi completati restano distinti da quelli non eseguiti.
                self._salva_resoconto(getattr(self.azioni, "episode", None) or {})
            self._registra_turno(testo, frase)
            self._mostra_risposta(frase)
            return {"eseguito": True, "risposta": frase, "tipo": "annulla"}

        attesa = (episodio_attivo or {}).get("waiting") or {};

        # 0.8.0 — ATTIVITA' CONDIVISA: prima aggiorna il residuo
        # dall'episodio operativo corrente, poi lo passa a Gemma.
        if episodio_aperto and episodio_attivo.get("condivisa"):
            try:
                with self._mx_avanzamento:
                    self.azioni._salva_attivita_condivisa(episodio_attivo)
            except Exception:  # noqa: BLE001 — il contesto condiviso è facoltativo
                LOGGER.exception("Aggiornamento del residuo condiviso fallito")
        attivita = self._attivita_condivisa()
        # Un messaggio durante un'attività viene comunque interpretato
        # dal Pianificatore: se è conversazione, l'episodio prosegue; se
        # è una nuova richiesta operativa, la nuova decisione lo sostituisce.
        # Nessun messaggio viene classificato come comando solo perché
        # Isola sta già facendo qualcosa.

        pianificatore = getattr(self, "pianificatore", None)
        if pianificatore is None:
            return self._chat(testo)      # nessun pianificatore: chat

        # La posizione di Isola e lo stato di presenza sono dati distinti:
        # Gemma riceve la presenza verificata senza conoscere la stanza di
        # Emi quando le due posizioni sono diverse.
        from isola_posizioni import contesto_presenza
        presenza = None
        try:
            presenza = leggi_presenza(
                getattr(self.cognizione, "uploads_dir", None))
            pos = presenza.isola or ""
        except Exception:  # noqa: BLE001
            pos = ""
        contesto_posizioni = contesto_presenza(presenza)
        # FASE 7: contesto conversazionale al pianificatore. La richiesta
        # CORRENTE non e' ancora nello storico (viene registrata dopo, in
        # _registra_turno/_chat): nessuna duplicazione fra `message` e
        # `conversation`.
        # il contesto e' FACOLTATIVO: se non si puo' costruire (storia
        # non leggibile), il pianificatore lavora comunque sul messaggio
        # singolo invece di non essere nemmeno chiamato.
        try:
            contesto = "\n".join(
                ("Emi: " if m.get("role") == "user" else "Isola: ")
                + str(m.get("content") or "")
                for m in self.conversazione.storia())
        except Exception:  # noqa: BLE001
            contesto = ""
        if presenza is not None and getattr(presenza, "consentita", False):
            contesto += (
                "\nSTATO ATTUALE VERIFICATO: Emi e Isola sono nella stessa "
                f"stanza ({presenza.isola}). Una domanda come 'sei qui con me?' "
                "può essere risposta direttamente in conversazione: non "
                "pianificare un'azione per verificare una presenza già accertata."
            )
        # Il contesto dell'attività condivisa viaggia separato dalla
        # cronologia: non può essere tagliato dal limite dei 1500 caratteri.
        # La valutazione della conclusione è abilitata solo per Emi e
        # quando non c'è un episodio operativo ancora aperto.
        riga_condivisa = riga_attivita_condivisa(attivita)
        contesto_attivita = (
            riga_condivisa + istruzione_proseguimento(attivita)
            if riga_condivisa else ""
        )
        prenotato = False
        prenota = getattr(self, "prenota_pianificatore", None)
        rilascia = getattr(self, "rilascia_pianificatore", None)

        def _rilascia_planner() -> None:
            nonlocal prenotato
            if prenotato and rilascia is not None:
                try:
                    rilascia()
                finally:
                    prenotato = False

        if prenota is not None:
            try:
                prenotato = bool(prenota())
            except Exception:  # noqa: BLE001
                LOGGER.exception("Prenotazione Pianificatore fallita")
                prenotato = False
            if not prenotato:
                return self._chat(
                    testo,
                    contesto_decisione=(
                        "Stai già valutando un'altra attività e non puoi avviare "
                        "questa nuova richiesta adesso. Dillo a Emi con parole "
                        "tue, chiedendole di attendere un momento."
                    ),
                ) | {"tipo": "planner_occupato"}
        # Durante la decisione, congela temporaneamente un episodio
        # richiesto da Emi: il piano non deve partire da una posizione
        # di Isola che cambia mentre Gemma sta ancora elaborando.
        episodio_in_pausa = ""
        if (
            episodio_aperto
            and isinstance(episodio_attivo, dict)
            and str(episodio_attivo.get("requester") or "emi") == "emi"
            and str(episodio_attivo.get("status") or "") == "IN_CORSO"
        ):
            try:
                with self._mx_avanzamento:
                    corrente = getattr(self.azioni, "episode", None)
                    if (
                        isinstance(corrente, dict)
                        and corrente.get("id") == episodio_attivo.get("id")
                        and str(corrente.get("status") or "") == "IN_CORSO"
                    ):
                        self._sospeso = True
                        self._sospeso_da = time.monotonic()
                        episodio_in_pausa = str(corrente.get("id") or "")
            except Exception:  # noqa: BLE001
                LOGGER.exception("Pausa temporanea dell'episodio fallita")
        if episodio_in_pausa:
            # La posizione di partenza va letta dopo aver fermato il passo
            # corrente, non prima dell'acquisizione del lock.
            try:
                presenza = leggi_presenza(
                    getattr(self.cognizione, "uploads_dir", None))
                pos = presenza.isola or pos
                contesto_posizioni = contesto_presenza(presenza)
            except Exception:  # noqa: BLE001
                contesto_posizioni = contesto_presenza(None)
                LOGGER.debug("Posizione di Isola non rileggibile dopo la pausa", exc_info=True)
        try:
            outcome = pianificatore.plan_action(
                testo, posizione=pos, positions=contesto_posizioni,
                conversation=contesto,
                attivita_condivisa=contesto_attivita,
                valuta_conclusione_condivisa=bool(
                    attivita and not episodio_aperto
                ))
        except Exception:  # noqa: BLE001
            LOGGER.exception("Pianificatore sul messaggio di Emi fallito")
            outcome = None
        if outcome is None:
            _rilascia_planner()
            if episodio_in_pausa:
                self._libera_sospensione()
            return self._chat(testo)      # non raggiungibile: chat

        rifiuto = bool(outcome.get("rifiuto"))
        if (
            not rifiuto
            and attivita
            and not episodio_aperto
            and outcome.get("attivita_condivisa_conclusa") is True
        ):
            self._chiudi_attivita_condivisa(
                "conclusione valutata da Isola: " + str(testo)[:80]
            )
            attivita = {}

        if outcome.get("azione"):
            # La classificazione condivisa/non condivisa resta quella
            # decisa da Gemma con il residuo dell'attività nel contesto.
            # Il Controllore non corregge il giudizio con euristiche:
            # applica separatamente l'eventuale conclusione già valutata
            # da Gemma e il piano operativo che il motore accetta.
            # Il motore deve accettare l'episodio PRIMA che Isola dichiari
            # di aver iniziato. La decisione del pianificatore, da sola,
            # non prova che l'azione sia partita.
            if self.azioni is None:
                _rilascia_planner()
                self._salva_azione_non_avviata(testo, "motore azioni assente")
                return self._chat(
                    testo,
                    contesto_decisione=(
                        "Il motore delle azioni non è disponibile, quindi non "
                        "puoi avviare la richiesta. Spiega a Emi il limite con "
                        "parole tue, senza fingere di aver compiuto l'azione."
                    ),
                ) | {"tipo": "azione_non_avviata",
                     "motivo": "motore azioni assente"}

            # La posizione di Isola viene riletta DOPO Gemma: il
            # piano parte dal luogo in cui si trova davvero al momento
            # dell'avvio. Non viene pianificato un rientro automatico.
            try:
                presenza_corrente = leggi_presenza(
                    getattr(self.cognizione, "uploads_dir", None))
                pos = presenza_corrente.isola or pos
            except Exception:  # noqa: BLE001
                LOGGER.debug("Posizioni non rileggibili dopo il piano", exc_info=True)

            episodio_precedente = None
            episodio_sostituito = False
            try:
                # Sostituzione atomica rispetto al tick che avanza i passi.
                # La vecchia attività viene archiviata solo dopo la cancellazione.
                with self._mx_avanzamento:
                    episodio_precedente = getattr(self.azioni, "episode", None)
                    if (
                        isinstance(episodio_precedente, dict)
                        and str(episodio_precedente.get("status") or "")
                        not in ("COMPLETATO", "ANNULLATO")
                    ):
                        annullamento = self.azioni.cancel(
                            "Sostituita da una nuova richiesta operativa di Emi")
                        if not annullamento.ok:
                            event = annullamento
                        else:
                            episodio_sostituito = True
                            # L'episodio precedente è terminale: non deve
                            # lasciare latch o scadenze attivi anche se il
                            # nuovo avvio viene rifiutato.
                            self._sospeso = False
                            self._sospeso_da = 0.0
                            self._messaggio_arrivato = 0.0
                            self._azione_scadenza = 0.0
                            event = self.azioni.start_generated(
                                outcome, requester="emi", richiesta=testo)
                    else:
                        event = self.azioni.start_generated(
                            outcome, requester="emi", richiesta=testo)
                    if event.ok:
                        # L'episodio appena creato parte sempre da uno stato
                        # temporale pulito, anche se il precedente è terminato
                        # durante l'elaborazione di Gemma.
                        self._sospeso = False
                        self._sospeso_da = 0.0
                        self._messaggio_arrivato = 0.0
                        self._azione_scadenza = 0.0
                if episodio_sostituito and episodio_precedente:
                    self._salva_resoconto(episodio_precedente)
            finally:
                _rilascia_planner()
            if not event.ok and episodio_in_pausa:
                self._libera_sospensione()
            if event.ok:
                # 0.8.1 — UNA NUOVA AZIONE DI Emi NON CHIUDE (chiarimento).
                #   (1) condivisa=true  -> prosecuzione/ampliamento:
                #       resta aperta, nessun segnale;
                #   (2) condivisa=false -> CAMBIO DI ATTIVITA': si segna
                #       il passaggio conservando il residuo, e si dice a
                #       Emi in chat che l'attivita' condivisa e' ancora
                #       aperta;
                #   (3) conclusione -> solo decisione esplicita di Gemma,
                #       applicata prima di gestire l'eventuale nuova azione.
                nota_passaggio = ""
                if attivita and not outcome.get("condivisa"):
                    nuova = str(outcome.get("obiettivo") or "").strip()
                    if self._segna_passaggio_attivita(nuova):
                        attivita = self._attivita_condivisa()
                        nota_passaggio = (
                            " Nota: l'attività condivisa con Emi è ancora "
                            "APERTA — non è stata conclusa: questa nuova "
                            "attività non la chiude. Non dichiarare finita "
                            "né chiusa l'attività precedente."
                        )
            if not event.ok:
                # Nessuna frase del piano viene mostrata come azione
                # iniziata se il motore l'ha rifiutata.
                dettaglio = str(event.display or event.reason or "avvio non riuscito").strip()
                LOGGER.info("azione non avviata (%s): %s",
                            event.reason, dettaglio)
                self._salva_azione_non_avviata(testo, event.reason)
                return self._chat(
                    testo,
                    contesto_decisione=(
                        "Il motore non è riuscito ad avviare l'attività. "
                        "Dettaglio tecnico: " + dettaglio + ". "
                        "Spiega a Emi che non sei riuscita a iniziare, con parole "
                        "tue. Non dire o lasciare intendere che l'azione sia "
                        "stata eseguita."
                    ),
                ) | {"tipo": "azione_non_avviata", "motivo": event.reason}

            # Il Pianificatore ha deciso e il motore ha accettato l'azione,
            # ma non scrive battute. È Isola a rispondere in chat, sapendo
            # che l'episodio è stato realmente avviato.
            # Segna subito l'episodio prima della chiamata chat: il tick
            # può completare uno o più passi mentre Gemma formula la risposta.
            # Così nessun avanzamento produce una seconda battuta in chat.
            if event.episode_id:
                self._risposte().add(str(event.episode_id))
            esito_chat = self._chat(
                testo, episode_id=str(event.episode_id or ""),
                contesto_decisione=(
                    "Il motore delle azioni ha accettato e avviato l'attività. "
                    "Obiettivo: " + str(outcome.get("obiettivo") or "") + ". "
                    "L'attività è stata accettata e compare nel pannello AZIONI. "
                    "Rispondi a Emi con parole tue, senza dire che l'attività è "
                    "già terminata." + nota_passaggio
                ),
            )
            esito_chat.update({
                "tipo": "azione", "episode_id": event.episode_id,
            })
            return esito_chat

        _rilascia_planner()
        if episodio_in_pausa:
            self._libera_sospensione()
        if rifiuto:
            motivo = str(outcome.get("ragione") or "").strip()
            cb = getattr(self, "registra_rifiuto", None)
            if cb is not None:            # registro della decisione, non di una battuta
                try:
                    cb(testo, "non_accettata", motivo,
                       category=str(outcome.get("categoria") or "PRINCIPIO"),
                       rivalutabile=bool(outcome.get("rivalutabile", True)),
                       conditions=outcome.get("condizioni"))
                except Exception:  # noqa: BLE001
                    LOGGER.debug("rifiuto non registrato", exc_info=True)
            # La decisione resta vincolante, ma la spiegazione a Emi la
            # formula il motore conversazionale con la voce di Isola.
            return self._chat(
                testo,
                contesto_decisione=(
                    "Decisione operativa: la richiesta non viene accolta. "
                    "Motivazione: " + motivo + ". "
                    "Categoria: " + str(outcome.get("categoria") or "PRINCIPIO") + ". "
                    "La decisione è vincolante: non proporre di eseguire il gesto "
                    "rifiutato. Spiega a Emi la tua scelta in prima persona, "
                    "con naturalezza e senza linguaggio burocratico."
                ),
            ) | {"tipo": "rifiuto", "motivo": motivo}

        return self._chat(testo)          # nessuna azione: chat

    def invia_in_thread(self, testo: str) -> None:
        # FASE 1: gate PRIMA del thread — il percorso asincrono non deve
        # mai arrivare a conversazione.rispondi()
        # E' QUESTO il percorso della finestra Qt (_invia → qui): per
        # questo P4 va anche qui, non solo in invia() che non ha chiamanti.
        bloccato, blocco, stato = self.gate_presenza()
        if bloccato:
            self._prova_ricongiungimento(stato)      # P4
            self._mostra_risposta(blocco)
            return
        if self._thread_invio and self._thread_invio.is_alive():
            return
        self._thread_invio = threading.Thread(
            target=self._invia_sotto, args=(testo,), daemon=True
        )
        self._thread_invio.start()

    def _invia_sotto(self, testo: str) -> None:
        try:
            self._inoltra(testo)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Invio del messaggio fallito")
            self._mostra_stato("Chat: errore durante l'invio")

    # ------------------------------------------------------------------
    def avvia(self) -> None:
        self._chiuso.clear()
        self.cognizione.segnala_riposo()
        # nuova sessione: il primo pensiero riparte dal corpo
        self._primo_pensiero = True
        self._ripresa_dopo_chat = False
        # FASE H24-1: la sessione riparte da adesso. Senza, il primo tick
        # dopo l'avvio chiederebbe gia' un'iniziativa autonoma.
        self._riposo_da = time.monotonic()
        self._ultima_iniziativa = 0.0
        pausa = self._rand.randint(self._pausa[0], self._pausa[1])
        self._prossimo_pensiero = time.monotonic() + pausa / 1000.0
        self._mostra_stato("A riposo — in ascolto dei pensieri")

    def chiudi(self) -> None:
        self._chiuso.set()
        for thread in (self._thread, self._thread_invio):
            if thread and thread.is_alive():
                thread.join(timeout=3.0)

    def stato(self) -> dict[str, Any]:
        return {
            "chat_attiva": self.chat_attiva,
            "pensiero_in_corso": self.pensiero_in_corso,
            "pensieri_abilitati": self._pensieri_abilitati.is_set(),
            "in_coda": self._coda_pensieri.qsize(),
            "attesa_riposo_s": round(self._attesa_riposo, 1),
            "pausa_pensiero_ms": list(self._pausa),
            "prossimo_pensiero_tra_s": round(
                max(0.0, self._prossimo_pensiero - time.monotonic()), 1
            ),
            "proiezione_attiva": self.conversazione.proiezione_attiva,
        }
    def segnala_attivita_chat(self, motivo: str = "chat in corso") -> None:
        self.cognizione.segnala_attivita(motivo)
        self._ultimo_messaggio = time.monotonic()
        # H24 Fase 2, passo 5: l'orologio di parete va aggiornato qui,
        # ma la FINESTRA dell'assenza si legge prima (vedi _inoltra).
        self._ultimo_messaggio_orologio = time.strftime("%Y-%m-%d %H:%M:%S")
        self._mostra_stato(f"Chat attiva — {motivo}")
        # H24 Fase 2, passo 2: il SOSPENSIONE avviene QUI, al messaggio,
        # non al riposo. Ogni messaggio successivo rinfresca solo
        # _ultimo_messaggio (il contatore del silenzio): _sospeso resta
        # gia' True e _sospeso_da NON viene azzerato, cosi' la durata
        # della sospensione conta dall'INIZIO della conversazione.
        #
        # 2c — LATCH PRIMA DI OGNI LOCK: _sospendi_se_autonomo() deve
        # attendere _mx_avanzamento, e se il thread Qt sta gia'
        # completando un passo l'attesa farebbe finire il passo DOPO
        # l'arrivo del messaggio. Il latch e' un float: scrittura
        # atomica, visibile subito, senza attendere nessuno.
        self._messaggio_arrivato = time.monotonic()
        self._sospendi_se_autonomo()

    def _sospendi_se_autonomo(self) -> None:
        """Ferma un'attivita' autonoma quando Emi torna a scrivere.

        Vale SOLO per requester == "isola" (vincolo R-P5): gli episodi
        richiesti da Emi mantengono il comportamento di sempre e non
        vengono toccati. Nessuna modifica al motore: si alza solo un
        flag, e l'episodio resta IN_CORSO con i passi dov'erano.
        """
        # Sezione critica (passo 2b): la lettura dell'episodio e la
        # scrittura del flag devono stare nella stessa sezione di
        # _avanza_azioni, altrimenti il thread Qt potrebbe iniziare o
        # completare un passo fra le due.
        with self._mx_avanzamento:
            if self._sospeso:
                return                  # gia' sospeso: nessun cambi
            azioni = getattr(self, "azioni", None)
            if azioni is None:
                return
            try:
                episodio = getattr(azioni, "episode", None)
            except Exception:  # noqa: BLE001 — meglio non sospendere che indovinare
                return
            if not isinstance(episodio, dict):
                return
            if str(episodio.get("requester") or "emi") != "isola":
                return                  # R-P5: richieste di Emi, intatte
            # Si sospende ogni stato NON terminale: se l'episodio esce da
            # un'attesa (imprevisto, decisione) e torna IN_CORSO mentre Emi
            # sta ancora scrivendo, il hold deve gia' essere al posto giusto.
            # Gli episodi terminali non hanno nulla da fermare.
            if str(episodio.get("status") or "") in ("COMPLETATO", "ANNULLATO"):
                return
            self._sospeso = True
            self._sospeso_da = time.monotonic()
        LOGGER.info("attivita' autonoma sospesa (%s)",
                    str(episodio.get("id") or "?")[:12])

    def emi_attivo(self) -> bool:
        """True se Emi è (ancora) in conversazione — PUNTO UNICO.

        chat_attiva (un messaggio è passato dal gate da <= ATTESA_RIPOSO)
        OPPURE silenzio < ATTESA_RIPRESA_S dall'ultimo messaggio.

        60 s è il riferimento della Fase 2 e NON il timer di 8 s: con un
        messaggio ogni 10 s la conversazione resta aperta per tutto il
        blocco, invece di aprirsi e richiudersi a ogni pausa.

        Chi la usa: CicloPonte, per le iniziative autonome
        (richiedi_iniziativa e _iniziativa). Nessun secondo calcolo
        altrove: la soglia sta qui, una volta sola.

        I RUMORI non la usano: vedi docs/VERIFICA.md (Passo 4) — il loro
        stimolo va riconvalidato, non temporizzato, per non ritardare il
        ricongiungimento.
        """
        if self.cognizione.chat_attiva:
            return True
        return (time.monotonic() - self._ultimo_messaggio) < ATTESA_RIPRESA_S

    def segnala_riposo_chat(self) -> None:
        if not self.cognizione.chat_attiva:
            return
        self.cognizione.segnala_riposo()
        # il pensiero che seguira' riparte dal corpo, come nel motore
        # originale ("RIPRESA DOPO ATTIVITA")
        self._ripresa_dopo_chat = True
        self._mostra_stato("A riposo — il flusso di pensiero riprende")

    # ------------------------------------------------------------------
    # LETTURA DEGLI ARCHIVI (sola lettura, nessuna scrittura)
    # ------------------------------------------------------------------
    def pensieri(self, limite: int = 40) -> list[dict]:
        """Ultimi pensieri da isola_thoughts.jsonl, dal piu' recente."""
        try:
            records = _leggi_jsonl(Path(self.cognizione.thoughts_file))
        except Exception:  # noqa: BLE001
            return []
        return records[-limite:][::-1] if limite else records[::-1]

    def ultima_modalita(self) -> str:
        """La modalita' (flash | normale | profondo) dell'ultimo pensiero.

        NON e' nel tuple di generate_thought_via_lm_studio: sta solo
        nel record JSONL, quindi si legge dal file.
        """
        records = self.pensieri(limite=1)
        return str(records[0].get("modalita") or "") if records else ""

    def intuizioni(self) -> list[dict]:
        """Tutte le intuizioni con il loro STATO REALE."""
        try:
            return _leggi_jsonl(Path(self.cognizione.intuitions_file))
        except Exception:  # noqa: BLE001
            return []

    def stato_interiore(self) -> list[str]:
        """Le tracce aperte che il motore scrive in isola_stato_interiore.txt.

        Formato: "[CATEGORIA] testo" — una riga per traccia.
        """
        try:
            percorso = Path(self.cognizione.interior_state_file)
            if not percorso.exists():
                return []
            return [
                riga.strip()
                for riga in percorso.read_text(
                    encoding="utf-8", errors="replace"
                ).splitlines()
                if riga.strip()
            ]
        except OSError:
            return []

    def desideri(self) -> list[dict]:
        """Desideri e impulsi: tracce con categoria DESIDERIO.

        Le lette da isola_stato_interiore.txt sono gia' pronte; qui si
        integrano con le tracce archiviate di categoria DESIDERIO, che
        sono la fonte completa.
        """
        fuori = []
        for record in self.intuizioni():
            if record.get("status") == "ARCHIVED":
                continue
            categoria = str(record.get("category") or "")
            libero = str(record.get("category_free") or "")
            if categoria == "DESIDERIO" or libero.upper() == "DESIDERIO":
                fuori.append(record)
        return fuori

    def statistiche_memoria(self) -> dict:
        """Conteggi per il pannello MEMORIA. Nessun contenuto."""
        try:
            rapporto = self.memoria.rapporto()
            messaggi = rapporto.get("messaggi", {})
        except Exception:  # noqa: BLE001
            messaggi = {}
        pensieri = len(_leggi_jsonl(Path(self.cognizione.thoughts_file)))
        intuizioni = self.intuizioni()
        per_stato = {s: 0 for s in STATI_INTUIZIONE}
        for record in intuizioni:
            stato = str(record.get("status") or "AVAILABLE")
            per_stato[stato] = per_stato.get(stato, 0) + 1
        return {
            "messaggi": int(messaggi.get("totale", 0)),
            "pensieri": pensieri,
            "intuizioni": len(intuizioni),
            "per_stato": per_stato,
            "desideri": len(self.desideri()),
            "tracce_aperte": len(self.stato_interiore()),
        }

    # ------------------------------------------------------------------
    # Ciclo
    # ------------------------------------------------------------------
    def _avanza_azioni(self) -> None:
        """Fa avanzare l'episodio di azione (PARTE AC, sez.89).

        Pilota begin_current_step() / complete_current_step() con le
        DURATE REALI del motore (duration / time_scale). NESSUN thread
        nuovo: gira nel tick, in main thread.

        - episodio non in corso          -> niente
        - passo non iniziato             -> begin + scadenza reale
        - scadenza raggiunta             -> complete (che aggiorna la
          stanza e, se il piano e' finito, chiama da solo
          _complete_episode)
        - eventi in cronologia           -> passo concluso, attesa di Emi,
          azione conclusa (l'avvio lo mostra gia' _applica_esito)
        """
        azioni = getattr(self, "azioni", None)
        if azioni is None:
            return
        try:
            vista = azioni.current_view()
        except Exception:  # noqa: BLE001
            LOGGER.exception("current_view fallito")
            return
        # H24 Fase 2, passo 2 — SOSPENSIONE. Il motore NON viene toccato:
        # plan e current_index restano dov'erano, quindi alla ripresa non
        # si perde nulla e non si ripete nessun passo.
        #
        # SEZIONE CRITICA (passo 2b): il controllo del flag E l'esecuzione
        # del passo stanno qui dentro, condivise con
        # segnala_attivita_chat(). Senza, il thread di invio poteva alzare
        # _sospeso fra "if self._sospeso" e begin/complete: un passo
        # avrebbe cominciato o finito DOCHE il messaggio di Emi era
        # gia' arrivato. Ora segnala_attivita_chat() attende la fine del
        # passo in corso, e da quando torna nessun passo parte piu'.
        evento = None
        with self._mx_avanzamento:
            # Lettura dell'episodio PRIMA di tutto: serve per capire se
            # e' un'attivita' autonoma (R-P5) e resta consistente perche'
            # il solo thread Qt lo muta.
            letto = getattr(azioni, "episode", None)
            autonomo = (
                isinstance(letto, dict)
                and str(letto.get("requester") or "emi") == "isola"
                and str(letto.get("status") or "")
                not in ("COMPLETATO", "ANNULLATO")
            )
            if not autonomo and not self.cognizione.chat_attiva:
                # Nessuna attivita' autonoma da fermare e conversazione
                # finita: il latch non deve restare appeso per ore, o il
                # prossimo episodio partirebbe gia' sospeso a distanza.
                self._messaggio_arrivato = 0.0
            # 2c — CONTROLLO A FILO: se il messaggio e' ARRIVATO mentre
            # stavamo dentro questa sezione, non si comincia e non si
            # completa. E' il latch, non _sospeso: _sospeso puo' non
            # essere ancora scritto perche' l'invio attende il lock.
            if autonomo and self._messaggio_arrivato and not self._sospeso:
                self._sospeso = True
                self._sospeso_da = self._messaggio_arrivato
                LOGGER.info("attivita' autonoma sospesa al messaggio (latch)")
                return
            if self._sospeso:
                return
            if self._sospeso_da:
                # Prima ripresa dopo una sospensione: il tempo passato a
                # conversare non deve essere sottratto al passo in corso,
                # altrimenti complete_current_step() scatterebbe subito.
                # (Fallback: _libera_sospensione() compensa gia' in
                # fretta; questo ramo copre i percorsi che non passano
                # di li, come una ripresa impostata a mano.)
                scarto = time.monotonic() - self._sospeso_da
                if self._azione_scadenza:
                    self._azione_scadenza += scarto
                LOGGER.info("ripresa dopo %.0f s di sospensione", scarto)
                self._sospeso_da = 0.0
            if vista.get("status") != "IN_CORSO":
                return
            episodio = letto or {}
            indice = int(episodio.get("current_index", 0))
            piano = episodio.get("plan") or []
            if not (0 <= indice < len(piano)):
                return
            passo = piano[indice]

            if not episodio.get("step_started"):
                # 2c — ultimo controllo, a filo con la chiamata
                if autonomo and self._messaggio_arrivato:
                    return
                try:
                    evento = azioni.begin_current_step()
                except Exception:  # noqa: BLE001
                    LOGGER.exception("begin_current_step fallito")
                    return
                if not evento.ok:
                    return                  # es. attesa di Emi: non avanza
                durata = float(passo.get("duration", 0.0))
                self._azione_scadenza = (
                    time.monotonic()
                    + max(0.0, float(azioni.real_seconds_for(durata)))
                )
                return

            if time.monotonic() < self._azione_scadenza:
                return                      # il passo sta ancora durando
            # 2c — ultimo controllo, a filo con la chiamata
            if autonomo and self._messaggio_arrivato:
                return
            try:
                evento = azioni.complete_current_step()
            except Exception:  # noqa: BLE001
                LOGGER.exception("complete_current_step fallito")
                return
        # --- fine sezione critica: la gestione degli eventi resta fuori,
        #     cosi' il lock non copre _salva_resoconto (SQLite + proiezione)
        #     ne' la generazione della voce.
        if evento is None or not evento.ok:
            return
        # eventi significativi nella cronologia di Isola. La chat e'
        # riservata agli episodi chiesti da Emi: le attivita' di Isola
        # (requester="isola") restano silenti e finiscono nel log.
        parla = self._parla_in_chat(episodio)
        episode_id = str((episodio or {}).get("id") or "")
        episodi_memoryvision = self.__dict__.get("_episodi_memoryvision", set())
        if episode_id and episode_id in episodi_memoryvision:
            parla = False
            LOGGER.info(
                "risposta Azioni soppressa: MemoryVision ha già gestito la richiesta (%s)",
                episode_id,
            )
        # La risposta iniziale generata da _inoltra() copre l'intero
        # episodio: avvio, passi intermedi e completamento. Il TAB AZIONI
        # e il resoconto registrano comunque l'esito reale del motore.
        # WAITING_EMI resta parlante: e' una domanda, non un'eco.
        if (
            parla
            and evento.event_type in ("STEP_COMPLETED", "EPISODE_COMPLETED")
            and episode_id in self._risposte()
        ):
            parla = False
            LOGGER.info(
                "eco %s non inviato in chat (risposta gia' data all'avvio)",
                evento.event_type,
            )
        if evento.event_type == "EPISODE_COMPLETED":
            if parla:
                self._voce_isola(
                    "L'attività richiesta da Emi è stata completata e il motore "
                    "lo conferma. Esito registrato: " + str(evento.display)
                    + ". Comunica il risultato con parole tue, senza aggiungere "
                      "dettagli non verificati."
                )
            else:
                LOGGER.info("episodio di Isola completato (silente): %s",
                            evento.display)
            # FASE 7: il resoconto FEDELE dell'episodio entra in SQLite.
            # Deriva solo dai dati reali (richiesta, obiettivo, passi
            # previsti/completati, esito): non lo inventa Gemma. UNA
            # scrittura per episodio — questo ramo scatta una volta
            # sola, perche' poi lo stato non e' piu' IN_CORSO e il tick
            # esce prima (nessuna duplicazione).
            self._salva_resoconto(episodio)
        elif evento.event_type == "WAITING_EMI":
            if parla:
                self._voce_isola(
                    "L'attività è in attesa di un'informazione o di un intervento "
                    "di Emi. Dettaglio necessario: " + str(evento.display)
                    + ". Formula tu una sola domanda naturale e breve per "
                      "chiedere ciò che serve."
                )
            else:
                LOGGER.info("episodio di Isola in attesa (silente): %s",
                            evento.display)
        elif evento.event_type == "STEP_COMPLETED":
            if parla:
                self._voce_isola(
                    "Hai appena completato questo singolo passaggio: "
                    + str(evento.display)
                    + ". Aggiorna Emi con una breve frase spontanea nella tua "
                      "voce. Non dire che l'intera attività è conclusa."
                )
            else:
                LOGGER.info("passo di Isola completato (silente): %s",
                            evento.display)

    # ------------------------------------------------------------------
    # FASE H24 — silenzio in chat per le attivita' di Isola
    # ------------------------------------------------------------------
    def registra_decisione_afk(self, decisione: str, attivita: str,
                               frase: str, avviata: bool = False,
                               motivo: str = "", mantenuta: bool = False) -> None:
        """Memoria breve della decisione AFK (0.9.0), origine propria.

        Conserva: decisione (condivisa | tempo libero), attivita' scelta,
        frase formulata da Gemma, data e ora (ts). NON e' una battuta di
        chat e NON e' un resoconto di azione: resta fuori da storia() e
        da rigenera_proiezione(). Un'attività non avviata NON viene
        registrata come eseguita: il resoconto lo scrive solo il motore.
        """
        etichetta = ("attivita' condivisa" if str(decisione) == "condivisa"
                     else "tempo libero")
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        # STATO coerente con il motore, mai anticipato: "si" SOLO dopo
        # event.ok. Se l'avvio e' stato rifiutato lo si DICE.
        if mantenuta:
            stato, riga_avvio = "attività condivisa mantenuta", "mantenuta"
        elif avviata:
            stato, riga_avvio = "attività avviata", "si"
        elif motivo:
            stato, riga_avvio = ("attività non partita",
                                 f"non partita ({str(motivo)[:60]})")
        else:
            stato, riga_avvio = "nessuna attività", "nessuna attivita"
        testo = (f"Decisione AFK: {etichetta}\n"
                 f"Attivita': {str(attivita or 'nessuna').strip()}\n"
                 f"Isola: {str(frase or '').strip()}\n"
                 f"Avvio: {riga_avvio}")
        try:
            self.memoria.aggiungi(ts=ts, label="Isola", testo=testo,
                                  origine=ORIGINE_AFK, riga=None)
        except Exception:  # noqa: BLE001 — la memoria non blocca H24
            LOGGER.exception("Decisione AFK non salvata")
        # Stato corrente per il TAB AZIONI: ogni decisione SOSTITUISCE
        # la precedente (nessun accumulo).
        self.afk = {
            "decisione": str(decisione or "tempo_libero"),
            "attivita": str(attivita or ""),
            "frase": str(frase or ""),
            "stato": stato,
            "quando": ts,
        }

    def _risposte(self) -> set:
        """Episodi per cui la chat ha GIA' risposto all'avvio (lazy).

        Accesso difensivo: le sottoclassi di test costruiscono il
        Controllore senza passare da __init__, quindi il campo puo'
        mancare. Lo si crea al primo uso, senza mai farlo fallire.
        """
        valore = self.__dict__.get("_risposte_chat")
        if valore is None:
            valore = set()
            self.__dict__["_risposte_chat"] = valore
        return valore

    @staticmethod
    def _parla_in_chat(episodio: Any) -> bool:
        """True se gli eventi di QUESTO episodio possono parlare a Emi.

        L'origine e' il campo `requester` dell'episodio, non il testo del
        messaggio: le attivita' con requester="isola" (iniziativa autonoma
        H24 e reazioni ai rumori) restano completamente silenziose nella
        chat, ne' all'avvio, ne' ai singoli passi, ne' alla conclusione o
        all'annullamento. L'avanzamento resta visibile nel TAB AZIONE, che
        legge il motore, e il resoconto fedele finisce comunque in SQLite.
        Gli episodi con requester="emi" (richieste di Emi) e quelli senza
        campo (casi precedenti) mantengono il comportamento di sempre.
        """
        try:
            return str((episodio or {}).get("requester") or "emi") == "emi"
        except Exception:  # noqa: BLE001 — mai zittire Emi per un dubbio
            return True

    # -----------------------------------------------------------------
    # ATTIVITA' CONDIVISA (0.8.0) — sola lettura + chiusura per rimozione
    # -----------------------------------------------------------------
    def _attivita_condivisa(self) -> dict:
        """Residuo dell'attivita' condivisa aperta, oppure {}.

        Nessuna scrittura, nessuna interpretazione: un file mancante o
        corrotto torna {} e il comportamento resta identico a prima.
        """
        try:
            uploads = getattr(getattr(self, "cognizione", None),
                              "uploads_dir", None)
            return leggi_attivita_condivisa(uploads)
        except Exception:  # noqa: BLE001 — il residuo e' opzionale
            LOGGER.exception("Lettura attivita' condivisa fallita")
            return {}

    def _chiudi_attivita_condivisa(self, motivo: str = "") -> bool:
        """Rimuove la chiave: l'unica via di chiusura (docs/VERIFICA.md)."""
        try:
            uploads = getattr(getattr(self, "cognizione", None),
                              "uploads_dir", None)
            return chiudi_attivita_condivisa(uploads, motivo)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Chiusura attivita' condivisa fallita")
            return False

    def _segna_passaggio_attivita(self, nuova: str) -> bool:
        """Caso (2): Emi ha proposto un'attivita' DIVERSA (0.8.1).

        Conserva il contesto precedente e segna il passaggio: NON e' una
        chiusura, l'attivita' condivisa resta aperta finche' Emi non la
        dichiara conclusa.
        """
        try:
            uploads = getattr(getattr(self, "cognizione", None),
                              "uploads_dir", None)
            return segna_passaggio_attivita(uploads, nuova)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Passaggio attivita' condivisa non registrato")
            return False

    def registro_azioni(self) -> str:
        """Vista breve e verificabile delle azioni per il prompt chat.

        Lo stato corrente arriva dall'episodio del motore; gli episodi
        terminali arrivano dai resoconti salvati in SQLite. Nessun testo
        generato dal modello viene promosso a prova di esecuzione.
        """
        righe: list[str] = []
        episodio = getattr(self.azioni, "episode", None) if self.azioni else None
        if isinstance(episodio, dict):
            stato = str(episodio.get("status") or "SCONOSCIUTO")
            richiesta = str(episodio.get("richiesta") or "").strip()
            obiettivo = str(episodio.get("goal") or "").strip()
            piano = list(episodio.get("plan") or [])
            indice = max(0, min(int(episodio.get("current_index", 0)), len(piano)))
            completati = indice
            totale_noto = len(piano)
            if stato in (
                "IN_CORSO", "IN_ATTESA_DI_EMI"
            ):
                riga = f"EPISODIO ATTUALE: {stato}; id={episodio.get('id', '')}"
                if richiesta:
                    riga += f"; richiesta={richiesta}"
                if obiettivo:
                    riga += f"; obiettivo={obiettivo}"
                riga += f"; passi completati={completati}; passi pianificati finora={totale_noto}"
                righe.append(riga)
            elif stato in ("COMPLETATO", "ANNULLATO"):
                riga = f"ULTIMO EPISODIO: {stato}; id={episodio.get('id', '')}"
                if richiesta:
                    riga += f"; richiesta={richiesta}"
                if obiettivo:
                    riga += f"; obiettivo={obiettivo}"
                riga += f"; passi completati={completati}; passi pianificati finora={totale_noto}"
                righe.append(riga)

        try:
            archivio = self.memoria.messaggi(
                origine="azione", limite=5, recenti=True)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Registro azioni SQLite non leggibile")
            archivio = []
        for record in archivio:
            # Il testo ORIGINALE, riga per riga: la normalizzazione in
            # una riga sola serve solo a capire se c'e' qualcosa.
            grezzo = str(record.get("testo") or "")
            if not grezzo.strip():
                continue
            # RIEPILOGO SINTETICO, mai il testo narrativo: ID, stato e
            # passi bastano alla regola qui sotto, mentre il resoconto
            # completo (con i display dei passi) finiva riletto in chat
            # come una battuta di Isola (docs/VERIFICA.md).
            riepilogo = _riepilogo_resoconto(grezzo)
            if riepilogo:
                righe.append(f"RESOCONTO ARCHIVIATO: {riepilogo}")
        # 0.8.0 — l'attivita' condivisa aperta NON e' un episodio: non ha
        # piu' un episodio in RAM ma non e' conclusa. Va detta al
        # Pianificatore, altrimenti Emi al ritorno non ritrova il filo.
        riga_condivisa = riga_attivita_condivisa(self._attivita_condivisa())
        if riga_condivisa:
            righe.append(riga_condivisa)
        if not righe:
            return ("Nessun episodio di azione registrato. Non affermare di "
                    "aver eseguito azioni fisiche non documentate.")
        return "\n".join(righe)[:5000]

    def _salva_azione_non_avviata(self, richiesta: str,
                                   motivo: str = "") -> None:
        """Registra che il motore NON ha avviato l'azione richiesta."""
        try:
            testo = (
                f"Richiesta di Emi: {str(richiesta or '').strip()}\n"
                "Esito verificato dal motore: NON_AVVIATO. "
                "Nessun episodio e nessun passo sono stati eseguiti."
            )
            if motivo:
                testo += f" Motivo: {str(motivo).strip()}"
            self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"),
                label="Isola", testo=testo, origine="azione", riga=None,
            )
        except Exception:  # noqa: BLE001
            LOGGER.exception("Esito azione non avviata non salvato")

    def _salva_resoconto(self, episodio: dict) -> None:
        """Resoconto verificabile dell'episodio -> SQLite.

        Vengono archiviati soltanto episodi terminali realmente gestiti
        dal motore. COMPLETATO e ANNULLATO restano distinti; i passi
        completati non vengono confusi con quelli soltanto pianificati.
        """
        if not isinstance(episodio, dict):
            return
        # DOPPIA RISPOSTA (0.8.4): episodio terminale -> la memoria di
        # "gia' risposto" si svuota qui, in un solo punto.
        episode_id = str((episodio or {}).get("id") or "")
        self._risposte().discard(episode_id)
        self.__dict__.get("_episodi_memoryvision", set()).discard(episode_id)
        if episodio.get("_resoconto_salvato"):
            return
        stato = str(episodio.get("status") or "")
        if stato not in ("COMPLETATO", "ANNULLATO"):
            return
        try:
            piano_corrente = list(episodio.get("plan") or [])
            indice_corrente = max(0, min(
                int(episodio.get("current_index", 0)), len(piano_corrente)))
            piano = piano_corrente
            completati = indice_corrente
            # Passo 5, correzione B — autonoma SOLO requester=="isola".
            # Prima era requester != "emi": qualsiasi altro valore veniva
            # etichettato "iniziativa autonoma di Isola" ed entrava nel
            # contesto dell'assenza. Ora i tre casi sono distinti.
            richiedente = str(episodio.get("requester") or "").strip().lower()
            autonomo = richiedente == "isola"
            richiesta = str(episodio.get("richiesta") or "").strip()
            if not richiesta and richiedente == "emi":
                for r in reversed(self.memoria.messaggi()):
                    if str(r.get("ruolo") or "") == "emi":
                        richiesta = str(r.get("testo") or "")
                        break

            righe = [f"ID episodio: {episodio.get('id') or 'non disponibile'}"]
            # Tre etichette, non due: un requester sconosciuto (o assente)
            # NON diventa un'iniziativa autonoma di Isola.
            if autonomo:
                righe.append("Origine: iniziativa autonoma di Isola")
            elif richiedente == "emi":
                righe.append("Origine: richiesta di Emi")
            else:
                righe.append("Origine: richiedente non specificato")
            if richiesta:
                righe.append(f"Richiesta di Emi: {richiesta}")
            obiettivo = str(episodio.get("goal") or "").strip()
            if obiettivo:
                righe.append(f"Obiettivo: {obiettivo}")

            if piano:
                previsti = "; ".join(
                    f"{i + 1}) {(p.get('meta') or {}).get('intent') or 'altro'}"
                    + (f" -> {(p.get('meta') or {}).get('luogo')}"
                       if (p.get('meta') or {}).get('luogo') else "")
                    for i, p in enumerate(piano))
                righe.append(f"Passi pianificati ({len(piano)}): {previsti}")

            fatti = [
                str(p.get("display") or "").strip()
                for p in piano[:completati]
                if str(p.get("display") or "").strip()
            ]
            if fatti:
                righe.append(f"Passi completati ({len(fatti)}): " + "; ".join(fatti))

            non_fatti = [
                str(p.get("display") or "").strip()
                for p in piano[completati:]
                if str(p.get("display") or "").strip()
            ]
            if stato == "ANNULLATO" and non_fatti:
                righe.append(
                    f"Passi non eseguiti ({len(non_fatti)}): " + "; ".join(non_fatti))

            esito = str(episodio.get("final_display") or "").strip()
            if stato == "COMPLETATO":
                righe.append(f"Esito verificato dal motore: COMPLETATO"
                             + (f" — {esito}" if esito else ""))
            else:
                righe.append(f"Esito verificato dal motore: ANNULLATO"
                             + (f" — {esito}" if esito else ""))

            testo = "\n".join(righe)
            salvato = self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"),
                label="Isola", testo=testo, origine="azione", riga=None,
            )
            # La chiamata e' idempotente per la vita dell'episodio:
            # anche se SQLite segnala un duplicato, non si ritenta a ogni tick.
            episodio["_resoconto_salvato"] = True
            if salvato and getattr(self.conversazione, "proiezione_attiva", False):
                self.memoria.rigenera_proiezione()
            LOGGER.info("resoconto episodio %s salvato: %s",
                        str(episodio.get("id") or "")[:12], stato)
            self._pubblica_report_tempo_libero(episodio)
        except Exception:  # noqa: BLE001 — mai bloccare il ciclo azioni
            LOGGER.exception("Resoconto azione non salvato")

    def _pubblica_report_tempo_libero(self, episodio: dict) -> None:
        """Racconta la decisione AFK e il suo esito, senza inventare fatti.

        Si applica a tutte le iniziative AFK di Isola, condivise o
        individuali. Il piano AFK corrente contiene un solo passo:
        il confronto usa goal, display del passo e current_index.
        """
        if not isinstance(episodio, dict):
            return
        if (str(episodio.get("type") or "").upper() != "AFK"
                or str(episodio.get("requester") or "").lower() != "isola"):
            return
        stato = str(episodio.get("status") or "")
        if stato not in ("COMPLETATO", "ANNULLATO"):
            return
        episode_id = str(episodio.get("id") or "")
        if not episode_id or episodio.get("_report_tempo_libero_avviato"):
            return
        piano = [p for p in (episodio.get("plan") or [])
                 if isinstance(p, dict)]
        try:
            indice = max(0, min(int(episodio.get("current_index", 0)),
                                len(piano)))
        except (TypeError, ValueError):
            indice = 0
        obiettivo = _clip_testo(episodio.get("goal"), 240)
        if not obiettivo:
            return
        descrizione = _clip_testo(
            piano[0].get("display") if piano else "", 300)
        fatti = [_clip_testo(p.get("display"), 240)
                 for p in piano[:indice] if _clip_testo(p.get("display"), 240)]
        non_fatti = [_clip_testo(p.get("display"), 240)
                     for p in piano[indice:]
                     if _clip_testo(p.get("display"), 240)]
        esito = "completata" if stato == "COMPLETATO" else "interrotta"
        parti = [
            "[Esperienza autonoma di Isola da raccontare a Emi]",
            f"Scelta iniziale: {obiettivo}.",
        ]
        if descrizione:
            parti.append(f"Come Isola aveva pensato di farlo: {descrizione}.")
        if fatti:
            parti.append("Il motore ha registrato come svolto: "
                         + "; ".join(fatti) + ".")
        else:
            parti.append("Il motore non ha registrato passi completati.")
        if non_fatti:
            parti.append("Era ancora da fare: " + "; ".join(non_fatti) + ".")
        parti.append(f"Esito registrato dal motore: {esito}.")
        parti.append(
            "Racconta a Emi in prima persona, con tono spontaneo e "
            "colloquiale, cosa volevi fare e cosa è successo davvero. "
            "Niente intestazioni o formule come 'durante il mio tempo "
            "libero' o 'ecco il resoconto'. Se qualcosa è rimasto da fare, "
            "dillo con naturalezza. Non inventare altre attività, luoghi, "
            "sensazioni o motivazioni. Si tratta dell'avanzamento narrativo "
            "del mondo simulato, non di una verifica fisica esterna."
        )
        contesto = "\n".join(parti)
        with self._mx_report:
            self._report_tempo_libero_pendenti[episode_id] = contesto
        try:
            chat_attiva = bool(
                getattr(getattr(self, "cognizione", None), "chat_attiva", False)
                or self.sta_scrivendo
            )
        except Exception:  # noqa: BLE001 — in caso di dubbio non sovrapporre voci
            chat_attiva = True
        voce = getattr(self, "_voce_in_corso", None)
        if voce is not None and voce.is_set():
            chat_attiva = True
        if chat_attiva:
            LOGGER.info("report Tempo Libero in attesa della chat: %s",
                        episode_id[:12])
            return
        if self._invia_report_tempo_libero_pendenti():
            episodio["_report_tempo_libero_avviato"] = True

    def _invia_report_tempo_libero_pendenti(self) -> bool:
        """Prenota un report e avvia una sola voce; resta pendente se fallisce."""
        # I controlli esterni evitano lavoro inutile; la prenotazione sotto
        # _mx_report decide atomicamente chi può usare il report.
        voce = getattr(self, "_voce_in_corso", None)
        if (self.sta_scrivendo or self.cognizione.chat_attiva
                or (voce is not None and voce.is_set())):
            return False
        with self._mx_report:
            pendenti = self._report_tempo_libero_pendenti
            in_corso = self._report_tempo_libero_in_corso
            episode_id = next(
                (key for key in pendenti if key not in in_corso), None)
            if episode_id is None:
                return False
            contesto = pendenti.get(episode_id) or ""
            if not contesto:
                pendenti.pop(episode_id, None)
                return False
            in_corso.add(episode_id)

        def concluso(riuscito: bool) -> None:
            with self._mx_report:
                self._report_tempo_libero_in_corso.discard(episode_id)
                if riuscito:
                    self._report_tempo_libero_pendenti.pop(episode_id, None)
            if riuscito:
                LOGGER.info("report Tempo Libero consegnato: %s",
                            episode_id[:12])
            else:
                LOGGER.warning(
                    "report Tempo Libero non generato; resta in coda: %s",
                    episode_id[:12])

        try:
            avvio = self._voce_isola(contesto, on_complete=concluso)
        except Exception:  # noqa: BLE001 — il resoconto non blocca il motore
            LOGGER.exception("Avvio report Tempo Libero fallito")
            concluso(False)
            return False
        if not avvio.get("eseguito"):
            concluso(False)
            return False
        return True

    # ------------------------------------------------------------------
    # H24 FASE 2, PASSO 3 — RIPRESA / ABBANDONO DI UN'ATTIVITA' SOSPESA
    # ------------------------------------------------------------------
    def _libera_sospensione(
        self, *, verifica_messaggio: bool = False,
        episodio_id: Optional[str] = None,
    ) -> bool:
        """Riavvia l'avanzamento solo se l'episodio atteso e' ancora corrente.

        episodio_id protegge il verdetto asincrono da una sostituzione
        dell'episodio mentre il Pianificatore stava lavorando. Il controllo
        dell'identita', quello del silenzio e la liberazione avvengono
        nella stessa sezione critica usata da _avanza_azioni().
        """
        with self._mx_avanzamento:
            if episodio_id is not None:
                azioni = getattr(self, "azioni", None)
                corrente = getattr(azioni, "episode", None) if azioni else None
                if (not isinstance(corrente, dict)
                        or str(corrente.get("id") or "") != str(episodio_id)):
                    LOGGER.info(
                        "ripresa ignorata: episodio atteso %s non piu' corrente",
                        str(episodio_id)[:12],
                    )
                    return False
            if verifica_messaggio and (
                    self.cognizione.chat_attiva
                    or time.monotonic() - self._ultimo_messaggio
                    < ATTESA_RIPRESA_S):
                LOGGER.info("ripresa rimandata: e' arrivato un messaggio "
                            "di Emi durante la valutazione")
                return False
            if self._sospeso_da:
                scarto = time.monotonic() - self._sospeso_da
                if self._azione_scadenza:
                    self._azione_scadenza += scarto
                LOGGER.info("ripresa dopo %.0f s di sospensione", scarto)
                self._sospeso_da = 0.0
            self._messaggio_arrivato = 0.0
            self._sospeso = False
            return True

    def _valuta_ripresa_autonoma(self) -> None:
        """Al riposo, decide se riprendere o abbandonare (una volta).

        Condizioni, in ordine: sospeso · nessuna valutazione gia' in
        corso · Isola non sta scrivendo · ATTESA_RIPRESA_S di silenzio
        continuo (un messaggio rinfresca _ultimo_messaggio) · episodio
        autonomo ancora vivo. requester != "isola" -> R-P5, fuori.
        """
        if not self._sospeso or self._ripresa_in_corso:
            return
        if self.sta_scrivendo:
            return
        if time.monotonic() - self._ultimo_messaggio < ATTESA_RIPRESA_S:
            return
        azioni = getattr(self, "azioni", None)
        if azioni is None:
            return
        episodio = getattr(azioni, "episode", None)
        if not isinstance(episodio, dict):
            self._libera_sospensione()
            return
        if str(episodio.get("requester") or "emi") != "isola":
            self._libera_sospensione()      # R-P5: non e' nostro caso
            return
        if str(episodio.get("status") or "") in ("COMPLETATO", "ANNULLATO"):
            self._libera_sospensione()      # niente da riprendere
            return
        pianificatore = getattr(self, "pianificatore", None)
        prenota = getattr(self, "prenota_pianificatore", None)
        if (pianificatore is None or not callable(prenota)
                or not hasattr(pianificatore, "valuta_ripresa")):
            # Nessun modo di decidere -> default "riprendi": un errore
            # non deve mai bloccare l'autonomia (R-P1). Stesso controllo
            # finale atomico del verdetto "riprendi".
            LOGGER.info("ripresa senza valutazione: pianificatore assente")
            self._libera_sospensione(
                verifica_messaggio=True,
                episodio_id=str(episodio.get("id") or ""),
            )
            return
        self._ripresa_in_corso = True
        threading.Thread(
            target=self._esegui_valutazione, args=(dict(episodio),),
            daemon=True, name="isola-ripresa",
        ).start()

    def _esegui_valutazione(self, episodio: dict) -> None:
        """Thread: chiede al Pianificatore e applica l'esito.

        Il planner viene prenotato e rilasciato qui (mai mentre Emi
        scrive: la priorita' 0 della chat lo annullerebbe comunque), e
        _ripresa_in_corso viene azzerato in un finally annidato: un
        errore non deve mai lasciare la ripresa bloccata.
        """
        esito = None
        prenotato = False
        try:
            prenota = getattr(self, "prenota_pianificatore", None)
            try:
                if callable(prenota):
                    prenotato = bool(prenota())
            except Exception:  # noqa: BLE001
                LOGGER.exception("Prenotazione del pianificatore fallita")
                prenotato = False
            if prenotato:
                try:
                    esito = self._chiedi_ripresa(episodio)
                except Exception:  # noqa: BLE001
                    LOGGER.exception("valuta_ripresa fallita")
                    esito = None
        finally:
            if prenotato:
                rilascia = getattr(self, "rilascia_pianificatore", None)
                if callable(rilascia):
                    try:
                        rilascia()
                    except Exception:  # noqa: BLE001
                        LOGGER.exception("Rilascio del pianificatore fallito")
            try:
                self._applica_esito_ripresa(esito, episodio)
            finally:
                self._ripresa_in_corso = False

    def _chiedi_ripresa(self, episodio: dict):
        """Costruisce gli argomenti e chiama IsolaPlanner.valuta_ripresa."""
        piano = list(episodio.get("plan") or [])
        indice = max(0, min(int(episodio.get("current_index", 0)), len(piano)))

        def display(p: Any) -> str:
            return str((p or {}).get("display") or "").strip()

        fatti = [x for x in (display(p) for p in piano[:indice]) if x]
        mancanti = [x for x in (display(p) for p in piano[indice:]) if x]
        conversazione = ""
        try:
            conv = getattr(self, "conversazione", None)
            if conv is not None:
                conversazione = "\n".join(
                    ("Emi: " if m.get("role") == "user" else "Isola: ")
                    + str(m.get("content") or "")
                    for m in conv.storia()
                )
        except Exception:  # noqa: BLE001 — la conversazione e' contesto, non vincolo
            LOGGER.debug("Cronologia non leggibile per la ripresa", exc_info=True)
        try:
            from isola_posizioni import contesto_presenza, leggi_presenza
            presenza = leggi_presenza(
                getattr(getattr(self, "cognizione", None), "uploads_dir", None))
            contesto_posizioni = contesto_presenza(presenza)
        except Exception:  # noqa: BLE001 — l'incertezza resta esplicita
            from isola_posizioni import contesto_presenza
            contesto_posizioni = contesto_presenza(None)
        return self.pianificatore.valuta_ripresa(
            obiettivo=str(episodio.get("goal") or episodio.get("obiettivo") or ""),
            passi_fatti=fatti,
            passi_mancanti=mancanti,
            conversazione=conversazione,
            positions=contesto_posizioni,
        )

    def _applica_esito_ripresa(self, esito: Any, episodio: dict) -> None:
        """Riprende, abbandona o rimanda senza agire su episodi sostituiti."""
        scelta, motivo = "riprendi", ""
        if isinstance(esito, dict):
            valore = str(esito.get("esito") or "").strip().lower()
            if valore in ("riprendi", "abbandona"):
                scelta = valore
            motivo = str(esito.get("motivo") or "").strip()
        # esito None / invalido -> "riprendi" (default concordato, R-P1)
        episodio_id = str(episodio.get("id") or "")
        if not episodio_id:
            LOGGER.warning("ripresa ignorata: episodio valutato senza ID")
            return

        if scelta == "abbandona":
            # Verifica e cancel sono atomici rispetto alla sostituzione
            # dell'episodio e all'avanzamento del thread Qt.
            annullamento = None
            attuale = None
            with self._mx_avanzamento:
                corrente = getattr(self.azioni, "episode", None) if self.azioni else None
                if (not isinstance(corrente, dict)
                        or str(corrente.get("id") or "") != episodio_id):
                    LOGGER.info("ripresa: episodio cambiato, nessuna azione")
                    return
                try:
                    annullamento = self.azioni.cancel(
                        ("Attivita' autonoma non piu' pertinente: " + motivo)[:200])
                except Exception:  # noqa: BLE001
                    LOGGER.exception("Annullamento dell'attivita' autonoma fallito")
                # Copia lo stato DOPO cancel: il resoconto deve vedere
                # status=ANNULLATO, non la fotografia IN_CORSO precedente.
                corrente_dopo = getattr(self.azioni, "episode", None)
                if (annullamento is not None and annullamento.ok
                        and isinstance(corrente_dopo, dict)
                        and str(corrente_dopo.get("id") or "") == episodio_id):
                    attuale = dict(corrente_dopo)
                # Se il cancel non riesce, si rimuove comunque la sospensione
                # dell'episodio ancora corrente, come nel comportamento storico.
                if (isinstance(corrente_dopo, dict)
                        and str(corrente_dopo.get("id") or "") == episodio_id):
                    if self._sospeso_da:
                        scarto = time.monotonic() - self._sospeso_da
                        if self._azione_scadenza:
                            self._azione_scadenza += scarto
                    self._sospeso_da = 0.0
                    self._messaggio_arrivato = 0.0
                    self._sospeso = False
            if annullamento is not None and annullamento.ok:
                LOGGER.info("attivita' autonoma abbandonata: %s",
                            motivo or "nessun motivo")
                self._salva_resoconto(attuale)
            return

        # Il controllo dei 60 s e la verifica dell'identita' dell'episodio
        # sono eseguiti insieme alla liberazione, sotto _mx_avanzamento.
        self._libera_sospensione(
            verifica_messaggio=True, episodio_id=episodio_id,
        )

    # ------------------------------------------------------------------
    # SALUTO DI RICONGIUNGIMENTO — Isola entra nella stanza di Emi
    # ------------------------------------------------------------------
    def _saluta_ricongiungimento(self) -> None:
        """Fronte di arrivo: Isola e'entrata dove si trova Emi.

        CHIAMA: tick(), subito dopo _avanza_azioni().
        NON simula nulla: il grilletto e' la lettura del file che
        _aggiorna_stanza() scrive davvero in complete_current_step(),
        quindi la posizione cambia SOLO a movimento compiuto.
        Il testo lo scrive Gemma via _voce_isola -> Conversazione (DNA):
        qui passa un solo contesto fattuale, il Pianificatore non c'e'.
        Se la voce e' gia' in corso o Emi sta scrivendo, il fronte NON
        viene consumato: si riprova al tick successivo.
        """
        try:
            esito = leggi_presenza(
                getattr(self.cognizione, "uploads_dir", None))
        except Exception:  # noqa: BLE001 — lettura fallita: nessun saluto
            return
        if esito is None:
            return
        chiave = (str(esito.stato or ""),
                  str(esito.isola or "").strip().lower())
        precedente = self._ricongiungimento_prev
        self._ricongiungimento_prev = chiave

        if precedente is None:
            return                      # prima lettura: si inizializza
        if chiave[0] != CONSENTITA:
            return                      # ancora separati o ignoti
        if precedente[0] == CONSENTITA:
            return                      # gia' insieme: nessun fronte
        if chiave[1] == precedente[1]:
            # la stanza di ISOLA non e' cambiata: e' Emi entrato da lei.
            # Lei non si e' mossa, quindi non "ritrova" nessuno.
            return
        # --- ORIGINE DEL MOVIMENTO (0.9.2): due casi, un solo saluto ---
        # (a) lo spostamento e' la risposta a una richiesta ESPRESSA di
        #     Emi (episodio con requester="emi" o con `richiesta`): la
        #     chat ha GIA' risposto in _inoltra -> nessun secondo saluto
        #     automatico per lo STESSO movimento;
        # (b) spostamento autonomo (rumore, iniziativa: requester="isola",
        #     richiesta vuota) -> saluto spontaneo come prima.
        # Il fronte e' gia' stato consumato sopra: qui si sceglie solo se
        # parlare. NON si disattiva nulla globalmente.
        episodio = (getattr(self.azioni, "episode", None)
                    if self.azioni else None)
        if isinstance(episodio, dict):
            origine = str(episodio.get("requester") or "").strip().lower()
            richiesta = str(episodio.get("richiesta") or "").strip()
            if origine == "emi" or richiesta:
                LOGGER.info(
                    "ricongiungimento: spostamento richiesto da Emi -> "
                    "nessun saluto automatico (risposta gia' data)")
                return
        # --- fronte positivo: nessuna interruzione, nessuna perdita ---
        if (self.sta_scrivendo
                or self.cognizione.chat_attiva
                or self._voce_in_corso.is_set()):
            self._ricongiungimento_prev = precedente   # si riprova dopo
            return
        LOGGER.info("ricongiungimento: Isola in %s con Emi", esito.isola)
        self._voce_isola(
            "Sei appena entrata nella stanza dove si trova Emi, dopo aver "
            "seguito un rumore. E' un incontro spontaneo: non c'e' una "
            "domanda da cui rispondere. Salutalo brevemente e con le tue "
            "parole, una o due frasi. Non dire di aver compiuto altro e "
            "non inventare dettagli."
        )

    def tick(self) -> bool:
        if self._chiuso.is_set():
            return False
        # --- AZIONI: avanzano SEMPRE, anche mentre Isola scrive ---
        try:
            self._avanza_azioni()
        except Exception:  # noqa: BLE001
            LOGGER.exception("Avanzamento azioni fallito")
        # --- SALUTO DI RICONGIUNGIMENTO: subito dopo l'avanzamento, cosi'
        # il fronte e' letto DOPO che complete_current_step() ha scritto
        # la posizione, e PRIMA del ritorno per "Isola sta scrivendo"
        # (altrimenti il fronte andrebbe perso). Non tocca H24.
        try:
            self._saluta_ricongiungimento()
        except Exception:  # noqa: BLE001 — mai fermare il tick
            LOGGER.exception("Saluto di ricongiungimento fallito")
        # --- ISOLA STA SCRIVENDO: niente pensieri.
        # Prima dei controlli di riposo, perche' chat_attiva si spegne
        # dopo 8 s anche se la risposta e' ancora in corso.
        if self.sta_scrivendo:
            return False
        # FASE 4c: la pubblicazione AUTOMATICA dei desideri in chat e'
        # stata rimossa. I desideri restano nella vita cognitiva di
        # Isola (categoria DESIDERIO, pannello SEZ-11, intuizioni,
        # archivi): nessun percorso li pubblica piu' da solo.
        if self.cognizione.chat_attiva:
            if time.monotonic() - self._ultimo_messaggio >= self._attesa_riposo:
                self.segnala_riposo_chat()
            return False
        # I report AFK in coda vengono inviati appena la chat e le
        # altre voci sono libere; non restano in attesa del prossimo
        # messaggio di Emi.
        try:
            if self._invia_report_tempo_libero_pendenti():
                return False
        except Exception:  # noqa: BLE001 — il report non deve fermare H24
            LOGGER.exception("Invio report Tempo Libero pendente fallito")
        # H24 Fase 2, passo 3 — RIPRESA. Si entra qui solo con
        # chat_attiva False (cioe' almeno ATTESA_RIPOSO dall'ultimo
        # messaggio): la soglia vera e' ATTESA_RIPRESA_S, dentro.
        try:
            self._valuta_ripresa_autonoma()
        except Exception:  # noqa: BLE001 — mai fermare il tick
            LOGGER.exception("Valutazione di ripresa fallita")
        # FASE H24-1 — iniziativa AFK indipendente dal ciclo dei Pensieri.
        # La chat e' gia' stata esclusa sopra (sta_scrivendo/chat_attiva).
        # Non subordinare questa decisione a _in_corso o al focus finestra:
        # il worker LLM serializza comunque le richieste a Gemma.
        self._iniziativa_autonoma()
        # --- PENSIERO AUTONOMO ---
        # Questi due gate riguardano SOLO la generazione dei Pensieri.
        if self._in_corso.is_set():
            return False
        if self.cognizione.is_locked_by_webui():
            return False
        # OFF sospende soltanto il flusso dei pensieri: le iniziative
        # autonome sono gia' state valutate e restano indipendenti.
        if not self._pensieri_abilitati.is_set():
            return False
        if time.monotonic() < self._prossimo_pensiero:
            return False
        self._in_corso.set()
        self._thread = threading.Thread(
            target=self._genera, daemon=True, name="isola-pensiero"
        )
        self._thread.start()
        return True

    # ------------------------------------------------------------------
    # FASE H24-1 — INIZIATIVA AUTONOMA: solo il "quando"
    # ------------------------------------------------------------------
    def imposta_afk_abilitato(self, abilitato: bool) -> None:
        """Abilita AFK manuale; OFF blocca solo le iniziative future."""
        with self._afk_lock:
            if abilitato:
                if not self._afk_abilitato.is_set():
                    self._afk_attivo_da = time.monotonic()
                    # Il primo tentativo è ammesso appena scadono i 30 s,
                    # senza dipendere dal tempo trascorso dall'avvio di Windows.
                    self._ultima_iniziativa = (
                        self._afk_attivo_da - INIZIATIVA_INTERVALLO_S
                    )
                    self._afk_abilitato.set()
            else:
                if self._afk_abilitato.is_set():
                    self._accoda_report_contatto_afk()
                self._afk_abilitato.clear()
                self._afk_attivo_da = 0.0

    def _accoda_report_contatto_afk(self) -> None:
        """Accoda una sola sintesi se AFK termina mentre il contatto è ancora attivo."""
        decisione = getattr(self, "afk", None)
        if not isinstance(decisione, dict) or decisione.get("decisione") != "condivisa":
            return
        try:
            from isola_posizioni import leggi_interazione_corporea
            uploads = getattr(getattr(self, "cognizione", None), "uploads_dir", None)
            stato = leggi_interazione_corporea(uploads)
        except Exception:
            LOGGER.debug("Stato corporeo non leggibile al termine AFK", exc_info=True)
            return
        if not stato.get("attiva"):
            return
        descrizione = str(stato.get("descrizione") or decisione.get("attivita") or "").strip()
        frase = str(decisione.get("frase") or "").strip()
        quando = str(decisione.get("quando") or time.strftime("%Y-%m-%d %H:%M:%S"))
        chiave = "contatto-afk-" + quando.replace(":", "").replace(" ", "-")
        with self._mx_report:
            pendenti = self._report_tempo_libero_pendenti
            if chiave in pendenti:
                return
        parti = [
            "[Esperienza condivisa da raccontare a Emi]",
            f"Durante AFK hai scelto di mantenere questa attività: {descrizione or 'il contatto già in corso'}.",
        ]
        if frase:
            parti.append("La tua decisione: " + frase)
        parti.append(
            "Racconta in prima persona, con naturalezza e senza formule introduttive, "
            "che hai scelto di restare in questa attività fino alla disattivazione di AFK. "
            "Non inventare gesti, durata precisa, sensazioni o dettagli non registrati."
        )
        with self._mx_report:
            pendenti = self._report_tempo_libero_pendenti
            if chiave not in pendenti:
                pendenti[chiave] = "\n".join(parti)

    def afk_abilitato(self) -> bool:
        return self._afk_abilitato.is_set()

    def stato_afk(self) -> dict:
        """Stato per il pulsante Qt, incluso il conto alla rovescia iniziale."""
        with self._afk_lock:
            abilitato = self._afk_abilitato.is_set()
            trascorsi = (time.monotonic() - self._afk_attivo_da
                         if abilitato and self._afk_attivo_da else 0.0)
        rimanenti = max(0.0, 30.0 - trascorsi) if abilitato else 0.0
        return {
            "abilitato": abilitato,
            "secondi_rimanenti": int(rimanenti + 0.999),
        }

    def avvia_afk_se_abilitato(self, avvio: Callable[[], Any]) -> Any:
        """Serializza OFF con l'avvio: se OFF arriva prima, non parte."""
        with self._afk_lock:
            if not self._afk_abilitato.is_set():
                return None
            return avvio()

    def _iniziativa_autonoma(self) -> bool:
        """Richiede iniziative solo quando AFK manuale è ON da 30 secondi.

        Dopo il primo via, mantiene l'intervallo esistente fra i tentativi.
        La chat e gli altri gate del Controllore restano invariati.
        """
        richiesta = getattr(self, "iniziativa", None)
        if richiesta is None or not self._afk_abilitato.is_set():
            return False
        adesso = time.monotonic()
        if not self._afk_attivo_da or adesso - self._afk_attivo_da < 30.0:
            return False
        # Se Emi è tornata, l'AFK resta armato ma aspetta che la
        # conversazione sia davvero terminata prima di consumare un tentativo.
        if self.emi_attivo():
            return False
        if adesso - self._ultima_iniziativa < INIZIATIVA_INTERVALLO_S:
            return False
        # Lo stato corporeo viene valutato da Gemma: la decisione AFK
        # può mantenere il contatto già in corso senza avviare un'azione nuova.
        # Si segna il tentativo anche se il CicloPonte è occupato:
        # niente richieste ripetute a ogni tick.
        self._ultima_iniziativa = adesso
        try:
            return bool(richiesta())
        except Exception:  # noqa: BLE001 — mai fermare il ciclo dei pensieri
            LOGGER.debug("iniziativa autonoma non richiesta", exc_info=True)
            return False

    def imposta_pensieri_abilitati(self, abilitati: bool) -> None:
        """Attiva o sospende solo la generazione dei pensieri autonomi."""
        if not abilitati:
            self._pensieri_abilitati.clear()
            # Scarta eventuali pensieri pronti ma non ancora mostrati.
            while True:
                try:
                    self._coda_pensieri.get_nowait()
                except queue.Empty:
                    break
            return
        if not self._pensieri_abilitati.is_set():
            self._pensieri_abilitati.set()
            pausa = self._rand.randint(self._pausa[0], self._pausa[1])
            self._prossimo_pensiero = time.monotonic() + pausa / 1000.0

    def _annulla(self) -> bool:
        return (
            not self._pensieri_abilitati.is_set()
            or self.cognizione.chat_attiva
        )

    def _prossimo_trigger(self) -> str:
        """Da dove parte il prossimo pensiero.

        Il motore aggiunge il CONTESTO CORPOREO solo per "AVVIO SISTEMA"
        e "RIPRESA DOPO ATTIVITA" (isola_cognitive_engine, riga1741):
        con un trigger sempre uguale ("FLUSSO INTERIORE") il primo
        pensiero della sessione non riceveva MAI il corpo.
        """
        if self._primo_pensiero:
            self._primo_pensiero = False
            return "AVVIO SISTEMA"
        if self._ripresa_dopo_chat:
            self._ripresa_dopo_chat = False
            return "RIPRESA DOPO ATTIVITA"
        return "FLUSSO INTERIORE"

    def _genera(self) -> None:
        try:
            esito = self.cognizione.generate_thought_via_lm_studio(
                trigger_source=self._prossimo_trigger(),
                cancel_check=self._annulla,
            )
            if esito and self._pensieri_abilitati.is_set():
                self._coda_pensieri.put(esito)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Generazione del pensiero fallita")
        finally:
            self._in_corso.clear()
            pausa = self._rand.randint(self._pausa[0], self._pausa[1])
            self._prossimo_pensiero = time.monotonic() + pausa / 1000.0

    def svuota_pensieri(self, limite: int = 20) -> list[tuple]:
        presi: list[tuple] = []
        if not self._pensieri_abilitati.is_set():
            while True:
                try:
                    self._coda_pensieri.get_nowait()
                except queue.Empty:
                    break
            return presi
        while len(presi) < limite:
            try:
                presi.append(self._coda_pensieri.get_nowait())
            except queue.Empty:
                break
        return presi

    @property
    def pensiero_in_corso(self) -> bool:
        return self._in_corso.is_set()

    # ------------------------------------------------------------------
    # Chat
    # ------------------------------------------------------------------
    # ------------------------------------------------------------------
    # FASE 1 — GATE DI PRESENZA (docs/VERIFICA.md sez.12 e 13)
    # Un solo controllo, PRIMA di ogni chiamata a conversazione.rispondi:
    # il messaggio bloccato non entra nello storico e quindi non arriva
    # nemmeno al ponte (che legge la proiezione della cronologia).
    # Entrambi i percorsi sono coperti e nessuno e' aggirabile:
    #   sincrono  -> invia()
    #   asincrono -> invia_in_thread() -> _invia_sotto(), che e'
    #                raggiungibile SOLO da invia_in_thread()
    # ------------------------------------------------------------------
    def gate_presenza(self) -> tuple[bool, str, str]:
        """Esito del gate di presenza, per i chiamanti esterni (P1).

        Ritorna (bloccato, avviso, stato), con stato in
        {consentita, stanze_diverse, posizione_sconosciuta}.
        Nessuna posizione di default: un errore di lettura vale ignoto,
        come prima — qui non si sblocca inventando una stanza.
        """
        try:
            esito = leggi_presenza(
                getattr(self.cognizione, "uploads_dir", None))
        except Exception:  # noqa: BLE001 — nessuna lettura: resta ignoto
            esito = None
        # nessuna posizione -> non si sblocca inventando una stanza
        if esito is None:
            return True, avviso_blocco(None), "posizione_sconosciuta"
        if not esito.consentita:
            stato = str(esito.stato or "posizione_schiusa")
            # l'unico stato che apre il ricongiungimento e' DIVERSE:
            # tutto il resto (mancato, etichetta non riconosciuta) resta
            # posizione sconosciuta, come da regola FASE 2.
            if stato != DIVERSE:
                stato = "posizione_sconosciuta"
            return True, avviso_blocco(esito), stato
        return False, "", "consentita"

    def _gate_presenza(self) -> Optional[str]:
        """Avviso da mostrare, oppure None se la comunicazione e' permessa."""
        bloccato, avviso, _stato = self.gate_presenza()
        return avviso if bloccato else None

    def _prova_ricongiungimento(self, stato: str) -> None:
        """P4 — un tentativo di Emi con il gate chiuso riapre la finestra.

        Vale SOLO per stanze_diverse: e' l'unico stato in cui lo stimolo
        del rumore esiste gia' (percezione_sonora). Qui NON si passa il
        messaggio, NON si chiama il pianificatore e NON si crea stimoli:
        si accorcia solo il backoff, e solo se e' attivo.
        """
        if stato != DIVERSE:
            return
        rinforza = getattr(self, "rinnova_percipione", None)
        if not callable(rinforza):
            return                      # shell vecchia: niente hook
        try:
            rinforza()
        except Exception:  # noqa: BLE001 — mai fermare l'invio
            LOGGER.debug("ricongiungimento non rinnovato", exc_info=True)

    def invia(self, testo: str) -> dict[str, Any]:
        testo = (testo or "").strip()
        if not testo:
            return {"eseguito": False, "motivo": "messaggio vuoto"}
        # FASE 1: qui si decide se il messaggio entra o no.
        # Prima di segnala_attivita_chat(): nessun turno comincia.
        bloccato, blocco, stato = self.gate_presenza()
        if bloccato:
            # P4 — IL MESSAGGIO NON PASSA: il gate resta dov'e'.
            self._prova_ricongiungimento(stato)
            self._mostra_risposta(blocco)
            return {
                "eseguito": False,
                "motivo": "comunicazione non possibile",
                "avviso": blocco,
            }
        return self._inoltra(testo)

    # ------------------------------------------------------------------
    # FASE 4 — INGRESSO UNICO: chat e azioni nello stesso punto
    # (docs/VERIFICA.md sez.22)
    # Il messaggio di Emi viene valutato UNA SOLA volta, dal
    # pianificatore:
    #   AZIONE   -> battuta di Isola + start_generated, SENZA una seconda
    #               chiamata a Gemma
    #   RIFIUTO  -> motivazione in chat, nessun movimento
    #   NESSUNA  -> Conversazione.rispondi (strumenti e memoria)
    # In ogni caso il messaggio e' registrato UNA volta e marcato per il
    # ponte, che non lo rielabora piu'. Il gate di presenza resta il
    # primo controllo, invariato, e il ciclo autonomo dei rumori non
    # passa da qui.
    # ------------------------------------------------------------------
    def contesto_assenza(self, dal_orologio: str, dal_monotonic: float) -> str:
        """Blocco di contesto con le attivita' AUTONOME fatte durante
        l'assenza di Emi (H24 Fase 2, passo 5).

        Ritorna una STRINGA per il system prompt: nessun testo viene
        mostrato in chat da qui, la decisione di raccontare resta a
        Isola. Ritorna "" quando non c'e' nulla di raccontabile, quindi
        il turno resta identico a prima.

        REGOLE:
          - finestra: almeno ATTESA_RIPRESA_S di silenzio, altrimenti
            non e' un'assenza (e i messaggi consecutivi non confondono
            l'intervallo);
          - SOLO attivita' autonome: la riga "Origine:" deve dire
            "iniziativa autonoma". Le richieste di Emi e le righe senza
            origine dichiarata restano fuori;
          - non si inventa nulla: obiettivo ed esito vengono soltanto
            letti dai resoconti gia' in SQLite;
          - distingue completata / annullata / ancora in corso;
          - dichiara che e' avanzamento narrativo, non un riscontro
            fisico (vincolo del passo 5).
        """
        if not dal_orologio or dal_monotonic <= 0:
            return ""
        if time.monotonic() - dal_monotonic < ATTESA_RIPRESA_S:
            return ""                       # non e' un'assenza
        memoria = getattr(self, "memoria", None)
        if memoria is None:
            return ""
        # 0.9.0 — DECISIONI AFK interrogate PRIMA: l'ultima chiamata che
        # resta in memoria resta quella dei resoconti (origine="azione"),
        # esattamente come prima di questa modifica.
        voci_afk: list = []
        try:
            decisioni = memoria.messaggi(
                origine=ORIGINE_AFK, da_ts=dal_orologio, limite=10,
                recenti=True)
        except Exception:  # noqa: BLE001 — fonte opzionale
            decisioni = []
        # Solo le NOSTRE etichette: mai testo grezzo (che puo' contenere
        # ID o righe tecniche) — il blocco dell'assenza non deve mai
        # diventare un rapporto con identificativi.
        etichette = ("Decisione AFK:", "Attivita':", "Isola:", "Avvio:")
        for record in (decisioni or []):
            righe_dec = [riga.strip()
                         for riga in str(record.get("testo") or "").split("\n")
                         if riga.strip().startswith(etichette)]
            if not righe_dec:
                continue
            voce = "Isola ha deciso: " + " · ".join(righe_dec)
            if voce not in voci_afk:
                voci_afk.append(voce)

        try:
            righe = memoria.messaggi(
                origine="azione", da_ts=dal_orologio, limite=40, recenti=True)
        except Exception:  # noqa: BLE001 — il contesto e' opzionale
            LOGGER.exception("Resoconti dell'assenza non leggibili")
            return ""
        voci = [v for v in (_voce_assenza(str(r.get("testo") or ""))
                            for r in righe) if v]
        troncato = len(righe) >= 40
        corso = self._attivita_autonoma_in_corso(dal_orologio)
        if corso:
            voci.append(corso)
        # 0.8.0 — l'attivita' condivisa non finisce con l'episodio: se e'
        # ancora aperta va detta qui (anche da sola), cosi' al ritorno
        # Emi ritrova il filo senza che si inventi nulla.
        riga_condivisa = riga_attivita_condivisa(self._attivita_condivisa())
        if riga_condivisa:
            voci.append(riga_condivisa)
        # 0.9.0 — le DECISIONI AFK si aggiungono al blocco: al ritorno
        # Emi ritrova anche ciò che Isola ha SCELTO, non solo ciò che ha
        # eseguito. Deduplicate, mai duplicate.
        for voce in voci_afk:
            if voce not in voci:
                voci.append(voce)
        if not voci:
            return ""
        adesso = time.strftime("%Y-%m-%d %H:%M:%S")
        righe_blocco = [
            "[Cosa hai fatto mentre Emi non scriveva — CONTESTO INTERNO, "
            "non un messaggio]",
            "Intervallo: da " + dal_orologio + " a " + adesso + ".",
            "Questo e' cio' che il motore registra: avanzamento di un "
            "attivita' narrativa, NON un riscontro fisico. Non e' un "
            "avvenimento accertato.",
        ] + ["- " + v for v in voci]
        if troncato:
            righe_blocco.append(
                "- …e altre attivita' dell'assenza non elencate qui.")
        righe_blocco += [
            "Se e' naturale puoi raccontargliene qualcosa con le tue "
            "parole, in prima persona e brevemente — oppure no: non sei "
            "tenuto a raccontare tutto, ne' a raccontare qualcosa, e la "
            "conversazione puo' benissimo riprendere su altro. Non citare "
            "ID, stati tecnici, numeri di passo, log o rapporti, non "
            "inventare dettagli che qui non compaiono e non ripetere "
            "questo testo cosi' com'e'.",
        ]
        return "\n".join(righe_blocco)

    def _attivita_autonoma_in_corso(self, dal_orologio: str) -> str:
        """Riga per l'attivita' autonoma ancora in corso (nessun resoconto).

        Un episodio non terminato non ha ancora un resoconto in SQLite:
        qui lo si descrive SENZA presentarlo come concluso.

        Passo 5, correzione A: deve essere INIZIATO DURANTE l'assenza.
        Il motore registra created_at in ISO UTC (utc_now() in
        isola_azioni.py, per start_generated):
        qui si converte su epoch e si confronta con la finestra locale,
        mai stringa UTC contro orario locale. Se created_at manca o non
        e' interpretabile, l'attivita' NON viene inclusa: meglio un
        silenzio che un'affermazione non verificata.
        """
        if not dal_orologio:
            return ""                        # finestra ignota: non si indovina
        inizio_assenza = _epoch_da_locale(dal_orologio)
        if inizio_assenza is None:
            return ""                        # finestra illeggibile: nessun rischio
        azioni = getattr(self, "azioni", None)
        if azioni is None:
            return ""
        try:
            episodio = getattr(azioni, "episode", None)
        except Exception:  # noqa: BLE001
            return ""
        if not isinstance(episodio, dict):
            return ""
        if str(episodio.get("requester") or "") != "isola":
            return ""                        # solo autonomo (R-P5 + correz. B)
        if str(episodio.get("status") or "") in ("COMPLETATO", "ANNULLATO"):
            return ""                        # gia' nel resoconto
        creato = _epoch_da_iso(episodio.get("created_at"))
        if creato is None:
            return ""                        # mancante o illeggibile: fuori
        if creato < inizio_assenza:
            return ""                        # iniziata PRIMA dell'assenza
        obiettivo = str(episodio.get("goal") or "").strip()
        if not obiettivo:
            return ""                        # niente da dire senza inventare
        return f"«{_clip_testo(obiettivo, 160)}»: ancora in corso."

    def _chat(
        self, testo: str, *, contesto_decisione: str = "", episode_id: str = ""
    ) -> dict[str, Any]:
        """Turno ordinario: Isola formula la risposta usando il contesto interno."""
        # H24 Fase 2, passo 5 — il contesto dell'assenza entra SOLO nel
        # turno normale: con contesto_decisione (messaggi di servizio,
        # planner occupato, errore) non ha senso e non va inquinato.
        assenza = ""
        if not contesto_decisione.strip():
            try:
                assenza = self.contesto_assenza(*self._finestra_assenza)
            except Exception:  # noqa: BLE001 — il contesto e' opzionale
                LOGGER.exception("Contesto dell'assenza non disponibile")
                assenza = ""
        # Un report maturato mentre Emi scriveva viene incorporato nel
        # prossimo turno, senza avviare una seconda voce concorrente.
        report_ids = []
        with self._mx_report:
            report_pendenti = self._report_tempo_libero_pendenti
            report_in_corso = self._report_tempo_libero_in_corso
            report_ids = [
                key for key in report_pendenti if key not in report_in_corso
            ]
            # La chat prenota gli stessi ID usati dalla voce autonoma:
            # nessun altro percorso può selezionarli durante la generazione.
            report_in_corso.update(report_ids)
            report_testi = [report_pendenti[key] for key in report_ids]
        if report_ids:
            blocco_report = (
                "[Esperienza di Isola da raccontare a Emi in questo turno]\n"
                + "\n\n".join(report_testi)
                + "\nRaccontala brevemente e in modo colloquiale, senza "
                  "formule da relazione; poi rispondi al messaggio di Emi."
            )
            base = contesto_decisione.strip()
            if not base and assenza:
                base = "[Contesto dell'assenza]\n" + assenza
            contesto_decisione = (base + "\n\n" + blocco_report).strip()

        callback_tool = None
        if episode_id:
            def registra_tool_memoryvision(nome: str) -> None:
                if nome not in {
                    "check_visual_memories", "save_visual_note",
                    "rename_visual_memory",
                }:
                    return
                self.__dict__.setdefault("_episodi_memoryvision", set()).add(
                    str(episode_id)
                )
                LOGGER.info(
                    "episodio %s associato allo strumento MemoryVision %s",
                    episode_id, nome,
                )
            callback_tool = registra_tool_memoryvision

        callback_eventi_tool = self._mostra_tool
        try:
            if contesto_decisione.strip():
                esito = self.conversazione.rispondi(
                    testo, contesto_decisione=contesto_decisione,
                    tool_call_callback=callback_tool,
                    tool_event_callback=callback_eventi_tool,
                )
            else:
                esito = self.conversazione.rispondi(
                    testo, contesto_assenza=assenza,
                    tool_call_callback=callback_tool,
                    tool_event_callback=callback_eventi_tool,
                )
        except Exception:
            # Se la generazione solleva un'eccezione, i report restano
            # pendenti e tornano selezionabili al prossimo tentativo.
            if report_ids:
                with self._mx_report:
                    self._report_tempo_libero_in_corso.difference_update(report_ids)
            raise
        if report_ids:
            with self._mx_report:
                if esito.get("eseguito"):
                    for report_id in report_ids:
                        self._report_tempo_libero_pendenti.pop(report_id, None)
                self._report_tempo_libero_in_corso.difference_update(report_ids)
        if esito.get("eseguito"):
            self._mostra_risposta(esito.get("risposta", ""))
        else:
            self._mostra_stato(f"Chat: {esito.get('motivo', 'errore')}")
        return esito

    def _voce_isola(
        self, contesto_decisione: str, *,
        on_complete: Optional[Callable[[bool], None]] = None,
    ) -> dict[str, Any]:
        """Genera una battuta in background e notifica l'esito reale."""
        # Il controllo e il set sono una sola operazione: due chiamanti
        # concorrenti non possono avviare due worker vocali.
        with self._mx_voce:
            if self._voce_in_corso.is_set():
                return {"eseguito": False, "motivo": "voce in corso",
                        "in_corso": True}
            self._voce_in_corso.set()

        def genera() -> None:
            riuscito = False
            try:
                esito = self.conversazione.rispondi(
                    "", contesto_decisione=contesto_decisione, solo_isola=True,
                    tool_event_callback=self._mostra_tool,
                )
                riuscito = bool(esito.get("eseguito"))
                if riuscito:
                    self._mostra_risposta(esito.get("risposta", ""))
                else:
                    self._mostra_stato(
                        f"Chat: {esito.get('motivo', 'errore')}"
                    )
            except Exception:  # noqa: BLE001
                LOGGER.exception("Generazione della voce di Isola fallita")
            finally:
                with self._mx_voce:
                    self._voce_in_corso.clear()
                if on_complete is not None:
                    try:
                        on_complete(riuscito)
                    except Exception:  # noqa: BLE001 — callback non blocca la voce
                        LOGGER.exception("Callback completamento voce fallita")

        worker = threading.Thread(
            target=genera, name="Isola-voce-decisione", daemon=True
        )
        try:
            worker.start()
        except Exception:
            with self._mx_voce:
                self._voce_in_corso.clear()
            raise
        return {"eseguito": True, "in_corso": True}

    def _registra_turno(self, testo: str, risposta: str) -> None:
        """Emi + Isola nello storico SENZA chiamare Gemma (una volta)."""
        try:
            self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"), label="Utente",
                testo=testo, origine="chat", riga=None,
            )
            self.memoria.aggiungi(
                ts=time.strftime("%Y-%m-%d %H:%M:%S"), label="Isola",
                testo=risposta, origine="chat", riga=None,
            )
        except Exception:  # noqa: BLE001
            LOGGER.exception("Registrazione del turno fallita")
            return
        try:
            if getattr(self.conversazione, "proiezione_attiva", False):
                self.memoria.rigenera_proiezione()
        except Exception:  # noqa: BLE001
            LOGGER.debug("Proiezione non rigenerata", exc_info=True)

    def _segna_ponte(self, testo: str) -> None:
        """Il ponte non deve rielaborare un messaggio gia' gestito qui."""
        ponte = getattr(self, "ponte", None)
        if ponte is None:
            return
        try:
            ponte.segna_gestito(testo)
        except Exception:  # noqa: BLE001
            LOGGER.debug("messaggio non marcato per il ponte", exc_info=True)

    def _e_interrupt(self, testo: str) -> bool:
        ponte = getattr(self, "ponte", None)
        if ponte is None:
            return False
        try:
            return bool(ponte.e_interrupt(testo))
        except Exception:  # noqa: BLE001
            return False

    def _inoltra(self, testo: str) -> dict[str, Any]:
        """Unica valutazione del messaggio di Emi (gate gia' fatto)."""
        # H24 Fase 2, passo 5 — FINESTRA DELL'ASSENZA. Va letta PRIMA di
        # segnala_attivita_chat(), che aggiorna l'orologio: altrimenti la
        # finestra partirebbe da questo messaggio e non da quello
        # precedente. Orologio di parete per SQLite + monotonic per la
        # soglia: due valori, due usi, nessuna confusione.
        self._finestra_assenza = (
            self._ultimo_messaggio_orologio, self._ultimo_messaggio)
        self.segnala_attivita_chat()

        # MARCATURA PRIMA DI TUTTO (FASE 4b): va fatta PRIMA di
        # plan_action, che richiede decine di secondi, cosi' il polling
        # di CicloPonte.tick() non puo' intercettare il messaggio durante
        # l'elaborazione — e va fatta ANCHE quando si cade sulla chat
        # normale (pianificatore assente o irraggiungibile).
        # Stesso oggetto ponte -> stesso dict di stato: nessuna corsa
        # con il thread del ponte (docs/VERIFICA.md sez.23).
        self._segna_ponte(testo)

        # Stato dell'episodio corrente: una conversazione non deve essere
        # assorbita automaticamente da un'attività già in corso.
        episodio_attivo = getattr(self.azioni, "episode", None) if self.azioni else None
        episodio_aperto = (
            isinstance(episodio_attivo, dict)
            and str(episodio_attivo.get("status") or "")
            not in ("COMPLETATO", "ANNULLATO")
        )

        # (0) ANNULLAMENTO: deterministico, solo con episodio aperto e
        # soltanto per comandi espliciti riconosciuti dal Ponte.
        if episodio_aperto and self._e_interrupt(testo):
            event = None
            if self.azioni is not None:
                try:
                    event = self.azioni.cancel("Richiesta di Emi dalla chat")
                except Exception:  # noqa: BLE001
                    LOGGER.exception("Annullamento fallito")
            frase = (event.display if event is not None and event.ok
                     else "Non sto facendo nulla da annullare.")
            if (event is not None and event.ok
                    and event.event_type == "EPISODE_CANCELLED"):
                # Anche un episodio interrotto lascia un resoconto fedele:
                # i passi completati restano distinti da quelli non eseguiti.
                self._salva_resoconto(getattr(self.azioni, "episode", None) or {})
            self._registra_turno(testo, frase)
            self._mostra_risposta(frase)
            return {"eseguito": True, "risposta": frase, "tipo": "annulla"}

        attesa = (episodio_attivo or {}).get("waiting") or {};

        # 0.8.0 — ATTIVITA' CONDIVISA: prima aggiorna il residuo
        # dall'episodio operativo corrente, poi lo passa a Gemma.
        if episodio_aperto and episodio_attivo.get("condivisa"):
            try:
                with self._mx_avanzamento:
                    self.azioni._salva_attivita_condivisa(episodio_attivo)
            except Exception:  # noqa: BLE001 — il contesto condiviso è facoltativo
                LOGGER.exception("Aggiornamento del residuo condiviso fallito")
        attivita = self._attivita_condivisa()
        # Un messaggio durante un'attività viene comunque interpretato
        # dal Pianificatore: se è conversazione, l'episodio prosegue; se
        # è una nuova richiesta operativa, la nuova decisione lo sostituisce.
        # Nessun messaggio viene classificato come comando solo perché
        # Isola sta già facendo qualcosa.

        pianificatore = getattr(self, "pianificatore", None)
        if pianificatore is None:
            return self._chat(testo)      # nessun pianificatore: chat

        # La posizione di Isola e lo stato di presenza sono dati distinti:
        # Gemma riceve la presenza verificata senza conoscere la stanza di
        # Emi quando le due posizioni sono diverse.
        from isola_posizioni import contesto_presenza
        presenza = None
        try:
            presenza = leggi_presenza(
                getattr(self.cognizione, "uploads_dir", None))
            pos = presenza.isola or ""
        except Exception:  # noqa: BLE001
            pos = ""
        contesto_posizioni = contesto_presenza(presenza)
        # FASE 7: contesto conversazionale al pianificatore. La richiesta
        # CORRENTE non e' ancora nello storico (viene registrata dopo, in
        # _registra_turno/_chat): nessuna duplicazione fra `message` e
        # `conversation`.
        # il contesto e' FACOLTATIVO: se non si puo' costruire (storia
        # non leggibile), il pianificatore lavora comunque sul messaggio
        # singolo invece di non essere nemmeno chiamato.
        try:
            contesto = "\n".join(
                ("Emi: " if m.get("role") == "user" else "Isola: ")
                + str(m.get("content") or "")
                for m in self.conversazione.storia())
        except Exception:  # noqa: BLE001
            contesto = ""
        if presenza is not None and getattr(presenza, "consentita", False):
            contesto += (
                "\nSTATO ATTUALE VERIFICATO: Emi e Isola sono nella stessa "
                f"stanza ({presenza.isola}). Una domanda come 'sei qui con me?' "
                "può essere risposta direttamente in conversazione: non "
                "pianificare un'azione per verificare una presenza già accertata."
            )
        # Il contesto dell'attività condivisa viaggia separato dalla
        # cronologia: non può essere tagliato dal limite dei 1500 caratteri.
        # La valutazione della conclusione è abilitata solo per Emi e
        # quando non c'è un episodio operativo ancora aperto.
        riga_condivisa = riga_attivita_condivisa(attivita)
        contesto_attivita = (
            riga_condivisa + istruzione_proseguimento(attivita)
            if riga_condivisa else ""
        )
        prenotato = False
        prenota = getattr(self, "prenota_pianificatore", None)
        rilascia = getattr(self, "rilascia_pianificatore", None)

        def _rilascia_planner() -> None:
            nonlocal prenotato
            if prenotato and rilascia is not None:
                try:
                    rilascia()
                finally:
                    prenotato = False

        if prenota is not None:
            try:
                prenotato = bool(prenota())
            except Exception:  # noqa: BLE001
                LOGGER.exception("Prenotazione Pianificatore fallita")
                prenotato = False
            if not prenotato:
                return self._chat(
                    testo,
                    contesto_decisione=(
                        "Stai già valutando un'altra attività e non puoi avviare "
                        "questa nuova richiesta adesso. Dillo a Emi con parole "
                        "tue, chiedendole di attendere un momento."
                    ),
                ) | {"tipo": "planner_occupato"}
        # Durante la decisione, congela temporaneamente un episodio
        # richiesto da Emi: il piano non deve partire da una posizione
        # di Isola che cambia mentre Gemma sta ancora elaborando.
        episodio_in_pausa = ""
        if (
            episodio_aperto
            and isinstance(episodio_attivo, dict)
            and str(episodio_attivo.get("requester") or "emi") == "emi"
            and str(episodio_attivo.get("status") or "") == "IN_CORSO"
        ):
            try:
                with self._mx_avanzamento:
                    corrente = getattr(self.azioni, "episode", None)
                    if (
                        isinstance(corrente, dict)
                        and corrente.get("id") == episodio_attivo.get("id")
                        and str(corrente.get("status") or "") == "IN_CORSO"
                    ):
                        self._sospeso = True
                        self._sospeso_da = time.monotonic()
                        episodio_in_pausa = str(corrente.get("id") or "")
            except Exception:  # noqa: BLE001
                LOGGER.exception("Pausa temporanea dell'episodio fallita")
        if episodio_in_pausa:
            # La posizione di partenza va letta dopo aver fermato il passo
            # corrente, non prima dell'acquisizione del lock.
            try:
                presenza = leggi_presenza(
                    getattr(self.cognizione, "uploads_dir", None))
                pos = presenza.isola or pos
                contesto_posizioni = contesto_presenza(presenza)
            except Exception:  # noqa: BLE001
                contesto_posizioni = contesto_presenza(None)
                LOGGER.debug("Posizione di Isola non rileggibile dopo la pausa", exc_info=True)
        try:
            outcome = pianificatore.plan_action(
                testo, posizione=pos, positions=contesto_posizioni,
                conversation=contesto,
                attivita_condivisa=contesto_attivita,
                valuta_conclusione_condivisa=bool(
                    attivita and not episodio_aperto
                ))
        except Exception:  # noqa: BLE001
            LOGGER.exception("Pianificatore sul messaggio di Emi fallito")
            outcome = None
        if outcome is None:
            _rilascia_planner()
            if episodio_in_pausa:
                self._libera_sospensione()
            return self._chat(testo)      # non raggiungibile: chat

        rifiuto = bool(outcome.get("rifiuto"))
        if (
            not rifiuto
            and attivita
            and not episodio_aperto
            and outcome.get("attivita_condivisa_conclusa") is True
        ):
            self._chiudi_attivita_condivisa(
                "conclusione valutata da Isola: " + str(testo)[:80]
            )
            attivita = {}

        if outcome.get("azione"):
            # La classificazione condivisa/non condivisa resta quella
            # decisa da Gemma con il residuo dell'attività nel contesto.
            # Il Controllore non corregge il giudizio con euristiche:
            # applica separatamente l'eventuale conclusione già valutata
            # da Gemma e il piano operativo che il motore accetta.
            # Il motore deve accettare l'episodio PRIMA che Isola dichiari
            # di aver iniziato. La decisione del pianificatore, da sola,
            # non prova che l'azione sia partita.
            if self.azioni is None:
                _rilascia_planner()
                self._salva_azione_non_avviata(testo, "motore azioni assente")
                return self._chat(
                    testo,
                    contesto_decisione=(
                        "Il motore delle azioni non è disponibile, quindi non "
                        "puoi avviare la richiesta. Spiega a Emi il limite con "
                        "parole tue, senza fingere di aver compiuto l'azione."
                    ),
                ) | {"tipo": "azione_non_avviata",
                     "motivo": "motore azioni assente"}

            # La posizione di Isola viene riletta DOPO Gemma: il
            # piano parte dal luogo in cui si trova davvero al momento
            # dell'avvio. Non viene pianificato un rientro automatico.
            try:
                presenza_corrente = leggi_presenza(
                    getattr(self.cognizione, "uploads_dir", None))
                pos = presenza_corrente.isola or pos
            except Exception:  # noqa: BLE001
                LOGGER.debug("Posizioni non rileggibili dopo il piano", exc_info=True)

            episodio_precedente = None
            episodio_sostituito = False
            try:
                # Sostituzione atomica rispetto al tick che avanza i passi.
                # La vecchia attività viene archiviata solo dopo la cancellazione.
                with self._mx_avanzamento:
                    episodio_precedente = getattr(self.azioni, "episode", None)
                    if (
                        isinstance(episodio_precedente, dict)
                        and str(episodio_precedente.get("status") or "")
                        not in ("COMPLETATO", "ANNULLATO")
                    ):
                        annullamento = self.azioni.cancel(
                            "Sostituita da una nuova richiesta operativa di Emi")
                        if not annullamento.ok:
                            event = annullamento
                        else:
                            episodio_sostituito = True
                            # L'episodio precedente è terminale: non deve
                            # lasciare latch o scadenze attivi anche se il
                            # nuovo avvio viene rifiutato.
                            self._sospeso = False
                            self._sospeso_da = 0.0
                            self._messaggio_arrivato = 0.0
                            self._azione_scadenza = 0.0
                            event = self.azioni.start_generated(
                                outcome, requester="emi", richiesta=testo)
                    else:
                        event = self.azioni.start_generated(
                            outcome, requester="emi", richiesta=testo)
                    if event.ok:
                        # L'episodio appena creato parte sempre da uno stato
                        # temporale pulito, anche se il precedente è terminato
                        # durante l'elaborazione di Gemma.
                        self._sospeso = False
                        self._sospeso_da = 0.0
                        self._messaggio_arrivato = 0.0
                        self._azione_scadenza = 0.0
                if episodio_sostituito and episodio_precedente:
                    self._salva_resoconto(episodio_precedente)
            finally:
                _rilascia_planner()
            if not event.ok and episodio_in_pausa:
                self._libera_sospensione()
            if event.ok:
                # 0.8.1 — UNA NUOVA AZIONE DI Emi NON CHIUDE (chiarimento).
                #   (1) condivisa=true  -> prosecuzione/ampliamento:
                #       resta aperta, nessun segnale;
                #   (2) condivisa=false -> CAMBIO DI ATTIVITA': si segna
                #       il passaggio conservando il residuo, e si dice a
                #       Emi in chat che l'attivita' condivisa e' ancora
                #       aperta;
                #   (3) conclusione -> solo decisione esplicita di Gemma,
                #       applicata prima di gestire l'eventuale nuova azione.
                nota_passaggio = ""
                if attivita and not outcome.get("condivisa"):
                    nuova = str(outcome.get("obiettivo") or "").strip()
                    if self._segna_passaggio_attivita(nuova):
                        attivita = self._attivita_condivisa()
                        nota_passaggio = (
                            " Nota: l'attività condivisa con Emi è ancora "
                            "APERTA — non è stata conclusa: questa nuova "
                            "attività non la chiude. Non dichiarare finita "
                            "né chiusa l'attività precedente."
                        )
            if not event.ok:
                # Nessuna frase del piano viene mostrata come azione
                # iniziata se il motore l'ha rifiutata.
                dettaglio = str(event.display or event.reason or "avvio non riuscito").strip()
                LOGGER.info("azione non avviata (%s): %s",
                            event.reason, dettaglio)
                self._salva_azione_non_avviata(testo, event.reason)
                return self._chat(
                    testo,
                    contesto_decisione=(
                        "Il motore non è riuscito ad avviare l'attività. "
                        "Dettaglio tecnico: " + dettaglio + ". "
                        "Spiega a Emi che non sei riuscita a iniziare, con parole "
                        "tue. Non dire o lasciare intendere che l'azione sia "
                        "stata eseguita."
                    ),
                ) | {"tipo": "azione_non_avviata", "motivo": event.reason}

            # Il Pianificatore ha deciso e il motore ha accettato l'azione,
            # ma non scrive battute. È Isola a rispondere in chat, sapendo
            # che l'episodio è stato realmente avviato.
            # Segna subito l'episodio prima della chiamata chat: il tick
            # può completare uno o più passi mentre Gemma formula la risposta.
            # Così nessun avanzamento produce una seconda battuta in chat.
            if event.episode_id:
                self._risposte().add(str(event.episode_id))
            esito_chat = self._chat(
                testo, episode_id=str(event.episode_id or ""),
                contesto_decisione=(
                    "Il motore delle azioni ha accettato e avviato l'attività. "
                    "Obiettivo: " + str(outcome.get("obiettivo") or "") + ". "
                    "L'attività è stata accettata e compare nel pannello AZIONI. "
                    "Rispondi a Emi con parole tue, senza dire che l'attività è "
                    "già terminata." + nota_passaggio
                ),
            )
            esito_chat.update({
                "tipo": "azione", "episode_id": event.episode_id,
            })
            return esito_chat

        _rilascia_planner()
        if episodio_in_pausa:
            self._libera_sospensione()
        if rifiuto:
            motivo = str(outcome.get("ragione") or "").strip()
            cb = getattr(self, "registra_rifiuto", None)
            if cb is not None:            # registro della decisione, non di una battuta
                try:
                    cb(testo, "non_accettata", motivo,
                       category=str(outcome.get("categoria") or "PRINCIPIO"),
                       rivalutabile=bool(outcome.get("rivalutabile", True)),
                       conditions=outcome.get("condizioni"))
                except Exception:  # noqa: BLE001
                    LOGGER.debug("rifiuto non registrato", exc_info=True)
            # La decisione resta vincolante, ma la spiegazione a Emi la
            # formula il motore conversazionale con la voce di Isola.
            return self._chat(
                testo,
                contesto_decisione=(
                    "Decisione operativa: la richiesta non viene accolta. "
                    "Motivazione: " + motivo + ". "
                    "Categoria: " + str(outcome.get("categoria") or "PRINCIPIO") + ". "
                    "La decisione è vincolante: non proporre di eseguire il gesto "
                    "rifiutato. Spiega a Emi la tua scelta in prima persona, "
                    "con naturalezza e senza linguaggio burocratico."
                ),
            ) | {"tipo": "rifiuto", "motivo": motivo}

        return self._chat(testo)          # nessuna azione: chat

    def invia_in_thread(self, testo: str) -> None:
        # FASE 1: gate PRIMA del thread — il percorso asincrono non deve
        # mai arrivare a conversazione.rispondi()
        # E' QUESTO il percorso della finestra Qt (_invia → qui): per
        # questo P4 va anche qui, non solo in invia() che non ha chiamanti.
        bloccato, blocco, stato = self.gate_presenza()
        if bloccato:
            self._prova_ricongiungimento(stato)      # P4
            self._mostra_risposta(blocco)
            return
        if self._thread_invio and self._thread_invio.is_alive():
            return
        self._thread_invio = threading.Thread(
            target=self._invia_sotto, args=(testo,), daemon=True
        )
        self._thread_invio.start()

    def _invia_sotto(self, testo: str) -> None:
        try:
            self._inoltra(testo)
        except Exception:  # noqa: BLE001
            LOGGER.exception("Invio del messaggio fallito")
            self._mostra_stato("Chat: errore durante l'invio")

    # ------------------------------------------------------------------
    def avvia(self) -> None:
        self._chiuso.clear()
        self.cognizione.segnala_riposo()
        # nuova sessione: il primo pensiero riparte dal corpo
        self._primo_pensiero = True
        self._ripresa_dopo_chat = False
        # FASE H24-1: la sessione riparte da adesso. Senza, il primo tick
        # dopo l'avvio chiederebbe gia' un'iniziativa autonoma.
        self._riposo_da = time.monotonic()
        self._ultima_iniziativa = 0.0
        pausa = self._rand.randint(self._pausa[0], self._pausa[1])
        self._prossimo_pensiero = time.monotonic() + pausa / 1000.0
        self._mostra_stato("A riposo — in ascolto dei pensieri")

    def chiudi(self) -> None:
        self._chiuso.set()
        for thread in (self._thread, self._thread_invio):
            if thread and thread.is_alive():
                thread.join(timeout=3.0)

    def stato(self) -> dict[str, Any]:
        return {
            "chat_attiva": self.chat_attiva,
            "pensiero_in_corso": self.pensiero_in_corso,
            "pensieri_abilitati": self._pensieri_abilitati.is_set(),
            "in_coda": self._coda_pensieri.qsize(),
            "attesa_riposo_s": round(self._attesa_riposo, 1),
            "pausa_pensiero_ms": list(self._pausa),
            "prossimo_pensiero_tra_s": round(
                max(0.0, self._prossimo_pensiero - time.monotonic()), 1
            ),
            "proiezione_attiva": self.conversazione.proiezione_attiva,
        }
