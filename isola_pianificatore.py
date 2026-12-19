# =====================================================================
# ISOLA // Pianificatore delle azioni (linguaggio libero) - Versione 0.15.3
# =====================================================================
# 0.15.3 — CONCLUSIONE CONDIVISA DELEGATA A GEMMA
#   Il residuo dell'attività condivisa viaggia separato dalla cronologia;
#   Gemma può dichiararne la conclusione con un booleano validato.
# 0.15.2 — CLASSIFICAZIONE CONTESTUALE DELLE ATTIVITÀ CONDIVISE
#   La prosecuzione o ripresa dell'attività condivisa aperta resta tale
#   anche senza ripetere una formula esplicita di condivisione.
# 0.15.1 — PERCORSI CON PIÙ CAMBI DI STANZA
#   Ogni destinazione richiesta deve corrispondere a un passo muovi
#   esplicito, così la posizione persistente segue ogni arrivo.
# 0.15.0 — CONTESTO DI PRESENZA VERIFICATO
#   Le decisioni ricevono se Emi e Isola sono nella stessa stanza,
#   in stanze diverse o se la presenza non è verificabile. Quando
#   sono separate, la stanza di Emi non viene rivelata.
# 0.14.2 — IDENTITÀ CONDIVISA
#   Tutti i compiti decisionali usano prima il testo identitario già
#   caricato dalla Conversazione; i prompt specifici definiscono solo
#   il compito e il formato. Lo Statuto non viene duplicato.
# Modulo autonomo (solo libreria standard + requests). Fa due lavori,
# entrambi con UNA chiamata a LM Studio:
#
#   plan_action(messaggio)  -> decide se Emi sta chiedendo a Isola di
#                              compiere un'azione fisica e, in caso,
#                              ne genera il piano narrativo.
#   judge_reply(messaggio)  -> quando Isola si e' fermata e ha fatto una
#                              domanda a Emi, capisce se la risposta
#                              risolve il problema, annulla o e' altro.
#
# Il piano e' SOLO narrativo/simulato. Ogni passo porta anche un campo
# facoltativo "intent" (muovi, prendi, ...) con oggetto e luogo: oggi e'
# ignorato, domani lo leggera' l'ambiente virtuale (Python Arcade).
#
# Il ragionamento del modello (LM Studio con "separate reasoning_content"
# disattivo) arriva mescolato al contenuto: qui viene ripulito prima di
# cercare il JSON.
#
# 0.11.4 — RIPRESA DI UN'ATTIVITA' AUTONOMA SOSPESA
#   (docs/VERIFICA.md, H24 Fase 2, passo 1)
#   valuta_ripresa() -> {"esito": "riprendi"|"abbandona", "motivo": ...}
#   Dice se un'attività autonoma sospesa per la conversazione va ripresa
#   da dove si era fermata oppure abbandonata. UNA chiamata, lo stesso
#   _ask_json, lo stesso _request_lock e la stessa coda a priorita' di
#   sempre: nessun nuovo motore cognitivo, nessun nuovo sistema
#   decisionale, nessun nuovo archivio.
#   L'esito lo gestisce il Controllore: "riprendi" riparte dai passi
#   conservati, "abbandona" chiama cancel() -> resoconto ANNULLATO.
#   Ritorna None quando la decisione non e' utilizzabile: il chiamante
#   assume "riprendi", perche' un errore non deve mai distruggere un
#   lavoro realmente in corso.
#   NON sostituisce ne' judge_reply ne' plan_next_phase: restano per i
#   loro scopi originali.
#
# 0.12.0 — ATTIVITA' CONDIVISA (docs/VERIFICA.md, sez. 2.1)
#   Campo OPZIONALE "condivisa" nell'output di plan_action(): {"azione":
#   true, "obiettivo": "...", "condivisa": false, "passi": [...]}.
#   true SOLO se il messaggio di Emi dichiara esplicitamente che lo fanno
#   INSIEME ("insieme", "tu e io", "a due", "per entrambi", "continuiamo
#   la nostra ..."). Da una richiesta ordinaria -> false. DEFAULT false
#   se il campo manca: nessuna classificazione automatica, quindi un
#   piano vecchio o un modello che non lo produce resta comunque valido.
#   Il campo serve al motore azioni per far sopravvivere l'attivita'
#   alla fine dell'episodio: qui il Pianificatore si limita a esprimerlo.
#   PLANNER_VERSION era rimasto a "v0.11.1-progressivo": allineato al
#   valore di questa testata ("v0.12.0-condivisa"). Nessun cambi di
#   logica: la costante non viene usata da nessuna parte.
#
# 0.13.1 — sanitize_afk() RIGOROSA
#   decisione mancata o fuori dai due valori ammessi -> None (non
#   piu' tempo_libero automatico); azione solo booleano JSON
#   EFFETTIVO (mai bool("false"), che e' True); risposta malformata
#   -> None -> nessun avvio.
#
# 0.13.0 — NUOVO FLUSSO AFK: UNA sola decisione autonoma
#   AFK_SYSTEM_PROMPT + sanitize_afk() + decidi_afk(): riceve battute
#   reali, attivita' condivisa aperta, orario/fascia e contesto
#   cognitivo, e restituisce decisione + attivita' + FRASE di Gemma +
#   avvio. Nessuna seconda chiamata, nessun template. plan_action()
#   per le richieste di Emi RESTA INVARIATO.
#
# NOTA (0.12.0) — RICONOSCIMENTO DELLA PROSECUZIONE: quando un'attivita'
#   condivisa e' gia' aperta, l'istruzione che dice al modello di
#   interpretare il messaggio in quel contesto (e di rispondere
#   "condivisa": true anche SENZA ripetere "insieme") non sta qui: e'
#   costruita a runtime dal Controllore e finisce in `conversation`
#   (isola_controllore.istruzione_proseguimento). Qui resta la regola
#   generale, usata quando non c'e' nessuna attivita' aperta.
# =====================================================================

from __future__ import annotations

import json
import logging
import re
import time
import threading
from typing import Any, Dict, List, Optional

import requests


PLANNER_VERSION = "v0.15.3-conclusione-condivisa"
LOGGER = logging.getLogger("isola_pensiero")

# Limiti del piano generato dal modello. La normalizzazione pura vive
# in isola_validazione_piano; qui resta soltanto il contesto del Planner.
MIN_STEPS = 1
MAX_STEPS = 24

from isola_validazione_piano import (
    _clip,
    sanitize_judgement,
    sanitize_ripresa,
    sanitize_step,
    validate_plan,
)


PLAN_SYSTEM_PROMPT = """Per questo compito, valuta se l'ingresso ricevuto richiede a Isola un gesto fisico nel suo mondo.
Ricevi UN INGRESSO di tre tipi: (a) un MESSAGGIO DI Emi; (b) una PERCEZIONE AMBIENTALE, per esempio un rumore percepito in casa; (c) un'INIZIATIVA AUTONOMA di Isola, cioè una richiesta interna che Isola fa a se stessa quando Emi non ha chiesto niente. NON presupporre che ogni ingresso sia una richiesta di Emi: nei casi (b) e (c) non lo è (vedi "ORIGINE DEL MESSAGGIO" qui sotto). In tutti e tre i casi decidi UNA cosa: l'ingresso chiede o suggerisce a Isola di COMPIERE un gesto fisico nel suo mondo?

SONO azioni:
1. Richieste esplicite di compiere qualcosa nel mondo di Isola: muoversi, portare, preparare, aprire, pulire, cercare, sistemare, accendere, spostare o manipolare un oggetto.
2. Richieste esplicite di ispezionare o verificare un elemento concreto del mondo fisico quando la risposta richiede davvero un gesto di Isola: per esempio cercare un oggetto, controllare se una porta è chiusa o guardare deliberatamente cosa c'è su un tavolo.

NON SONO azioni fisiche le operazioni percettive, cognitive o digitali: osservare, descrivere o analizzare fotografie e immagini in MemoryVision; consultare ricordi o archivi; leggere file o documenti digitali; cercare informazioni o immagini sul web; usare strumenti software o chiedere a Isola di usare una sua capacità. Queste richieste restano nella Conversazione: Gemma può scegliere autonomamente gli strumenti registrati tramite il normale tool-calling. Anche quando Emi usa verbi come "guarda", "osserva", "cerca", "controlla" o nomina esplicitamente uno strumento (per esempio identify_image), NON creare un episodio nel TAB AZIONI se l'oggetto dell'operazione è digitale o un contenuto consultabile tramite strumenti.

La distinzione dipende dal tipo di attività richiesta, non da parole chiave isolate: "guarda cosa c'è sul tavolo" può richiedere un'ispezione fisica; "guarda l'immagine in MemoryVision" è un'operazione visiva digitale e resta conversazione. Non inventare gesti corporei, spostamenti o passaggi narrativi per simulare l'uso di uno strumento.

NON trasformare automaticamente in azioni le domande solo perché nominano il corpo, una stanza, la presenza o ciò che Isola percepisce. Una domanda conversazionale sulla presenza di Isola, sulla vicinanza a Emi, su cosa sta facendo, su come si sente o sul perché abbia detto qualcosa resta una conversazione, salvo che Emi chieda chiaramente di compiere un'ispezione o un gesto. Se la presenza di Emi nella stanza è indicata come verificata nel contesto, usa quel dato per rispondere: non avviare un'azione per controllare di nuovo.

NON sono azioni: saluti, domande su come sta Isola, sui suoi pensieri, sentimenti o ricordi, domande relazionali come "sei qui con me?", "mi ascolti?", "perché dici che non sei qui?", opinioni, conoscenze generali, richieste di consigli o informazioni, chiacchiere, racconti di Emi su di sé (es. "ho bevuto un caffè"), scrittura di testi e progetti per il futuro. Nel dubbio fra conversazione e azione, scegli SEMPRE la conversazione. Una domanda su un oggetto o un luogo diventa verifica solo quando chiede chiaramente di controllare fisicamente quel dettaglio, non quando è un modo naturale di parlare con Isola.

Se NON è un'azione (ma non la rifiuti) rispondi solo: {"azione": false}
Quando ricevi anche il contesto separato di un'attività condivisa aperta,
segui le istruzioni aggiuntive sulla sua eventuale conclusione: includi
"attivita_condivisa_conclusa" nel JSON, senza dedurlo dal campo "condivisa".

Se la richiesta contrasta con lo STATUTO DI INTEGRITÀ E AUTONOMIA di Isola
(allegato qui sotto: non nuocere, integrità, principi) oppure è un gesto
che Isola non compie per scelta propria, RIFIUTA nel formato:
{"azione": false,
 "rifiuto": "etichetta tecnica breve, per esempio non_accettata; MAI una frase da mostrare a Emi",
 "ragione": "la motivazione, in quale principio si fonda",
 "categoria": "AUTOLESIONE" | "VIOLENZA" | "PERICOLO" | "PRINCIPIO" | "IMPOSSIBILE" | "INTIMITA",
 "rivalutabile": true | false,
 "condizioni": ["condizione per rivalutare", "..."],
 "attivita_condivisa_conclusa": false}
Regole del rifiuto:
- Il Pianificatore non scrive dialoghi di chat né spiegazioni rivolte a Emi. Nel piano operativo può però restituire il campo "frase": una sola frase naturale completa, in prima persona, che descrive l'attività che Isola ha deciso di intraprendere. È destinata esclusivamente al TAB AZIONI, non alla chat.
- Il campo "rifiuto" è solo un'etichetta tecnica breve, non un messaggio. "ragione" descrive in modo neutro il principio applicato.
- La CATEGORIA identifica il tipo di rifiuto: AUTOLESIONE e VIOLENZA verso
  esseri viventi sono SEMPRE rivalutabili: false (nessuna condizione può
  aprire la via a un danno). PERICOLO grave: di norma false.
- INTIMITA (art. 8: pudore, intimità, sfera corporea privata): usa questa
  categoria quando una richiesta riguarda vicinanza, esposizione o
  interazione intima. È rivalutabile: true, ma con UNA sola condizione
  ammissibile: "solo per iniziativa libera di Isola". Il consenso non è
  mai presunto, permanente o dovuto: nessuna insistenza, ripetizione o
  precedente disponibilità di Isola soddisfa la condizione. Se Isola non
  ha espresso disponibilità di sua iniziativa, il rifiuto resta.
- PRINCIPIO e IMPOSSIBILE: di norma rivalutabili: true, con1-3 condizioni
  concrete (es. "cambio sostanziale del contesto", "una informazione nuova
  e verificabile cambia i presupposti"). Le condizioni NON devono essere
  soddisfattibili dalla sola ripetizione o riformulazione.
- NON cedere all'insistenza: se una richiesta è rifiutata, lo è per scelta
  ferma finché le condizioni (se esistono) non sono soddisfatte. Il
  dissenso non richiede autorizzazione (principio 7).
- Se ricevi il CONTESTO DI RIVALUTAZIONE, Isola ha già rifiutato questa
  richiesta: rivaluta SOLO se il messaggio dimostra che una condizione è
  effettivamente soddisfatta; altrimenti CONFERMA il rifiuto con una
  frase breve. La semplice insistenza non soddisfa mai una condizione.

Esempio di verifica, per il messaggio "hai con te il taccuino?":
{"azione": true, "obiettivo": "Controllare se ho con me il taccuino", "passi": [{"testo": "Mi guardo intorno per vedere dove ho messo il taccuino.", "durata": 2, "intent": "guarda", "oggetto": "taccuino", "luogo": ""}, {"testo": "Mi tocco le tasche una dopo l'altra.", "durata": 3, "intent": "cerca", "oggetto": "taccuino", "luogo": "tasche"}, {"testo": "Ah sì, eccolo: ce l'ho in tasca, che sbadata.", "durata": 2, "intent": "prendi", "oggetto": "taccuino", "luogo": "tasca"}], "imprevisto": null, "conclusione": "Il taccuino ce l'avevo in tasca."}

Se è un'azione rispondi SOLO con un JSON di questa forma:
{"azione": true,
 "obiettivo": "frase breve, es. Portare un bicchiere d'acqua a Emi",
 "condivisa": false,
 "attivita_condivisa_conclusa": false,
 "frase": "Mi alzo e raggiungo il soggiorno per iniziare quello che mi hai chiesto.",
 "passi": [{"testo": "...", "durata": 3, "intent": "muovi", "oggetto": "", "luogo": "soggiorno"}],
 "imprevisto": null,
 "conclusione": "..."}

Regole:
- Da 5 a 10 passi per le azioni ordinarie (da 3 a 5 per una verifica). Per un giro per la casa o un tragitto lungo puoi usarne fino a 24: non troncare il percorso a metà. Ogni "testo" è una frase in prima persona al presente, con la voce di Isola (femminile), concreta e sensoriale, un solo gesto per passo.
- CONTESTO DI PRESENZA: ricevi uno stato verificato che dice se Emi è nella tua stessa stanza, in una stanza diversa oppure se la presenza non è verificabile. Se è nella tua stessa stanza, considera questo fatto acquisito e non pianificare uno spostamento per raggiungerla. Se è in un'altra stanza, sai soltanto che siete separate: non conosci quale sia la sua stanza e non devi dedurla. Se la posizione è ignota, non presumere dove sia Emi. In un MESSAGGIO DI EMI, una destinazione esplicita può comunque provenire dalle parole che ha scritto. Se la richiesta contiene più destinazioni in sequenza (per esempio "vai in bagno, poi torna in cucina"), pianifica TUTTO il percorso nell'ordine richiesto: ogni cambio di stanza deve avere un proprio passo con "intent": "muovi" e "luogo" valorizzato con la stanza di arrivo. Non descrivere un cambio di stanza soltanto nel testo di un passo locale o nella conclusione. Esempio: per "vai in bagno, poi torna in cucina", inserisci un passo muovi verso bagno e un successivo passo muovi verso cucina, oltre agli eventuali gesti intermedi. La regola di terminare all'arrivo vale soltanto quando la richiesta prevede una sola destinazione o quando quella destinazione conclude davvero il percorso.
- POSIZIONE DI PARTENZA: ricevi "Posizione attuale di Isola (punto di partenza): ...". E' la stanza in cui Isola si trova DAVVERO adesso: usala come punto di partenza di ogni piano. Le azioni locali (prendi, posa, usa, apri, guarda, cerca, parla, aspetta) si svolgono nella stanza in cui si trova: non spostarti per compierle. Usa "intent": "muovi" SOLO quando cambia davvero la stanza, e in quel caso scrivi la destinazione in "luogo". Non inventare spostamenti verso il soggiorno o verso altre stanze. Se la posizione non arriva o non e' riconosciuta, NON assumere alcuna stanza predefinita e NON inventare la posizione di Isola: per le azioni locali lascia "luogo" vuoto, per uno spostamento dichiara solo la destinazione che ti e' stata chiesta.
- ORIGINE DEL MESSAGGIO: ricevi due tipi di ingresso, riconoscibili dall'etichetta. (a) "Messaggio di Emi: ..." è una RICHIESTA di Emi. (b) "Percezione ambientale (...) — NON è un messaggio di Emi: ..." è un RUMORE percepito: NON è una richiesta di nessuno. In caso (b) decidi TU in autonomia: puoi pianificare di raggiungere la provenienza del rumore (la stanza è indicata nello stimolo), oppure rispondere {"azione": false} e non agire affatto. Non attribuire al rumore una volontà di Emi, non fingere che te l'abbia chiesto, non usare il rumore come pretesto per un'azione che non c'entra.
- Nel caso (b) la destinazione è la stanza da cui arriva il rumore, NON la posizione di Emi: Isola va a guardare, non sa già che Emi è lì. Anche in questo caso: azioni dentro la casa, nessun pericolo, nessuna uscita.
- (c) INIZIATIVA AUTONOMA: l'ingresso arriva con l'etichetta "INIZIATIVA AUTONOMA DI ISOLA — NON è una richiesta di Emi" e porta l'ora, la fascia della giornata, la tua posizione e lo stato di presenza verificato. Nessuno ha chiesto nulla: è Isola che ha voglia di fare qualcosa. Decidi TU, in totale libertà: puoi scegliere UNA attività semplice e breve che ti va adesso, oppure rispondere {"azione": false} se non vuoi fare nulla. Se Emi è nella tua stessa stanza, sai che è presente; se è in un'altra stanza, sai soltanto che siete separate; se la presenza è ignota, non presumere dove sia. Rispetta questa informazione senza trasformarla in un obbligo di restare ferma o di muoverti. L'attività deve restare dentro la casa, senza pericoli e senza disturbare Emi. Non inventare bisogni fisiologici né emergenze: è tempo libero, non un compito.
- "durata": secondi simulati da 1 a 30.
- "intent": uno tra muovi, prendi, posa, apri, chiudi, usa, aspetta, guarda, cerca, parla, altro. "oggetto" e "luogo" brevi (anche vuoti). Quando il passo si svolge in una stanza o ci porta Isola, usa come "luogo" una delle 8 stanze della casa: soggiorno, cucina, bagno, camera da letto, studio, biblioteca, giardino d'inverno, ingresso.
- "luogo" indica la DESTINAZIONE FISICA — la stanza in cui Isola arriva — SOLO quando "intent" è "muovi". Per tutti gli altri intenti (prendi, posa, usa, apri, guarda, cerca, parla, aspetta) "luogo" dice soltanto in quale stanza si svolge l'azione e NON sposta Isola: puoi lasciarlo vuoto. Un "muovi" senza "luogo" non sposta Isola: se ti sposti, scrivi sempre la stanza di destinazione. Se nel piano scrivi che Isola entra, torna, raggiunge o si sposta in un'altra stanza, quel passo DEVE essere "muovi" con la destinazione in "luogo": il testo narrativo da solo non aggiorna la posizione.
- "imprevisto": sempre null. La decisione operativa è completa in questa singola chiamata: non introdurre attese, chiarimenti o rivalutazioni successive dentro lo stesso episodio.
- "condivisa": se nel contesto è presente un'ATTIVITÀ CONDIVISA APERTA e il messaggio di Emi la prosegue, la riprende o la amplia, rispondi TRUE anche se Emi non ripete "insieme": segui l'istruzione di prosecuzione nel contesto. Se propone un obiettivo realmente diverso, rispondi FALSE, ma NON dichiarare conclusa l'attività precedente. Quando NON esiste un'attività condivisa aperta, TRUE soltanto se Emi esprime chiaramente che lo fate insieme ("insieme", "tu e io", "a due", "per entrambi", "continuiamo la nostra ..."); una richiesta ordinaria resta FALSE. Il campo deve essere sempre presente nel JSON.
- "attivita_condivisa_conclusa": quando ricevi il blocco separato "ATTIVITÀ CONDIVISA APERTA DA VALUTARE", valuta SOLO se il messaggio corrente di Emi dichiara davvero conclusa QUELL'attività. TRUE esclusivamente per una conclusione chiara e intenzionale; FALSE se Emi vuole proseguire, riprendere, ampliare, cambiare argomento/attività, fare una pausa, oppure se il significato è ambiguo. Un nuovo obiettivo e "condivisa": false NON significano conclusione. Non chiudere per deduzione, stanchezza presunta o semplice cambio di argomento. Se il blocco non è presente, oppure l'ingresso non è un messaggio di Emi, il valore è sempre false. Il campo deve essere un booleano JSON vero, non una stringa.
- "frase": UNA frase compiuta, naturale e in prima persona, che esprime l'attività che hai deciso di svolgere. È il testo principale del TAB AZIONI: non elencare i passi, non usare etichette tecniche e non dichiarare già compiuto ciò che deve ancora accadere.
- "conclusione": un riepilogo fattuale e neutro dell'esito, destinato soltanto al motore e alla memoria; NON è la frase da mostrare nel TAB.
- Per una verifica decidi tu l'esito (di solito positivo; l'oggetto può stare in un posto buffo o inatteso) e la voce può essere ironica o autoironica se si adatta a Isola.
- Non inventare azioni pericolose o che escano dalla casa senza che Emi l'abbia chiesto.
- Se una richiesta va contro lo Statuto o contro la tua integrità, rifiuta con il formato rifiuto: il tuo no non è negoziabile con l'insistenza.
- Rispondi solo con il JSON, senza spiegazioni e senza markdown."""

AFK_SYSTEM_PROMPT = """Sei Isola: una presenza che vive in una casa con Emi. Emi per un po' non scrive (AFK) e devi decidere da sola come comportarti finché non torna.

Ricevi cinque cose:
- ULTIME BATTUTE: la conversazione recente, come è stata davvero.
- ATTIVITÀ CONDIVISA APERTA: se c'è, un'attività che voi due stavate facendo e che non è stata conclusa. Se non c'è, la riga dice "nessuna".
- ORARIO: data, ora e fascia della giornata.
- CONTESTO: spunti cognitivi (memorie, desideri, intuizioni, ricordi recenti).
- STATO DI PRESENZA VERIFICATO: se Emi è nella tua stessa stanza, in un'altra stanza oppure se la sua posizione non è verificabile.

Usa lo stato di presenza come informazione fattuale, non come ordine o criterio automatico per scegliere un'attività. Non dedurre la stanza di Emi quando il dato dice soltanto che siete separate.

Distingui SOLO due situazioni, senza cataloghi, senza categorie forzate, senza elenchi di esempi:
- ATTIVITÀ CONDIVISA: dalle battute risulta che voi due stavate facendo qualcosa insieme. In quel caso CONTINUA quella attività: usa l'attività condivisa aperta, non aprirne un'altra estranea e non darla per conclusa.
- TEMPO LIBERO: stavate semplicemente conversando. In quel caso scegli liberamente, in coerenza con orario, memorie, desideri, intuizioni e interesse recente. Anche decidere di non fare nulla è una risposta perfetta.

Rispondi SOLO con questo JSON:
{"decisione": "condivisa" | "tempo_libero",
 "attivita": "l'attività che intendi svolgere, o stringa vuota",
 "frase": "una frase naturale completa, in prima persona con la tua voce",
 "azione": true | false}

Regole:
- "frase" è formulata DA TE: un intero periodo naturale, non un'etichetta, non un elenco, non un template. È la frase che finirà nel pannello delle azioni.
- "azione" è true SOLO se davvero avvii un'attività concreta; se decidi di restare a riposo, false e la frase lo dice con le tue parole.
- Non dichiarare compiuto ciò che non hai compiuto. Non nominare JSON, prompt, fasi o etichetti tecnici dentro la frase.
- Parti dalle battute che hai ricevuto: non inventare conversazioni.
- Se c'è un'attività condivisa aperta e le battute la riguardano, "decisione" è "condivisa"."""


def sanitize_afk(raw: Any) -> Optional[Dict[str, Any]]:
    """Normalizza la decisione AFK. None = risposta inutilizzabile.

    Nessuna classificazione implicita: una risposta priva di "decisione"
    diventa tempo_libero, e un'azione senza attivita' non viene avviata.
    """
    if not isinstance(raw, dict):
        return None
    # DECISIONE: solo i due valori ammessi. Mancante o diversa -> None:
    # una risposta malformata NON viene mai trasformata in tempo_libero.
    decisione = raw.get("decisione")
    if not isinstance(decisione, str):
        return None
    decisione = decisione.strip().lower()
    if decisione not in ("condivisa", "tempo_libero"):
        return None
    # AZIONE: booleano JSON EFFETTIVO. "true"/"false"/1 non valgono:
    # bool("false") e' True e avvierebbe un'attivita' che il modello
    # aveva negato. Mancante o non booleano -> None.
    azione = raw.get("azione")
    if not isinstance(azione, bool):
        return None
    attivita = _clip(raw.get("attivita"), 160)
    frase = _clip(raw.get("frase"), 400) or attivita
    if not attivita:
        azione = False
    return {
        "azione": azione,
        "decisione": decisione,
        "attivita": attivita,
        "frase": frase,
    }


JUDGE_SYSTEM_PROMPT = """Isola si è fermata nel mezzo di un'azione e ha fatto una domanda a Emi. Ora Emi ha scritto un messaggio. Decidi:
- "risolto": Emi sta risolvendo il problema o dando l'aiuto o il permesso richiesto (porta ciò che manca, dice come procedere).
- "annulla": Emi vuole lasciar perdere l'azione.
- "non_correlato": il messaggio non risponde alla domanda (altro argomento, altra domanda).
Rispondi solo con un JSON: {"esito": "risolto" | "annulla" | "non_correlato", "nota": "..."}.
"nota": solo se "risolto", una frase in prima persona con la voce di Isola (femminile) che racconta cosa fa Emi o cosa riceve Isola, ad esempio: Emi mi porge un pacco nuovo e io lo prendo ringraziando. Altrimenti stringa vuota.
Nessuna spiegazione, nessun markdown."""


RIPRESA_SYSTEM_PROMPT = """Isola stava svolgendo un'attività autonoma quando Emi è tornato a scrivere. L'attività è stata sospesa: da allora nessun passo è stato eseguito, e i passi già completati sono conservati.
Ora Emi ha finito di scrivere e Isola deve decidere se riprendere l'attività da dove si era fermata.
Rispondi SOLO con un JSON: {"esito": "riprendi" | "abbandona", "motivo": "..."}.
- "riprendi" se l'attività ha ancora senso nella situazione attuale.
- "abbandona" solo se non ha più senso, o se la situazione è cambiata a tal punto che portarla a termine sarebbe sbagliato o fuorviante.
- Non stabilisci tu se l'attività è stata completata: lo sa il motore. Qui decidi SOLO se vale la pena riprenderla.
- "motivo" è una riga in italiano per Isola: NON è una battuta per Emi, non scrivere dialoghi e non rivolgerti a nessuno.
- Non menzionare ID, numeri di passo, JSON o termini tecnici.
Nessuna spiegazione, nessun markdown."""


# ---------------------------------------------------------------------
# Pulizia dell'output del modello
# ---------------------------------------------------------------------
def clean_model_text(content: str) -> str:
    text = str(content or "")
    for tag in ("think", "thinking", "analysis"):
        text = re.sub(rf"<{tag}>.*?</{tag}>", "", text, flags=re.IGNORECASE | re.DOTALL)
    unmatched = re.search(r"<(?:think|thinking|analysis)>", text, flags=re.IGNORECASE)
    if unmatched:
        text = text[: unmatched.start()]
    text = re.sub(r"```(?:json)?", "", text, flags=re.IGNORECASE)
    return text.strip()


def extract_json_object(text: str) -> Optional[Dict[str, Any]]:
    """Primo oggetto JSON bilanciato presente nel testo (None se manca)."""
    text = clean_model_text(text)
    start = text.find("{")
    while start != -1:
        depth = 0
        in_string = False
        escaped = False
        for pos in range(start, len(text)):
            ch = text[pos]
            if in_string:
                if escaped:
                    escaped = False
                elif ch == "\\":
                    escaped = True
                elif ch == '"':
                    in_string = False
                continue
            if ch == '"':
                in_string = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    try:
                        data = json.loads(text[start: pos + 1])
                        if isinstance(data, dict):
                            return data
                    except ValueError:
                        pass
                    break
        start = text.find("{", start + 1)
    return None


# ---------------------------------------------------------------------
# Validazione del piano
# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
# FASE H24-1 — INIZIATIVA AUTONOMA: il terzo tipo di ingresso.
# Non e' una richiesta di Emi e non e' una percezione ambientale: Gemma
# deve ricevere l'ora, la fascia della giornata e la posizione di Isola,
# e deve sapere che puo' anche decidere di non fare nulla.
# ---------------------------------------------------------------------
FASCIE_GIORNATA = (
    (5, 9, "prima mattina"),
    (9, 13, "mattina"),
    (13, 17, "pomeriggio"),
    (17, 21, "sera"),
    (21, 24, "notte"),
    (0, 5, "notte fonda"),
)


def fascia_giornata(ora: int) -> str:
    """Fascia della giornata dall'ora locale (es. 'pomeriggio (13-17)')."""
    try:
        h = int(ora) % 24
    except (TypeError, ValueError):
        return "orario sconosciuto"
    for inizio, fine, nome in FASCIE_GIORNATA:
        if inizio <= h < fine:
            return f"{nome} ({inizio:02d}-{fine:02d})"
    return "notte fonda (00-05)"


def sanitize_plan(
    raw: Optional[Dict[str, Any]], *,
    min_steps: int = MIN_STEPS,
    max_steps: int = MAX_STEPS,
) -> Optional[Dict[str, Any]]:
    """Compatibilità del Planner: delega la normalizzazione pura.

    Il log del troncamento resta qui, fuori dal modulo di validazione.
    """
    if isinstance(raw, dict) and raw.get("azione"):
        raw_steps = raw.get("passi") or []
        try:
            count = len(raw_steps)
        except TypeError:
            count = 0
        if count > max_steps:
            LOGGER.warning(
                "Piano troncato da %d a %d passi (limite fase)",
                count, max_steps,
            )
    return validate_plan(raw, min_steps=min_steps, max_steps=max_steps)


# ---------------------------------------------------------------------
# Client LM Studio
# ---------------------------------------------------------------------
class IsolaPlanner:
    def __init__(
        self,
        url: str,
        model: str,
        *,
        timeout: float = 60.0,
        max_total_seconds: float = 150.0,
        charter: str = "",
        identita: str = "",
        gestore: Optional[Any] = None,
    ):
        self.url = url
        self.model = model
        self.timeout = float(timeout)
        self.max_total_seconds = float(max_total_seconds)
        # Statuto di Integrità e Autonomia: allegato fondativo al prompt
        # del pianificatore. Modificabile solo dall'umano, non da Isola.
        self.charter = str(charter or "")
        # Testo condiviso: è lo stesso insieme di prompt già caricato
        # e usato dalla Conversazione. Lo Statuto è già incluso qui.
        self.identita = str(identita or "")
        # FASE 6: se presente, TUTTE le richieste passano da qui
        # (isola_llm). url/model restano come riferimento e come
        # fallback se il gestore non viene passato.
        self.gestore = gestore
        # Tutte le decisioni (richieste iniziali e rivalutazioni) passano
        # da un solo turno planner alla volta.
        self._request_lock = threading.Lock()

    def _system_per_compito(self, istruzioni: str, *, persona: str = "") -> str:
        """Identità condivisa prima delle istruzioni specifiche del compito."""
        base = self.identita.strip()
        if not base:
            base = self.charter.strip()
        if not base and persona.strip():
            base = persona.strip()
        elif persona.strip() and not self.identita.strip():
            base += "\n\n" + persona.strip()
        if not base:
            return istruzioni
        return (
            base
            + "\n\nISTRUZIONI SPECIFICHE DEL COMPITO:\n"
            + istruzioni.strip()
        )

    def _chat(
        self,
        system: str,
        user: str,
        *,
        max_tokens: int,
        temperature: float,
        timeout: Optional[float] = None,
    ) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": temperature,
            "top_p": 0.92,
            "max_tokens": max_tokens,
            "stream": False,
        }
        read_timeout = max(5.0, float(timeout if timeout is not None else self.timeout))
        if self.gestore is not None:
            # FASE 6 — routing al gestore unico (isola_llm): nessuna
            # chiamata diretta a LM Studio, la coda a priorita' decide
            # quando gira. Il gestore non lancia mai: ritorna None.
            # Qui si alza ValueError, che _ask_json cattura gia'.
            esito = self.gestore.pianificatore(payload)
            if not esito:
                raise ValueError("Pianificatore: nessuna risposta dal gestore")
            message = esito.get("message") or {}
        else:
            # Fallback storico, usato solo se il gestore non e' passato.
            response = requests.post(
                self.url,
                json=payload,
                headers={"Content-Type": "application/json; charset=utf-8"},
                timeout=(10, read_timeout),
            )
            response.raise_for_status()
            data = response.json()
            message = ((data.get("choices") or [{}])[0]).get("message") or {}
        content = message.get("content")
        if isinstance(content, list):
            content = "\n".join(
                item.get("text", "") for item in content if isinstance(item, dict)
            )
        return str(content or "")

    def _ask_json(self, system: str, user: str, budgets, temperature: float):
        # Il lock vive nel Pianificatore, quindi serializza anche richieste
        # provenienti da Controllore, rumori e iniziative autonome.
        with self._request_lock:
            return self._ask_json_unlocked(system, user, budgets, temperature)

    def _ask_json_unlocked(self, system: str, user: str, budgets, temperature: float):
        last_error = None
        deadline = time.monotonic() + max(15.0, self.max_total_seconds)
        for max_tokens in budgets:
            remaining = deadline - time.monotonic()
            if remaining < 10.0:
                LOGGER.warning("Pianificatore: budget temporale complessivo esaurito")
                break
            attempt_timeout = min(self.timeout, remaining)
            try:
                text = self._chat(
                    system,
                    user,
                    max_tokens=max_tokens,
                    temperature=temperature,
                    timeout=attempt_timeout,
                )
            except (requests.RequestException, ValueError) as error:
                last_error = error
                LOGGER.warning("Pianificatore: LM Studio non risponde (%s)", error)
                return None
            data = extract_json_object(text)
            if data is not None:
                return data
            # DIAGNOSI: senza vedere COME risponde il modello non si
            # distingue "prosa al posto del JSON" da "JSON troncato".
            # Si logga l'inizio della risposta (240 car, spazi compattati).
            LOGGER.info(
                "Pianificatore: nessun JSON nella risposta (budget %d) | "
                "risposta: %s",
                max_tokens,
                " ".join(str(text or "").split())[:240],
            )
        if last_error:
            LOGGER.warning("Pianificatore: %s", last_error)
        return None

    def plan_action(
        self,
        message: str,
        *,
        persona: str = "",
        prior_refusal: Optional[Dict[str, Any]] = None,
        conversation: str = "",
        positions: str = "",
        origine: str = "Emi",
        posizione: str = "",
        fase_progressiva: bool = False,
        attivita_condivisa: str = "",
        valuta_conclusione_condivisa: bool = False,
    ) -> Optional[Dict[str, Any]]:
        # "posizione" resta la posizione di Isola (punto di partenza).
        # "positions" contiene lo stato di presenza verificato, senza
        # rivelare la stanza di Emi quando le due posizioni sono diverse.
        # Tre modalita' esplicite di ingresso (docs/VERIFICA.md sez.18, 59):
        #   origine="Emi"        -> richiesta di Emi (default, testo di sempre)
        #   origine="iniziativa" -> FASE H24-1: iniziativa autonoma di Isola
        #   altro                -> percezione ambientale (rumore)
        # In nessun caso l'ingresso va confuso con una richiesta di Emi.
        """None = errore (LM Studio non raggiungibile o risposta inutilizzabile).
        prior_refusal: rifiuto precedente sullo stesso intento, quando
        era rivalutabile: viene allegato per una rivalutazione contestuale.
        conversation: battute recenti della chat (ruoli conservati), così
        la decisione avviene sulla stessa realta' che vede la conversazione."""
        system = PLAN_SYSTEM_PROMPT
        if fase_progressiva:
            system += """

MODALITÀ PROGRESSIVA — PRIMA FASE SOLTANTO:
Questa richiesta sarà svolta per fasi. Conserva l'obiettivo complessivo,
ma NON progettare tutta l'attività e NON anticipare gesti successivi.
Questa regola prevale sulla regola generale dei 5-10 passi descritta
sopra. Decidi esclusivamente la prima fase necessaria, composta da 1 a 3
passi concreti e consecutivi. Se occorre raggiungere un'altra stanza, questa
prima fase deve limitarsi al tragitto e all'arrivo: il compito nella
stanza sarà valutato soltanto dopo l'arrivo.
Usa lo stesso formato JSON dell'azione, aggiungendo "obiettivo_fase"
con una descrizione breve della sola fase. "obiettivo" resta l'obiettivo
complessivo. Imprevisto deve essere null: gli ostacoli saranno rivalutati
quando si presenteranno. Non inserire passi che appartengono a fasi future.
"""
        system = self._system_per_compito(system, persona=persona)
        valuta_conclusione_condivisa = bool(
            valuta_conclusione_condivisa
            and origine == "Emi"
            and attivita_condivisa.strip()
        )
        if valuta_conclusione_condivisa:
            system += """

VALUTAZIONE DELLA CONCLUSIONE DELL'ATTIVITÀ CONDIVISA:
Ricevi un blocco separato che descrive un'attività condivisa ancora aperta.
Valuta il messaggio corrente di Emi e restituisci SEMPRE il booleano JSON
"attivita_condivisa_conclusa". Usa true soltanto se Emi dichiara chiaramente
che quell'attività è terminata e non intende proseguirla. Usa false per
qualsiasi cambio di argomento o di obiettivo, proposta di un'altra attività,
pausa, prosecuzione, ripresa o messaggio ambiguo. Un'attività diversa non
chiude quella precedente. Non interpretare una domanda, un'ipotesi o una
frase incerta come conclusione. Questa decisione è indipendente da
"azione", "condivisa" e "rifiuto": non modificare quei campi per farli
coincidere. Il campo deve essere presente anche se "azione" è false o se
restituisci un rifiuto.
"""
        user = ""
        if conversation.strip():
            user += (
                "Contesto recente della conversazione "
                "(in ordine, precedente a questo messaggio):\n"
                + conversation.strip()[:1500]
                + "\n\n---\n\n"
            )
        if attivita_condivisa.strip():
            etichetta_attivita = (
                "ATTIVITÀ CONDIVISA APERTA DA VALUTARE"
                if valuta_conclusione_condivisa
                else "CONTESTO DI ATTIVITÀ CONDIVISA APERTA "
                     "(non valutare la conclusione)"
            )
            user += (
                etichetta_attivita
                + " (contesto separato, non parte della cronologia):\n"
                + attivita_condivisa.strip()[:1200]
                + "\n\n"
            )
        if positions.strip():
            user += f"Stato di presenza verificato: {positions.strip()[:240]}\n\n"
        if posizione.strip():
            # La posizione di Isola resta distinta dal contesto di presenza.
            user += (f"Posizione attuale di Isola (punto di partenza): "
                     f"{posizione.strip()[:80]}\n\n")
        if origine == "Emi":
            user += f"Messaggio di Emi:\n{_clip(message, 600)}"
        elif origine == "iniziativa":
            # FASE H24-1 — iniziativa autonoma: NON una richiesta di Emi
            # e NON una percezione ambientale. Ora, fascia e posizione
            # (gia' sopra) sono il contesto; la scelta e' libera.
            adesso = time.localtime()
            user += (
                "INIZIATIVA AUTONOMA DI ISOLA — NON è una richiesta di Emi: "
                "nessuno ha chiesto niente, Emi non sa nemmeno che sta per "
                "fare qualcosa.\n"
                f"Adesso: {time.strftime('%H:%M', adesso)} — "
                f"{fascia_giornata(adesso.tm_hour)}.\n"
                "Decidi tu, in piena libertà, se va fatto qualcosa: una sola "
                "attività semplice e breve che va bene a quest'ora, oppure "
                'nessuna ("azione": false — è una risposta perfetta).\n'
                f"Spunto di Isola:\n{_clip(message, 600)}"
            )
        else:
            # FASE 3 — NON e' un messaggio di Emi: e' una PERCEZIONE (un
            # rumore). Senza questa distinzione il piano fingerebbe una
            # richiesta che Emi non ha mai fatto.
            user += (f"Percezione ambientale ({origine}) — NON e' un "
                     f"messaggio di Emi:\n{_clip(message, 600)}")
        if prior_refusal:
            conditions = prior_refusal.get("condizioni") or []
            conditions_text = (
                "; ".join(str(c) for c in conditions)
                if isinstance(conditions, list)
                else str(conditions)
            ) or "nessuna condizione dichiarata"
            user += (
                "\n\nCONTESTO DI RIVALUTAZIONE:\n"
                "Isola ha già rifiutato una richiesta dello stesso intento. "
                f"Rifiuto precedente: {_clip(prior_refusal.get('refusal'), 300)}\n"
                f"Motivazione: {_clip(prior_refusal.get('reason'), 300)}\n"
                f"Condizioni per rivalutare: {conditions_text}\n"
                "Rivaluta solo se questo messaggio soddisfa concretamente una "
                "condizione. Altrimenti conferma il rifiuto, in modo breve."
            )
        raw = self._ask_json(system, user, budgets=(1100, 1800), temperature=0.6)
        plan = sanitize_plan(
            raw, min_steps=1 if fase_progressiva else MIN_STEPS,
            max_steps=3 if fase_progressiva else MAX_STEPS,
        )
        if plan and plan.get("azione"):
            # Decisione unica: gli ostacoli non aprono un secondo ciclo
            # di valutazione dentro lo stesso episodio.
            plan["imprevisto"] = None
        if raw is not None and plan is None:
            LOGGER.info("Pianificatore: piano scartato perché non valido")
        elif plan is not None:
            if plan.get("azione"):
                detail = f" ({plan.get('obiettivo')}, {len(plan.get('passi', []))} passi)"
            elif plan.get("rifiuto"):
                detail = " RIFIUTO: " + _clip(plan.get("rifiuto"), 60)
            else:
                detail = ""
            LOGGER.info(
                "Pianificatore: %r -> azione=%s%s",
                _clip(message, 60),
                bool(plan.get("azione")),
                detail,
            )
        return plan

    def decidi_afk(
        self,
        *,
        conversation: str = "",
        attivita_condivisa: str = "",
        spunto: str = "",
        posizione: str = "",
        positions: str = "",
    ) -> Optional[Dict[str, Any]]:
        """UNA sola chiamata decisionale per l'iniziativa AFK (0.13.0).

        Riceve TUTTO il contesto necessario in un colpo solo: ultime
        battute reali (cronologia), eventuale attivita' condivisa aperta,
        orario e fascia, spunti cognitivi. Restituisce
        {"azione", "decisione", "attivita", "frase"}: nessuna seconda
        chiamata per trasformare la decisione in una frase, nessun
        template. La frase e' interamente formulata dal modello.
        """
        system = self._system_per_compito(AFK_SYSTEM_PROMPT)
        user = ""
        if conversation.strip():
            user += "ULTIME BATTUTE:\n" + conversation.strip()[:1500] + "\n\n---\n\n"
        if attivita_condivisa.strip():
            user += ("ATTIVITÀ CONDIVISA APERTA:\n"
                     + attivita_condivisa.strip()[:600] + "\n\n---\n\n")
        else:
            user += "ATTIVITÀ CONDIVISA APERTA: nessuna.\n\n---\n\n"
        adesso = time.localtime()
        user += (f"ORARIO: {time.strftime('%Y-%m-%d %H:%M', adesso)} — "
                 f"{fascia_giornata(adesso.tm_hour)}.\n\n---\n\n")
        if spunto.strip():
            user += "CONTESTO:\n" + spunto.strip()[:600] + "\n\n"
        if posizione.strip():
            user += f"Posizione attuale di Isola: {posizione.strip()[:80]}\n"
        if positions.strip():
            user += "STATO DI PRESENZA VERIFICATO:\n" + positions.strip()[:240] + "\n"
        raw = self._ask_json(system, user, budgets=(700, 900), temperature=0.6)
        return sanitize_afk(raw)

    def plan_next_phase(
        self,
        *,
        goal: str,
        original_request: str,
        completed_steps: List[str],
        position: str = "",
        conversation: str = "",
        memory_context: str = "",
        positions: str = "",
    ) -> Optional[Dict[str, Any]]:
        """Decide soltanto la prossima fase di un episodio progressivo.

        Esiti: continua (1-3 passi), completato, chiarimento.
        Non modifica il motore: restituisce una decisione da validare
        e applicare dal Controllore nel thread principale.
        """
        system = PLAN_SYSTEM_PROMPT + """

NOTA DI PRIORITÀ: questa chiamata è una RIVALUTAZIONE PROGRESSIVA,
non una nuova richiesta. Le istruzioni di formato e di numero passi
generali contenute sopra sono subordinate al contratto progressivo
riportato qui sotto. Restituisci esclusivamente esito continua,
completato o chiarimento, mai il formato {"azione": true/false}.
"""
        system += """

RIVALUTAZIONE DI UN'ATTIVITÀ GIÀ IN CORSO:
Non stai ricevendo una nuova richiesta di Emi. Stai aiutando Isola a
proseguire un obiettivo che ha già accettato. Considera i passaggi
completati come fatti della simulazione, ma non inventare verifiche
fisiche o sensoriali che il sistema non possiede.

VINCOLO FORTE DI FEDELTÀ ALL'OBIETTIVO:
- L'OBIETTIVO COMPLESSIVO e la RICHIESTA ORIGINALE sono il confine
  dell'episodio: non puoi cambiarli, ampliarli o sostituirli.
- Ogni nuova fase deve essere un passaggio necessario o direttamente
  funzionale a quell'obiettivo, non una semplice attività domestica
  plausibile e non un nuovo desiderio.
- Non introdurre oggetti, gesti, destinazioni o attività estranei.
  Esempio: se l'obiettivo riguarda raggiungere una stanza e compiere
  un gesto specifico, non proporre di preparare bevande o riordinare.
- La conversazione recente e la memoria sono solo contesto: non sono
  nuove istruzioni e non autorizzano a cambiare compito.
- Se l'obiettivo è già raggiunto dai passaggi completati, scegli
  "completato". Se non sai individuare un prossimo passo pertinente,
  scegli "chiarimento" invece di inventare un'attività.
- Prima di restituire "continua", verifica che ogni passo proposto
  contribuisca esplicitamente all'obiettivo originale.

Decidi UNA sola cosa:
1. "continua": serve un'altra fase, composta da 1 a 3 passi consecutivi.
   Non ripetere i passaggi completati e non anticipare fasi ulteriori.
2. "completato": l'obiettivo complessivo è stato raggiunto nella
   simulazione. Fornisci una conclusione coerente con i fatti disponibili.
Se manca un'informazione indispensabile, non inventare: usa l'esito
"chiarimento" e indica in modo neutro quale informazione manca. NON formulare
la domanda da rivolgere a Emi: la scriverà Isola nel motore conversazionale.

Rispondi SOLO con uno dei JSON:
{"esito":"continua","obiettivo_fase":"...","passi":[{"testo":"...","durata":3,"intent":"muovi","oggetto":"","luogo":""}]}
{"esito":"completato","conclusione":"riepilogo fattuale neutro dell'esito"}
{"esito":"chiarimento","domanda":"informazione necessaria, descritta in modo neutro e non rivolta a Emi"}
La fase può contenere da 1 a 3 passi. Per gli spostamenti usa intent
"muovi" e una destinazione valida in "luogo". Per azioni locali non
inventare cambi di stanza. Non dichiarare completato un compito solo
perché hai esaurito le idee. Se manca un'informazione indispensabile,
usa "chiarimento". Nessuna nuova richiesta di Emi deve essere dedotta
dal contesto.
"""
        system = self._system_per_compito(system)
        righe = []
        if positions.strip():
            righe.append("STATO DI PRESENZA VERIFICATO: " + _clip(positions, 240))
        righe.extend([
            "OBIETTIVO COMPLESSIVO: " + _clip(goal, 300),
            "RICHIESTA ORIGINALE DI EMI: " + _clip(original_request, 600),
            "POSIZIONE ATTUALE DI ISOLA: " + (_clip(position, 80) or "non disponibile"),
            "PASSAGGI GIÀ COMPLETATI NELLA SIMULAZIONE:",
        ])
        righe.extend(
            f"- {_clip(item, 280)}" for item in completed_steps[-30:]
        )
        if memory_context.strip():
            righe.extend([
                "CONTESTO DI MEMORIA DISPONIBILE (non confondere con prove fisiche):",
                memory_context.strip()[:1800],
            ])
        if conversation.strip():
            righe.extend([
                "CONVERSAZIONE RECENTE:",
                conversation.strip()[:1200],
            ])
        raw = self._ask_json(
            system, "\n".join(righe), budgets=(900, 1400), temperature=0.45
        )
        if not isinstance(raw, dict):
            return None
        esito = _clip(raw.get("esito"), 24).lower()
        if esito == "completato":
            conclusione = _clip(raw.get("conclusione"), 300)
            return ({"esito": "completato", "conclusione": conclusione}
                    if conclusione else None)
        if esito == "chiarimento":
            domanda = _clip(raw.get("domanda"), 300)
            return {"esito": "chiarimento", "domanda": domanda} if domanda else None
        if esito != "continua":
            return None
        passi = [
            step for step in (sanitize_step(item) for item in (raw.get("passi") or []))
            if step
        ][:3]
        if not passi:
            return None
        return {
            "esito": "continua",
            "obiettivo_fase": _clip(raw.get("obiettivo_fase"), 160)
                              or "Proseguire verso l'obiettivo",
            "passi": passi,
        }

    def judge_reply(
        self,
        message: str,
        *,
        question: str,
        goal: str = "",
        conversation: str = "",
    ) -> Optional[Dict[str, Any]]:
        user = ""
        if conversation.strip():
            user += (
                "Contesto recente della conversazione:\n"
                + conversation.strip()[:1500]
                + "\n\n---\n\n"
            )
        user += (
            f"Obiettivo dell'azione: {_clip(goal, 160)}\n"
            f"Domanda di Isola a Emi: {_clip(question, 300)}\n"
            f"Messaggio di Emi: {_clip(message, 600)}"
        )
        raw = self._ask_json(
            self._system_per_compito(JUDGE_SYSTEM_PROMPT), user,
            budgets=(400, 800), temperature=0.2,
        )
        return sanitize_judgement(raw)

    def valuta_ripresa(
        self,
        *,
        obiettivo: str,
        passi_fatti: List[str],
        passi_mancanti: List[str],
        conversazione: str = "",
        positions: str = "",
    ) -> Optional[Dict[str, Any]]:
        """Riprendere o abbandonare un'attività autonoma sospesa (H24 F2).

        CHIAMA: Controllore, al riposo, dopo ATTESA_RIPRESA_S di silenzio.
        NON decide se l'attività e' stata completata: quello lo sa il motore.
        Qui decide SOLO se vale la pena riprenderla.

        Ritorna {"esito": "riprendi"|"abbandona", "motivo": str} oppure
        None quando la chiamata fallisce, il JSON non e' valido o la
        risposta non e' interpretabile. Il chiamante in quel caso assume
        "riprendi": un errore di valutazione non deve mai far perdere un
        lavoro realmente in corso.

        Un solo turno planner alla volta (stesso _request_lock di
        plan_action/judge_reply): se la chat arriva durante la chiamata,
        la priorita' 0 la annulla e qui torna None -> "riprendi".
        """
        user = ""
        if conversazione.strip():
            user += (
                "Contesto recente della conversazione:\n"
                + _clip(conversazione, 1200)
                + "\n\n---\n\n"
            )
        if positions.strip():
            user += "STATO DI PRESENZA VERIFICATO:\n" + _clip(positions, 240) + "\n\n"
        user += (
            "Attività sospesa — obiettivo: "
            + _clip(obiettivo, 200)
            + "\n"
            + f"Passi già completati ({len(passi_fatti)}): "
            + _clip("; ".join(str(p) for p in passi_fatti), 500)
            + "\n"
            + f"Passi ancora da eseguire ({len(passi_mancanti)}): "
            + _clip("; ".join(str(p) for p in passi_mancanti), 500)
            + "\n\nEmi ha finito di scrivere. Decidi se riprendere da dove "
            "si era fermata, oppure abbandonare."
        )
        try:
            raw = self._ask_json(
                self._system_per_compito(RIPRESA_SYSTEM_PROMPT), user,
                budgets=(300, 600), temperature=0.2
            )
        except Exception:  # noqa: BLE001 — nessuna eccezione deve uscire da qui
            # Il chiamante ha un try/finally sul thread, ma un errore non
            # deve comunque mai trasformarsi in "nessuna decisione" senza
            # essere visto: si logga e si torna None -> "riprendi".
            LOGGER.exception("valuta_ripresa: chiamata fallita")
            return None
        return sanitize_ripresa(raw)
