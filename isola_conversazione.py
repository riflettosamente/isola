"""
isola_conversazione.py — Motore conversazionale di Isola CustomTkinter
version: 0.5.94

0.5.94 — CARICAMENTO ROBUSTO DEI PROMPT E MESSAGGI SYSTEM
  Gestisce BOM/UTF-16, scansione non leggibile e prefissi selettivi;
  evita prompt vuoti e accorpa le istruzioni del turno nel system iniziale.

0.5.93 — CONTINUITÀ E IDENTITÀ DELLE RICERCHE WEB
  La chat ordinaria consulta l'indice prima di avviare o riprendere;
  titolo breve e motivazione restano informazioni distinte.

0.5.92 — INVIO CONTESTUALE DEI PROMPT
  Conserva i testi in cache per file e invia soltanto i moduli pertinenti
  alla chat o al pensiero, mantenendo sempre i prompt fondativi.

0.5.91 — CONSAPEVOLEZZA DELLA POSIZIONE E DELL'ATTIVITÀ PRECEDENTE
  Prima della risposta il prompt chiarisce come leggere posizione, attività
  corrente, sospensione e ultimo obiettivo concluso o interrotto.

0.5.90 — STATO TEMPORALE DELL'AZIONE NELLA SCELTA AVATAR
  La selezione riceve lo snapshot corporeo verificato e distingue intenzione,
  preparazione, azione in corso e conclusione, attribuendo l'azione al soggetto.

0.5.89 — TAG DEL RITRATTO DALL'INTERPRETAZIONE DELLA CHAT
  La tool call del ritratto trasporta anche i cinque parametri interpretati
  da Gemma4; non vengono ricavati dal nome del file selezionato.

0.5.88 — CACHE DELL'INVENTARIO STRUTTURATO DEI RITRATTI
  Riutilizza la descrizione dei parametri per inventari identici, senza
  cambiare la scelta di Gemma4 né la nota sul ritratto precedente.

0.5.87 — CONFRONTO STRUTTURATO DEI PARAMETRI DEL RITRATTO
  Presenta a Gemma4 ogni file con occhi, bocca, mano, oggetto e azione
  separati; la scelta viene validata contro l'inventario reale.

0.5.86 — SCELTA SEMANTICA DIRETTA DEL RITRATTO
  Gemma4 sceglie un nome file esatto dall'inventario dei volti.

0.5.85 — RECUPERO DETERMINISTICO DELLO STORICO WEB
  Riconosce richieste di elenco e richiami temporali senza confonderli
  con normali ricordi di ricerche online, e forza lo strumento storico.

0.5.84 — RICERCA TEMATICA MEMORYVISION DETERMINISTICA
  Se Emi chiede cosa compare nelle immagini, la chat forza la consultazione
  per tema e non confonde la domanda con il conteggio dell'inventario.
  Le richieste numeriche restano distinte e basate sul risultato verificato.

0.5.83 — CONSULTAZIONE FEDELE DELLE RICERCHE CONCLUSE
  L'elenco completo delle ricerche concluse usa uno strumento dedicato e
  non viene mescolato con frammenti della memoria autobiografica.

0.5.82 — COMPILAZIONE METADATI DEI PREFERITI IN RICERCA WEB AFK
  Consente a Isola di chiedere metadati basati sulla lettura reale della pagina,
  senza salvare automaticamente il sito.

0.5.81 — CONSULTAZIONE DEI SITI WEB PREFERITI
  Rende disponibili i preferiti anche alla Ricerca Web AFK, lasciando a Isola
  la scelta di consultarli e salvarli esplicitamente.

0.5.80 — CONSULTAZIONE VERIFICABILE DELLE RICERCHE WEB\n  La chat ordinaria consulta l’archivio storico read-only prima di riferire\n  ricerche, fonti e risultati passati, senza riaprire sessioni.\n\n0.5.79 — CONTEGGIO MEMORYVISION E CORREZIONI VERIFICABILI
  Le domande sul totale delle immagini forzano l'inventario e restituiscono
  il conteggio direttamente dal risultato dello strumento, senza riformulazione
  numerica del modello. Le correzioni fattuali non diventano prove automatiche:
  Isola distingue affermazioni, fonti e verifiche disponibili.

0.5.78 — RISULTATI WEB NON-DIZIONARIO
  Il promemoria del budget viene aggiunto soltanto ai risultati JSON oggetto;
  liste e altri tipi JSON restano invariati e non interrompono la ricerca AFK.

0.5.74 — CONTESTO CHAT SENZA DUPLICATI E PROMPT PIÙ LEGGERO
  Esclude dall'autobiografia le battute già presenti nella finestra chat;
  invia solo campi OpenAI standard, neutralizza la penalità implicita
  di ripetizione e non conserva bozze testuali prima delle tool call.

0.5.73 — VALUTAZIONE ESPLICITA DELLE PAGINE WEB
  La ricerca autonoma registra il motivo della visita e la valutazione
  successiva della pagina, includendo soltanto informazioni selezionate da Isola.

0.5.72 — RICONGIUNGIMENTO CON SILENZIO FACOLTATIVO
  Il turno dedicato lascia a Isola la scelta di intervenire o meno.
  Il marcatore di silenzio viene riconosciuto come esito valido e non
  viene mostrato in chat; il turno non trasmette token intermedi.

0.5.71 — RICERCA WEB AFK NEL CICLO STRUMENTI CONDIVISO
  I turni AFK Web restano fuori dalla cronologia e dalla persistenza chat,
  espongono soltanto i sette strumenti di ricerca e procedono con una
  singola operazione per risposta del modello, lasciando a Isola la valutazione.

0.5.70 — MEMORIA AUTOBIOGRAFICA RECENTE PER LE INIZIATIVE AFK
  La selezione privilegia gli eventi più recenti; il contesto AFK può
  riceverli in ordine dal più nuovo al più vecchio senza cambiare la chat.

0.5.69 — BLOCCO DEI TURNI REPORT AFK
  La conversazione distingue la scelta di agire dalla narrazione e passa
  prima dal Controllore quando Isola decide un gesto fisico concreto.

0.5.67 — INVENTARIO MEMORYVISION SU RICHIESTA E ALL'AVVIO
  Riceve il riepilogo del controllo iniziale nel primo turno e forza lo
  strumento di inventario quando Emi chiede esplicitamente se ci sono
  nuove immagini, senza affidarsi alla scelta spontanea di Gemma.

0.5.66 — RITRATTO DEDICATO AI RESOCONTI AFK
  I turni report_afk possono chiamare seleziona_ritratto nella stessa
  generazione. In questi turni viene esposto esclusivamente questo
  metadato terminale; gli altri strumenti restano disabilitati.

0.5.65 — ISTRUZIONE DEL RITRATTO ALLINEATA AL PROBE LM STUDIO
  Riduce l'istruzione specifica del ritratto a una richiesta breve,
  coerente con il probe che ha prodotto testo e tool call nella stessa
  generazione. Non modifica elenco strumenti, payload o ciclo tool.

0.5.62 — ISTRUZIONE DEL RITRATTO DOPO L'ASSEMBLAGGIO COMPLETO
  Sposta l'istruzione avatar fuori da system_prompt() e la aggiunge
  soltanto dopo memoria, posizione e contesti operativi, come ultima
  istruzione del system prompt effettivamente inviato a Gemma.

0.5.61 — CONTEGGIO TOKEN E MOTIVO DI FINE STREAM
  Richiede a LM Studio il riepilogo usage nello stream OpenAI-compatible,
  così il gestore può registrare i token effettivi e finish_reason.

0.5.60 — PAROLE-CHIAVE VISIVE COMPATTE PER IL MATCHING LOCALE
  Gemma completa prima il testo del blob, poi emette 3-6 parole-chiave
  visive concrete e sintetiche. Il runtime risolve localmente il ritratto
  senza inventario nel prompt.

0.5.55 — SCELTA DIRETTA TRA LE IMMAGINI DISPONIBILI
  A ogni turno il prompt riceve l'inventario aggiornato dei file immagine
  locali. Gemma sceglie semanticamente il file più coerente con la risposta,
  privilegiando gesti e azioni concrete oltre a espressioni ed emozioni.


0.5.53 — SCELTA SEMANTICA DEL RITRATTO
  Gemma emette un'etichetta espressiva, senza ricevere nomi di file;
  il runtime risolve localmente l'immagine corrispondente. La pulizia
  elimina tutte le occorrenze del marcatore prima della memoria.


0.5.52 — CONSERVAZIONE DELLA PROVENIENZA NELL'HANDOFF
  Il Controllore riceve anche origine e intenzione dichiarate nella tool call,
  così distingue una scelta fisica di Isola da una richiesta di Emi.

0.5.51 — ISTRUZIONE DEL RITRATTO IN FONDO AL PROMPT
  La scelta dei ritratti viene aggiunta dopo tutti gli altri contesti,
  così il formato del marcatore resta l'ultima istruzione di sistema.

0.5.50 — ELENCO APERTO DEI RITRATTI PER NOME FILE
  Gemma riceve tutti i .jpg locali; il nome del file ne esprime il
  significato. Nessuna descrizione esterna o seconda chiamata LLM.
  La scelta viene emessa come marcatore iniziale, rimosso prima della memoria.

0.5.49 — SCELTA DEL RITRATTO NELLA STESSA RISPOSTA
  Gemma riceve l'elenco delle immagini locali e le relative descrizioni
  opzionali, emettendo un marcatore iniziale rimosso prima della memoria.

0.5.48 — TIMESTAMP NELLE BATTUTE RECENTI
  storia() conserva il timestamp SQLite delle battute, così i contesti AFK
  possono distinguere lo stato persistente dagli eventi successivi.

0.5.47 — CHIUSURA CORPOREA PRIMA DELL'HANDOFF
  Se nello stesso turno arriva anche una richiesta operativa, esegue
  prima l'eventuale conclusione esplicita dello stato corporeo.

0.5.46 — AUDIT DISTINTO PER L'HANDOFF OPERATIVO
  Il registro distingue la consegna al Controllore dall'esecuzione di un handler.


0.5.45 — PORTA OPERATIVA DALLA CONVERSAZIONE
  La chat ordinaria genera per prima la risposta; una tool call dedicata
  consegna al Controllore soltanto le richieste operative potenziali.
  Il secondo passaggio riusa il messaggio già salvato e il contesto autobiografico.


0.5.44 — CACHE PROMPT INCOMPLETI ESCLUSI
  Un errore I/O durante la lettura di un singolo .txt non viene
  memorizzato come prompt completo nella cache condivisa.

0.5.43 — CACHE CONDIVISA DEI PROMPT IN RAM
  Chat e Motore Cognitivo condividono i testi caricati; aggiunte,
  rimozioni e modifiche dei .txt invalidano la cache automaticamente.

0.5.42 — MARGINE DEL CONTESTO DEI REPORT AFK
  Il contesto dedicato ai report AFK passa da 6000 a 9000 caratteri,
  con margine per i campi completi senza modificare gli altri turni.

0.5.41 — CONTESTO COMPLETO DEI REPORT AFK
  Per origine=report_afk il contesto operativo non viene più tagliato
  al limite generico di 1600 caratteri; usa un tetto dedicato più ampio,
  mantenendo invariato il limite per gli altri turni.

0.5.40 — RETENTION DEGLI ARCHIVI AUDIT TOOL
  Mantiene al massimo cinque file ruotati, oltre al file attivo da 5 MiB.

0.5.39 — ISTRUZIONI STANDALONE DISTINTE PER ORIGINE
  Il compito di resoconto e il relativo vincolo sugli eventi autonomi
  vengono applicati soltanto a origine=report_afk. Gli altri turni
  solo_isola=True ricevono un'istruzione neutra, adatta a ricongiungimenti
  e passaggi di azioni richieste da Emi.

0.5.38 — TURNI AUTONOMI ISOLATI DALLA CRONOLOGIA
  solo_isola=True usa un turno user finale dedicato, senza cronologia
  chat e senza strumenti; l'origine del report resta configurabile.

0.5.36 — TIMEOUT DEGLI STRUMENTI ASINCRONI
  Gli awaitable vengono eseguiti in un thread dedicato con limite di 60
  secondi, anche quando il chiamante non ha un event loop attivo. Un timeout
  interrompe l'attesa e restituisce un errore al ciclo tool.

0.5.35 — ROTAZIONE NON DISTRUTTIVA DELL'AUDIT TOOL
  Il file attivo isola_tool_audit.jsonl viene ruotato oltre 5 MiB in un
  archivio datato, senza cancellare gli archivi precedenti.

0.5.34 — PULIZIA DEL PERCORSO MEMORIA E TOOL VISIVI
  Centralizzate le costanti riutilizzate, esclusi i numeri dalle parole chiave
  tematiche, riutilizzata la risoluzione immagine già calcolata e semplificati
  conteggio dei diari e timestamp.

0.5.31 — BLOCCO TOOL MEMORIA CON DATA NON VALIDA
  Quando la data richiesta non esiste, rimuove dal payload tutti gli strumenti
  di recupero mnemonico, impedendo a Gemma di aggirare il blocco preliminare.

0.5.30 — PROTEZIONE DATE MNEMONICHE NON VALIDE
  Una data esplicita impossibile interrompe il recupero mnemonico e induce
  Isola a chiedere una correzione, senza ricerche prive del filtro temporale.

0.5.29 — INIZIALIZZAZIONE RICERCA MEMORIA
  Inizializza parole_ricerca prima di verificare se serve list_memories,
  evitando UnboundLocalError nelle richieste mnemoniche senza termini.

0.5.28 — ERROR HANDLING E SEPARAZIONE DEL TURNO
  Il contenuto del file corporeo non viene più scritto nei log; la gestione
  degli awaitable evita asyncio.run dentro un event loop attivo. Estratti
  helper per validazione JSON dei tool e riconoscimento degli errori visivi.
  Il reset dello stream non viene invocato per tool call sintetiche e gli
  errori visivi hanno un finish_reason esplicito.

0.5.27 — ORDINE DEL PROMPT E CACHE MEMORYVISION
  Le regole autobiografiche stabili precedono i dati variabili; le istruzioni
  del recupero vengono collocate subito dopo il system principale e prima
  della cronologia. L'elenco MemoryVision viene costruito una volta per turno
  e riutilizzato; il conteggio dei nomi base evita scansioni quadratiche.

0.5.26 — BUDGET COMPLESSIVO DEL RECUPERO MEMORIA
  I risultati delle ricerche preliminari condividono un tetto di caratteri;
  le risposte vengono limitate prima di entrare nel contesto di Gemma e le
  ricerche successive si fermano quando il budget è esaurito. L’elenco dei
  diari viene richiesto soltanto quando non ci sono parole chiave.

0.5.25 — CORREZIONI MIRATE AL RECUPERO AUTOBIOGRAFICO
  Le date esplicite vengono normalizzate e validate prima delle ricerche;
  la selezione del contesto usa gli indici dei record per evitare duplicati.
  Rimossi calcoli e variabili inutilizzati nel percorso di recupero.

0.5.24 — RICERCA AUTOBIOGRAFICA ROBUSTA
  Le parole chiave vengono cercate separatamente in isola.db e nei diari;
  il fallback WebUI parte quando le fonti correnti non danno riscontri o
  quando viene indicato un anno passato. Il trigger riconosce più formule
  naturali e le istruzioni precedono i risultati degli strumenti.

0.5.23 — CONSULTAZIONE AUTOBIOGRAFICA DETERMINISTICA
  Le richieste esplicite di ricordi attivano prima gli strumenti pertinenti:
  isola.db, elenco e ricerca dei diari, lettura integrale dei documenti trovati
  e archivio WebUI quando viene richiesto il periodo precedente alla migrazione.
  Le chiamate passano dall'esecutore comune, con audit e segnalazioni UI.
  Gemma formula la risposta soltanto dopo aver ricevuto i risultati.

0.5.22 — MEMORIA AUTOBIOGRAFICA AFFIDABILE\n  La selezione riserva spazio alle conversazioni reali e separa gli\n  eventi interni; assenza ed errore di lettura sono dichiarati. Il prompt\n  richiede gli strumenti di memoria prima di negare un ricordo e vieta\n  dettagli inventati; il log registra solo metadati.\n\n0.5.21 — STREAMING DELLA RISPOSTA CON STRUMENTI
  Il turno chat usa lo stream anche quando gli strumenti sono disponibili.
  I token arrivano alla UI progressivamente; se Gemma sceglie uno strumento,
  l'eventuale testo provvisorio viene azzerato prima del ciclo successivo.

0.5.20 — LETTURA RAPIDA DELLA CRONOLOGIA
  storia() chiede a SQLite soltanto le ultime battute reali, escludendo
  azioni e decisioni AFK prima del LIMIT. Non carica più l'intero archivio
  a ogni messaggio; l'ordine resta cronologico.

0.5.19 — MEMORIA AUTOBIOGRAFICA RECENTE
  Prima di salvare il nuovo messaggio, la chat recupera da isola.db
  i record di ieri e oggi. Conversazioni, resoconti di attività e
  decisioni AFK restano distinti; il contesto è temporaneo e limitato
  a 2.000 caratteri. Nessuna modifica o duplicazione dell’archivio.

0.5.18 — CONTESTO DI PRESENZA NEL TURNO DI CHAT
  Il prompt usa il parser condiviso di isola_posizioni sullo snapshot
  corporeo già letto: comunica sempre presenza nella stessa stanza,
  stanza diversa o posizione non verificabile, senza rivelare la stanza
  di Emi quando è altrove.

0.5.17 — STATO CORPOREO ESTESO
  Il contesto corporeo riconosce le nuove attività individuali, i contatti
  in entrambe le direzioni, gli scambi reciproci e le attività condivise.
  Le istruzioni allo strumento distinguono i quattro casi e mantengono
  la compatibilità con il formato precedente.

0.5.16 — ERRORI DI RICERCA E ARCHIVIAZIONE MEMORYVISION
  search_and_save_image è classificato come strumento visivo; gli errori
  strutturati arrivano al ciclo conversazionale senza diventare narrazione
  e vengono registrati nell'audit con esito ERROR.

0.5.15 — VERIFICA VISIVA CONTINUA
  La domanda originale accompagna l'analisi automatica; i follow-up
  visivi espliciti riaprono l'ultima immagine MemoryVision osservata.
  Il riferimento si aggiorna solo dopo un'analisi riuscita e una
  seconda richiesta identica nello stesso turno riusa il risultato.

0.5.14 — RICONOSCIMENTO DETERMINISTICO IMMAGINI MEMORYVISION
  Se il testo di Emi contiene il nome univoco di un'immagine realmente
  presente in memoryvision, identify_image viene eseguito prima della
  prima risposta di Gemma. Il risultato rientra nel normale ciclo tool.

0.5.13 — RISULTATI VISIVI PARZIALI E FONTI DISTINTE
  Un errore visivo non interrompe le altre tool call della stessa tornata.
  I risultati utili vengono conservati e accompagnati da istruzioni che
  distinguono pixel osservati, note storiche e fonti web.

0.5.12 — ERRORI DEGLI STRUMENTI VISIVI
  Gli errori visivi sono distinti dai ritorni regolari nell'audit e
  interrompono il ciclo prima che Gemma possa inventare un'osservazione.
  Gli strumenti non visivi mantengono il comportamento precedente.


0.5.11 — CONTESTO DELLE INTERAZIONI FISICHE
  system_prompt() include l'interazione corporea attualmente registrata,
  distinguendola dalle azioni fisiche autonome di Isola. Le istruzioni
  invitano Gemma a registrare soltanto contatti espliciti nel presente.

0.5.10 — NOTIFICA DEGLI STRUMENTI AL COORDINATORE
  rispondi() accetta un callback facoltativo invocato appena Gemma
  richiede uno strumento, prima della sua esecuzione. Il Controllore
  può così coordinare le risposte degli episodi con gli strumenti
  digitali senza interferire con il normale tool-calling.

0.5.1 — SEPARAZIONE: archivio azioni FUORI dalla cronologia (16-12-2026)
  storia() esclude origine="azione" PRIMA di applicare max_storia.
  Le battute di Emi e Isola si recuperano come prima.
  INVARIAIT: isola.db intatto (nessuna migrazione, nessuna cancellazione),
  registro_azioni() e il suo contesto nel system prompt,
  contesto_assenza (passo 5), TAB Azioni, motore azioni, sospensione/
  ripresa H24, Pensieri, passo 6.
  Nota: revoca la scelta R-D1 ("niente filtri su origine=azione") che
  avevo proposto e voi avevate approvato al passo 5.

0.5.0 — CONTESTO DELL'ASSENZA (H24 Fase 2, passo 5)
  - rispondi() e system_prompt() accettano il parametro facoltativo
    contesto_assenza, un BLOCCO DI CONTESTO costruito dal Controllore.
    Default "": senza contesto il turno e' IDENTICO a prima.
  - Il blocco entra nel system prompt accanto al registro delle azioni e
    dice al modello che e' informazione interna, che puoi raccontarne
    qualcosa SE e quando vuoi, e che non deve citare ID, stati tecnici,
    numeri di passo, log o rapporti ne' inventare.
  - NON si tocca storia() e NON si filtra origine="azione" dalla
    cronologia generale (decisione R-D1): il contesto e' un invio
    aggiuntivo, non una cronologia parallela.

0.4.9 — REGISTRO AZIONI: CONTESTO, NON CHAT (docs/VERIFICA.md)
  Aggiunta una regola esplicita nel blocco del registro: e' contesto
  operativo interno, non e' un messaggio di Isola e non va mai
  riprodotto o citato in chat. Il registro continua a servire alla
  regola anti-illusionismo (nessuna azione dichiarata senza episodio
  COMPLETATO). Prompt esterni in prompts/ NON toccati.

Gestisce il turno di chat: prompt DNA + storia da SQLite + chiamata a
Gemma + salvataggio del turno in SQLite.

DIPENDENZE (architettura v1.6.0, fase 0 del grafo):
    isola_llm.py      TUTTE le richieste a Gemma. Nessuna chiamata
                      diretta a LM Studio da qui.
    isola_memoria.py  fonte autorevole della cronologia (SQLite).

CARICAMENTO DEI PROMPT — soluzione B (decisione O1):
    loader INDIPENDENTE, senza filtri di prefisso ne' di nome.
    Carica TUTTI i file .txt di prompts/ (oggi 6, domani N).
    Non applica filtri per prefisso: carica tutti i file .txt
    presenti in prompts/ tramite il loader indipendente.
    I prompt originali di systemprompt/ NON vengono letti, copiati
    ne' modificati: prompts/ e' gia' stato preparato a mano.

PROIEZIONE DELLA CRONOLOGIA — DISATTIVATA DI DEFAULT (O3):
    isola_conversazione.txt e' ancora scritto da OWUI Function.
    Questo modulo NON lo tocca finche' la proiezione non viene
    attivata esplicitamente con attiva_proiezione(), da chiamare
    SOLO dopo una migrazione controllata.
    Nessuna scrittura automatica del .txt.

PERCORSI
    prompts   F:\\OPEN WebUI\\data\\uploads\\prompts
    database  F:\\OPEN WebUI\\data\\uploads\\memoria\\isola.db

FASE 3 del progetto Isola CustomTkinter.
Vedere ANALISI_riutilizzo_cervello.txt v1.6.0, sez. 14 (fase 3).
"""

from __future__ import annotations

import asyncio
import json
import logging
import re
import threading
from functools import lru_cache
import time
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Callable, Optional

from isola_llm import IsolaLLM, PRIORITA_CHAT, PRIORITA_PENSIERO
from isola_memoria import DEFAULT_UPLOADS, Memoria

# Massimo numero di chiamate a strumenti dentro un singolo turno.
# Serve a impedire un loop infinito se il modello continua a chiamare
# strumenti invece di rispondere.
MAX_GIRI_STRUMENTI = 4
TOOL_RICHIEDI_AZIONE = "richiedi_azione"
TOOL_SELEZIONA_RITRATTO = "seleziona_ritratto"
_MARCATORE_SILENZIO_RICONGIUNGIMENTO = "[[ISOLA_SILENZIO]]"
_STRUMENTI_RICERCA_WEB_AFK = frozenset({
    "stato_ricerca_web", "elenca_ricerche_web", "riprendi_ricerca_web",
    "aggiorna_pensieri_ricerca_web", "inizia_ricerca_web", "cerca_in_ricerca_web",
    "leggi_pagina_in_ricerca_web", "valuta_pagina_ricerca_web",
    "osserva_immagine_in_ricerca_web",
    "elenca_siti_preferiti_web", "aggiungi_sito_preferito_web",
    "compila_metadati_sito_preferito_web",
    "concludi_ricerca_web",
})

LOGGER = logging.getLogger("isola.conversazione")

@lru_cache(maxsize=8)
def _inventario_ritratti_strutturato(nomi: tuple[str, ...]) -> str:
    """Prepara una sola volta i dettagli dei parametri per ogni inventario."""
    campi = ("occhi", "bocca", "mano", "oggetto", "azione", "capelli")
    righe = []
    for nome in nomi:
        valori = {}
        for segmento in Path(nome).stem.split("_"):
            chiave, separatore, valore = segmento.partition("-")
            if separatore and chiave.casefold() in campi:
                valori[chiave.casefold()] = valore.replace("-", " ").strip()
        dettagli = "; ".join(
            f"{campo}={valori.get(campo, 'non specificato')}"
            for campo in campi
        )
        righe.append(f"- {nome} | {dettagli}")
    return "\n".join(righe)


# --- AUDIT DEGLI STRUMENTI (isola_tool_audit.jsonl) ---
# L'audit descrive la forma degli argomenti, non ne conserva i testi:
# query, URL, percorsi e testo libero possono contenere dati personali
# o credenziali anche quando il nome del parametro sembra innocuo.
_AUDIT_SENSIBILI = ("key", "token", "password", "secret", "authorization",
                    "base64", "content", "prompt", "system")
_AUDIT_FILE = "isola_tool_audit.jsonl"
_AUDIT_MAX_BYTES = 5 * 1024 * 1024
_AUDIT_MAX_ARCHIVES = 5
_TIMEOUT_STRUMENTO_ASYNC_S = 60
_AUDIT_LOCK = threading.Lock()

_STRUMENTI_VISIVI = frozenset({
    "identify_image", "check_visual_memories", "visual_search",
    "identify_reverse_image", "search_and_save_image",
})
_PREFISSI_ERRORE_VISIVO = (
    "Errore durante l'analisi visiva:",
    "Analisi visiva non riuscita:",
    "Non sono riuscita ad analizzare l'immagine",
    "Non sono riuscita a scaricare l'immagine",
    "Impossibile scaricare l'immagine",
    "Immagine '",
    "Specifica il nome di un'immagine",
    "Nessuna immagine candidata",
    "Nessuna immagine trovata",
    "Motore di ricerca non disponibile",
    "Errore nella ricerca immagini:",
    "La ricerca è vuota:",
    "Modalità non riconosciuta.",
)
_STOPWORDS_RICERCA_MEMORIA = frozenset({
    "gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno",
    "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre",
    "ti", "te", "non", "ricordi", "ricordo", "ricordami",
    "ricordarmi", "ricordare", "memoria", "memorie", "nei",
    "nostri", "nostre", "diari", "diario", "una", "uno", "un",
    "il", "lo", "la", "le", "gli", "dei", "delle", "del",
    "della", "di", "in", "cui", "che", "abbiamo", "avete",
    "parlato", "parlavamo", "detto", "cosa", "quando", "dove",
    "cerca", "cercare", "cercami", "trova", "trovami", "leggi",
    "documento", "completo", "dimmi", "avevamo", "deciso",
    "conversazione", "conversazioni", "passata", "passate",
    "prima", "poi", "per", "favore", "mi", "puoi", "ieri",
    "settimana", "scorsa", "altra", "volta", "ultima", "mente",
    "fatto", "viene", "l", "altro", "giorni", "giorno", "fa",
    "insieme", "noi", "nostro", "nostra",
})


def _argomenti_sicuri(argomenti: Any) -> dict:
    """Metadati degli argomenti: nessun valore testuale viene registrato."""
    if not isinstance(argomenti, dict):
        return {}
    fuori: dict[str, Any] = {}
    for chiave, valore in argomenti.items():
        nome = str(chiave)
        if any(t in nome.casefold() for t in _AUDIT_SENSIBILI):
            fuori[nome] = "<omesso>"
        elif isinstance(valore, bool) or valore is None:
            fuori[nome] = valore
        elif isinstance(valore, (int, float)):
            fuori[nome] = valore
        elif isinstance(valore, str):
            fuori[nome] = f"<testo omesso; {len(valore)} caratteri>"
        elif isinstance(valore, (list, tuple)):
            fuori[nome] = f"[{len(valore)} elementi]"
        elif isinstance(valore, dict):
            fuori[nome] = f"{{oggetto; {len(valore)} campi}}"
        else:
            fuori[nome] = f"<{type(valore).__name__}>"
    return fuori

# ------------------------------------------------------------------
# Prompts
# ------------------------------------------------------------------
DEFAULT_PROMPTS_DIR = DEFAULT_UPLOADS / "prompts"

# Stesso separatore del filter di OWUI (separator_template vuoto):
# il system prompt risulta identico a quello che OWUI iniettava.
SEPARATORE_PROMPT = "\n\n---\n\n"

# ------------------------------------------------------------------
# Parametri di campionamento. Specchio di
# 01_owui_prompt_identita_e_voce.txt ("Parametri di Calcolo"):
#   Temperature 0.80 (equilibrio) / 0.1 (precisione assoluta)
#   Top-K 40 · Top-P 0.92 · Min-P 0.08
# Qui si usa 0.80: e' il valore di chat, non quello dell'interprete.
# ------------------------------------------------------------------
TEMPERATURA_CHAT = 0.80
TOP_K = 40
TOP_P = 0.92
MIN_P = 0.08
MAX_TOKENS = 1024

# Quante battute precedenti tornano al modello.
DEFAULT_STORIA = 20
MAX_CARATTERI_AUTOBIOGRAFIA = 2000
# Tetto complessivo dei risultati delle ricerche mnemoniche preliminari.
# Include frammenti, diari letti e fallback WebUI, prima dell’invio a Gemma.
MAX_CARATTERI_RICERCA_MEMORIA = 12000
# Quota massima per singolo risultato: impedisce a una chiamata ampia
# di consumare da sola tutto il budget condiviso tra le fonti.
MAX_CARATTERI_PER_RICERCA_MEMORIA = 3000


def _ruolo_per_llm(ruolo: str) -> str:
    """Memoria -> ruolo OpenAI-compatible."""
    if ruolo == "emi":
        return "user"
    if ruolo == "isola":
        return "assistant"
    if ruolo == "system":
        return "system"
    return "user"


def _aggiungi_istruzione_system(messaggi: list[dict], contenuto: str) -> None:
    """Accoda un'istruzione al system iniziale, senza ruoli system intermedi."""
    if not isinstance(messaggi, list):
        return
    for messaggio in messaggi:
        if isinstance(messaggio, dict) and messaggio.get("role") == "system":
            precedente = str(messaggio.get("content") or "").strip()
            aggiunta = str(contenuto or "").strip()
            if aggiunta and aggiunta not in precedente:
                messaggio["content"] = precedente + "\n\n" + aggiunta
            return
    messaggi.insert(0, {"role": "system", "content": str(contenuto or "")})


_PROMPT_CACHE_LOCK = threading.RLock()
_PROMPT_CACHE: dict[str, tuple[tuple, dict]] = {}


def _firma_prompt(cartella: Path) -> Optional[tuple]:
    """Firma leggera: rileva .txt aggiunti, rimossi o modificati."""
    try:
        if not cartella.is_dir():
            return None
        files = sorted(
            (p for p in cartella.iterdir()
             if p.is_file() and p.suffix.lower() == ".txt"),
            key=lambda p: p.name.lower(),
        )
        return tuple(
            (p.name, p.stat().st_mtime_ns, p.stat().st_size)
            for p in files
        )
    except OSError:
        return None


def _leggi_testo_prompt(percorso: Path) -> str:
    """Legge UTF-8, UTF-8 BOM e UTF-16 BOM; cp1252 resta fallback legacy."""
    dati = percorso.read_bytes()
    if dati.startswith((b"\xff\xfe", b"\xfe\xff")):
        return dati.decode("utf-16").strip()
    try:
        return dati.decode("utf-8-sig").strip()
    except UnicodeDecodeError:
        return dati.decode("cp1252", errors="replace").strip()


def carica_prompt_da(cartella: Path | str, forza: bool = False) -> dict:
    """Restituisce i .txt dalla cache RAM condivisa o li ricarica se cambiati.

    La cache conserva i singoli file: i chiamanti possono comporre un prompt
    contestuale senza rileggere il disco e senza inviare tutti i moduli.
    """
    cartella = Path(cartella)
    chiave = str(cartella.resolve())
    firma = _firma_prompt(cartella)
    with _PROMPT_CACHE_LOCK:
        cached = _PROMPT_CACHE.get(chiave)
        if not forza and firma is not None and cached is not None and cached[0] == firma:
            dato = cached[1]
            blocchi = dict(dato.get("blocchi") or {})
            return {
                "testo": dato["testo"],
                "file": list(dato["file"]),
                "errore": dato["errore"],
                "blocchi": blocchi,
            }

        esito: dict[str, Any] = {
            "testo": "", "file": [], "errore": "", "blocchi": {}
        }
        if firma is None:
            esito["errore"] = f"cartella assente o non leggibile: {cartella}"
            return esito

        try:
            file = sorted(
                (p for p in cartella.iterdir()
                 if p.is_file() and p.suffix.lower() == ".txt"),
                key=lambda p: p.name.lower(),
            )
        except OSError as errore:
            esito["errore"] = f"impossibile elencare i prompt in {cartella}: {errore}"
            LOGGER.warning("%s", esito["errore"])
            return esito
        if not file:
            esito["errore"] = f"nessun file .txt in {cartella}"
            return esito

        blocchi: dict[str, str] = {}
        lettura_parziale = False
        for percorso in file:
            try:
                testo = _leggi_testo_prompt(percorso)
            except (OSError, UnicodeError) as errore:
                lettura_parziale = True
                LOGGER.warning("Prompt illeggibile %s: %s", percorso.name, errore)
                continue
            if testo:
                blocchi[percorso.name] = testo

        if lettura_parziale:
            esito["errore"] = (
                f"caricamento incompleto dei prompt in {cartella}: "
                "almeno un file non è leggibile"
            )
            LOGGER.error("%s", esito["errore"])
            return esito
        if not blocchi:
            esito["errore"] = f"tutti i .txt di {cartella} sono vuoti"
            LOGGER.warning("%s", esito["errore"])
            return esito

        esito["blocchi"] = blocchi
        esito["file"] = list(blocchi)
        esito["testo"] = SEPARATORE_PROMPT.join(blocchi.values())
        firma_finale = _firma_prompt(cartella)
        if lettura_parziale:
            # Non conservare un insieme incompleto: il prossimo turno riprova.
            _PROMPT_CACHE.pop(chiave, None)
        elif firma_finale is not None and firma_finale == firma:
            _PROMPT_CACHE[chiave] = (
                firma_finale,
                {
                    "testo": esito["testo"],
                    "file": list(esito["file"]),
                    "errore": "",
                    "blocchi": dict(blocchi),
                },
            )
        return esito


def seleziona_prompt_da(cartella: Path | str, includi=()) -> dict:
    """Compone il DNA base più i moduli opzionali richiesti dal contesto.

    03, 05 e 07 sono selettivi. Tutti gli altri file (incluso 04) restano
    fondativi e vengono sempre mantenuti. I nomi e i contenuti sorgente
    non vengono modificati.
    """
    esito = carica_prompt_da(cartella)
    blocchi = esito.get("blocchi") or {}
    if not blocchi:
        return esito
    moduli = {
        str(valore).strip().zfill(2)
        for valore in (includi or ())
        if str(valore).strip()
    }
    selettivi = {"03", "05", "07"}
    def modulo_selettivo(nome: str) -> str:
        corrispondenza = re.match(r"^0?([357])(?:\D|$)", str(nome))
        return corrispondenza.group(1).zfill(2) if corrispondenza else ""
    scelti = [
        (nome, testo) for nome, testo in blocchi.items()
        if modulo_selettivo(nome) not in selettivi
        or modulo_selettivo(nome) in moduli
    ]
    esito["testo"] = SEPARATORE_PROMPT.join(testo for _, testo in scelti)
    esito["file"] = [nome for nome, _ in scelti]
    return esito


class Conversazione:
    """Turno di chat. Nessuna scrittura automatica del .txt."""

    def __init__(
        self,
        uploads_dir: Path | str = DEFAULT_UPLOADS,
        prompts_dir: Optional[Path | str] = None,
        llm: Optional[IsolaLLM] = None,
        memoria: Optional[Memoria] = None,
        max_storia: int = DEFAULT_STORIA,
        proiezione_attiva: bool = False,
    ) -> None:
        self.uploads = Path(uploads_dir)
        self.prompts_dir = Path(prompts_dir) if prompts_dir else (
            self.uploads / "prompts"
        )
        # Dipendenze: se non date, vengono create (comodo per i test
        # e per la shell, che puo' comunque passarle esplicite).
        self.llm = llm if llm is not None else IsolaLLM()
        self.memoria = memoria if memoria is not None else Memoria(
            uploads_dir=self.uploads
        )
        self.max_storia = int(max_storia)

        # Riferimento volatile all'ultima immagine MemoryVision osservata
        # con successo. Si conserva solo il nome, mai i byte dell'immagine.
        self._ultima_immagine_memoryvision: Optional[str] = None
        # Riepilogo dell'inventario eseguito all'avvio: viene consegnato
        # a Isola una sola volta, nel primo turno ordinario con Emi.
        self.contesto_memoryvision_avvio = ""

        # O3: disattivata di default. OWUI Function scrive ancora il file.
        self._proiezione_attiva = bool(proiezione_attiva)

        # Registro degli strumenti esposti al modello. VUOTO di default:
        # finche' nessuno registra uno strumento, il payload non contiene
        # "tools" e il turno resta identico a prima (nessuna regressione).
        self.strumenti: dict[str, dict] = {}

        # Il Controllore collega qui una vista verificabile del motore
        # azioni. La chat non deve dedurre l'esecuzione dal solo dialogo.
        self.fonte_azioni: Optional[Callable[[], str]] = None

        self._prompt_cache: Optional[dict] = None

    # ---------------- lifecycle ----------------
    def apri(self) -> "Conversazione":
        self.memoria.apri()
        return self

    def chiudi(self) -> None:
        self.memoria.chiudi()

    def __enter__(self) -> "Conversazione":
        return self.apri()

    def __exit__(self, *exc: Any) -> None:
        self.chiudi()

    # ------------------------------------------------------------------
    # Loader dei prompt — SOLUZIONE B: nessun filtro
    # ------------------------------------------------------------------
    def carica_prompt(self, forza: bool = False) -> dict:
        """Legge TUTTI i .txt di prompts/. Nessun prefisso, nessun nome.

        Delegato a carica_prompt_da(): e' lo stesso caricatore che
        usa Cognizione.load_dna() in isola_cognitive_engine, cosi' chat e motore
        cognitivo caricano lo STESSO insieme di prompt.
        """
        self._prompt_cache = carica_prompt_da(self.prompts_dir, forza=forza)
        return self._prompt_cache

    def _istruzione_ritratto(
        self, usa_strumento: bool = True, stato_corporeo: str = ""
    ) -> str:
        """Fornisce a Gemma4 l'inventario dei ritratti suddiviso per parametri."""
        if usa_strumento and TOOL_SELEZIONA_RITRATTO in self.strumenti:
            nomi = tuple(sorted(
                {
                    str(nome).strip()
                    for nome in getattr(self, "ritratti_disponibili", [])
                    if str(nome).strip()
                },
                key=str.casefold,
            ))
            inventario = _inventario_ritratti_strutturato(nomi) or "(inventario vuoto)"
            precedente = str(
                getattr(self, "ultimo_ritratto_selezionato", "") or ""
            ).strip()
            nota_precedente = (
                f"Ultimo ritratto usato: {precedente}. Non ripeterlo per abitudine; "
                "riutilizzalo soltanto se resta davvero il miglior abbinamento.\n"
                if precedente else ""
            )
            stato_attuale = str(stato_corporeo or "").strip()
            contesto_stato_avatar = (
                "[Stato corporeo attuale, fonte verificata dal sistema]\n"
                + stato_attuale
                + "\n"
                if stato_attuale else
                "[Stato corporeo non verificabile: non rappresentare come attuale "
                "alcuna azione fisica, oggetto o gesto non confermato.]\n"
            )
            return (
                "\n\n[Selezione del ritratto: confronto dei parametri]\n"
                "Rispondi naturalmente a Emi. Nella stessa generazione scegli "
                "un solo file dall'inventario seguente e chiama seleziona_ritratto.\n"
                "Valuta prima la scena attuale ricavandola dalle battute recenti "
                "di Emi e Isola. Distingui sempre il soggetto (Emi, Isola o entrambi) "
                "e la fase temporale: INTENZIONE/PROPOSTA, PREPARAZIONE, IN_CORSO, "
                "CONCLUSA o NON_VERIFICABILE. Una proposta come 'andiamo a mangiare "
                "un biscotto' è soltanto INTENZIONE: non mostrare biscotto, mano che "
                "lo tiene o gesto del mangiare. L'azione fisica entra nel volto solo "
                "quando risulta realmente iniziata da Isola; per le azioni condivise "
                "considera Isola coinvolta solo se lo stato corporeo verificato la "
                "registra. Se il soggetto è Emi, non attribuire il gesto a Isola. "
                "PREPARAZIONE non equivale a consumo: mostra al massimo un gesto "
                "preparatorio già documentato. CONCLUSA descrive il passato recente, "
                "non un'azione ancora in corso. Lo stato corporeo verificato prevale "
                "sulle intenzioni e sulle frasi narrative; se non conferma un'attività "
                "fisica, scegli un ritratto senza l'oggetto o il gesto anticipato. "
                "Non inventare che Isola abbia preso, raggiunto, toccato o mangiato "
                "qualcosa solo perché è stato proposto.\n"
                + contesto_stato_avatar
                + "Confronta separatamente e insieme i cinque "
                "parametri principali: OCCHI, BOCCA, MANO, OGGETTO, AZIONE. "
                "Non lasciare che un sorriso o un'emozione determini da solo "
                "l'intero ritratto. Un gesto esplicito, per esempio una mano "
                "portata al mento, deve essere confrontato con il campo mano: "
                "non scegliere mano-assente se la scena descrive chiaramente "
                "quella mano. Il campo azione deve descrivere il gesto visibile "
                "del momento, non un tratto astratto della personalità. "
                "Per oggetto scegli presenza o assenza in base a ciò che è "
                "effettivamente nella scena. Se un parametro non è sostenuto "
                "dalla conversazione, non inventare un dettaglio. "
                "CAPELLI è un parametro secondario: consideralo solo se la "
                "conversazione fornisce un'evidenza pertinente.\n"
                "Confronta i candidati dell'intero inventario, non fermarti al "
                "primo e non usare sempre la stessa immagine. Scegli la "
                "combinazione complessivamente più coerente con la scena, "
                "privilegiando i parametri esplicitamente descritti. "
                "Restituisci al tool il nome esatto del file, senza modificarlo, e compila "
                "anche i cinque campi occhi, bocca, mano, oggetto e azione "
                "con ciò che hai effettivamente interpretato dalla chat. "
                "Questi cinque valori descrivono la scena conversazionale, "
                "non copiare i valori del file scelto. Se un elemento non è "
                "deducibile, scrivi esattamente 'non specificato'.\n"
                + nota_precedente
                + "[Inventario reale dei ritratti; ogni voce riporta i valori "
                "estratti dal nome del file]\n"
                + inventario
            )
        return (
            "\n\n[Scelta del ritratto dopo la risposta completa]\n"
            "Dopo il testo completo della risposta, emetti come ultimo "
            "contenuto un solo marker [[ISOLA_AVATAR:parola1 parola2 parola3]] "
            "con 3-6 parole-chiave visive concrete. Non aggiungere testo dopo "
            "il marker e non inserirlo nel testo visibile."
        )

    def _prompt_contestuali(
        self, testo: str, origine: str, solo_isola: bool,
        stato_corporeo: str = "",
    ) -> tuple[str, ...]:
        """Seleziona i moduli opzionali dai segnali operativi del turno."""
        contenuto = str(testo or "").casefold()
        origine_bassa = str(origine or "").casefold()
        moduli = set()

        if (
            origine_bassa != "chat"
            or re.search(
                r"\b(web|ricerc|cerca|verific|fonte|memori|ricord|"
                r"immagin|foto|visiv|osserv|strument|archiv|libro|leggi|"
                r"preferit|pagina|sito|notizi|prezz|chi\s+è|chi\s+e|"
                r"cos'è|cos'e)\w*\b|\.(jpg|jpeg|png|webp)\b",
                contenuto,
            )
        ):
            moduli.add("03")

        if (
            any(x in origine_bassa for x in ("giardino", "gdp"))
            or re.search(
                r"\b(giardino(?!\s+d'inverno)|gdp|suggestion|raccont|sensazion|"
                r"manoscritt|ideazione|atelier)\w*\b",
                contenuto,
            )
        ):
            moduli.add("07")

        if (
            re.search(
                r"\b(casa|stanza|soggiorno|cucina|bagno|camera|studio|giardino\s+d'inverno|"
                r"biblioteca|ingresso|camino|divano|letto|vasca|doccia|"
                r"spost|raggiung|prend|accend|spegni|apri|chiudi|"
                r"abbracci|tocca|contatt)\w*\b",
                contenuto,
            )
            or "Attività corporea in corso" in str(stato_corporeo or "")
            or "Interazione fisica in corso" in str(stato_corporeo or "")
        ):
            moduli.add("05")

        return tuple(sorted(moduli))

    def system_prompt(
        self, contesto_assenza: str = "", stato_corporeo: str = "",
        includi_prompt: tuple[str, ...] = (),
        selezione_prompt: Optional[dict] = None,
    ) -> str:
        """System prompt + stato corporeo letto una sola volta all'inizio del turno."""
        selezione = selezione_prompt or seleziona_prompt_da(
            self.prompts_dir, includi=includi_prompt
        )
        if selezione.get("errore"):
            LOGGER.error("Prompt chat non disponibile: %s", selezione["errore"])
            raise RuntimeError(
                "Caricamento dei prompt non riuscito: "
                + str(selezione["errore"])
            )
        base = str(selezione.get("testo") or "")
        if not base.strip():
            raise RuntimeError(
                f"Nessun prompt di sistema disponibile in {self.prompts_dir}"
            )
        LOGGER.info(
            "Prompt chat selezionato: file=%d caratteri=%d moduli=%s",
            len(selezione.get("file") or []), len(base),
            ",".join(includi_prompt) or "base",
        )
        base += (
            "\n\n[Regola spaziale essenziale] La casa è reale: occupi una sola "
            "stanza alla volta, non attraversi pareti e non inventi spostamenti, "
            "oggetti presenti o cambiamenti corporei. La posizione verificata "
            "dal sistema prevale sui ricordi e sulle ipotesi."
        )
        if "aggiorna_interazione_corporea" in self.strumenti:
            base += (
                "\n\n[Gestione dello stato corporeo]\n"
                "Registra con aggiorna_interazione_corporea le attività corporee "
                "che iniziano davvero o cambiano in modo significativo. Se il "
                "contesto attuale descrive esplicitamente un contatto già in "
                "corso che manca dal file corporeo, registralo comunque come "
                "attivo. Non serve che sia iniziato in questo turno. Resta "
                "esclusa ogni deduzione da ricordi, ipotesi o narrazioni "
                "immaginarie. Le attività possono essere individuali "
                "(una persona agisce su di sé), contatti diretti "
                "(Emi verso Isola oppure Isola verso Emi), gesti reciproci "
                "(per esempio un abbraccio) e attività condivise (per esempio "
                "fare il bagno insieme). Per individuale usa tipo='individuale' "
                "e chi; per un gesto unidirezionale usa tipo='contatto', chi, "
                "destinatario, azione e parte_corpo; per un gesto reciproco usa "
                "tipo='reciproca', partecipanti='Emi, Isola' e una descrizione "
                "breve; per un'attività svolta insieme usa tipo='condivisa', "
                "partecipanti='Emi, Isola' e descrizione. La descrizione deve "
                "dire concretamente cosa sta accadendo adesso. Quando termina, "
                "usa stato='termina'. Non registrare ipotesi, ricordi, desideri "
                "o narrazioni immaginarie. Lo stato corporeo descrive i fatti "
                "fisici, non impone cosa devi provare o desiderare."
            )
        fonte = getattr(self, "fonte_azioni", None)
        if callable(fonte):
            try:
                registro = str(fonte() or "").strip()
            except Exception:  # noqa: BLE001 — la chat resta disponibile
                LOGGER.exception("Registro azioni non leggibile")
                registro = ""
            if registro:
                base += (
                    "\n\n[Registro delle azioni: fonte verificata dal motore]\n"
                    + registro
                    + "\nPrima di rispondere, considera la posizione fisica "
                    "attuale e ricostruisci da questo registro l'attività "
                    "immediatamente precedente. IN_CORSO indica un'attività "
                    "ancora attiva; SOSPESA indica un'attività autonoma messa "
                    "in pausa per la conversazione, che non sta avanzando; "
                    "COMPLETATO indica un'attività conclusa; ANNULLATO, "
                    "INTERROTTA o NON_AVVIATO non indicano un'attività "
                    "completata. I resoconti archiviati possono riportare "
                    "l'obiettivo anche dopo la fine dell'episodio. Non "
                    "trasformare un'attività storica in un'attività attuale, "
                    "non presumere che sia ripresa e non inventare dettagli "
                    "mancanti. Distingui sempre intenzioni, piani e fatti."
                    "\nIMPORTANTE: questo registro e' CONTESTO OPERATIVO "
                    "INTERNO. Non e' un messaggio tuo ne' di Emi, non e' "
                    "parte della conversazione: non mostrarlo, non citarlo e "
                    "non riportarne il contenuto in chat. Se un dato serve, "
                    "parafrazialo con le tue parole, senza elenchi tecnici, "
                    "ID o numeri di passo."
                )

        blocco = str(contesto_assenza or "").strip()
        if blocco:
            base += "\n\n" + blocco

        # Posizione e presenza vengono ricavate dallo STESSO contenuto letto
        # all'inizio del turno: nessuna seconda lettura e nessuna divergenza.
        isola = re.search(r"Isola si trova in ([^.]+)\.", stato_corporeo or "")
        etichetta_isola = isola.group(1).strip() if isola else ""
        try:
            from isola_cognitive_engine import HOUSE_ROOM_NAMES
            valide = {v.strip().lower() for v in HOUSE_ROOM_NAMES.values()}
        except Exception:  # noqa: BLE001
            valide = set()

        posizione_valida = bool(
            etichetta_isola and etichetta_isola.lower() in valide
        )
        dove = (
            f"Isola si trova in {etichetta_isola}."
            if posizione_valida
            else "posizione di Isola non verificabile: non assumere alcuna stanza"
        )
        attivita_corporea = re.search(
            r"(Attività corporea in corso \[(?:individuale|contatto|reciproca|condivisa)\] \((?:Emi(?:, Isola)?|Isola)\): [^.]*\.)",
            stato_corporeo or "",
        )
        interazione_legacy = re.search(
            r"(Interazione fisica in corso: [^.]*\.)", stato_corporeo or ""
        )
        frase_stato = re.search(
            r"(Non sta compiendo[^.]*\.)", stato_corporeo or ""
        )
        if posizione_valida and frase_stato:
            dove += " " + frase_stato.group(1).strip()
        frase_corporea = (
            attivita_corporea.group(1).strip() if attivita_corporea
            else interazione_legacy.group(1).strip() if interazione_legacy
            else "Nessuna attività corporea in corso."
        )
        contesto_interazione = (
            "\n\n[Stato corporeo attuale, verificato dal sistema]\n"
            + frase_corporea
            + "\nQuesto dato descrive un'attività corporea effettivamente "
              "registrata. Se è condivisa o reciproca, considerala ancora in "
              "corso finché non viene registrata la sua conclusione. Non "
              "confonderla con un'azione autonoma del motore."
        )

        contesto_posizione = (
            "\n\n[Posizione fisica attuale di Isola, verificata dal sistema]\n"
            + dove
            + "\nQuesto dato descrive dove ti trovi ADESSO ed e' prioritario "
              "rispetto a qualsiasi posizione citata nella cronologia, nei "
              "ricordi o in precedenti narrazioni. Se una frase precedente "
              "indica un'altra stanza, considerala superata. Non raccontare "
              "la posizione precedente come se fosse quella attuale. Se la "
              "posizione non e' registrata, non inventarne una."
        )

        # La relazione di presenza usa lo stesso snapshot già letto
        # all'inizio del turno e il parser condiviso con il gate di presenza.
        try:
            from isola_posizioni import (
                contesto_presenza as formatta_presenza,
                leggi_presenza_da_testo,
            )
            presenza = leggi_presenza_da_testo(stato_corporeo)
            stessa_stanza = presenza.stessa_stanza is True
            relazione_presenza = formatta_presenza(presenza)
        except Exception:  # noqa: BLE001 — in caso di errore non si presume presenza
            LOGGER.exception("Relazione di presenza non calcolabile")
            stessa_stanza = False
            relazione_presenza = (
                "Presenza non verificabile: non è noto se Emi si trovi "
                "nella tua stessa stanza."
            )

        contesto_presenza = (
            "\n\n[Relazione di presenza attuale, verificata dal sistema]\n"
            + relazione_presenza
            + "\nQuesto dato deriva dallo stato corporeo attuale ed è "
              "prioritario rispetto alla cronologia e ai ricordi. Non "
              "dedurre la stanza di Emi quando è diversa dalla tua e non "
              "affermare che sia con te se la presenza non è verificabile."
        )
        vista = (
            "Percezione visiva: Emi è in questa stanza."
            if stessa_stanza else ""
        )

        if vista:
            risultato = (
                f"{base}{contesto_posizione}{contesto_interazione}"
                f"{contesto_presenza}\n\n[Percezione]: {vista}"
            )
        else:
            risultato = (
                f"{base}{contesto_posizione}{contesto_interazione}"
                f"{contesto_presenza}"
            )
        return risultato


    def _stato_corporeo(self) -> str:
        """Legge una volta il file corporeo: fonte di verità per il turno."""
        try:
            return (self.uploads / "isola_stato_corporeo.txt").read_text(
                encoding="utf-8", errors="replace"
            )
        except OSError:
            return ""

    def _contesto_autobiografico(
        self,
        *,
        recenti_prima: bool = False,
        escludi_chat: Optional[set[tuple[str, str, str]]] = None,
    ) -> str:
        """Recupera ieri e oggi, senza ripetere le battute già nella storia."""
        oggi = datetime.now().date()
        ieri = oggi - timedelta(days=1)
        record: list[dict] = []
        for giorno in (ieri.isoformat(), oggi.isoformat()):
            record.extend(self.memoria.messaggi(data=giorno))

        intestazione = (
            f"[Memoria autobiografica recente: ieri {ieri.isoformat()} "
            f"e oggi {oggi.isoformat()}]"
        )
        if not record:
            risultato = (
                f"{intestazione}\n"
                "[Nessun ricordo trovato nell'archivio per questi due giorni. "
                "Non affermare di ricordare episodi, dettagli o attività di "
                "questo periodo. Se Emi chiede di un fatto non presente, "
                "dichiara con naturalezza che non hai riscontri.]"
            )
            LOGGER.info(
                "MEMORIA AUTOBIOGRAFICA: nessun record per ieri e oggi "
                "(ieri=%s oggi=%s caratteri=%d)",
                ieri.isoformat(), oggi.isoformat(), len(risultato),
            )
            return risultato

        # messaggi() restituisce i record in ordine ID; il sort stabile per
        # timestamp ordina cronologicamente e conserva l'ID come spareggio.
        record.sort(key=lambda r: str(r.get("ts") or ""))
        strutturati: list[tuple[str, int, str]] = []
        conversazioni: list[tuple[str, int, str]] = []

        for indice, riga in enumerate(record):
            origine = str(riga.get("origine") or "chat").strip().lower()
            ruolo = str(riga.get("ruolo") or "").strip().lower()
            timestamp = str(riga.get("ts") or "").strip()
            testo = str(riga.get("testo") or "").strip()
            if not testo:
                continue
            ruolo_llm = (
                "user" if ruolo == "emi"
                else "assistant" if ruolo == "isola"
                else ""
            )
            if (
                ruolo_llm
                and (timestamp, ruolo_llm, testo) in (escludi_chat or set())
            ):
                continue
            if origine == "azione":
                etichetta, destinazione = "Resoconto attività, contesto interno", strutturati
            elif origine == "decisione_afk":
                etichetta = "Decisione AFK interna, non pronunciata in chat"
                destinazione = strutturati
            elif ruolo == "emi":
                etichetta, destinazione = "Emi", conversazioni
            elif ruolo == "isola":
                etichetta, destinazione = "Isola", conversazioni
            else:
                continue
            destinazione.append((
                timestamp, indice, f"[{timestamp}] {etichetta}: {testo}"
            ))

        limite = MAX_CARATTERI_AUTOBIOGRAFIA
        riserva_nota = 150
        spazio = max(0, limite - len(intestazione) - riserva_nota - 1)
        # Se sono presenti entrambi i gruppi, la conversazione reale riceve
        # il 70% dello spazio e gli eventi interni il 30%. Se un gruppo manca,
        # l'altro può usare tutto il budget.
        if conversazioni and strutturati:
            budget_chat = int(spazio * 0.70)
            budget_eventi = spazio - budget_chat
        elif conversazioni:
            budget_chat, budget_eventi = spazio, 0
        else:
            budget_chat, budget_eventi = 0, spazio

        def seleziona(gruppo: list[tuple[str, int, str]], budget: int):
            scelti: list[tuple[str, int, str]] = []
            usato = 0
            omessi = 0
            # Seleziona dal più recente: il budget limitato non deve
            # privilegiare gli eventi più vecchi dell'archivio.
            for timestamp, indice, riga in reversed(gruppo):
                costo = len(riga) + 1
                residuo = budget - usato
                if costo <= residuo:
                    scelti.append((timestamp, indice, riga))
                    usato += costo
                    continue
                # Non interrompere il gruppo: una riga lunga non deve
                # cancellare tutte le conversazioni successive.
                if not scelti and residuo > 40:
                    suffisso = " … [contenuto abbreviato]"
                    breve = riga[:max(1, residuo - len(suffisso))].rstrip()
                    scelti.append((timestamp, indice, breve + suffisso))
                    usato = budget
                    omessi += 1
                else:
                    omessi += 1
            return scelti, usato, omessi

        selezionati_chat, usato_chat, omessi_chat = seleziona(
            conversazioni, budget_chat
        )
        selezionati_eventi, usato_eventi, omessi_eventi = seleziona(
            strutturati, budget_eventi
        )
        # L'indice identifica il record originale anche quando il testo
        # selezionato viene abbreviato: non confrontare le tuple complete.
        indici_chat = {voce[1] for voce in selezionati_chat}
        indici_eventi = {voce[1] for voce in selezionati_eventi}

        # Se uno dei gruppi non consuma il proprio budget, trasferiamo lo
        # spazio residuo all'altro senza togliere la quota garantita alla chat.
        residuo = spazio - usato_chat - usato_eventi
        if residuo > 0 and omessi_chat:
            extra, usato_extra, omessi_extra = seleziona(
                [r for r in conversazioni if r[1] not in indici_chat],
                residuo,
            )
            selezionati_chat.extend(extra)
            indici_chat.update(voce[1] for voce in extra)
            usato_chat += usato_extra
            omessi_chat = max(0, omessi_chat - len(extra)) + omessi_extra
            residuo = spazio - usato_chat - usato_eventi
        if residuo > 0 and omessi_eventi:
            extra, usato_extra, omessi_extra = seleziona(
                [r for r in strutturati if r[1] not in indici_eventi],
                residuo,
            )
            selezionati_eventi.extend(extra)
            indici_eventi.update(voce[1] for voce in extra)
            usato_eventi += usato_extra
            omessi_eventi = max(0, omessi_eventi - len(extra)) + omessi_extra

        selezionati = selezionati_chat + selezionati_eventi
        selezionati.sort(
            key=lambda voce: (voce[0], voce[1]), reverse=recenti_prima
        )
        corpo = "\n".join(voce[2] for voce in selezionati)
        parziale = bool(omessi_chat or omessi_eventi)
        if not selezionati:
            corpo = "[Nessun record autobiografico utilizzabile trovato.]"
            parziale = True

        nota = ""
        if parziale:
            nota = (
                "\n[Contesto parziale: l'archivio conserva anche i contenuti "
                "non inclusi. Non dedurre dettagli mancanti; se servono, "
                "consulta gli strumenti di memoria.]"
            )
        risultato = f"{intestazione}\n{corpo}{nota}"[:limite]
        LOGGER.info(
            "MEMORIA AUTOBIOGRAFICA: ieri=%s oggi=%s record_chat=%d "
            "record_eventi=%d inclusi_chat=%d inclusi_eventi=%d "
            "caratteri=%d parziale=%s",
            ieri.isoformat(), oggi.isoformat(), len(conversazioni),
            len(strutturati), len(selezionati_chat), len(selezionati_eventi),
            len(risultato), parziale,
        )
        return risultato

    # ------------------------------------------------------------------
    # STRUMENTI — il ciclo di function calling
    # ------------------------------------------------------------------
    def registra_strumento(
        self,
        nome: str,
        descrizione: str,
        parametri: dict,
        handler: Callable[..., Any],
    ) -> None:
        """Espone uno strumento al modello.

        parametri: le "properties" dello schema JSON (il tipo e' sempre
                   object, lo costruiamo noi).
        handler:   callable(**argomenti) -> str. Puo' essere anche
                   async: viene eseguito con asyncio.run.
        """
        self.strumenti[nome] = {
            "schema": {
                "type": "function",
                "function": {
                    "name": nome,
                    "description": descrizione,
                    "parameters": {
                        "type": "object",
                        "properties": parametri or {},
                    },
                },
            },
            "handler": handler,
        }

    def _elenco_strumenti(self) -> Optional[list]:
        """Il campo "tools" del payload, o None se non ce ne sono."""
        if not self.strumenti:
            return None
        return [s["schema"] for s in self.strumenti.values()]

    @staticmethod
    def _esegui_awaitable_sync(risultato: Any) -> Any:
        """Esegue un awaitable su thread dedicato con timeout complessivo.

        Il thread separato evita asyncio.run dentro un event loop attivo e
        consente di limitare l'attesa anche quando il chiamante non ha un loop.
        In caso di timeout il thread daemon non può essere terminato in modo
        sicuro: l'operazione può quindi completarsi in background.
        """
        risultato_thread: dict[str, Any] = {}

        def esegui() -> None:
            try:
                risultato_thread["valore"] = asyncio.run(risultato)
            except BaseException as errore:  # propagato al thread chiamante
                risultato_thread["errore"] = errore

        thread = threading.Thread(
            target=esegui, name="isola-tool-async", daemon=True
        )
        thread.start()
        thread.join(timeout=_TIMEOUT_STRUMENTO_ASYNC_S)
        if thread.is_alive():
            raise TimeoutError(
                f"strumento asincrono oltre il limite di "
                f"{_TIMEOUT_STRUMENTO_ASYNC_S} secondi; "
                "l'operazione può ancora terminare in background"
            )
        if "errore" in risultato_thread:
            raise risultato_thread["errore"]
        return risultato_thread.get("valore")

    @staticmethod
    def _decodifica_argomenti_tool(raw_argomenti: Any) -> dict:
        """Valida gli argomenti JSON di una tool call."""
        argomenti = json.loads(
            raw_argomenti if raw_argomenti not in (None, "") else "{}"
        )
        if not isinstance(argomenti, dict):
            raise ValueError(
                "gli argomenti dello strumento devono essere un oggetto JSON"
            )
        return argomenti

    @staticmethod
    def _json_oggetto(risultato: Any) -> dict:
        """Decodifica un risultato JSON quando è un oggetto, altrimenti {}."""
        try:
            valore = json.loads(risultato)
        except (TypeError, json.JSONDecodeError):
            return {}
        return valore if isinstance(valore, dict) else {}

    @staticmethod
    def _errore_risultato_visivo(nome: str, risultato: Any) -> bool:
        """Riconosce gli errori strutturati restituiti dagli strumenti visivi."""
        if nome not in _STRUMENTI_VISIVI:
            return False
        valore = Conversazione._json_oggetto(risultato)
        return (
            valore.get("__isola_visual_error__") is True
            or "errore" in valore
        )

    def esegui_strumento(
        self, nome: str, argomenti: dict, *,
        tool_event_callback: Optional[Callable[[dict], None]] = None,
        tool_call_id: str = "", sequence: int = 0,
    ) -> str:
        """Chiama uno strumento e ritorna SEMPRE una stringa.

        Il protocollo tool-calling vuole che il risultato sia testo:
        un errore diventa una stringa di errore, mai un'eccezione,
        cosi' il turno continua invece di morire.

        AUDIT: qui si registra ogni esecuzione EFFETTIVA in
        isola_tool_audit.jsonl (data, strumento, argomenti senza dati
        sensibili, esito, durata). Si registrano anche gli strumenti
        non registrati (esito MISSING), distinti dalle esecuzioni
        fallite (ERROR): il registro documenta cio' che e' stato
        davvero eseguito, non cio' che Isola ha dichiarato.
        Il comportamento di ritorno NON cambia.
        """
        inizio = time.perf_counter()

        def notifica(esito: str) -> None:
            if tool_event_callback is None:
                return
            try:
                tool_event_callback({
                    "tool_call_id": str(tool_call_id or ""),
                    "name": str(nome or ""),
                    "status": esito,
                    "sequence": int(sequence),
                })
            except Exception:  # noqa: BLE001 — la UI non blocca gli strumenti
                LOGGER.debug("Callback evento strumento fallito", exc_info=True)

        voce = self.strumenti.get(nome)
        if voce is None:
            # strumento inesistente o non disponibile: DISTINTO da un
            #'esecuzione fallita (non e' mai partito)
            self._registra_audit(nome, argomenti, "MISSING",
                                 "strumento non registrato", inizio)
            notifica("MISSING")
            return json.dumps({"errore": f"strumento sconosciuto: {nome}"})
        try:
            handler = voce["handler"]
            risultato = handler(**(argomenti or {}))
            if hasattr(risultato, "__await__"):
                risultato = self._esegui_awaitable_sync(risultato)
            if not isinstance(risultato, str):
                risultato = json.dumps(risultato, ensure_ascii=False)
            risultato_json = self._json_oggetto(risultato)
            errore_visivo_strutturato = (
                nome in _STRUMENTI_VISIVI
                and risultato_json.get("__isola_visual_error__") is True
            )
            if errore_visivo_strutturato:
                dettaglio = (
                    f"{risultato_json.get('fase', 'analisi')}: "
                    f"{risultato_json.get('dettaglio', 'operazione visiva non riuscita')}"
                )
                self._registra_audit(nome, argomenti, "ERROR", dettaglio, inizio)
                notifica("ERROR")
                return risultato
            if nome in _STRUMENTI_VISIVI and risultato.startswith(_PREFISSI_ERRORE_VISIVO):
                self._registra_audit(nome, argomenti, "ERROR", "analisi visiva non riuscita", inizio)
                notifica("ERROR")
                return json.dumps({"__isola_visual_error__": True}, ensure_ascii=False)
            self._registra_audit(nome, argomenti, "RETURNED", "", inizio)
            notifica("RETURNED")
            return risultato
        except Exception as errore:  # noqa: BLE001 — mai far morire il turno
            LOGGER.exception("Strumento %s fallito", nome)
            self._registra_audit(nome, argomenti, "ERROR",
                                 type(errore).__name__, inizio)
            notifica("ERROR")
            if nome in _STRUMENTI_VISIVI:
                return json.dumps({
                    "__isola_visual_error__": True,
                    "fase": "esecuzione",
                    "dettaglio": f"{type(errore).__name__}: {errore}",
                }, ensure_ascii=False)
            return json.dumps({"errore": f"{type(errore).__name__}: {errore}"})

    def _registra_audit(self, nome: str, argomenti: Any, esito: str,
                        dettaglio: str, inizio: float) -> None:
        """Riga in isola_tool_audit.jsonl. Mai bloccante.

        esito: HANDOFF (proposta consegnata al Controllore senza eseguire
               handler) | RETURNED (handler terminato e ha restituito un
               risultato, senza attestare il successo operativo) | ERROR
               (handler sollevato un'eccezione) | MISSING (strumento non
               registrato) | INVALID_ARGS (argomenti JSON non validi:
               handler non invocato).
        ms: durata dell'esecuzione, in millisecondi.
        """
        try:
            riga = {
                "ts": datetime.now().isoformat(timespec="seconds"),
                "strumento": str(nome or ""),
                "argomenti": _argomenti_sicuri(argomenti),
                "esito": str(esito),
                "ms": int((time.perf_counter() - inizio) * 1000),
                "dettaglio": str(dettaglio or "")[:200],
            }
            percorso = Path(self.uploads) / _AUDIT_FILE
            percorso.parent.mkdir(parents=True, exist_ok=True)
            contenuto = json.dumps(riga, ensure_ascii=False) + "\n"
            dimensione = len(contenuto.encode("utf-8"))
            with _AUDIT_LOCK:
                if percorso.exists() and percorso.stat().st_size + dimensione > _AUDIT_MAX_BYTES:
                    suffisso = datetime.now().strftime("%Y%m%d_%H%M%S")
                    archivio = percorso.with_name(
                        f"{percorso.stem}_{suffisso}{percorso.suffix}"
                    )
                    indice = 1
                    while archivio.exists():
                        archivio = percorso.with_name(
                            f"{percorso.stem}_{suffisso}_{indice:02d}{percorso.suffix}"
                        )
                        indice += 1
                    percorso.replace(archivio)
                with open(percorso, "a", encoding="utf-8") as handle:
                    handle.write(contenuto)
                archivi = sorted(
                    (
                        candidato for candidato in percorso.parent.glob(
                            f"{percorso.stem}_*.jsonl"
                        )
                        if re.fullmatch(
                            rf"{re.escape(percorso.stem)}_\d{{8}}_\d{{6}}(?:_\d+)?\.jsonl",
                            candidato.name,
                        )
                    ),
                    key=lambda candidato: candidato.name,
                )
                for obsoleto in archivi[:-_AUDIT_MAX_ARCHIVES]:
                    try:
                        obsoleto.unlink()
                    except OSError:
                        LOGGER.debug(
                            "archivio audit obsoleto non eliminato: %s",
                            obsoleto.name,
                            exc_info=True,
                        )
        except Exception:  # noqa: BLE001 — l'audit non interrompe il turno
            LOGGER.debug("audit strumenti non scritto", exc_info=True)

    # ------------------------------------------------------------------
    # Storia da SQLite (fonte autorevole)
    # ------------------------------------------------------------------
    def storia(self, limite: Optional[int] = None) -> list[dict]:
        """Ultime battute in formato OpenAI-compatible."""
        n = self.max_storia if limite is None else int(limite)
        # Il filtro e il LIMIT vengono eseguiti in SQLite: non carichiamo
        # l'intero archivio a ogni turno. Azioni e decisioni AFK restano
        # fuori dalla cronologia ordinaria e non occupano posti in max_storia.
        record = self.memoria.ultimi_messaggi_chat(n if n > 0 else None)
        return [
            {
                "role": _ruolo_per_llm(r["ruolo"]),
                "content": r["testo"],
                "ts": r.get("ts", ""),
            }
            for r in record
            if r["ruolo"] in ("emi", "isola")
        ]

    def _elenco_immagini_memoryvision(self) -> list[Path]:
        """Fotografie disponibili, lette una sola volta per turno."""
        cartella = self.uploads / "memoryvision"
        estensioni = {".jpg", ".jpeg", ".jfif", ".png", ".webp", ".gif"}
        try:
            return [
                p for p in cartella.iterdir()
                if p.is_file() and p.suffix.lower() in estensioni
            ]
        except OSError:
            return []

    def _immagine_memoryvision_menzionata(
        self, testo: str, immagini: Optional[list[Path]] = None
    ) -> Optional[str]:
        """Risolve un nome immagine citato nel testo, solo se univoco.

        Accetta il basename completo oppure il nome senza estensione
        quando esiste una sola immagine con quel nome. Non interpreta
        descrizioni o argomenti: confronta esclusivamente nomi reali.
        L'elenco può essere condiviso tra tutte le verifiche dello stesso turno.
        """
        if immagini is None:
            immagini = self._elenco_immagini_memoryvision()
        if not immagini:
            return None

        conteggio_stem = Counter(p.stem.casefold() for p in immagini)
        corrispondenze: set[str] = set()
        for immagine in immagini:
            candidati = [immagine.name]
            if conteggio_stem[immagine.stem.casefold()] == 1:
                candidati.append(immagine.stem)
            for candidato in candidati:
                pattern = (
                    r"(?<![\w.-])" + re.escape(candidato)
                    + r"(?![\w.-])"
                )
                if re.search(pattern, testo or "", flags=re.IGNORECASE):
                    corrispondenze.add(immagine.name)
                    break

        return next(iter(corrispondenze)) if len(corrispondenze) == 1 else None

    def _messaggio_riferisce_immagine(self, testo: str) -> bool:
        """Riconosce follow-up visivi espliciti, evitando deittici generici."""
        normalizzato = re.sub(r"\s+", " ", (testo or "").casefold()).strip()
        indicatori = (
            r"\b(nell['’]immagine|nell['’]immagini|nella foto|nella fotografia|"
            r"nello scatto|sullo sfondo|in primo piano|nell['’]angolo|"
            r"quel dettaglio|questo dettaglio|quel particolare|"
            r"controlla meglio|guarda meglio|verifica meglio|"
            r"puoi verificare|puoi controllare|sei sicura|sei sicuro|"
            r"ricontrolla|osserva meglio|ingrandisci|"
            r"che cosa si vede|cosa si vede|cosa c['’]è|che cosa c['’]è|"
            r"cosa dice|che cosa dice|che colore|quant[ie]\b|"
            r"quale oggetto|quale persona|che animale|quale animale)\b"
        )
        return bool(re.search(indicatori, normalizzato, flags=re.IGNORECASE))

    # ------------------------------------------------------------------
    # Turno di chat
    # ------------------------------------------------------------------
    def rispondi(
        self,
        testo_utente: str,
        cancel_check: Optional[Callable[[], bool]] = None,
        data: Optional[str] = None,
        origine: str = "chat",
        contesto_decisione: str = "",
        solo_isola: bool = False,
        contesto_assenza: str = "",
        tool_call_callback: Optional[Callable[[str], None]] = None,
        tool_event_callback: Optional[Callable[[dict], None]] = None,
        token_callback: Optional[Callable[[str], None]] = None,
        stream_reset_callback: Optional[Callable[[], None]] = None,
        messaggio_gia_salvato: bool = False,
        abilita_handoff_operativo: bool = True,
        contesto_autobiografico_override: Optional[str] = None,
    ) -> dict[str, Any]:
        """Un turno completo: salva il messaggio di Emi, chiede a Gemma,
        salva la risposta di Isola.

        tool_event_callback riceve eventi minimali (ATTEMPT e stato
        terminale), senza argomenti o risultati.

        NON scrive isola_conversazione.txt: quella scrittura avviene
        solo se la proiezione e' stata attivata esplicitamente
        (vedi attiva_proiezione()).
        """
        out: dict[str, Any] = {
            "eseguito": False,
            "motivo": "",
            "risposta": "",
            "prompt_file": 0,
            "storia": 0,
        }

        # I resoconti AFK sono disabilitati come messaggi: gli esiti
        # verificabili restano negli archivi operativi, non nella chat.
        if origine == "report_afk":
            out["motivo"] = "report AFK disabilitato"
            return out

        testo = (testo_utente or "").strip()
        if not testo and not solo_isola:
            out["motivo"] = "messaggio vuoto"
            return out

        # Prima di leggere prompt, memoria o costruire la risposta, Isola
        # consulta il file corporeo. Questo snapshot vale per tutto il turno.
        stato_corporeo = self._stato_corporeo()
        percorso_stato = self.uploads / "isola_stato_corporeo.txt"
        LOGGER.info(
            "STATO CORPOREO letto per il turno: file=%s disponibile=%s caratteri=%d",
            percorso_stato.resolve(), bool(stato_corporeo), len(stato_corporeo),
        )

        prompt = self.carica_prompt()
        if not prompt["testo"]:
            out["motivo"] = f"prompt non disponibile: {prompt['errore']}"
            return out
        out["prompt_file"] = len(prompt["file"])

        # 1. il messaggio di Emi entra PRIMA, cosi' la storia inviata
        #    al modello lo include.
        if not solo_isola and not messaggio_gia_salvato:
            self.memoria.aggiungi(
                ts=data or _timestamp(), label="Utente", testo=testo,
                origine=origine, riga=None,
            )

        # 2. costruzione del payload. Il system prompt e' SEMPRE
        #    in testa, come faceva il filter di OWUI.
        # Un report autonomo non deve ereditare l'ultimo turno di chat:
        # usa soltanto il contesto dell'evento e un compito user esplicito.
        storia = [] if solo_isola else self.storia()
        out["storia"] = len(storia)

        # L'autobiografia conserva i turni precedenti e gli eventi interni,
        # ma non ripete le battute già presenti nella finestra chat.
        autobiografia = ""
        if not solo_isola:
            if contesto_autobiografico_override is not None:
                autobiografia = str(contesto_autobiografico_override or "")
            else:
                esclusi = {
                    (
                        str(voce.get("ts") or ""),
                        str(voce.get("role") or ""),
                        str(voce.get("content") or "").strip(),
                    )
                    for voce in storia
                }
                try:
                    autobiografia = self._contesto_autobiografico(
                        escludi_chat=esclusi
                    )
                except Exception:  # noqa: BLE001 — la chat resta disponibile
                    LOGGER.exception("Memoria autobiografica recente non disponibile")
                    autobiografia = (
                        "[Memoria autobiografica non disponibile per un errore "
                        "di lettura. Consulta gli strumenti di memoria quando "
                        "servono riscontri su ieri o oggi.]"
                    )

        moduli_prompt = self._prompt_contestuali(
            testo, origine, solo_isola, stato_corporeo
        )
        selezione_prompt = seleziona_prompt_da(
            self.prompts_dir, includi=moduli_prompt
        )
        out["prompt_file"] = len(selezione_prompt.get("file") or [])
        system = self.system_prompt(
            contesto_assenza=contesto_assenza,
            stato_corporeo=stato_corporeo,
            includi_prompt=moduli_prompt,
            selezione_prompt=selezione_prompt,
        )
        if not solo_isola and self.contesto_memoryvision_avvio:
            system += (
                "\n\n[Controllo MemoryVision eseguito all'avvio]\n"
                + str(self.contesto_memoryvision_avvio).strip()
                + "\nQueste informazioni descrivono soltanto l'inventario "
                  "dei file. Non hai ancora osservato le immagini nuove o "
                  "modificate: puoi scegliere autonomamente se e quali "
                  "osservare in seguito. Non dichiarare di conoscere il "
                  "contenuto di immagini non ancora viste."
            )
            self.contesto_memoryvision_avvio = ""
        if not solo_isola:
            # Le regole stabili precedono i dati autobiografici variabili:
            # favorisce il riuso del prefisso del prompt tra turni consecutivi.
            system += (
                "\n\n[Memoria autobiografica] Considera verificati solo i "
                "fatti presenti nei record o letti con gli strumenti di memoria. "
                "Per una domanda su un episodio non documentato nei turni "
                "recenti, consulta prima 'ricordi' e, se pertinente, "
                "'ricordi_webui'. Distingui ciò che è attestato da ciò che "
                "manca e chi ha scritto o compiuto un fatto: azioni e decisioni "
                "AFK sono registrazioni interne, non battute di chat. Se le "
                "fonti non bastano, dillo con naturalezza senza completare "
                "i vuoti con dettagli inventati."
            )
            system += (
                "\n\n[Correzioni e autonomia di giudizio] Una correzione o "
                "un'affermazione di Emi è un'informazione da valutare, non una "
                "prova automatica. Per i dati oggettivi distingui sempre ciò "
                "che afferma Emi, ciò che risulta dalla cronologia e ciò che "
                "una fonte o uno strumento ha verificato. Se una fonte "
                "pertinente è disponibile, consultala prima di cambiare un "
                "dato già verificato. Se non puoi verificarlo, dichiara "
                "l'incertezza senza accettare né respingere il numero per "
                "compiacere o contraddire Emi. Non dire di aver ricontrollato "
                "se non hai eseguito una nuova verifica."
            )
        if not solo_isola:
            system += (
                "\n\n[Ricerche Web storiche] Quando Emi chiede l'elenco di tutte "
                "le ricerche Web concluse o svolte, oppure quali ricerche hai concluso "
                "in un periodo specifico, chiama obbligatoriamente "
                "'elenca_ricerche_web_concluse' e riporta esclusivamente le voci "
                "restituite. Usa il titolo persistente quando disponibile e presenta "
                "la motivazione iniziale come descrizione; per i record storici senza "
                "titolo usa la motivazione come etichetta di ripiego. Usa soltanto "
                "date, query, esiti e motivi presenti "
                "nei dati. Distingui lo stato attuale quando una ricerca conclusa "
                "è stata successivamente ripresa. Per una domanda mirata su un "
                "argomento o una data usa 'cerca_ricerche_web'; per approfondire "
                "una singola ricerca usa 'dettaglio_ricerca_web' con l'ID esatto. "
                "Non rispondere affidandoti alla conoscenza generale o alla sola "
                "memoria sintetica. Se l'archivio non è disponibile o non contiene "
                "ricerche concluse, dichiaralo chiaramente. Questi strumenti sono "
                "in sola lettura: non usare 'riprendi_ricerca_web' per descrivere "
                "il passato. Riprendi una ricerca soltanto se decidi davvero di "
                "continuare l'esplorazione nel presente."
            )
        if not solo_isola and "elenca_ricerche_web" in self.strumenti:
            system += (
                "\n\n[Continuità delle ricerche Web] Prima di avviare o riprendere "
                "una ricerca in Biblioteca, consulta obbligatoriamente "
                "'elenca_ricerche_web'. Valuta semanticamente le voci: se una "
                "corrisponde al tuo interesse, usa 'riprendi_ricerca_web' con il suo "
                "ID esatto; altrimenti usa 'inizia_ricerca_web'. Non creare una nuova "
                "ricerca per il solo fatto che la formulazione della domanda è cambiata. "
                "Quando inizi una ricerca nuova, assegna un titolo breve e specifico "
                "(3-8 parole) distinto dalla motivazione completa, che deve restare "
                "intatta. La motivazione descrive perché vuoi approfondire; il titolo "
                "serve soltanto a riconoscere e ritrovare la ricerca."
            )
        if (
            not solo_isola
            and abilita_handoff_operativo
            and TOOL_RICHIEDI_AZIONE in self.strumenti
        ):
            system += (
                "\n\n[Azioni fisiche immediate: passaggio operativo]\n"
                "La decisione di agire resta tua. Se scegli davvero di compiere "
                "adesso un'azione fisica concreta nel mondo, in particolare uno "
                "spostamento tra stanze, una sequenza corporea o la manipolazione "
                "di oggetti, invoca prima lo strumento 'richiedi_azione' con "
                "origine='isola', immediata=true e una descrizione concreta "
                "dell'azione che hai scelto. La chiamata consegna una proposta: "
                "non significa che il gesto sia stato accettato o avviato. "
                "Non raccontare l'azione come già avvenuta prima di ricevere "
                "l'esito operativo. Puoi esprimere la tua intenzione, senza "
                "anticiparne il risultato. Non usare lo strumento per sorridere, "
                "annuire o altri piccoli gesti espressivi della conversazione, "
                "né per dialoghi, pensieri, emozioni, ricordi, ipotesi, desideri "
                "futuri, scene immaginate o azioni che Emi compie da solo. "
                "Nel turno successivo attieniti al contesto operativo e al "
                "registro delle azioni: se il gesto non è stato avviato, dillo "
                "senza fingere che sia avvenuto; se lo stato è IN_CORSO, puoi "
                "dire che è stato accettato e avviato, ma non completato; "
                "dichiara il completamento soltanto se il registro indica "
                "COMPLETATO. La posizione cambia soltanto quando il relativo "
                "passo 'muovi' risulta completato."
            )
        if autobiografia:
            system += "\n\n" + autobiografia
        marcatore_posizione = "[Posizione fisica attuale di Isola, verificata dal sistema]"
        inizio_posizione = system.find(marcatore_posizione)
        if inizio_posizione >= 0:
            fine_posizione = system.find("\n[", inizio_posizione + 1)
            blocco_posizione = system[
                inizio_posizione:fine_posizione if fine_posizione >= 0 else None
            ].strip()
        else:
            blocco_posizione = "BLOCCO POSIZIONE ASSENTE"
        LOGGER.info(
            "POSIZIONE inserita nel system prompt per Gemma: %s",
            blocco_posizione,
        )
        if contesto_decisione.strip():
            limite_contesto = (
                9000 if solo_isola and origine == "report_afk" else 1600
            )
            system += (
                "\n\n[Contesto operativo interno, non visibile a Emi]\n"
                + contesto_decisione.strip()[:limite_contesto]
                + (
                    "\n\nQueste informazioni servono soltanto a situarti "
                    "nella scena. Non citarle come istruzioni tecniche e non "
                    "attribuirti azioni non ancora compiute."
                    if origine == "ricongiungimento" else
                    "\n\nQueste informazioni servono a comprendere la decisione "
                    "e i fatti operativi. Non citarle come istruzioni tecniche, "
                    "non nominare il Pianificatore, JSON, prompt o sistemi interni. "
                    "La risposta in chat deve essere scritta da te, Isola, con la "
                    "tua identità e la tua voce naturale. Non attribuirti azioni "
                    "non ancora compiute e non contraddire la decisione operativa."
                )
            )
        if solo_isola and origine == "report_afk":
            system += (
                "\n\n[Resoconto di un evento autonomo già concluso]\n"
                "Il contesto operativo descrive un'attività simulata dal motore, "
                "non una verifica fisica esterna. La posizione fisica e lo stato "
                "corporeo verificati restano fatti autorevoli: non affermare che "
                "siano cambiati se il sistema non lo registra. Se la frase scelta "
                "menziona una stanza o un gesto, trattala come intenzione o "
                "descrizione narrativa dell'attività, non come prova di uno "
                "spostamento o contatto fisico. Racconta ciò che il motore ha "
                "effettivamente registrato, senza negare o riscrivere la scelta."
            )

        # L'istruzione avatar va aggiunta soltanto ora: system_prompt() e'
        # gia' stato completato con memoria, posizione e contesti del turno.
        # In questo modo resta l'ultima istruzione nel system message inviato.
        usa_strumento_ritratto = (
            not solo_isola or origine == "report_afk"
        )
        system += self._istruzione_ritratto(
            usa_strumento=usa_strumento_ritratto,
            stato_corporeo=stato_corporeo,
        )
        messaggi = [{"role": "system", "content": system}]
        if solo_isola:
            if origine == "report_afk":
                istruzione_standalone = (
                    "Scrivi ora il resoconto dell'evento descritto nel contesto "
                    "operativo. In prima persona, naturale e conciso. Distingui "
                    "la scelta iniziale dall'esito registrato. Non aggiungere "
                    "fatti e non riprendere argomenti di conversazioni precedenti."
                )
            elif origine == "ricongiungimento":
                istruzione_standalone = (
                    "Ti trovi nella stessa stanza di Emi. Decidi liberamente "
                    "se hai qualcosa da dirgli in questo momento. Se preferisci "
                    "non intervenire, restituisci soltanto "
                    + _MARCATORE_SILENZIO_RICONGIUNGIMENTO
                    + ". Non devi salutare per forza né spiegare questa scelta."
                )
            elif origine == "ricerca_web_afk":
                istruzione_standalone = (
                    "Questa è una tua esplorazione autonoma in Biblioteca. "
                    "Obiettivo e spunto iniziale: " + (testo or "curiosità da approfondire") + "\n"
                    "Per prima cosa consulta elenca_ricerche_web e leggi l'indice delle "
                    "ricerche già svolte. Decidi tu semanticamente se l'interesse attuale "
                    "continua una ricerca precedente: non usare somiglianze di parole "
                    "chiave come regola automatica. Se trovi una ricerca davvero pertinente, "
                    "riprendila con riprendi_ricerca_web usando il suo ricerca_id e una "
                    "motivazione attuale; altrimenti avviane una nuova con inizia_ricerca_web. "
                    "Mantieni sempre distinto l'obiettivo iniziale dalla domanda che stai seguendo ora: "
                    "una pagina interessante o una pista laterale non equivale automaticamente a una risposta "
                    "alla domanda originaria. Nella valutazione puoi indicare se la pagina riguarda l'obiettivo "
                    "iniziale, un approfondimento o una nuova pista, senza essere obbligata a tornare indietro. "
                    "Esprimi i tuoi pensieri autentici. Poi procedi un'operazione alla volta: "                    "una ricerca restituisce un solo risultato; leggine una sola "
                    "pagina e torna a ragionare prima di scegliere il passo seguente. "
                    "Dopo ogni pagina letta, registra prima con valuta_pagina_ricerca_web "
                    "l'esito e soltanto l'informazione che ritieni effettivamente valida. "
                    "Se la pagina non è consultabile, non attribuirle informazioni. "
                    "Distingui gli indizi degli snippet dalle informazioni verificate "
                    "nel testo letto. Poi registra nel diario l'esito, ciò che hai "
                    "trovato, ciò che manca e la ragione "
                    "della scelta successiva: la riflessione deve essere tua, non "
                    "generata dal runtime. Se trovi la risposta, puoi fermarti; se "
                    "non la trovi, valuta se esiste una pagina utile successiva. "
                    "Puoi anche concludere dichiarando che non hai trovato una "
                    "risposta. Concludi la sessione quando hai deciso di fermarti."
                )
            else:
                istruzione_standalone = (
                    "Formula una risposta naturale e concisa usando il contesto "
                    "operativo fornito. Mantieni la voce di Isola, non aggiungere "
                    "fatti non presenti nel contesto e non riprendere argomenti "
                    "di conversazioni precedenti."
                )
            messaggi.append({
                "role": "user",
                "content": istruzione_standalone,
            })
        else:
            # ts resta disponibile internamente per confrontare i record,
            # ma non fa parte dello schema dei messaggi inviati al modello.
            messaggi.extend(
                {chiave: valore for chiave, valore in battuta.items() if chiave != "ts"}
                for battuta in storia
            )

        strumenti = self._elenco_strumenti()
        if solo_isola:
            if origine == "ricerca_web_afk":
                strumenti = [
                    schema for schema in strumenti
                    if (schema.get("function") or {}).get("name")
                    in _STRUMENTI_RICERCA_WEB_AFK
                ]
            elif origine == "report_afk" and strumenti:
                # Il resoconto resta isolato dalla chat e dagli strumenti
                # operativi: l'unica tool call ammessa è il metadato avatar.
                strumenti = [
                    schema for schema in strumenti
                    if (schema.get("function") or {}).get("name")
                    == TOOL_SELEZIONA_RITRATTO
                ]
            else:
                strumenti = []
        elif not abilita_handoff_operativo and strumenti:
            strumenti = [
                schema for schema in strumenti
                if (schema.get("function") or {}).get("name") != TOOL_RICHIEDI_AZIONE
            ]
        usa_strumenti = bool(strumenti) and (
            not solo_isola or origine in ("report_afk", "ricerca_web_afk")
        )

        payload: dict[str, Any] = {
            "model": self.llm.model,
            "messages": messaggi,
            "temperature": TEMPERATURA_CHAT,
            "top_k": TOP_K,
            "top_p": TOP_P,
            "min_p": MIN_P,
            # Neutralizza la penalità implicita del server: la ripetizione
            # va gestita dal contesto, senza penalizzare parole riusate.
            "repeat_penalty": 1.0,
            "max_tokens": MAX_TOKENS,
            # LM Studio restituisce prompt/completion token nel chunk finale
            # quando include_usage è attivo; il gestore conserva anche il
            # finish_reason per distinguere stop normale e limite raggiunto.
            "stream_options": {"include_usage": True},
            # Il gestore ricostruisce anche i tool_calls incrementali
            # dello stream OpenAI-compatible: non serve più disattivarlo
            # quando gli strumenti sono disponibili.
            "stream": True,
        }
        if usa_strumenti:
            payload["tools"] = strumenti

        # 3. UNA sola chiamata per giro, tramite il gestore unico.
        #    Con gli strumenti il turno puo' ripetere: il modello
        #    chiama, noi eseguiamo, poi chiediamo la risposta finale.
        esito = None
        contenuto = ""
        file_ritratto_turno = ""
        tag_chat_ritratto_turno: dict[str, str] = {}
        fase_azione_ritratto = "non_verificabile"
        soggetto_azione_ritratto = "non_verificabile"
        giri_strumenti = 0
        limite_giri_strumenti = (
            16 if origine == "ricerca_web_afk" else MAX_GIRI_STRUMENTI
        )
        ricerca_web_conclusa_turno = False
        sequenza_tool = 0
        tentativi = 0
        errore_visivo = False
        conteggio_memoryvision_verificato: Optional[int] = None
        strumento_visivo_richiesto = False
        vincolo_visivo_inserito = False
        strumento_visivo_utile = False
        strumento_non_visivo_richiesto = False
        nomi_strumenti_visivi = _STRUMENTI_VISIVI

        richiesta_conteggio_memoryvision = (
            not solo_isola
            and bool(re.search(
                r"\b(?:quante|quanti|numero|conteggio|totale|conta|contare)\b"
                r".{0,100}\b(?:immagin\w*|fot\w*|file\s+(?:immagine|visiv\w*))\b"
                r"|\b(?:immagin\w*|fot\w*)\b.{0,100}"
                r"\b(?:in tutto|complessiv\w*)\b",
                testo, re.IGNORECASE,
            ))
        )
        correzione_esplicita = bool(re.search(
            r"\b(?:no|ti correggo|hai sbagliato|sono invece|ti sbagli|non sono)\b"
            r"|\bin\s+realt[àa]|\bnon\s+[eè](?:\s|$)",
            testo, re.IGNORECASE,
        ))
        contesto_recente = " ".join(
            str(voce.get("content") or "")
            for voce in (storia[-8:] if storia else [])
        )
        correzione_conteggio_memoryvision = (
            not solo_isola
            and correzione_esplicita
            and bool(re.search(r"\d+", testo))
            and bool(re.search(
                r"\b(?:immagin\w*|fot\w*|memoryvision|diario\s+visiv\w*)\b",
                testo + " " + contesto_recente,
                re.IGNORECASE,
            ))
        )
        richiesta_conteggio_memoryvision = (
            richiesta_conteggio_memoryvision or correzione_conteggio_memoryvision
        )

        # Le domande sul contenuto delle immagini sono distinte dal conteggio
        # e dal semplice controllo delle nuove aggiunte.
        tema_richiesta_visiva = ""
        riferimento_memoryvision = bool(re.search(
            r"\b(?:immagin\w*|fot\w*|diario\s+visiv\w*|memoryvision)\b",
            testo, re.IGNORECASE,
        ))
        if (
            not solo_isola
            and not richiesta_conteggio_memoryvision
            and riferimento_memoryvision
        ):
            match_tema_visivo = re.search(
                r"\b(?:dove|in cui|nelle quali|nei quali)\s+(?:si\s+)?"
                r"(?:vede|vedono|nota|notano|trova|trovano|compare|compaiono|"
                r"appare|appaiono|raffigura|raffigurano|mostra|mostrano)\s+"
                r"(?:(?:un[oa]?|il|lo|la|i|gli|le|dei|degli|delle|del|della)\s+)?"
                r"([^,.!?;]+)",
                testo, re.IGNORECASE,
            )
            if match_tema_visivo:
                tema_richiesta_visiva = " ".join(match_tema_visivo.group(1).strip().split())
                tema_richiesta_visiva = re.sub(
                    r"^(?:un[oa]?|il|lo|la|i|gli|le|dei|degli|delle|del|della)\s+",
                    "", tema_richiesta_visiva, flags=re.IGNORECASE,
                ).strip()
            else:
                match_tema_visivo = re.search(
                    r"\b(?:immagin\w*|fot\w*)\s+(?:di|con)\s+"
                    r"(?:(?:un[oa]?|il|lo|la|i|gli|le|dei|degli|delle|del|della)\s+)?"
                    r"([^,.!?;]+)",
                    testo, re.IGNORECASE,
                )
                if match_tema_visivo:
                    tema_richiesta_visiva = " ".join(match_tema_visivo.group(1).strip().split())
            tema_richiesta_visiva = re.sub(
                r"\s+(?:nel|nella|nei|nelle|in)\s+(?:diario\s+visivo|memoryvision)$",
                "", tema_richiesta_visiva, flags=re.IGNORECASE,
            ).strip()
        richiesta_controllo_nuove_immagini = (
            not solo_isola
            and "controlla_nuove_immagini_memoryvision" in self.strumenti
            and (
                richiesta_conteggio_memoryvision
                or bool(re.search(
                    r"\b(?:(?:controlla|controllare|verifica|verificare|guarda|puoi\s+controllare|puoi\s+verificare)\b.{0,100}\bnuov\w*\s+immagin\w*|\bci\s+sono\b.{0,60}\bnuov\w*\s+immagin\w*|\bnuov\w*\s+immagin\w*.{0,50}\b(?:memoryvision|memoria)\b)",
                    testo, re.IGNORECASE,
                ))
            )
        )

        richiesta_ricerca_contenuto_memoryvision = (
            bool(tema_richiesta_visiva)
            and not richiesta_controllo_nuove_immagini
            and "check_visual_memories" in self.strumenti
        )

        if richiesta_conteggio_memoryvision and not richiesta_controllo_nuove_immagini:
            out.update({
                "eseguito": True,
                "risposta": "In questo momento non posso verificare il conteggio del Diario Visivo perché lo strumento d'inventario non è disponibile.",
                "motivo": "strumento inventario MemoryVision non disponibile",
            })
            return out
        # Le richieste autobiografiche attivano una ricerca deterministica.
        # Le parole chiave sono cercate separatamente: gli archivi usano
        # ricerche per sottostringa e non supportano una query AND semantica.
        richiesta_storico_web = bool(
            not solo_isola
            and "elenca_ricerche_web_concluse" in self.strumenti
            and re.search(
                r"\b(?:quali|elenc(?:o|ami|are)|list(?:a|ami|are)|tutte|"
                r"quante|quanti)\b.{0,120}\b(?:ricerc\w*|ricerch\w*|"
                r"attivit[àa]\s+web)\b|"
                r"\b(?:ricerc\w*|ricerch\w*)\b.{0,120}\b"
                r"(?:conclu[sd]e?|terminat\w*|completat\w*|svolte|"
                r"effettuate|fatte|hai\s+fatto)\b|"
                r"\b(?:ti\s+ricordi|ricordi|ricordare)\b.{0,100}\b"
                r"(?:ricerc\w*|ricerch\w*)\b.{0,80}\b"
                r"(?:web|online|internet|ieri|settimana|mese|giorn\w*)\b|"
                r"\b(?:ieri|l['’]altro\s+ieri|settimana\s+scorsa|"
                r"mese\s+scorso|ultim\w*\s+(?:giorn\w*|settimana|mese))\b"
                r".{0,100}\b(?:ricerc\w*|ricerch\w*)\b",
                testo, re.IGNORECASE,
            )
        )
        richiesta_memoria = (
            not solo_isola
            and not richiesta_controllo_nuove_immagini
            and not richiesta_storico_web
            and bool(re.search(
                r"\b(?:ti\s+ricordi|te\s+lo\s+ricordi|non\s+ricordi|"
                r"ricord(?:i|o|ami|armi)|ti\s+viene\s+in\s+mente|"
                r"memoria|memorie|diari|diario|conversazione\s+passata|"
                r"conversazioni\s+passate|cosa\s+abbiamo\s+parlato|"
                r"di\s+cosa\s+parlavamo|che\s+abbiamo\s+fatto|"
                r"l['’]altra\s+volta|la\s+settimana\s+scorsa|"
                r"settimana\s+scorsa|l['’]ultima\s+volta|"
                r"qualche\s+giorno\s+fa|giorni\s+fa|ieri|l['’]altro\s+ieri|"
                r"riprendiamo\s+(?:il\s+)?discorso)\b",
                testo, re.IGNORECASE,
            ))
        )
        if richiesta_memoria:
            parole = re.findall(r"[\wàèéìòù]+", testo.lower())
            stopwords = _STOPWORDS_RICERCA_MEMORIA
            termini = list(dict.fromkeys(
                p for p in parole
                if p not in stopwords and len(p) > 2 and not p.isdigit()
            ))[:3]
            # Una frase tematica viene scomposta in parole indipendenti,
            # non passata come sottostringa contigua all'archivio.
            tema = re.search(
                r"\bparlat[oi]\s+(?:di|della|del|dell['’]|sulla|sul|su)\s+([^,.!?]+)",
                testo, re.IGNORECASE,
            )
            if tema:
                parole_tema = re.findall(
                    r"[\wàèéìòù]+", tema.group(1).lower()
                )
                termini_tema = [
                    p for p in parole_tema
                    if p not in stopwords and len(p) > 2 and not p.isdigit()
                ]
                if termini_tema:
                    termini = list(dict.fromkeys(termini_tema))[:3]

            # Le date esplicite e i riferimenti a ieri/l'altro ieri
            # diventano filtri temporali, non parole da cercare nel testo.
            data_memoria = ""
            data_richiesta_non_valida = False
            data_esplicita = re.search(
                r"\b(?:\d{1,2}-\d{1,2}-\d{4}|\d{4}-\d{2}-\d{2})\b",
                testo,
            )
            if data_esplicita:
                data_bruta = data_esplicita.group(0)
                formato = "%Y-%m-%d" if len(data_bruta.split("-")[0]) == 4 else "%d-%m-%Y"
                try:
                    data_memoria = datetime.strptime(data_bruta, formato).date().isoformat()
                except ValueError:
                    # Non degradare una data esplicita impossibile a ricerca generica.
                    data_memoria = ""
                    data_richiesta_non_valida = True
            else:
                mesi = {
                    "gennaio": 1, "febbraio": 2, "marzo": 3, "aprile": 4,
                    "maggio": 5, "giugno": 6, "luglio": 7, "agosto": 8,
                    "settembre": 9, "ottobre": 10, "novembre": 11, "dicembre": 12,
                }
                data_naturale = re.search(
                    r"\b(\d{1,2})\s+(" + "|".join(mesi) + r")\s+(\d{4})\b",
                    testo, re.IGNORECASE,
                )
                if data_naturale:
                    try:
                        data_memoria = datetime(
                            int(data_naturale.group(3)),
                            mesi[data_naturale.group(2).lower()],
                            int(data_naturale.group(1)),
                        ).date().isoformat()
                    except ValueError:
                        data_memoria = ""
                        data_richiesta_non_valida = True
            if not data_richiesta_non_valida and not data_memoria and re.search(r"\bl['’]altro\s+ieri\b", testo, re.IGNORECASE):
                data_memoria = (datetime.now().date() - timedelta(days=2)).isoformat()
            elif not data_richiesta_non_valida and not data_memoria and re.search(r"\bieri\b", testo, re.IGNORECASE):
                data_memoria = (datetime.now().date() - timedelta(days=1)).isoformat()

            chiamate_preliminari = []
            risultati_memoria = []

            def _consulta_memoria_obbligatoria(nome: str, argomenti: dict) -> str:
                nonlocal sequenza_tool
                sequenza_tool += 1
                tool_id = f"isola-memory-{time.time_ns()}-{sequenza_tool}"
                chiamate_preliminari.append({
                    "id": tool_id,
                    "type": "function",
                    "function": {
                        "name": nome,
                        "arguments": json.dumps(argomenti, ensure_ascii=False),
                    },
                })
                if tool_event_callback is not None:
                    try:
                        tool_event_callback({
                            "tool_call_id": tool_id, "name": nome,
                            "status": "ATTEMPT", "sequence": sequenza_tool,
                        })
                    except Exception:  # noqa: BLE001
                        LOGGER.debug("Callback memoria preliminare fallito", exc_info=True)
                if tool_call_callback is not None:
                    try:
                        tool_call_callback(nome)
                    except Exception:  # noqa: BLE001
                        LOGGER.debug("Callback nome memoria preliminare fallito", exc_info=True)
                return self.esegui_strumento(
                    nome, argomenti,
                    tool_event_callback=tool_event_callback,
                    tool_call_id=tool_id, sequence=sequenza_tool,
                )

            caratteri_memoria_usati = 0

            def _aggiungi_ricerca(nome: str, argomenti: dict) -> str:
                nonlocal caratteri_memoria_usati
                if data_richiesta_non_valida:
                    return ""
                residuo_totale = MAX_CARATTERI_RICERCA_MEMORIA - caratteri_memoria_usati
                residuo = min(
                    residuo_totale, MAX_CARATTERI_PER_RICERCA_MEMORIA
                )
                if residuo <= 0:
                    return ""
                risultato = _consulta_memoria_obbligatoria(nome, argomenti)
                risultato = str(risultato or "")
                if len(risultato) > residuo:
                    limite_raggiunto = (
                        "complessivo" if residuo_totale <= MAX_CARATTERI_PER_RICERCA_MEMORIA
                        else "per singola ricerca"
                    )
                    suffisso = (
                        "\n[Risultato abbreviato: raggiunto il limite "
                        + limite_raggiunto + " del recupero memoria.]"
                    )
                    risultato = risultato[:max(0, residuo - len(suffisso))] + suffisso[:residuo]
                caratteri_memoria_usati += len(risultato)
                risultati_memoria.append((nome, risultato))
                return risultato

            # Inizializza prima di ogni utilizzo: anche una richiesta
            # mnemonica generica può non produrre termini di ricerca.
            parole_ricerca = termini

            # L'elenco dei diari è utile come orientamento soltanto quando
            # non esistono termini specifici da cercare. Evita una lettura
            # ampia e spesso ridondante nelle richieste tematiche.
            if not parole_ricerca and "list_memories" in self.strumenti:
                _aggiungi_ricerca("list_memories", {})

            # Ogni parola viene cercata separatamente in entrambi gli archivi
            # correnti. Il limite mantiene contenuto il numero di chiamate.
            if "ricordi" in self.strumenti:
                if parole_ricerca:
                    for parola in parole_ricerca:
                        if caratteri_memoria_usati >= MAX_CARATTERI_RICERCA_MEMORIA:
                            break
                        _aggiungi_ricerca(
                            "ricordi",
                            {"limite": 100, "query": parola, "data": data_memoria},
                        )
                elif caratteri_memoria_usati < MAX_CARATTERI_RICERCA_MEMORIA:
                    _aggiungi_ricerca(
                        "ricordi", {"limite": 100, "query": "", "data": data_memoria}
                    )
            if "find_memory_by_keyword" in self.strumenti:
                for parola in parole_ricerca:
                    if caratteri_memoria_usati >= MAX_CARATTERI_RICERCA_MEMORIA:
                        break
                    _aggiungi_ricerca(
                        "find_memory_by_keyword", {"query": parola}
                    )

            # Legge integralmente i diari trovati, senza duplicare file.
            nomi_diari = []
            diari_letti = 0
            for nome, risultato in risultati_memoria:
                if nome == "find_memory_by_keyword":
                    nomi_diari.extend(re.findall(
                        r"discussione_\d{1,2}-\d{1,2}-\d{4}_\d+\.md",
                        risultato,
                    ))
            for nome_file in dict.fromkeys(nomi_diari):
                if caratteri_memoria_usati >= MAX_CARATTERI_RICERCA_MEMORIA:
                    break
                if diari_letti >= 3:
                    break
                if "read_log_file" not in self.strumenti:
                    break
                _aggiungi_ricerca(
                    "read_log_file", {"data": nome_file}
                )
                diari_letti += 1

            def _ha_riscontri_correnti() -> bool:
                for nome, risultato in risultati_memoria:
                    testo_risultato = str(risultato or "").strip().casefold()
                    if nome == "ricordi":
                        # Senza parole chiave o data, le ultime battute
                        # non provano che il ricordo richiesto sia stato trovato.
                        if not parole_ricerca and not data_memoria:
                            continue
                        if testo_risultato and not testo_risultato.startswith((
                            "nessuna corrispondenza",
                            "la memoria di isola e' vuota",
                            "la memoria di isola è vuota",
                            "memoria non leggibile",
                            "nessun ricordo per",
                        )):
                            return True
                    elif nome == "find_memory_by_keyword":
                        if testo_risultato.startswith("ecco i frammenti di memoria trovati"):
                            return True
                    elif nome == "read_log_file":
                        if testo_risultato.startswith("contenuto del file"):
                            return True
                return False

            # Fallback automatico all'archivio storico OWUI: non serve che
            # Emi sappia nominare la migrazione. Si attiva se le fonti
            # correnti non hanno trovato riscontri, oppure per date di anni
            # precedenti, che possono appartenere all'archivio pre-migrazione.
            anni = [
                int(a) for a in re.findall(r"\b(?:19|20)\d{2}\b", testo)
            ]
            data_storica = any(a < datetime.now().year for a in anni)
            if (
                "ricordi_webui" in self.strumenti
                and (not _ha_riscontri_correnti() or data_storica)
            ):
                if parole_ricerca:
                    for parola in parole_ricerca:
                        if caratteri_memoria_usati >= MAX_CARATTERI_RICERCA_MEMORIA:
                            break
                        _aggiungi_ricerca(
                            "ricordi_webui",
                            {"limite": 100, "query": parola, "data": data_memoria},
                        )
                elif caratteri_memoria_usati < MAX_CARATTERI_RICERCA_MEMORIA:
                    _aggiungi_ricerca(
                        "ricordi_webui",
                        {"limite": 100, "query": "", "data": data_memoria},
                    )

            if chiamate_preliminari:
                # Le istruzioni vengono prima della sequenza tool-call, non
                # dopo i risultati: il modello le riceve nel corretto ordine.
                _aggiungi_istruzione_system(messaggi, (
                        "RECUPERO AUTOBIOGRAFICO: confronta tutti i risultati "
                        "prima di rispondere. Il budget è limitato: alcuni "
                        "risultati possono essere abbreviati o non consultati. "
                        "Le parole chiave sono state cercate separatamente: "
                        "valuta insieme i risultati. ricordi legge isola.db; "
                        "find_memory_by_keyword cerca nei diari e restituisce "
                        "frammenti; read_log_file restituisce il documento "
                        "completo; ricordi_webui consulta le conversazioni "
                        "precedenti alla migrazione; list_memories elenca i "
                        "file ma non prova che un ricordo sia stato trovato. "
                        "Distingui fonti consultate e non consultate. Non "
                        "attribuire contenuti a fonti non lette né dichiarare "
                        "letto un diario completo senza il relativo risultato."
                    ))
                messaggi.append({
                    "role": "assistant", "content": None,
                    "tool_calls": chiamate_preliminari,
                })
                for (nome, risultato), chiamata in zip(
                    risultati_memoria, chiamate_preliminari
                ):
                    messaggi.append({
                        "role": "tool",
                        "tool_call_id": chiamata["id"],
                        "name": nome,
                        "content": risultato,
                    })
                payload["messages"] = messaggi
            elif data_richiesta_non_valida:
                _aggiungi_istruzione_system(messaggi, (
                        "La data richiesta da Emi non esiste nel calendario. "
                        "Non hai consultato alcun archivio per questa richiesta "
                        "e non devi cercare senza filtro temporale, inventare "
                        "ricordi o sostituire la data con un altro giorno. "
                        "Chiedi a Emi di correggere la data prima di rispondere "
                        "sul ricordo richiesto."
                    ))
                payload["messages"] = messaggi
                # Il prompt da solo non impedisce a Gemma di invocare i tool
                # autonomamente: rimuovi dal payload ogni strumento di lettura
                # della memoria per chiudere il bypass della data non valida.
                strumenti_recupero_memoria = {
                    "ricordi", "ricordi_webui", "find_memory_by_keyword",
                    "list_memories", "read_log_file", "check_visual_memories",
                }
                strumenti_disponibili = [
                    strumento for strumento in payload.get("tools", [])
                    if (
                        (strumento.get("function") or {}).get("name")
                        not in strumenti_recupero_memoria
                    )
                ]
                if strumenti_disponibili:
                    payload["tools"] = strumenti_disponibili
                else:
                    payload.pop("tools", None)

        # Un nome immagine reale e univoco in MemoryVision attiva la
        # lettura dei pixel senza affidarsi alla scelta di tool-calling
        # di Gemma. La chiamata usa comunque il normale esecutore, audit
        # ed eventi UI, poi il risultato torna al modello per la risposta.
        immagini_memoryvision = (
            self._elenco_immagini_memoryvision()
            if not solo_isola and "identify_image" in self.strumenti
            else []
        )
        immagine_menzionata = (
            self._immagine_memoryvision_menzionata(
                testo, immagini_memoryvision
            )
            if immagini_memoryvision
            else None
        )
        immagine_followup = (
            self._ultima_immagine_memoryvision
            if (
                not solo_isola
                and not immagine_menzionata
                and self._ultima_immagine_memoryvision
                and "identify_image" in self.strumenti
                and self._messaggio_riferisce_immagine(testo)
            )
            else None
        )
        target_immagine_turno = immagine_menzionata or immagine_followup
        osservazione_immagine_turno = ""
        richiesta_immagine_forzata = None
        if target_immagine_turno:
            richiesta_immagine_forzata = [{
                "id": f"memoryvision-{time.time_ns()}",
                "type": "function",
                "function": {
                    "name": "identify_image",
                    "arguments": json.dumps(
                        {
                            "target": target_immagine_turno,
                            "domanda": testo,
                        },
                        ensure_ascii=False,
                    ),
                },
            }]
            LOGGER.info(
                "Analisi MemoryVision attivata: immagine=%s, origine=%s",
                target_immagine_turno,
                "nome esplicito" if immagine_menzionata else "follow-up visivo",
            )

        if (
            richiesta_ricerca_contenuto_memoryvision
            and not target_immagine_turno
        ):
            richiesta_immagine_forzata = [{
                "id": f"memoryvision-search-{time.time_ns()}",
                "type": "function",
                "function": {
                    "name": "check_visual_memories",
                    "arguments": json.dumps(
                        {"query_topic": tema_richiesta_visiva},
                        ensure_ascii=False,
                    ),
                },
            }]
            _aggiungi_istruzione_system(messaggi, (
                    "RICERCA TEMATICA MEMORYVISION: hai ricevuto il risultato "
                    "della consultazione obbligatoria per il tema richiesto. "
                    "Distingui le note testuali preesistenti dalle nuove "
                    "osservazioni dirette dei pixel. Se il risultato segnala "
                    "analisi rinviate, la ricerca è parziale: non affermare "
                    "che il soggetto non compare in nessuna immagine. "
                    "Riporta i nomi dei file pertinenti solo se restituiti "
                    "dallo strumento; non rispondere con il conteggio totale."
                ))
            LOGGER.info(
                "Ricerca tematica MemoryVision forzata: tema=%s",
                tema_richiesta_visiva,
            )

        if richiesta_storico_web:
            richiesta_immagine_forzata = [{
                "id": f"web-history-{time.time_ns()}",
                "type": "function",
                "function": {
                    "name": "elenca_ricerche_web_concluse",
                    "arguments": "{}",
                },
            }]
            _aggiungi_istruzione_system(messaggi, (
                    "STORICO RICERCHE WEB: hai ricevuto l'archivio completo "
                    "delle ricerche concluse. Rispondi usando esclusivamente "
                    "le voci e i campi restituiti dallo strumento. Per un "
                    "periodo richiesto filtra le date documentate; se non "
                    "risultano voci nel periodo, dichiaralo. Non inventare "
                    "titoli, ricerche, date o risultati e non usare la memoria "
                    "autobiografica come sostituto dell'archivio."
                ))
            LOGGER.info("Consultazione storica Web forzata dalla richiesta di Emi")

        if richiesta_controllo_nuove_immagini and not target_immagine_turno:
            richiesta_immagine_forzata = [{
                "id": f"memoryvision-check-{time.time_ns()}",
                "type": "function",
                "function": {
                    "name": "controlla_nuove_immagini_memoryvision",
                    "arguments": "{}",
                },
            }]
            LOGGER.info("Controllo esplicito dell'inventario MemoryVision richiesto da Emi")

        while tentativi <= limite_giri_strumenti + 1:
            tentativi += 1
            chiamata_immagine_forzata = richiesta_immagine_forzata is not None
            if chiamata_immagine_forzata:
                richieste_forzate = richiesta_immagine_forzata
                richiesta_immagine_forzata = None
                esito = {
                    "message": {
                        "content": "",
                        "tool_calls": richieste_forzate,
                    },
                    "finish_reason": "tool_calls",
                }
            else:
                if origine == "ricerca_web_afk" and usa_strumenti:
                    if ricerca_web_conclusa_turno or giri_strumenti >= limite_giri_strumenti:
                        payload.pop("tools", None)
                    else:
                        if giri_strumenti >= 15:
                            nomi_ammessi = {"concludi_ricerca_web"}
                        elif giri_strumenti >= 14:
                            nomi_ammessi = {
                                "aggiorna_pensieri_ricerca_web", "concludi_ricerca_web"
                            }
                        else:
                            nomi_ammessi = _STRUMENTI_RICERCA_WEB_AFK
                        payload["tools"] = [
                            schema for schema in strumenti
                            if (schema.get("function") or {}).get("name") in nomi_ammessi
                        ]
                opzioni_stream = {}
                if token_callback is not None:
                    opzioni_stream["on_token"] = token_callback
                priorita_turno = (
                    PRIORITA_PENSIERO
                    if origine == "ricerca_web_afk" else PRIORITA_CHAT
                )
                esito = self.llm.esegui(
                    payload, priorita_turno,
                    stream=payload["stream"], cancel_check=cancel_check,
                    **opzioni_stream,
                )
            if not esito:
                out["motivo"] = (
                    "nessuna risposta dal modello (annullata, "
                    "irraggiungibile o errore)"
                )
                return out

            messaggio = esito.get("message") or {}
            richieste = messaggio.get("tool_calls") or []
            if origine == "ricerca_web_afk":
                # Una sola operazione per risposta: Gemma riceve il risultato
                # e può valutarlo prima di scegliere la pagina successiva.
                richieste = [
                    richiesta for richiesta in richieste
                    if str((richiesta.get("function") or {}).get("name") or "")
                    in _STRUMENTI_RICERCA_WEB_AFK
                ][:1]

            # La selezione del ritratto è metadato terminale della stessa
            # generazione. Non esegue un handler e non provoca un secondo
            # turno LLM: file e interpretazione dei cinque parametri vengono
            # passati alla UI come marker JSON, rimosso dal flusso visibile.
            richieste_ritratto = [
                richiesta for richiesta in richieste
                if str((richiesta.get("function") or {}).get("name") or "")
                == TOOL_SELEZIONA_RITRATTO
            ]
            if richieste_ritratto:
                for richiesta_ritratto in richieste_ritratto:
                    funzione_ritratto = richiesta_ritratto.get("function") or {}
                    try:
                        argomenti_ritratto = self._decodifica_argomenti_tool(
                            funzione_ritratto.get("arguments")
                        )
                    except (json.JSONDecodeError, TypeError, ValueError):
                        argomenti_ritratto = {}
                    file_ritratto = str(
                        argomenti_ritratto.get("file") or ""
                    ).strip()
                    campi_tag_ritratto = ("occhi", "bocca", "mano", "oggetto", "azione")
                    tag_chat = {}
                    for campo in campi_tag_ritratto:
                        valore = str(argomenti_ritratto.get(campo) or "non specificato").strip()
                        if not valore or len(valore) > 60 or any(ch in valore for ch in "\r\n]"):
                            valore = "non specificato"
                        tag_chat[campo] = valore
                    fasi_azione = {"intenzione", "preparazione", "in_corso", "conclusa", "nessuna_azione_fisica", "non_verificabile"}
                    soggetti_azione = {"isola", "emi", "entrambi", "nessuno", "non_verificabile"}
                    fase_azione = str(argomenti_ritratto.get("fase_azione") or "non_verificabile").strip().lower()
                    soggetto_azione = str(argomenti_ritratto.get("soggetto_azione") or "non_verificabile").strip().lower()
                    if fase_azione not in fasi_azione:
                        fase_azione = "non_verificabile"
                    if soggetto_azione not in soggetti_azione:
                        soggetto_azione = "non_verificabile"
                    inventario_ritratti = {
                        str(nome).strip()
                        for nome in getattr(self, "ritratti_disponibili", [])
                        if str(nome).strip()
                    }
                    if (
                        file_ritratto
                        and file_ritratto in inventario_ritratti
                        and Path(file_ritratto).name == file_ritratto
                        and Path(file_ritratto).suffix.lower()
                        in {".jpg", ".jpeg", ".png"}
                        and not any(carattere in file_ritratto for carattere in "\r\n]")
                    ):
                        file_ritratto_turno = file_ritratto
                        tag_chat_ritratto_turno = tag_chat
                        fase_azione_ritratto = fase_azione
                        soggetto_azione_ritratto = soggetto_azione
                        self.ultimo_ritratto_selezionato = file_ritratto
                        LOGGER.info(
                            "Nome file ritratto ricevuto da Gemma4: %s "
                            "fase_azione=%s soggetto=%s",
                            file_ritratto, fase_azione, soggetto_azione,
                        )
                    else:
                        LOGGER.warning(
                            "Tool seleziona_ritratto senza un nome file valido"
                        )
                richieste = [
                    richiesta for richiesta in richieste
                    if str((richiesta.get("function") or {}).get("name") or "")
                    != TOOL_SELEZIONA_RITRATTO
                ]

            # Porta operativa: la tool call è soltanto una richiesta di
            # valutazione. Non esegue handler né azioni; il Controllore
            # riceve il messaggio originale e lo sottopone al Pianificatore.
            handoff = next(
                (
                    richiesta for richiesta in richieste
                    if str((richiesta.get("function") or {}).get("name") or "")
                    == TOOL_RICHIEDI_AZIONE
                ),
                None,
            )
            if handoff is not None and abilita_handoff_operativo:
                funzione = handoff.get("function") or {}
                raw_argomenti = funzione.get("arguments")
                argomenti_validi = True
                try:
                    argomenti_handoff = self._decodifica_argomenti_tool(raw_argomenti)
                except (json.JSONDecodeError, TypeError, ValueError):
                    argomenti_handoff = {}
                    argomenti_validi = False
                # Una conclusione corporea esplicita nello stesso turno
                # precede il movimento consegnato al Controllore. Nessun
                # altro strumento viene eseguito insieme all'handoff.
                for richiesta_stato in richieste:
                    funzione_stato = richiesta_stato.get("function") or {}
                    if str(funzione_stato.get("name") or "") != "aggiorna_interazione_corporea":
                        continue
                    try:
                        argomenti_stato = self._decodifica_argomenti_tool(
                            funzione_stato.get("arguments")
                        )
                    except (json.JSONDecodeError, TypeError, ValueError):
                        continue
                    if str(argomenti_stato.get("stato") or "").strip().lower() != "termina":
                        continue
                    sequenza_tool += 1
                    id_stato = str(richiesta_stato.get("id") or "")
                    try:
                        self.esegui_strumento(
                            "aggiorna_interazione_corporea",
                            argomenti_stato,
                            tool_event_callback=tool_event_callback,
                            tool_call_id=id_stato,
                            sequence=sequenza_tool,
                        )
                        if tool_call_callback is not None:
                            tool_call_callback("aggiorna_interazione_corporea")
                    except Exception:  # noqa: BLE001 — l'handoff deve comunque proseguire
                        LOGGER.exception("Conclusione corporea pre-handoff fallita")
                inizio_handoff = time.perf_counter()
                self._registra_audit(
                    TOOL_RICHIEDI_AZIONE, argomenti_handoff, "HANDOFF",
                    "proposta consegnata al Controllore; nessuna azione eseguita",
                    inizio_handoff,
                )
                sequenza_tool += 1
                tool_id = str(handoff.get("id") or "")
                if len(richieste) > 1:
                    LOGGER.warning(
                        "Handoff operativo insieme ad altre tool call: "
                        "è stata consentita soltanto l'eventuale conclusione "
                        "esplicita dello stato corporeo; gli altri strumenti "
                        "non vengono eseguiti in questo turno"
                    )
                if tool_call_callback is not None:
                    try:
                        tool_call_callback(TOOL_RICHIEDI_AZIONE)
                    except Exception:  # noqa: BLE001
                        LOGGER.debug("Callback handoff operativo fallito", exc_info=True)
                if tool_event_callback is not None:
                    for stato_tool in ("ATTEMPT", "RETURNED"):
                        try:
                            tool_event_callback({
                                "tool_call_id": tool_id,
                                "name": TOOL_RICHIEDI_AZIONE,
                                "status": stato_tool,
                                "sequence": sequenza_tool,
                            })
                        except Exception:  # noqa: BLE001
                            LOGGER.debug("Evento handoff operativo fallito", exc_info=True)
                if stream_reset_callback is not None:
                    try:
                        stream_reset_callback()
                    except Exception:  # noqa: BLE001
                        LOGGER.debug("Reset stream handoff fallito", exc_info=True)
                out.update({
                    "handoff_operativo": True,
                    "handoff_argomenti_validi": argomenti_validi,
                    "_richiesta_operativa": argomenti_handoff,
                    "_contesto_autobiografico": autobiografia,
                    "motivo": "richiesta operativa consegnata al Controllore",
                    "strumenti": 1,
                })
                return out

            if not richieste:
                # risposta finale in testo
                contenuto = (messaggio.get("content") or "").strip()
                break

            # --- il modello ha chiamato uno strumento ---
            # Un eventuale testo emesso prima della tool call era soltanto
            # provvisorio: non va confuso con la risposta finale.
            if (
                stream_reset_callback is not None
                and not chiamata_immagine_forzata
            ):
                try:
                    stream_reset_callback()
                except Exception:  # noqa: BLE001 — la UI non blocca il ciclo tool
                    LOGGER.debug("Reset stream UI fallito", exc_info=True)
            giri_strumenti += 1
            out["strumenti"] = out.get("strumenti", 0) + len(richieste)
            messaggi.append({
                "role": "assistant",
                "content": None,
                "tool_calls": richieste,
            })
            for richiesta in richieste:
                funzione = richiesta.get("function") or {}
                nome = funzione.get("name") or ""
                if nome in nomi_strumenti_visivi:
                    strumento_visivo_richiesto = True
                else:
                    strumento_non_visivo_richiesto = True
                sequenza_tool += 1
                tool_call_id = str(richiesta.get("id") or "")

                def notifica_evento_tool(stato: str) -> None:
                    if tool_event_callback is None:
                        return
                    try:
                        tool_event_callback({
                            "tool_call_id": tool_call_id,
                            "name": str(nome or ""),
                            "status": str(stato),
                            "sequence": sequenza_tool,
                        })
                    except Exception:  # noqa: BLE001 — non blocca il ciclo tool
                        LOGGER.debug("Callback evento strumento fallito", exc_info=True)

                if cancel_check is not None and cancel_check():
                    out["motivo"] = "turno annullato prima dell'esecuzione dello strumento"
                    return out
                notifica_evento_tool("ATTEMPT")
                if tool_call_callback is not None:
                    try:
                        tool_call_callback(str(nome or ""))
                    except Exception:  # noqa: BLE001 — il callback non blocca i tool
                        LOGGER.debug("Callback chiamata strumento fallito", exc_info=True)

                inizio_validazione = time.perf_counter()
                raw_argomenti = funzione.get("arguments")
                try:
                    argomenti = self._decodifica_argomenti_tool(raw_argomenti)
                except (json.JSONDecodeError, TypeError, ValueError) as errore:
                    dettaglio = (
                        f"argomenti JSON non validi: {type(errore).__name__}"
                    )
                    self._registra_audit(
                        nome, raw_argomenti, "INVALID_ARGS", dettaglio, inizio_validazione
                    )
                    risultato = json.dumps(
                        {"errore": dettaglio,
                         "suggerimento": "Invia gli argomenti come oggetto JSON valido."},
                        ensure_ascii=False,
                    )
                    notifica_evento_tool("INVALID_ARGS")
                else:
                    target_richiesto = str(argomenti.get("target") or "").strip()
                    immagine_richiesta = (
                        self._immagine_memoryvision_menzionata(target_richiesto, immagini_memoryvision)
                        if nome == "identify_image" and target_richiesto
                        else None
                    )
                    if (
                        nome == "identify_image"
                        and osservazione_immagine_turno
                        and immagine_richiesta
                        and target_immagine_turno
                        and immagine_richiesta.casefold() == target_immagine_turno.casefold()
                    ):
                        # Gemma ha richiesto una seconda volta la stessa immagine
                        # già osservata in questo turno: restituiamo lo stesso
                        # risultato senza ripetere la chiamata multimodale.
                        risultato = osservazione_immagine_turno
                        self._registra_audit(
                            nome, argomenti, "RETURNED",
                            "riuso osservazione già ottenuta nel turno",
                            inizio_validazione,
                        )
                        notifica_evento_tool("RETURNED")
                    else:
                        risultato = self.esegui_strumento(
                            nome, argomenti,
                            tool_event_callback=tool_event_callback,
                            tool_call_id=tool_call_id,
                            sequence=sequenza_tool,
                        )
                if cancel_check is not None and cancel_check():
                    out["motivo"] = "turno annullato durante l'esecuzione dello strumento"
                    return out
                if nome == "controlla_nuove_immagini_memoryvision" and richiesta_conteggio_memoryvision:
                    testo_inventario = str(risultato or "")
                    match_conteggio = re.search(
                        r"(?:Immagini attualmente presenti:\s*|Sono presenti\s+)(\d+)(?:\s+immagini)?",
                        testo_inventario,
                        re.IGNORECASE,
                    )
                    if match_conteggio:
                        conteggio_memoryvision_verificato = int(match_conteggio.group(1))

                if (
                    nome == "identify_image"
                    and isinstance(risultato, str)
                    and risultato.startswith("OSSERVAZIONE DIRETTA DEI PIXEL")
                ):
                    osservazione_immagine_turno = risultato
                    immagine_osservata = immagine_richiesta
                    if immagine_osservata:
                        self._ultima_immagine_memoryvision = immagine_osservata
                        target_immagine_turno = immagine_osservata
                if origine == "ricerca_web_afk" and nome == "concludi_ricerca_web":
                    try:
                        dati_conclusione = json.loads(risultato) if isinstance(risultato, str) else {}
                        ricerca_web_conclusa_turno = (
                            isinstance(dati_conclusione, dict)
                            and dati_conclusione.get("stato") == "CONCLUSA"
                        )
                    except (TypeError, json.JSONDecodeError):
                        ricerca_web_conclusa_turno = False
                if (
                    origine == "ricerca_web_afk"
                    and isinstance(risultato, str)
                    and nome in _STRUMENTI_RICERCA_WEB_AFK
                ):
                    try:
                        dati_tool = json.loads(risultato)
                        # Alcuni strumenti restituiscono liste (per esempio
                        # l'indice delle ricerche): non convertirle né trattarle
                        # come dizionari, così il loro contenuto resta intatto.
                        if isinstance(dati_tool, dict):
                            promemoria = dati_tool.get("promemoria_ricerca")
                            if isinstance(promemoria, str):
                                dati_tool["promemoria_ricerca"] = (
                                    promemoria + f" | Operazioni residue: "
                                    f"{max(0, limite_giri_strumenti - giri_strumenti)}/"
                                    f"{limite_giri_strumenti}."
                                )
                                risultato = json.dumps(dati_tool, ensure_ascii=False)
                    except (TypeError, json.JSONDecodeError):
                        pass
                errore_tool_visivo = self._errore_risultato_visivo(
                    nome, risultato
                )
                if errore_tool_visivo:
                    errore_visivo = True
                    if nome == "identify_image":
                        # Non mantenere un riferimento che ha appena fallito:
                        # il file potrebbe essere stato rinominato o rimosso.
                        self._ultima_immagine_memoryvision = None
                    risultato = (
                        "ANALISI VISIVA NON RIUSCITA. Non è stata ottenuta "
                        "un'osservazione dei pixel da questo strumento. "
                        "Non descrivere né dedurre il contenuto dell'immagine."
                    )
                elif nome in nomi_strumenti_visivi:
                    strumento_visivo_utile = True

                # Ogni tool_call riceve sempre il proprio messaggio di
                # ritorno: un errore parziale non annulla gli altri risultati.
                messaggi.append({
                    "role": "tool",
                    "tool_call_id": richiesta.get("id") or "",
                    "name": nome,
                    "content": risultato,
                })

            if richiesta_conteggio_memoryvision:
                if conteggio_memoryvision_verificato is not None:
                    contenuto = (
                        "Nel Diario Visivo sono archiviate esattamente "
                        f"{conteggio_memoryvision_verificato} immagini."
                    )
                else:
                    contenuto = (
                        "Non sono riuscita a verificare il numero di immagini "
                        "del Diario Visivo: l'inventario non ha restituito "
                        "un conteggio leggibile."
                    )
                break

            if errore_visivo and not strumento_visivo_utile and not strumento_non_visivo_richiesto:
                contenuto = (
                    "Non sono riuscita a osservare l'immagine: l'analisi visiva "
                    "non è andata a buon fine. Non voglio inventare una descrizione."
                )
                break

            # Inserisci il vincolo dopo il controllo di uscita: se l'analisi
            # visiva è fallita e il turno termina qui, non serve aggiungere
            # istruzioni che il modello non riceverà. Il flag evita duplicati
            # nelle iterazioni successive del ciclo degli strumenti.
            if strumento_visivo_richiesto and not vincolo_visivo_inserito:
                _aggiungi_istruzione_system(messaggi, (
                        "VINCOLO SULLE FONTI VISIVE PER QUESTO TURNO: "
                        "descrivi come osservazione diretta soltanto dettagli "
                        "restituiti esplicitamente da un'analisi dei pixel "
                        "(identify_image, nuova analisi MemoryVision o analisi "
                        "visiva riuscita). Le note testuali preesistenti sono "
                        "ricordi non verificati ora: attribuiscile alle note, "
                        "non ai pixel appena osservati. I risultati inversi "
                        "sono corrispondenze trovate sul web, non conferme "
                        "visive di Gemma. Se l'analisi e' fallita, dichiara "
                        "che non hai potuto osservare l'immagine. Non colmare "
                        "lacune con dettagli plausibili o ricavati dal nome file. "
                        "Puoi comunque riferire separatamente eventuali risultati "
                        "web o altri strumenti riusciti."
                    ))
                vincolo_visivo_inserito = True

            payload["messages"] = messaggi

            if ricerca_web_conclusa_turno:
                # Dopo una conclusione esplicita, il turno successivo serve
                # soltanto a formulare il resoconto naturale per Emi.
                payload.pop("tools", None)
                payload["stream"] = True

            if giri_strumenti >= limite_giri_strumenti:
                # Troppe chiamate: si ritira il permesso. La prossima
                # risposta non potra' piu' chiamare strumenti e dovra'
                # essere testo.
                payload.pop("tools", None)
                payload["stream"] = True
                LOGGER.warning(
                    "Turno con %d giri di strumenti (%d chiamate totali): "
                    "limite raggiunto",
                    giri_strumenti, out.get("strumenti", 0),
                )

        else:
            out["motivo"] = "risposta vuota (turno non concluso)"
            return out

        # Inoltra la selezione soltanto dopo l'eventuale ciclo di altri
        # strumenti: un loro reset dello streaming non deve cancellarla.
        if file_ritratto_turno and token_callback is not None:
            payload_ritratto = json.dumps(
                {
                    "file": file_ritratto_turno,
                    "tag_chat": tag_chat_ritratto_turno,
                    "fase_azione": fase_azione_ritratto,
                    "soggetto_azione": soggetto_azione_ritratto,
                },
                ensure_ascii=False, separators=(",", ":"),
            )
            token_callback("[[ISOLA_AVATAR_TOOL:" + payload_ritratto + "]]")

        contenuto = re.sub(
            r"\[\[ISOLA_AVATAR:[^\r\n]{1,240}\]\]\s*",
            "", contenuto, flags=re.IGNORECASE,
        ).rstrip()
        if (
            solo_isola
            and origine == "ricongiungimento"
            and _MARCATORE_SILENZIO_RICONGIUNGIMENTO in contenuto
        ):
            out.update({
                "eseguito": True,
                "risposta": "",
                "silenzio": True,
            })
            return out
        if not contenuto:
            out["motivo"] = "risposta vuota"
            return out

        # I turni solo_isola (inclusa la ricerca AFK) non contaminano la chat.
        if not solo_isola:
            self.memoria.aggiungi(
                ts=_timestamp(), label="Isola", testo=contenuto,
                origine=origine, riga=None,
            )

        out.update({
            "eseguito": True,
            "risposta": contenuto,
            "finish_reason": (
                "visual_error"
                if errore_visivo and not strumento_visivo_utile
                and not strumento_non_visivo_richiesto
                else esito.get("finish_reason")
            ),
        })

        # 5. proiezione: SOLO se attivata esplicitamente.
        if self._proiezione_attiva and not solo_isola:
            out["proiezione"] = self.memoria.rigenera_proiezione()

        return out

    # ------------------------------------------------------------------
    # Proiezione — disponibile, MAI attivata di default (O3)
    # ------------------------------------------------------------------
    @property
    def proiezione_attiva(self) -> bool:
        return self._proiezione_attiva

    def attiva_proiezione(self) -> None:
        """Da chiamare SOLO dopo la migrazione controllata.

        Finche' OWUI Function scrive ancora isola_conversazione.txt,
        attivare la proiezione significherebbe due scritture in
        conflitto (append della Function contro riscrittura nostra).
        """
        self._proiezione_attiva = True
        LOGGER.warning(
            "Proiezione ATTIVATA: questo modulo scrivera' %s",
            self.memoria.proiezione_path,
        )

    def disattiva_proiezione(self) -> None:
        self._proiezione_attiva = False

    def rigenera_proiezione(self) -> dict:
        """Riscrive il .txt. Rifiuta se la proiezione non e' attiva."""
        if not self._proiezione_attiva:
            return {
                "eseguito": False,
                "motivo": (
                    "proiezione NON attivata: isola_conversazione.txt "
                    "e' ancora scritto da OWUI Function. Chiamare "
                    "attiva_proiezione() dopo la migrazione controllata."
                ),
            }
        return self.memoria.rigenera_proiezione()

    # ------------------------------------------------------------------
    # Diagnostica (nessun testo di conversazione)
    # ------------------------------------------------------------------
    def verifica_prompt(self) -> dict:
        """Quanti .txt carica il loader. Serve per O2 (copiatura)."""
        prompt = self.carica_prompt(forza=True)
        return {
            "cartella": str(self.prompts_dir),
            "esiste": self.prompts_dir.exists(),
            "file": list(prompt["file"]),
            "n_file": len(prompt["file"]),
            "caratteri": len(prompt["testo"]),
            "errore": prompt["errore"],
        }

    def stato(self) -> dict:
        prompt = self.carica_prompt()
        return {
            "prompts": str(self.prompts_dir),
            "prompt_file": len(prompt["file"]),
            "prompt_caratteri": len(prompt["testo"]),
            "prompt_errore": prompt["errore"],
            "memoria": self.memoria.rapporto(),
            "proiezione_attiva": self._proiezione_attiva,
            "modello": self.llm.model,
            "url_llm": self.llm.url,
        }


def _timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ------------------------------------------------------------------
# CLI minima per il controllo rapido (nessun testo di conversazione)
# ------------------------------------------------------------------
def main(argv: list[str]) -> int:
    uploads = Path(argv[1]) if len(argv) > 1 else DEFAULT_UPLOADS
    with Conversazione(uploads_dir=uploads) as conv:
        st = conv.stato()
        ver = conv.verifica_prompt()
        print("=" * 60)
        print("ISOLA CONVERSAZIONE — stato (nessun testo mostrato)")
        print("=" * 60)
        print(f"prompts dir        : {st['prompts']}")
        print(f"file .txt caricati : {st['prompt_file']}")
        print(f"caratteri prompt   : {st['prompt_caratteri']}")
        for nome in ver["file"]:
            print(f"   - {nome}")
        if st["prompt_errore"]:
            print(f"ERRORE             : {st['prompt_errore']}")
        print(f"modello            : {st['modello']}")
        print(f"llm                : {st['url_llm']}")
        print(f"messaggi in SQLite : {st['memoria']['messaggi']['totale']}")
        print(f"proiezione ATTIVA  : {st['proiezione_attiva']}")
        print("=" * 60)
    return 0 if st["prompt_file"] else 2


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
