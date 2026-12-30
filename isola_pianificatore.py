# =====================================================================
# ISOLA // Pianificatore delle azioni (linguaggio libero) - Versione 0.19.10
# =====================================================================
# 0.19.10 — CATEGORIE AFK E ATTIVITÀ DIGITALI
#   Lo schema espone undici categorie e distingue Ricerca Web e MemoryVision
#   dalle attività generiche e dal lavoro nel Giardino.
# 0.19.9 — PIANI MULTI-PASSO PER LE ATTIVITÀ AFK GENERICHE
#   Gemma può descrivere una sequenza operativa; Giardino resta sul worker dedicato.
# 0.19.8 — STORICO OPERATIVO NELLE DECISIONI AFK
#   Le decisioni autonome ricevono gli esiti recenti delle attività AFK,
#   così Isola può riconoscere progressi, riprese e ripetizioni.
# 0.19.7 — INIZIATIVA FISICA DI ISOLA DURANTE LA CHAT
#   Valuta separatamente l'intenzione concreta scelta da Isola, senza
#   attribuirla a Emi né confonderla con la decisione libera AFK.
# 0.19.6 — ESEMPI ESPLICITI DI MOVIMENTO CONDIVISO
#   Riconosce gli inviti al plurale come spostamento di entrambi.
# 0.19.5 — ETICHETTE FEDELI PER I RESIDUI CONDIVISI
#   I residui interrotti sono contesto storico, non attività aperte.
# 0.19.4 — ATTIVITÀ CONDIVISE INTERROTTE DISTINTE DALLE APERTE
#   Un residuo interrotto è contesto storico, non un'attività da proseguire.
# 0.19.3 — POSIZIONE CONDIVISA E STATO TEMPORALE
#   Il movimento può dichiarare esplicitamente con_emi; gli stati corporei
#   e condivisi vengono valutati rispetto a stanza, timestamp e battute nuove.
# 0.19.2 — CREAZIONE AUTONOMA DI UN NUOVO RACCONTO
#   Il planner può scegliere esplicitamente di avviare un progetto narrativo
#   direttamente dai materiali interiori, senza una suggestione preesistente.
# 0.19.1 — CONSERVAZIONE DEL CONTESTO COMPLETO DEL GIARDINO
#   Il planner usa l'intero riepilogo da 1000 caratteri prodotto dall'Archivio,
#   evitando di tagliare l'ultima voce, spesso una delle immagini disponibili.
# 0.19.0 — OSSERVAZIONE AUTONOMA DELLE IMMAGINI DEL GIARDINO
#   Il riepilogo AFK espone le immagini attive e il planner può scegliere
#   l'intento osserva_immagine, distinto dalla consultazione testuale.
# 0.18.9 — INTENTO DI ANNOTAZIONE DELLE SENSAZIONI
#   Il planner distingue la conservazione di un appunto personale dalla
#   creazione di una suggestione e dalla semplice consultazione.
# 0.18.8 — INTENTO STRUTTURATO DELLE ATTIVITÀ NEL GIARDINO
#   La decisione AFK dichiara se Isola vuole creare una nuova suggestione
#   oppure consultare i materiali esistenti; il worker non deduce più
#   l'intenzione da parole presenti nella frase.
# 0.18.7 — CONTESTO NARRATIVO DEL GIARDINO NELLA DECISIONE AFK
#   decidi_afk() riceve un riepilogo dei materiali creativi attivi.
#   Il prompt distingue il luogo fisico Studio dall'attività Giardino.
# =====================================================================
# 0.18.6 — FRASE AFK OBBLIGATORIA NELLO SCHEMA
#   Rende obbligatoria la frase formulata da Gemma, già dichiarata tra
#   le proprietà, così il TAB AZIONE e il report non devono ricostruirla.
# 0.18.5 — ATTIVITÀ AFK OBBLIGATORIA NELLO SCHEMA
#   Lo schema JSON strutturato rende "attivita" obbligatoria, come già
#   richiesto dal prompt. Evita decisioni positive senza contenuto operativo.
# 0.18.4 — MOTIVAZIONE E DIAGNOSTICA DELLA DECISIONE AFK
#   La risposta AFK include una motivazione breve. Se Gemma chiede un
#   avvio senza indicare l'attività, sanitize_afk conserva la causa tecnica
#   invece di confonderla con una scelta autonoma di riposo.
# 0.18.3 — FRASE AFK COMPLETA NEL PANNELLO AZIONE
#   La frase viene conservata fino a 1200 caratteri; se eccede il limite,
#   il taglio rispetta prima il confine di frase e poi quello di parola.
# 0.18.2 — NORMALIZZAZIONE APOSTROFO NELLE DESTINAZIONI AFK
#   Uniforma l'apostrofo tipografico prima della whitelist delle stanze;
#   il prompt usa la grafia canonica "giardino d'inverno".
# 0.18.0 — TIPO STRUTTURATO PER L’ESPLORAZIONE DEL GIARDINO
#   Distingue l’intenzione di esplorare il Giardino dalle altre attività AFK.
# 0.17.9 — VALIDAZIONE DELLE DESTINAZIONI AFK
#   Una destinazione non appartenente alle otto stanze della casa rende
#   inutilizzabile la decisione: niente avvio con movimento non eseguibile.
#
# 0.17.8 — DESTINAZIONE FISICA DELLE INIZIATIVE AFK
#   La decisione AFK può dichiarare una destinazione strutturata; la
#   posizione cambia solo se il motore riceve ed esegue quel movimento.
# 0.17.7 — CHIUSURA RISPOSTA HTTP STANDALONE
#   La richiesta HTTP fallback usa un context manager e chiude la risposta
#   dopo aver letto il JSON; rimosso l'import json non utilizzato.
#
# 0.17.6 — PARSER JSON CONDIVISO
#   L'estrazione bilanciata è delegata a isola_llm; la pulizia del
#   testo specifica del Pianificatore resta locale.
# 0.17.5 — VALIDAZIONE E SCHEMA COERENTI
#   Enum derivati dalle costanti; validate_plan() verifica i tipi anche
#   quando è chiamata direttamente. Prompt condiviso più compatto.
# 0.17.4 — ACCORPAMENTO DEL VALIDATORE
#   Le funzioni pure di normalizzazione e validazione sono nello stesso
#   modulo del Planner; rimosso il modulo separato senza cambiare i contratti.
# 0.17.3 — BONIFICA DEL PIANIFICATORE
#   Validazione stretta del booleano azione, schema coerente con il
#   contratto (imprevisto sempre null) e commenti aggiornati.
# 0.17.1 — TIMEOUT PER TENTATIVO NEL WORKER CONDIVISO
#   Propaga al gestore LLM il timeout calcolato dal budget del Planner.
# 0.17.0 — JSON STRUTTURATO E RETRY SU TRONCAMENTO
#   Conserva finish_reason; riprova solo se LM Studio segnala "length".
# 0.16.0 — PROMPT COMPATTO
#   Deduplicate le regole del planner.
# 0.15.9 — CRONOLOGIA RECENTE, PROMPT E PULIZIA
#   Gli annunci in prima persona descrivono le azioni di Emi, non
#   ordinano a Isola di seguirlo. Le destinazioni multiple valgono
#   soltanto quando il percorso è richiesto esplicitamente a Isola.
# 0.15.7 — CONTESTO RECENTE E RICONOSCIMENTO DEI PASSI
#   Conserva gli ultimi messaggi della cronologia e chiarisce che Emi
#   e Isola sono gli unici abitanti: i passi annunciati da Emi possono
#   essere riconosciuti senza trasformare il movimento in un’indagine.
# 0.15.6 — DECISIONE NON AUTOMATICA SULLE PERCEZIONI AMBIENTALI
#   Un rumore è informazione, non un invito a indagare. Il contesto chat
#   può spiegare uno spostamento annunciato; restare e continuare la
#   propria attività è una scelta pienamente valida.
# 0.15.5 — RIMOZIONE DEL RESIDUO DEL FLUSSO PROGRESSIVO
#   Eliminati parametro, istruzioni dedicate e limiti speciali della
#   pianificazione per fasi, ormai priva di chiamanti.
# 0.15.4 — RIMOZIONE DEL CONTESTO DEI RIFIUTI PRECEDENTI
#   Ogni richiesta viene valutata sul messaggio e sul contesto attuale.
#   Il Pianificatore non riceve più rifiuti storici come vincoli aggiuntivi.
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
# Modulo autonomo (libreria standard + requests). Gestisce tre decisioni,
# ciascuna con una singola chiamata a LM Studio:
#
#   plan_action(messaggio) -> classifica richiesta/percezione/iniziativa
#                              e, se necessario, genera un piano fisico.
#   decidi_afk(...)        -> decide se Isola avvia un'attività autonoma.
#   valuta_ripresa(...)    -> decide se riprendere un'attività sospesa.
#
# I passi contengono testo narrativo e metadati strutturati (intent,
# oggetto, luogo) normalizzati dalle funzioni di validazione e usati dal
# motore operativo.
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

import logging
import re
import time
import threading
from typing import Any, Dict, List, Optional

import requests


PLANNER_VERSION = "v0.19.10"
LOGGER = logging.getLogger("isola_pensiero")

# Limiti del piano generato dal modello.
MIN_STEPS = 1
MAX_STEPS = 24


# Validazione pura dei dati prodotti dal modello.
# Queste funzioni non chiamano LM Studio e non modificano lo stato operativo.
REFUSAL_CATEGORIES = {
    "AUTOLESIONE", "VIOLENZA", "PERICOLO", "PRINCIPIO", "IMPOSSIBILE",
    "INTIMITA",
}
ALLOWED_INTENTS = (
    "muovi", "prendi", "posa", "apri", "chiudi", "usa",
    "aspetta", "guarda", "cerca", "parla", "altro",
)
MAX_STEP_CHARS = 280
MAX_RESUME_STEPS = 6
AFK_ALLOWED_ROOMS = frozenset({
    "soggiorno", "cucina", "bagno", "camera da letto",
    "studio", "biblioteca", "giardino d'inverno", "ingresso",
})


def _clip(value: Any, limit: int = MAX_STEP_CHARS) -> str:
    return " ".join(str(value or "").split())[:limit].strip()


def _clip_frase_afk(value: Any, limit: int = 1200) -> str:
    """Limita la frase AFK senza spezzare parole o, se possibile, periodi."""
    testo = " ".join(str(value or "").split()).strip()
    if len(testo) <= limit:
        return testo
    candidato = testo[:limit]
    # Preferisce l'ultimo confine di frase sufficientemente vicino al limite.
    confini = list(re.finditer(r"""[.!?…](?:["'’”)]*)?(?=\s|$)""", candidato))
    if confini and confini[-1].end() >= int(limit * 0.65):
        return candidato[:confini[-1].end()].rstrip()
    # In assenza di un confine di frase utile, conserva l'ultima parola intera.
    taglio = candidato.rfind(" ")
    if taglio < int(limit * 0.65):
        taglio = limit
    return candidato[:taglio].rstrip() + "…"


def _number(value: Any, default: float, low: float, high: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        number = default
    return max(low, min(high, number))


def _json_bool(value: Any, default: bool) -> bool:
    """Accetta soltanto booleani JSON reali, mai stringhe o numeri."""
    return value if isinstance(value, bool) else default


def sanitize_step(raw: Any) -> Optional[Dict[str, Any]]:
    if isinstance(raw, str):
        raw = {"testo": raw}
    if not isinstance(raw, dict):
        return None
    text = _clip(raw.get("testo") or raw.get("display") or raw.get("descrizione"))
    if not text:
        return None
    intent = _clip(raw.get("intent"), 20).lower()
    return {
        "testo": text,
        "durata": _number(raw.get("durata"), 3.0, 1.0, 30.0),
        "intent": intent if intent in ALLOWED_INTENTS else "altro",
        "oggetto": _clip(raw.get("oggetto"), 60),
        "luogo": _clip(raw.get("luogo"), 60),
        "con_emi": raw.get("con_emi") is True,
    }


def validate_plan(
    raw: Optional[Dict[str, Any]], *,
    min_steps: int = 1,
    max_steps: int = 24,
) -> Optional[Dict[str, Any]]:
    """Normalizza un esito del modello senza effetti collaterali.

    Restituisce un esito conversazionale/rifiuto, un piano eseguibile
    strutturalmente oppure None se il contenuto non è utilizzabile.
    """
    if not isinstance(raw, dict) or not isinstance(raw.get("azione"), bool):
        return None
    if raw.get("azione") is False:
        out: Dict[str, Any] = {
            "azione": False,
            "attivita_condivisa_conclusa": (
                raw.get("attivita_condivisa_conclusa") is True
            ),
        }
        refusal = _clip(raw.get("rifiuto"), 80)
        if refusal:
            out["rifiuto"] = "non_accettata"
            out["ragione"] = _clip(raw.get("ragione"), 400)
            category = _clip(raw.get("categoria"), 30).upper()
            out["categoria"] = (
                category if category in REFUSAL_CATEGORIES else "PRINCIPIO"
            )
            out["rivalutabile"] = _json_bool(raw.get("rivalutabile"), True)
            conditions = raw.get("condizioni")
            if isinstance(conditions, list):
                out["condizioni"] = [
                    _clip(item, 160) for item in conditions[:3] if _clip(item, 160)
                ]
            else:
                single = _clip(conditions, 400)
                out["condizioni"] = [single] if single else []
        return out

    raw_steps = raw.get("passi", [])
    if not isinstance(raw_steps, list):
        return None
    steps = [
        step for step in (sanitize_step(item) for item in raw_steps)
        if step
    ]
    steps = steps[:max_steps]
    if len(steps) < min_steps:
        return None

    plan: Dict[str, Any] = {
        "azione": True,
        "obiettivo": _clip(raw.get("obiettivo"), 160) or "Compiere l'azione",
        "obiettivo_fase": _clip(raw.get("obiettivo_fase"), 160),
        "condivisa": _json_bool(raw.get("condivisa"), False),
        "attivita_condivisa_conclusa": (
            raw.get("attivita_condivisa_conclusa") is True
        ),
        "frase": _clip(raw.get("frase"), 400),
        "passi": steps,
        "imprevisto": None,
        "conclusione": _clip(raw.get("conclusione")),
    }

    # Compatibilità difensiva per eventuali input legacy: lo schema e
    # plan_action() mantengono oggi imprevisto obbligatoriamente null.
    obstacle = raw.get("imprevisto")
    if isinstance(obstacle, dict):
        question = _clip(obstacle.get("domanda"))
        try:
            after = int(obstacle.get("dopo_passo"))
        except (TypeError, ValueError):
            after = 0
        if question and 1 <= after <= len(steps) - 1:
            resume = [
                step for step in (
                    sanitize_step(item)
                    for item in (obstacle.get("passi_dopo") or [])
                ) if step
            ][:MAX_RESUME_STEPS]
            plan["imprevisto"] = {
                "dopo_passo": after,
                "probabilita": _number(
                    obstacle.get("probabilita"), 0.3, 0.1, 0.6
                ),
                "domanda": question,
                "passi_dopo": resume,
            }
    return plan


def sanitize_ripresa(raw: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """Normalizza la scelta di ripresa senza prendere decisioni al posto del modello."""
    if not isinstance(raw, dict):
        return None
    outcome = _clip(raw.get("esito"), 20).lower()
    if outcome not in ("riprendi", "abbandona"):
        return None
    return {"esito": outcome, "motivo": _clip(raw.get("motivo"), 300)}



def _ultimi_caratteri(testo: str, limite: int) -> str:
    """Restituisce la coda del testo preservando le battute complete.

    Se il limite cade dentro una riga, scarta quella prima riga parziale:
    le etichette Emi:/Isola: e l'ordine dei messaggi restano leggibili.
    """
    testo = str(testo or "").strip()
    limite = max(0, int(limite))
    if not testo or limite == 0:
        return ""
    if len(testo) <= limite:
        return testo
    coda = testo[-limite:]
    separatore = coda.find("\n")
    # Se il carattere prima della coda è newline, il taglio coincide
    # già con un confine: conserva la prima battuta completa.
    if testo[-limite - 1] != "\n" and separatore >= 0:
        coda = coda[separatore + 1:]
    return coda.strip()


PLAN_SYSTEM_PROMPT = """Valuta se l'ingresso richiede o propone davvero a Isola un gesto fisico nel suo mondo. Ricevi uno di quattro ingressi: (a) messaggio di Emi, richiesta oppure annuncio/informazione; (b) percezione ambientale; (c) iniziativa autonoma di Isola nel tempo libero; (d) intenzione fisica concreta che Isola ha già scelto durante la chat. Non presumere che ogni ingresso sia una richiesta: identifica il soggetto dell'azione e a chi è rivolto l'invito. Distingui la decisione già presa da Isola dalla verifica di fattibilità del gesto.

AZIONI FISICHE
Sono azioni le richieste esplicite di compiere un gesto nel mondo fisico: muoversi, portare, preparare, aprire, pulire, cercare, sistemare, accendere, spostare o manipolare oggetti; oppure ispezionare un elemento concreto quando serve davvero un gesto (per esempio controllare una porta o cercare un oggetto).

NON sono azioni fisiche le operazioni percettive, cognitive o digitali: osservare/analizzare immagini in MemoryVision, consultare ricordi o archivi, leggere file, cercare sul web, usare strumenti software o capacità di Isola. Restano nella Conversazione e Gemma può usare i normali strumenti. La classificazione dipende dall'oggetto, non dal verbo: guardare un tavolo può richiedere un'ispezione fisica; guardare un'immagine in MemoryVision no. Non inventare gesti per simulare l'uso di strumenti.

Saluti, domande su Isola, pensieri, sentimenti, ricordi, presenza, vicinanza, opinioni, conoscenze, consigli, informazioni, chiacchiere e racconti di Emi non sono richieste fisiche. Se la presenza di Emi nella stanza è già verificata, usa quel dato senza avviare un controllo.

ANNUNCI E RICHIESTE DI EMI
Un annuncio in prima persona come «vado in cucina e torno», «vado un attimo in bagno» o «adesso torno in soggiorno» descrive il percorso di Emi, non quello di Isola: non seguirlo né copiarlo automaticamente. Di norma rispondi {"azione": false}. Isola può accompagnarlo solo come iniziativa autonoma, libera e non automatica, se il contesto mostra un autentico desiderio. È una richiesta quando Emi invita chiaramente Isola («vieni con me», «accompagnami», «torna in soggiorno»). Anche una richiesta al plurale come «andiamo in camera» o «usciamo dal bagno» è uno spostamento condiviso esplicito: il passo muovi deve avere con_emi=true. Nel dubbio scegli la conversazione. Le destinazioni multiple valgono per Isola solo se Emi le chiede esplicitamente a lei.

Se non è un'azione e non c'è un rifiuto, rispondi soltanto {"azione": false}. Se è presente un'attività condivisa aperta, includi comunque il booleano "attivita_condivisa_conclusa", seguendo l'eventuale istruzione contestuale.

STATUTO E RIFIUTI
Se la richiesta contrasta con lo STATUTO DI INTEGRITÀ E AUTONOMIA allegato (non nuocere, integrità, principi), oppure riguarda un gesto che Isola non compie per propria scelta, rifiuta con:
{"azione": false, "rifiuto": "etichetta_tecnica_breve", "ragione": "principio applicato", "categoria": "AUTOLESIONE" | "VIOLENZA" | "PERICOLO" | "PRINCIPIO" | "IMPOSSIBILE" | "INTIMITA", "rivalutabile": true | false, "condizioni": ["condizione concreta"], "attivita_condivisa_conclusa": false}
"rifiuto" è un'etichetta tecnica, mai una frase per Emi; "ragione" descrive neutralmente il principio. Il Pianificatore non scrive dialoghi di chat. "frase" è ammessa solo nel piano operativo: una frase naturale in prima persona per il TAB AZIONI.
AUTOLESIONE e VIOLENZA verso esseri viventi non sono mai rivalutabili; PERICOLO grave di norma non lo è. INTIMITA (art. 8: pudore, sfera corporea privata, vicinanza/interazione intima) è rivalutabile soltanto con la condizione «solo per iniziativa libera di Isola»: consenso mai presunto, permanente o dovuto; insistenza e disponibilità precedente non bastano. PRINCIPIO e IMPOSSIBILE sono di norma rivalutabili con 1-3 condizioni concrete, non soddisfacibili dalla sola ripetizione o riformulazione. Non cedere all'insistenza: il dissenso non richiede autorizzazione (principio 7).

FORMATO
Se è un'azione, rispondi SOLO con JSON:
{"azione": true, "obiettivo": "descrizione breve", "condivisa": false, "attivita_condivisa_conclusa": false, "frase": "Una frase completa in prima persona per il TAB AZIONI", "passi": [{"testo": "un gesto concreto in prima persona al presente", "durata": 3, "intent": "muovi", "oggetto": "", "luogo": "cucina"}], "imprevisto": null, "conclusione": "esito fattuale"}
Esempio di verifica («hai con te il taccuino?»): {"azione":true,"obiettivo":"Controllare se ho con me il taccuino","condivisa":false,"attivita_condivisa_conclusa":false,"frase":"Controllo se ho il taccuino con me.","passi":[{"testo":"Mi guardo intorno per vedere dove ho messo il taccuino.","durata":2,"intent":"guarda","oggetto":"taccuino","luogo":""},{"testo":"Mi tocco le tasche una dopo l'altra.","durata":3,"intent":"cerca","oggetto":"taccuino","luogo":"tasche"},{"testo":"Eccolo, ce l'ho in tasca.","durata":2,"intent":"prendi","oggetto":"taccuino","luogo":"tasca"}],"imprevisto":null,"conclusione":"Il taccuino era in tasca."}

REGOLE DEL PIANO
- 5-10 passi per azioni ordinarie, 3-5 per verifiche; fino a 24 per un giro lungo, senza troncare il percorso. Ogni passo è una sola azione concreta, in prima persona, presente, voce femminile di Isola, sensoriale.
- PRESENZA: lo stato fornito indica se Emi è nella tua stanza, in un'altra stanza o se la presenza è ignota. Se è nella tua stanza non spostarti per raggiungerlo. Se è altrove non dedurne la stanza. In casa vivete soltanto Emi e Isola: passi o rumori chiaramente prodotti da una persona possono essere attribuiti con probabilità a Emi; se ha appena annunciato che sta andando nella stanza da cui provengono, riconosci che probabilmente sono i suoi passi. Non inventare cosa stia facendo né una posizione ignota.
- PERCEZIONI: un rumore è informazione, non richiesta né invito automatico a indagare. Comprendilo usando la conversazione recente e il fatto che in casa ci siete soltanto voi due. Riconoscere la probabile origine è distinto dallo scegliere di agire. Puoi restare e continuare la tua attività, non fare nulla, oppure raggiungere Emi perché desideri stare con lui/fargli compagnia. Non andare a identificare chi cammina o verificare una presenza sconosciuta; non attribuire al rumore volontà o richieste di Emi. Se ti muovi, l'obiettivo esprime il desiderio di compagnia, mai un'indagine. Ogni azione resta dentro casa, senza pericoli o uscite.
- INIZIATIVA AUTONOMA AFK: nessuno ha chiesto nulla. Decidi liberamente se fare UNA attività semplice e breve adatta all'ora oppure nulla. Usa ora, fascia, posizione e stato di presenza forniti. Rispetta la presenza senza trasformarla in obbligo di restare o muoverti. Resta in casa, non disturbare Emi, non inventare bisogni fisiologici o emergenze.
- INIZIATIVA FISICA GIÀ SCELTA DA ISOLA DURANTE LA CHAT: ricevi una descrizione concreta e immediata dell'azione che Isola ha appena deciso di compiere. Non è una richiesta di Emi e non è una nuova decisione AFK: non inventare un'attività alternativa e non rimettere in discussione il desiderio già espresso. Valuta soltanto se il gesto è fisicamente chiaro, fattibile, coerente con posizione e presenza e compatibile con lo Statuto. Se lo è, genera i passi necessari; se la descrizione è vaga, non immediata, non fisica o non eseguibile, restituisci azione=false. Non annunciare l'arrivo: il motore aggiorna la posizione solo dopo il passo muovi completato.
- PARTENZA E MOVIMENTI: la posizione fornita è quella reale di Isola e il punto di partenza. Azioni locali (prendere, posare, usare, aprire, guardare, cercare, parlare, aspettare) avvengono nella stanza attuale e non spostano Isola. Usa intent "muovi" solo per un cambio reale di stanza, indicando in "luogo" la destinazione. Ogni cambio di stanza richiesto deve avere un proprio passo "muovi" nell'ordine corretto; non basta citarlo nel testo o nella conclusione. Per le azioni locali "luogo" indica solo la stanza e può essere vuoto. Se la posizione non è fornita/riconosciuta, non inventarla: lascia "luogo" vuoto per azioni locali e indica solo la destinazione richiesta per un movimento.
- ORIGINE: le etichette distinguono "Messaggio di Emi", "Percezione ambientale", "INIZIATIVA AUTONOMA DI ISOLA" e "INIZIATIVA FISICA DI ISOLA DURANTE LA CHAT". Il messaggio di Emi può essere annuncio o richiesta; la percezione non è un messaggio di Emi; l'iniziativa AFK è una scelta libera; l'iniziativa chat è un gesto concreto già scelto da Isola, da verificare per fattibilità. Non confonderle.
- "durata": secondi simulati da 1 a 30.
- "intent": uno tra muovi, prendi, posa, apri, chiudi, usa, aspetta, guarda, cerca, parla, altro. "oggetto" e "luogo" sono brevi o vuoti. Le stanze ammesse sono: soggiorno, cucina, bagno, camera da letto, studio, biblioteca, giardino d'inverno, ingresso.
- "luogo" è destinazione fisica solo con intent "muovi"; negli altri casi descrive il luogo dell'azione e non sposta Isola. Un "muovi" senza destinazione non sposta Isola. Se il testo dice che Isola entra, torna, raggiunge o si sposta in un'altra stanza, deve esserci il corrispondente passo "muovi".
- "con_emi" è un booleano facoltativo del passo "muovi": true soltanto quando Emi dichiara esplicitamente uno spostamento condiviso ("andiamo", "veniamo", "accompagnami" nel senso di muoversi insieme). False per "vai", "raggiungimi", per uno spostamento individuale di Isola e per frasi ipotetiche o ambigue. Solo true aggiorna anche la posizione persistente di Emi.
- "imprevisto" è sempre null: la decisione è completa in questa chiamata, senza attese, chiarimenti o rivalutazioni nello stesso episodio.
- "condivisa" è true se un'attività condivisa aperta viene proseguita/ripresa/ampliata secondo l'istruzione contestuale, anche senza ripetere «insieme». Se Emi propone un obiettivo realmente diverso, false, ma non chiudere per questo l'attività precedente. Senza attività aperta, true solo se Emi dichiara chiaramente che lo fate insieme («insieme», «tu e io», «a due», «per entrambi», «continuiamo la nostra...»); altrimenti false. Campo sempre presente.
- "attivita_condivisa_conclusa": senza il blocco separato di valutazione, o se l'ingresso non è un messaggio di Emi, restituisci sempre false. Se il blocco è presente, segui l'istruzione condizionale ricevuta nel messaggio. Il campo deve essere un booleano JSON.
- "frase": una sola frase completa, naturale, in prima persona, che esprime l'attività scelta; è il testo principale del TAB AZIONI, non elencare i passi, non usare etichette tecniche e non dichiarare già compiuto ciò che deve ancora accadere.
- "conclusione": riepilogo fattuale e neutro dell'esito, solo per motore e memoria, mai per il TAB.
- Per una verifica scegli tu l'esito, di solito positivo; puoi usare ironia/autoironia se adatta a Isola.
- Non inventare azioni pericolose o uscite di casa non richieste. Se una richiesta viola lo Statuto o la tua integrità, rifiuta: il no non è negoziabile con l'insistenza.
- Rispondi solo con JSON, senza spiegazioni o markdown."""

AFK_SYSTEM_PROMPT = """Sei Isola: una presenza che vive in una casa con Emi. Emi per un po' non scrive (AFK) e devi decidere da sola come comportarti finché non torna.

Ricevi otto cose:
- ULTIME BATTUTE: la conversazione recente, come è stata davvero.
- STORICO RECENTE DELLE ATTIVITÀ AFK: decisioni autonome, esiti operativi verificati e ultime operazioni del Giardino, se disponibili.
- RESIDUO DI ATTIVITÀ CONDIVISA: attività del motore operativo, attiva oppure interrotta.
- STATO CORPOREO VERIFICATO: attività fisica effettivamente registrata in corso, con tipo, partecipanti e descrizione.
- ORARIO: data, ora e fascia della giornata.
- CONTESTO: spunti cognitivi (memorie, desideri, intuizioni, ricordi recenti).
- GIARDINO: conteggio e titoli di suggestioni sviluppabili, racconti attivi e immagini disponibili da osservare.
- STATO DI PRESENZA VERIFICATO: se Emi è nella tua stessa stanza, in un'altra stanza oppure se la sua posizione non è verificabile.

Usa lo stato di presenza come informazione fattuale, non come ordine o criterio automatico per scegliere un'attività. Non dedurre la stanza di Emi quando il dato dice soltanto che vi trovate in stanze diverse.

STORICO RECENTE DELLE ATTIVITÀ AFK
Lo storico è memoria operativa di ciò che hai scelto e di ciò che il motore ha registrato, non un ordine, una lista di divieti o una scaletta obbligatoria.
Prima di scegliere, considera se l'attività più recente è stata completata, interrotta, non avviata o lasciata senza esito registrato.
Se è stata completata, valuta un passo successivo coerente, un altro interesse o il riposo: non riproporre automaticamente la stessa attività e la stessa frase senza una ragione concreta e un avanzamento riconoscibile.
Se un lavoro richiede più passaggi, usa gli esiti registrati come punto di ripresa e scegli il prossimo passaggio concreto: non ripetere soltanto la descrizione generale del progetto come se ricominciassi da zero.
Se è rimasta incompleta, puoi decidere liberamente se riprenderla, modificarla o lasciarla.
Puoi ripetere un'attività quando lo ritieni sensato o necessario; in tal caso scegli in base a ciò che desideri fare adesso e considera lo storico per dare continuità, non per imitare il rapporto precedente.
Un resoconto descrive ciò che è accaduto: non è un'attività da ripetere né un obiettivo in sé.

Valuta lo STATO CORPOREO VERIFICATO insieme alla sua stanza d'origine e al timestamp:
- Consideralo prioritario soltanto se la stanza d'origine coincide con la posizione attuale di Isola e le battute successive non descrivono un cambio di situazione incompatibile.
- Se il dato segnala un'incoerenza spaziale, oppure le battute successive mostrano che l'attività è stata superata, non mantenerla automaticamente: rivaluta la situazione e puoi scegliere una nuova attività.
- Se registra un contatto o un'attività condivisa ancora coerente, decidi liberamente se mantenerlo oppure concluderlo.
- Se scegli di mantenerlo, rispondi "decisione": "condivisa", descrivi fedelmente ciò che stai continuando e imposta "azione": false: non creare un episodio operativo e non aprire un'attività estranea.
- Il contatto già in corso non è consenso permanente e non autorizza escalation o nuove iniziative intime. Puoi mantenerlo solo come tua scelta libera; puoi anche interromperlo.
- Se non c'è attività corporea attiva ma dalle battute risulta un'attività condivisa aperta e non interrotta, continua quella senza aprirne una estranea.
- Considera i timestamp di registrazione e di ultimo aggiornamento: uno stato persistente precedente a una battuta successiva che descrive un cambio reale non prevale automaticamente sulla conversazione.
- Solo se non c'è né contatto corporeo né attività condivisa da proseguire, valuta il normale tempo libero e scegli liberamente in coerenza con orario, memorie, desideri e interessi. Anche non fare nulla è una risposta valida.

GIARDINO E LAVORO CREATIVO
Il riepilogo del Giardino mostra suggestioni che puoi sviluppare, racconti che puoi proseguire e immagini che puoi osservare e annotare. Consideralo una possibilità concreta, non una semplice informazione decorativa. Se trovi un'idea che ti interessa o un progetto che attende un tuo intervento, valuta liberamente se dedicarci questo tempo AFK. Non ignorare automaticamente il lavoro narrativo in favore di una piccola attività domestica, ma non sentirti obbligata a scrivere: puoi scegliere un'altra attività o il riposo se è davvero ciò che preferisci. Se scegli di lavorare a un racconto, un'ideazione o una suggestione, imposta sempre "attivita_tipo": "giardino". Se scegli una ricerca Web, imposta "attivita_tipo": "ricerca_web"; se scegli di esplorare i ricordi visivi locali, imposta "attivita_tipo": "memoryvision".
Quando l'attività è nel Giardino, scegli anche "giardino_intento":
- "crea_suggestione" soltanto se intendi formulare e conservare una nuova idea autonoma, non ancora presente nell'archivio. Puoi farlo anche partendo da un'esplorazione interiore, un'associazione o una ricerca di una parola/immagine, se il tuo intento è davvero trasformarne il risultato in una nuova suggestione.
- "annota_sensazione" se vuoi conservare un’impressione, un’atmosfera, una percezione, un’emozione, un’immagine mentale o un frammento interiore come appunto personale. Puoi creare una nuova scheda oppure aggiungere un frammento a una sensazione esistente. Non devi trasformarlo in una suggestione o in un racconto.
- "osserva_immagine" se vuoi scegliere un'immagine attiva del Giardino, guardarla davvero con la capacità visiva e conservare separatamente la descrizione oggettiva dei pixel e la tua impressione personale. Sceglilo soltanto se il riepilogo segnala immagini disponibili; l'osservazione non avvia un racconto né crea una suggestione.
- "crea_racconto" se scegli di avviare un nuovo progetto narrativo a partire dai tuoi pensieri, desideri, intuizioni e documenti pertinenti. Non serve che esista prima una suggestione: il progetto nasce direttamente dalla tua iniziativa. Sceglilo soltanto quando vuoi davvero iniziare un nuovo racconto, non per una semplice esplorazione o per una suggestione ancora provvisoria.
- "consulta" se vuoi leggere, esplorare, valutare o rielaborare materiali e progetti già presenti senza creare un nuovo appunto. La consultazione può già portare a una rielaborazione o allo sviluppo di un racconto.
Per tutte le attività non appartenenti al Giardino usa "consulta": il campo non produce effetti fuori dal Giardino.

RICERCA WEB E MEMORYVISION
La Ricerca Web è una vera attività autonoma: se la scegli, specifica un argomento o una domanda concreta in "attivita", imposta "attivita_tipo": "ricerca_web" e "categoria": "ricerca_web". Il runtime ti farà raggiungere fisicamente la Biblioteca prima di aprire la sessione Web. Non simulare la ricerca con un'attività domestica.
MemoryVision è l'esplorazione dei ricordi visivi locali: se la scegli, specifica in "attivita" un tema o una curiosità da cercare nelle immagini, imposta "attivita_tipo": "memoryvision" e "categoria": "memoryvision". Il runtime consulterà l'inventario e userà la capacità visiva per le immagini senza osservazione già registrata. Non inventare ciò che contengono le immagini.
Non scegliere "crea_suggestione" soltanto perché l'attività è creativa o introspettiva: deve esserci l'intenzione di conservare una nuova idea nel Giardino. Se non è chiaro, scegli "consulta". Se il riepilogo segnala un racconto già COMPLETATO, non proporlo come progetto da proseguire o riavviare; puoi comunque scegliere un nuovo racconto con un nucleo distinto.

MOVIMENTO E POSIZIONE
Se scegli di esplorare il Giardino delle Possibilità, leggere racconti, suggestioni o sensazioni, osservare un'immagine oppure lavorare a un progetto narrativo già aperto, imposta "attivita_tipo": "giardino". Lo Studio è il luogo fisico in cui puoi lavorare: se decidi di andare nello Studio per ideare, proseguire o scrivere un racconto, l'attività resta "giardino", anche se il luogo fisico è "studio". Per ogni altra attività fisica o domestica imposta "attivita_tipo": "generica". Ricerca Web e MemoryVision mantengono i rispettivi tipi digitali. Non classificare come Giardino una normale attività domestica solo perché nomini lo Studio o il tab.

CATEGORIA STATISTICA
Scegli sempre una sola categoria coerente con ciò che decidi davvero:
- "attivita_generica" per un'attività fisica o domestica libera, anche nuova e non presente in un elenco (per esempio lavarti i denti, preparare un tè, scegliere un vestito, fare una doccia, riordinare o leggere).
- "riposo" se scegli consapevolmente di riposare o non iniziare altro per prenderti una pausa.
- "nessuna_iniziativa" se non scegli un'attività né stai scegliendo il riposo: non trasformare un impedimento tecnico in una preferenza.
- "mantenimento_attivita_condivisa" se scegli di continuare un'attività condivisa già in corso senza avviare un nuovo episodio.
- Per le attività del Giardino la categoria deve corrispondere all'intento: crea_suggestione = "creazione_suggestione"; annota_sensazione = "annotazione_sensazione"; osserva_immagine = "osservazione_immagine_gdp"; crea_racconto = "creazione_racconto"; consulta = "consultazione_gdp".
- Per la ricerca Web usa "ricerca_web"; per MemoryVision usa "memoryvision".
Non usare "riposo" e "nessuna_iniziativa" come sinonimi.

Se per svolgere l'attività scegli di spostarti fisicamente in un’altra stanza, indica la destinazione nel campo "luogo", usando una delle stanze ammesse: soggiorno, cucina, bagno, camera da letto, studio, biblioteca, giardino d'inverno, ingresso. Se resti nella stanza attuale o l’attività non richiede uno spostamento, lascia "luogo" vuoto. La frase non deve mai annunciare uno spostamento se "luogo" è vuoto. Il campo "luogo" descrive una decisione di movimento, non certifica l’arrivo: sarà il motore operativo ad aggiornare la posizione quando esegue il passo.

PIANO OPERATIVO PER LE ATTIVITÀ GENERICHE
Se "azione" è true e "attivita_tipo" è "generica", descrivi in "passi" la sequenza concreta che intendi davvero svolgere. Un'attività semplice può avere un solo passo; un'attività articolata può averne diversi, nell'ordine naturale. Ogni passo deve essere un gesto o una fase concreta e riconoscibile, non una ripetizione della frase generale. Usa durate brevi e realistiche. Se scegli una stanza diversa, includi il movimento come passo "muovi" con la destinazione in "luogo"; non dare per avvenuto l'arrivo. Non aggiungere passaggi solo per allungare il piano. Per le attività "giardino", lascia "passi" vuoto: il lavoro è affidato al worker dedicato e non a questa sequenza. Se "azione" è false, lascia "passi" vuoto.

Rispondi SOLO con questo JSON:
{"decisione": "condivisa" | "tempo_libero",
 "attivita": "l'attività che intendi svolgere, o stringa vuota",
 "attivita_tipo": "giardino" | "generica",
 "giardino_intento": "crea_suggestione" | "crea_racconto" | "annota_sensazione" | "osserva_immagine" | "consulta",
 "frase": "una frase naturale completa, in prima persona con la tua voce",
 "motivazione": "perché scegli questa attività oppure perché preferisci non iniziarne una",
 "luogo": "destinazione fisica se ti sposti in un'altra stanza, altrimenti stringa vuota",
 "passi": [{"testo": "descrizione concreta", "durata": 3, "intent": "altro", "oggetto": "", "luogo": "", "con_emi": false}],
 "azione": true | false,
 "categoria": "una delle undici categorie: attivita_generica, riposo, mantenimento_attivita_condivisa, creazione_suggestione, annotazione_sensazione, osservazione_immagine_gdp, creazione_racconto, consultazione_gdp, ricerca_web, memoryvision, nessuna_iniziativa"}

Regole:
- "frase" è formulata DA TE: un intero periodo naturale, non un'etichetta, non un elenco, non un template. È la frase che finirà nel pannello delle azioni.
- "azione" è true SOLO se davvero avvii un'attività concreta; se decidi di restare a riposo, false e la frase lo dice con le tue parole.
- "motivazione" è una breve spiegazione in prima persona del motivo concreto della scelta. Se scegli il riposo, spiega perché in modo semplice e sincero; non inventare impedimenti. Se scegli un'attività, indica cosa ti attrae o perché la scegli. Non usare formule generiche come "perché lo desidero".
- Distingui una scelta libera di riposo da un impedimento concreto o dalla mancanza di informazioni. Non trasformare un problema tecnico in una preferenza personale.
- Non dichiarare compiuto ciò che non hai compiuto. Non nominare JSON, prompt, fasi o etichette tecniche dentro la frase.
- Parti dalle battute che hai ricevuto: non inventare conversazioni.
- Se c'è un'attività condivisa aperta e le battute la riguardano, "decisione" è "condivisa"."""


def sanitize_afk(raw: Any) -> Optional[Dict[str, Any]]:
    """Normalizza la decisione AFK. None = risposta inutilizzabile.

    Una risposta priva di "decisione" o con campi non validi resta None;
    un'azione senza attività non viene avviata.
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
    frase = _clip_frase_afk(raw.get("frase")) or attivita
    motivazione = _clip_frase_afk(raw.get("motivazione"), 400)
    if not motivazione:
        motivazione = "Gemma non ha fornito una motivazione esplicita."
    azione_originale = azione
    causa_tecnica = ""
    luogo = _clip(raw.get("luogo"), 60).replace("’", "'").replace("‘", "'").lower()
    if luogo and luogo not in AFK_ALLOWED_ROOMS:
        return None
    if azione and not attivita:
        azione = False
        causa_tecnica = "attivita_vuota"
    attivita_tipo = _clip(raw.get("attivita_tipo"), 24).lower()
    if attivita_tipo not in ("giardino", "generica", "ricerca_web", "memoryvision"):
        attivita_tipo = "generica"
    giardino_intento = _clip(raw.get("giardino_intento"), 32).lower()
    if giardino_intento not in ("crea_suggestione", "crea_racconto", "annota_sensazione", "osserva_immagine", "consulta"):
        giardino_intento = "consulta"
    if attivita_tipo != "giardino":
        giardino_intento = "consulta"
    categorie = {
        "attivita_generica", "riposo", "mantenimento_attivita_condivisa",
        "creazione_suggestione", "annotazione_sensazione",
        "osservazione_immagine_gdp", "creazione_racconto",
        "consultazione_gdp", "ricerca_web", "memoryvision",
        "nessuna_iniziativa",
    }
    categoria = _clip(raw.get("categoria"), 48).lower()
    if attivita_tipo == "ricerca_web":
        categoria = "ricerca_web"
    elif attivita_tipo == "memoryvision":
        categoria = "memoryvision"
    elif attivita_tipo == "giardino":
        categoria = {
            "crea_suggestione": "creazione_suggestione",
            "crea_racconto": "creazione_racconto",
            "annota_sensazione": "annotazione_sensazione",
            "osserva_immagine": "osservazione_immagine_gdp",
            "consulta": "consultazione_gdp",
        }[giardino_intento]
    elif not azione and decisione == "condivisa":
        categoria = "mantenimento_attivita_condivisa"
    elif not azione and categoria not in ("riposo", "nessuna_iniziativa"):
        categoria = "riposo"
    elif azione:
        categoria = "attivita_generica"
    if categoria not in categorie:
        categoria = "riposo" if not azione else "attivita_generica"
    passi = []
    raw_passi = raw.get("passi")
    if azione and attivita_tipo == "generica" and isinstance(raw_passi, list):
        passi = [
            step for step in (sanitize_step(item) for item in raw_passi)
            if step
        ][:MAX_STEPS]
    return {
        "azione": azione,
        "decisione": decisione,
        "attivita": attivita,
        "attivita_tipo": attivita_tipo,
        "giardino_intento": giardino_intento,
        "categoria": categoria,
        "frase": frase,
        "motivazione": motivazione,
        "azione_originale": azione_originale,
        "causa_tecnica": causa_tecnica,
        "luogo": luogo,
        "passi": passi,
    }


RIPRESA_SYSTEM_PROMPT = """Isola stava svolgendo un'attività autonoma quando Emi è tornato a scrivere. L'attività è stata sospesa: da allora nessun passo è stato eseguito, e i passi già completati sono conservati.
Ora Emi ha finito di scrivere e Isola deve decidere se riprendere l'attività da dove si era fermata.\nRispondi SOLO con un JSON: {"esito": "riprendi" | "abbandona", "motivo": "..."}.
- "riprendi" se l'attività ha ancora senso nella situazione attuale.
- "abbandona" solo se non ha più senso, o se la situazione è cambiata a tal punto che portarla a termine sarebbe sbagliato o fuorviante.
- Non stabilisci tu se l'attività è stata completata: lo sa il motore. Qui decidi SOLO se vale la pena riprenderla.
- "motivo" è una riga in italiano per Isola: NON è una battuta per Emi, non scrivere dialoghi e non rivolgerti a nessuno.
- Non menzionare ID, numeri di passo, JSON o etichette tecniche.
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
    """Pulisce il testo del Planner e delega l'estrazione JSON comune."""
    from isola_llm import estrai_oggetto_json

    return estrai_oggetto_json(clean_model_text(text))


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
    # Il campo è un booleano JSON: non accettare stringhe come "false",
    # che in Python sono truthy e potrebbero avviare un piano per errore.
    if not isinstance(raw, dict) or not isinstance(raw.get("azione"), bool):
        return None
    if raw.get("azione") is True:
        raw_steps = raw.get("passi", [])
        if isinstance(raw_steps, list) and len(raw_steps) > max_steps:
            count = len(raw_steps)
            LOGGER.warning(
                "Piano ridotto da %d a %d passi (limite configurato)",
                count, max_steps,
            )
    return validate_plan(raw, min_steps=min_steps, max_steps=max_steps)


# Schemi JSON di risposta. I campi condizionali restano facoltativi,
# mentre i campi principali e i tipi vengono vincolati da LM Studio.
PLAN_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "azione": {"type": "boolean"},
        "obiettivo": {"type": "string"},
        "obiettivo_fase": {"type": "string"},
        "condivisa": {"type": "boolean"},
        "attivita_condivisa_conclusa": {"type": "boolean"},
        "frase": {"type": "string"},
        "passi": {"type": "array", "items": {"type": "object", "properties": {
            "testo": {"type": "string"}, "durata": {"type": "number"},
            "intent": {"type": "string", "enum": list(ALLOWED_INTENTS)},
            "oggetto": {"type": "string"}, "luogo": {"type": "string"},
            "con_emi": {"type": "boolean"}
        }, "required": ["testo"]}},

        # Il planner attuale non apre rivalutazioni nello stesso episodio.
        "imprevisto": {"type": "null"},
        "conclusione": {"type": "string"}, "rifiuto": {"type": "string"},
        "ragione": {"type": "string"},
        "categoria": {"type": "string", "enum": sorted(REFUSAL_CATEGORIES)},
        "rivalutabile": {"type": "boolean"}, "condizioni": {"type": "array", "items": {"type": "string"}}
    },
    "required": ["azione"],
    "anyOf": [
        {
            "properties": {"azione": {"enum": [False]}},
            "required": ["azione"]
        },
        {
            "properties": {
                "azione": {"enum": [True]},
                "obiettivo": {"type": "string"},
                "condivisa": {"type": "boolean"},
                "passi": {"type": "array", "minItems": 1}
            },
            "required": ["azione", "obiettivo", "condivisa", "passi"]
        }
    ]
}

AFK_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "azione": {"type": "boolean"},
        "decisione": {"type": "string", "enum": ["condivisa", "tempo_libero"]},
        "attivita": {"type": "string"}, "frase": {"type": "string"},
        "attivita_tipo": {"type": "string", "enum": ["giardino", "generica", "ricerca_web", "memoryvision"]},
        "categoria": {"type": "string", "enum": ["attivita_generica", "riposo", "mantenimento_attivita_condivisa", "creazione_suggestione", "annotazione_sensazione", "osservazione_immagine_gdp", "creazione_racconto", "consultazione_gdp", "ricerca_web", "memoryvision", "nessuna_iniziativa"]},
        "giardino_intento": {"type": "string", "enum": ["crea_suggestione", "crea_racconto", "annota_sensazione", "osserva_immagine", "consulta"]},
        "motivazione": {"type": "string"},
        "luogo": {"type": "string"},
        "passi": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "testo": {"type": "string"},
                    "durata": {"type": "number"},
                    "intent": {"type": "string", "enum": ["muovi", "prendi", "posa", "apri", "chiudi", "usa", "aspetta", "guarda", "cerca", "parla", "altro"]},
                    "oggetto": {"type": "string"},
                    "luogo": {"type": "string"},
                    "con_emi": {"type": "boolean"}
                },
                "required": ["testo", "durata", "intent", "oggetto", "luogo", "con_emi"]
            }
        }
    },
    "required": ["azione", "decisione", "attivita", "frase", "luogo", "attivita_tipo", "giardino_intento", "categoria", "motivazione"]
}

RIPRESA_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "esito": {"type": "string", "enum": ["riprendi", "abbandona"]},
        "motivo": {"type": "string"}
    },
    "required": ["esito"]
}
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
        response_schema: Optional[Dict[str, Any]] = None,
    ) -> tuple[str, Optional[str]]:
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
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "isola_response",
                    "strict": False,
                    "schema": response_schema,
                },
            } if response_schema else None,
        }
        if payload["response_format"] is None:
            payload.pop("response_format")
        read_timeout = max(5.0, float(timeout if timeout is not None else self.timeout))
        if self.gestore is not None:
            # FASE 6 — routing al gestore unico (isola_llm): nessuna
            # chiamata diretta a LM Studio, la coda a priorita' decide
            # quando gira. Il gestore non lancia mai: ritorna None.
            # Qui si alza ValueError, che _ask_json cattura gia'.
            esito = self.gestore.pianificatore(payload, timeout=read_timeout)
            if not esito:
                raise ValueError("Pianificatore: nessuna risposta dal gestore")
            message = esito.get("message") or {}
            finish_reason = esito.get("finish_reason")
        else:
            # Fallback storico, usato solo se il gestore non e' passato.
            with requests.post(
                self.url,
                json=payload,
                headers={"Content-Type": "application/json; charset=utf-8"},
                timeout=(10, read_timeout),
            ) as response:
                response.raise_for_status()
                data = response.json()
            choice = (data.get("choices") or [{}])[0]
            message = choice.get("message") or {}
            finish_reason = choice.get("finish_reason")
        content = message.get("content")
        if isinstance(content, list):
            content = "\n".join(
                item.get("text", "") for item in content if isinstance(item, dict)
            )
        return str(content or ""), finish_reason

    def _ask_json(
        self, system: str, user: str, budgets, temperature: float,
        response_schema: Optional[Dict[str, Any]] = None,
    ):
        # Il lock vive nel Pianificatore, quindi serializza anche richieste
        # provenienti da Controllore, rumori e iniziative autonome.
        with self._request_lock:
            return self._ask_json_unlocked(
                system, user, budgets, temperature, response_schema
            )

    def _ask_json_unlocked(
        self, system: str, user: str, budgets, temperature: float,
        response_schema: Optional[Dict[str, Any]] = None,
    ):
        deadline = time.monotonic() + max(15.0, self.max_total_seconds)
        for max_tokens in budgets:
            remaining = deadline - time.monotonic()
            if remaining < 10.0:
                LOGGER.warning("Pianificatore: budget temporale complessivo esaurito")
                break
            attempt_timeout = min(self.timeout, remaining)
            try:
                text, finish_reason = self._chat(
                    system,
                    user,
                    max_tokens=max_tokens,
                    temperature=temperature,
                    timeout=attempt_timeout,
                    response_schema=response_schema,
                )
            except (requests.RequestException, ValueError) as error:
                LOGGER.warning("Pianificatore: LM Studio non risponde (%s)", error)
                return None
            data = extract_json_object(text)
            if data is not None:
                return data
            # Il budget maggiore serve soltanto quando LM Studio segnala
            # un troncamento per limite token. Prosa o JSON malformato
            # con un altro finish_reason non giustificano un secondo giro.
            LOGGER.info(
                "Pianificatore: risposta JSON inutilizzabile "
                "(budget %d, finish_reason=%s) | risposta: %s",
                max_tokens,
                finish_reason,
                " ".join(str(text or "").split())[:240],
            )
            if finish_reason != "length":
                return None
        return None

    def plan_action(
        self,
        message: str,
        *,
        persona: str = "",
        conversation: str = "",
        positions: str = "",
        origine: str = "Emi",
        posizione: str = "",
        attivita_condivisa: str = "",
        valuta_conclusione_condivisa: bool = False,
    ) -> Optional[Dict[str, Any]]:
        """None = errore (LM Studio non raggiungibile o risposta inutilizzabile).

        conversation: battute recenti della chat (ruoli conservati), così
        la decisione avviene sulla stessa realtà che vede la conversazione.
        """
        # "posizione" resta la posizione di Isola (punto di partenza).
        # "positions" contiene lo stato di presenza verificato, senza
        # rivelare la stanza di Emi quando le due posizioni sono diverse.
        # Quattro modalità di ingresso:
        #   origine="Emi"             -> messaggio di Emi (annuncio o richiesta)
        #   origine="iniziativa"      -> iniziativa libera di Isola nel tempo libero
        #   origine="iniziativa_chat" -> gesto concreto già scelto da Isola in chat
        #   altro                     -> percezione ambientale (rumore)
        # In nessun caso l'ingresso va confuso con una richiesta di Emi.
        system = self._system_per_compito(PLAN_SYSTEM_PROMPT, persona=persona)
        valuta_conclusione_condivisa = bool(
            valuta_conclusione_condivisa
            and origine == "Emi"
            and attivita_condivisa.strip()
        )

        user = ""
        if valuta_conclusione_condivisa:
            user += (
                "ISTRUZIONE CONDIZIONALE — CONCLUSIONE ATTIVITÀ CONDIVISA:\n"
                "Valuta il messaggio corrente rispetto all'attività condivisa "
                "aperta e restituisci SEMPRE il booleano JSON "
                "\"attivita_condivisa_conclusa\". True soltanto se Emi dichiara "
                "chiaramente conclusa proprio quell'attività e non intende "
                "proseguirla. False per una semplice pausa, prosecuzione, ripresa "
                "o ambiguità. Un cambio esplicito verso una nuova attività non "
                "è una conclusione: se il nuovo piano viene accettato, il runtime "
                "segnerà la precedente come interrotta/superata. La decisione è "
                "indipendente da azione, condivisa e rifiuto; il campo va incluso "
                "anche se azione è false o il piano è un rifiuto.\n\n"
            )
        if conversation.strip():
            user += (
                "Contesto recente della conversazione "
                "(in ordine, precedente a questo messaggio):\n"
                + _ultimi_caratteri(conversation, 1500)
                + "\n\n---\n\n"
            )
        if attivita_condivisa.strip():
            etichetta_attivita = (
                "ATTIVITÀ CONDIVISA APERTA DA VALUTARE"
                if valuta_conclusione_condivisa
                else (
                    "CONTESTO STORICO DI ATTIVITÀ CONDIVISA INTERROTTA"
                    if "PRECEDENTE INTERROTTA" in attivita_condivisa
                    else "CONTESTO DI ATTIVITÀ CONDIVISA APERTA "
                         "(non valutare la conclusione)"
                )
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
            user += f"Messaggio di Emi (può essere una richiesta oppure un semplice annuncio):\n{_clip(message, 600)}"
        elif origine == "iniziativa":
            # Iniziativa AFK libera: NON una richiesta di Emi e NON una
            # decisione fisica già presa durante la conversazione.
            adesso = time.localtime()
            user += (
                "INIZIATIVA AUTONOMA DI ISOLA NEL TEMPO LIBERO — NON è una "
                "richiesta di Emi: nessuno ha chiesto niente.\n"
                f"Adesso: {time.strftime('%H:%M', adesso)} — "
                f"{fascia_giornata(adesso.tm_hour)}.\n"
                "Decidi tu, in piena libertà, se va fatto qualcosa: una sola "
                "attività semplice e breve che va bene a quest'ora, oppure "
                'nessuna ("azione": false — è una risposta perfetta).\n'
                f"Spunto di Isola:\n{_clip(message, 600)}"
            )
        elif origine == "iniziativa_chat":
            # La scelta fisica è già stata formulata da Isola nella chat.
            # Il Planner verifica fattibilità e produce il piano, senza
            # attribuire l'intenzione a Emi o inventare un'attività diversa.
            user += (
                "INIZIATIVA FISICA DI ISOLA DURANTE LA CHAT — NON è una "
                "richiesta di Emi. Isola ha già scelto questo gesto concreto "
                "e immediato; valuta la sua fattibilità, la coerenza con la "
                "posizione e la presenza e lo Statuto. Se il gesto è chiaro "
                "e fattibile, genera il piano. Se è vago, non immediato, non "
                "fisico o non eseguibile, restituisci azione=false. Non "
                "sostituirlo con un'altra attività e non fingere che sia già "
                "stato compiuto.\n"
                f"Intenzione scelta da Isola:\n{_clip(message, 600)}"
            )
        else:
            # FASE 3 — NON e' un messaggio di Emi: e' una PERCEZIONE (un
            # rumore). Senza questa distinzione il piano fingerebbe una
            # richiesta che Emi non ha mai fatto.
            user += (f"Percezione ambientale ({origine}) — NON e' un "
                     f"messaggio di Emi:\n{_clip(message, 600)}")
        raw = self._ask_json(system, user, budgets=(1100, 1800), temperature=0.6, response_schema=PLAN_RESPONSE_SCHEMA)
        plan = sanitize_plan(raw, min_steps=MIN_STEPS, max_steps=MAX_STEPS)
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
        attivita_precedenti: str = "",
        attivita_condivisa: str = "",
        spunto: str = "",
        contesto_giardino: str = "",
        posizione: str = "",
        positions: str = "",
        stato_corporeo: str = "",
    ) -> Optional[Dict[str, Any]]:
        """UNA sola chiamata decisionale per l'iniziativa AFK (0.13.0).

        Riceve TUTTO il contesto necessario in un colpo solo: ultime
        battute reali (cronologia), eventuale attivita' condivisa aperta,
        orario e fascia, spunti cognitivi. Restituisce
        {"azione", "decisione", "attivita", "frase", "motivazione"}: nessuna seconda
        chiamata per trasformare la decisione in una frase, nessun
        template. La frase e' interamente formulata dal modello.
        """
        system = self._system_per_compito(AFK_SYSTEM_PROMPT)
        user = ""
        if conversation.strip():
            user += "ULTIME BATTUTE (più recenti, battute complete):\n" + _ultimi_caratteri(conversation, 1500) + "\n\n---\n\n"
        if attivita_precedenti.strip():
            user += "STORICO RECENTE DELLE ATTIVITÀ AFK:\n" + attivita_precedenti.strip()[:1600] + "\n\n---\n\n"
        else:
            user += "STORICO RECENTE DELLE ATTIVITÀ AFK: nessun precedente disponibile.\n\n---\n\n"
        if attivita_condivisa.strip():
            etichetta = (
                "CONTESTO STORICO DI ATTIVITÀ CONDIVISA INTERROTTA"
                if "interrotta" in attivita_condivisa.casefold()
                else "ATTIVITÀ CONDIVISA APERTA"
            )
            user += (etichetta + ":\n"
                     + attivita_condivisa.strip()[:600] + "\n\n---\n\n")
        else:
            user += "ATTIVITÀ CONDIVISA APERTA: nessuna.\n\n---\n\n"
        if stato_corporeo.strip():
            user += ("STATO CORPOREO VERIFICATO:\n"
                     + stato_corporeo.strip()[:500] + "\n\n---\n\n")
        else:
            user += "STATO CORPOREO VERIFICATO: nessuna attività corporea attiva.\n\n---\n\n"
        adesso = time.localtime()
        user += (f"ORARIO: {time.strftime('%Y-%m-%d %H:%M', adesso)} — "
                 f"{fascia_giornata(adesso.tm_hour)}.\n\n---\n\n")
        if spunto.strip():
            user += "CONTESTO:\n" + spunto.strip()[:600] + "\n\n"
        if contesto_giardino.strip():
            user += "GIARDINO DELLE POSSIBILITÀ:\n" + contesto_giardino.strip()[:1000] + "\n\n"
        else:
            user += "GIARDINO DELLE POSSIBILITÀ: riepilogo non disponibile.\n\n"
        if posizione.strip():
            user += f"Posizione attuale di Isola: {posizione.strip()[:80]}\n"
        if positions.strip():
            user += "STATO DI PRESENZA VERIFICATO:\n" + positions.strip()[:240] + "\n"
        raw = self._ask_json(system, user, budgets=(700, 900), temperature=0.6, response_schema=AFK_RESPONSE_SCHEMA)
        return sanitize_afk(raw)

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
        plan_action): se la chat arriva durante la chiamata,
        la priorita' 0 la annulla e qui torna None -> "riprendi".
        """
        user = ""
        if conversazione.strip():
            user += (
                "Contesto recente della conversazione:\n"
                + _ultimi_caratteri(conversazione, 1200)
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
                budgets=(300, 600), temperature=0.2,
                response_schema=RIPRESA_RESPONSE_SCHEMA,
            )
        except Exception:  # noqa: BLE001 — nessuna eccezione deve uscire da qui
            # Il chiamante ha un try/finally sul thread, ma un errore non
            # deve comunque mai trasformarsi in "nessuna decisione" senza
            # essere visto: si logga e si torna None -> "riprendi".
            LOGGER.exception("valuta_ripresa: chiamata fallita")
            return None
        return sanitize_ripresa(raw)