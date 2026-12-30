"""
isola_posizioni.py — presenza (FASE 1) + percezioni locali (FASE 3)
version: 0.11.0

0.11.0 — SINCRONIZZAZIONE COMPLETA DELLA MATRICE DALLA POSIZIONE AUTOREVOLE
  Un unico helper legge entrambe le posizioni corporee sotto il lock
  dello stato e aggiorna insieme room/emi_room nella matrice. Etichette
  mancanti o non riconosciute interrompono la sincronizzazione senza
  cancellare o inventare dati.

0.10.0 — AGGIORNAMENTO SERIALIZZATO DELLA MATRICE CONDIVISA
  Un solo helper coordina le modifiche read-modify-write con lock,
  lettura fail-safe, temporaneo univoco, flush/fsync e os.replace.
  File JSON assente = matrice nuova; file illeggibile/corrotto = nessuna
  scrittura, per evitare di cancellare dati che non si sono potuti leggere.

0.9.1 — STATO CORPOREO ANCORATO ALLA STANZA E AL TEMPO
  Registra stanza d'avvio e timestamp nella matrice persistente; segnala
  come interrotta un'attività incompatibile con uno spostamento reale.

0.9.0 — PRESENZA DA SNAPSHOT CONDIVISO
  Aggiunta leggi_presenza_da_testo(): applica le stesse regole di
  validazione a uno snapshot già letto, senza riaprire il file.

0.8.0 — ATTIVITÀ CORPOREE FLESSIBILI
  Supporta attività individuali, contatti in entrambe le direzioni,
  interazioni reciproche e attività condivise. Lettura strutturata
  compatibile con le vecchie righe 0.7.0; la conclusione ripristina
  la frase di stato inattivo senza alterare le posizioni.

0.6.0 — CONTESTO DI PRESENZA PER LE DECISIONI
  contesto_presenza() espone a Gemma solo la relazione di presenza:
  stessa stanza, stanza diversa senza indicare quale, oppure ignota.
  Il file di stato continua a conservare entrambe le posizioni reali.

0.4.1 — MOTIVO ESPPLICITO PER L'ETICHETTA NON VALIDA (docs/VERIFICA.md, A1)
  Il caso "mancante" gia' nominava chi manca; il caso "non valida" usava
  la stringa fissa "etichetta non riconosciuta (Isola o Emi)" e in chat
  non si capiva quale dei due. Ora nomina i colpevoli, stessa forma di
  codice. NESSUN cambi di stato: si resta in posizione_sconosciuta.

Legge e interpreta isola_stato_corporeo.txt, l'UNICA fonte di verita'
sulle posizioni di Isola ed Emi (vedi docs/VERIFICA.md sez.12).
Il SISTEMA puo' conoscere entrambe; qui esce solo cio' che serve.

PRINCIPI
  1. NON inventa mai una posizione mancante: file assente, frase
     assente o etichetta vuota -> posizione IGNOTA.
  2. Le posizioni si leggono dal file; gli eventi ambientali sono
     in memoria e conservano un solo movimento reale ancora attuale.
     Uno stimolo consumato o superato non viene riproposto.
  3. Tre condizioni esplicite:
        consentita          stessa stanza -> si puo' parlare
        stanze_diverse      stanze diverse -> comunicazione bloccata
        posizione_sconosciuta una delle due non e' registrata ->
                             comunicazione bloccata, non verificabile

USO — FASE 1 (gate di presenza)
    from isola_posizioni import avviso_blocco, leggi_presenza
    p = leggi_presenza(uploads_dir)
    if not p.consentita:
        mostra(avviso_blocco(p))
        return
    ...

USO — FASE 3 (percezioni locali di Isola)
    from isola_posizioni import percezione_sonora, percezione_visiva
    rumore = percezione_sonora(uploads_dir)   # stanze diverse: un suono
    vista  = percezione_visiva(uploads_dir)   # stessa stanza: vede Emi
    # nessuna delle due nomina Emi quando le stanze sono diverse

NON modifica le logiche del motore cognitivo, del pianificatore o delle azioni: espone soltanto la transazione condivisa per la matrice.
"""

from __future__ import annotations

import json
import logging
import os
import re
import threading
import tempfile
from datetime import datetime, timezone
from uuid import uuid4
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

VERSION = "0.11.0"
LOGGER = logging.getLogger("isola.posizioni")

FILE_STATO = "isola_stato_corporeo.txt"
_STATO_LOCK = threading.RLock()
_MATRICE_LOCK = threading.RLock()
FILE_MATRICE = "isola_azione_stato.json"


def modifica_matrice(uploads_dir, modificatore) -> bool:
    """Esegue una modifica read-modify-write serializzata della matrice.

    Il file assente equivale a una matrice nuova. Errori di lettura, JSON
    corrotto o struttura diversa da un oggetto JSON interrompono la
    transazione senza sovrascrivere il contenuto esistente.
    Il callback riceve un dict indipendente, lo modifica e restituisce
    True per confermare la modifica oppure False per non scrivere.
    """
    if uploads_dir is None or not callable(modificatore):
        return False
    percorso = Path(uploads_dir) / FILE_MATRICE
    temporaneo = None
    with _MATRICE_LOCK:
        try:
            try:
                testo = percorso.read_text(encoding="utf-8")
            except FileNotFoundError:
                dati = {}
            else:
                try:
                    dati = json.loads(testo)
                except (ValueError, TypeError):
                    LOGGER.error("Matrice JSON non valida: %s", percorso)
                    return False
                if not isinstance(dati, dict):
                    LOGGER.error("Matrice con struttura non valida: %s", percorso)
                    return False
            originale = dict(dati)
            risultato = modificatore(dati)
            if risultato is False:
                return False
            if dati == originale:
                return True
            percorso.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=percorso.parent,
                prefix=f".{percorso.name}.", suffix=".tmp", delete=False,
            ) as handle:
                temporaneo = handle.name
                json.dump(dati, handle, ensure_ascii=False)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporaneo, percorso)
            temporaneo = None
            return True
        except Exception:  # noqa: BLE001 — la matrice non deve essere corrotta
            LOGGER.exception("Aggiornamento matrice fallito: %s", percorso)
            return False
        finally:
            if temporaneo:
                try:
                    Path(temporaneo).unlink(missing_ok=True)
                except OSError:
                    LOGGER.warning("Temporaneo matrice non eliminato: %s", temporaneo)


def modifica_stato_corporeo(uploads_dir, modificatore):
    """Modifica il file corporeo in modo atomico e serializzato nel processo."""
    percorso = Path(uploads_dir) / FILE_STATO
    with _STATO_LOCK:
        try:
            testo = percorso.read_text(encoding="utf-8", errors="replace") if percorso.exists() else ""
        except OSError:
            return None
        try:
            nuovo = str(modificatore(testo) or "")
        except Exception:
            LOGGER.exception("Modifica dello stato corporeo fallita")
            return None
        if " ".join(nuovo.split()) == " ".join(testo.split()):
            return testo
        tmp = percorso.parent / f".{percorso.name}.tmp"
        try:
            percorso.parent.mkdir(parents=True, exist_ok=True)
            with open(tmp, "w", encoding="utf-8", newline="") as handle:
                handle.write(nuovo)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(tmp, percorso)
            return nuovo
        except OSError:
            LOGGER.exception("Scrittura dello stato corporeo fallita")
            try:
                tmp.unlink(missing_ok=True)
            except OSError:
                pass
            return None



def sincronizza_matrice_da_stato_corporeo(uploads_dir) -> bool:
    """Allinea room ed emi_room alle due posizioni corporee correnti.

    Il lock dello stato resta acquisito durante la lettura e l'aggiornamento
    della matrice: un altro movimento non può inserirsi tra lo snapshot
    autorevole e la sua pubblicazione. Le posizioni mancanti o non valide
    non vengono indovinate e non provocano la cancellazione di campi.
    """
    if uploads_dir is None:
        return False

    percorso = Path(uploads_dir) / FILE_STATO
    with _STATO_LOCK:
        try:
            testo = percorso.read_text(encoding="utf-8", errors="replace")
        except OSError:
            LOGGER.exception("Impossibile leggere lo stato corporeo per la matrice: %s", percorso)
            return False

        match_isola = _P_ISOLA.search(testo)
        match_emi = _P_EMI.search(testo)
        etichetta_isola = match_isola.group(1).strip() if match_isola else ""
        etichetta_emi = match_emi.group(1).strip() if match_emi else ""
        if not etichetta_isola or not etichetta_emi:
            LOGGER.error(
                "Sincronizzazione matrice interrotta: posizione mancante "
                "(Isola=%r, Emi=%r)", etichetta_isola, etichetta_emi,
            )
            return False

        try:
            from isola_cognitive_engine import HOUSE_ROOM_NAMES
            id_per_label = {
                str(label).strip().casefold(): str(room_id)
                for room_id, label in HOUSE_ROOM_NAMES.items()
            }
        except Exception:  # noqa: BLE001 — senza elenco non si inventano ID
            LOGGER.exception("Elenco stanze non disponibile per la sincronizzazione matrice")
            return False

        room = id_per_label.get(etichetta_isola.casefold())
        emi_room = id_per_label.get(etichetta_emi.casefold())
        if not room or not emi_room:
            LOGGER.error(
                "Sincronizzazione matrice interrotta: etichetta non valida "
                "(Isola=%r, Emi=%r)", etichetta_isola, etichetta_emi,
            )
            return False

        def aggiorna(dati):
            dati["room"] = room
            dati["emi_room"] = emi_room
            return True

        return modifica_matrice(uploads_dir, aggiorna)



def _leggi_meta_attivita_corporea(uploads_dir) -> dict:
    try:
        percorso = Path(uploads_dir) / "isola_azione_stato.json"
        dati = json.loads(percorso.read_text(encoding="utf-8")) if percorso.exists() else {}
        meta = dati.get("attivita_corporea") if isinstance(dati, dict) else {}
        return dict(meta) if isinstance(meta, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def _scrivi_meta_attivita_corporea(uploads_dir, meta) -> bool:
    def aggiorna(dati):
        if isinstance(meta, dict) and meta:
            dati["attivita_corporea"] = dict(meta)
        else:
            dati.pop("attivita_corporea", None)
        return True

    return modifica_matrice(uploads_dir, aggiorna)


def leggi_interazione_corporea(uploads_dir) -> dict:
    """Restituisce l'attività corporea attiva, anche nel vecchio formato."""
    try:
        testo = (Path(uploads_dir) / FILE_STATO).read_text(
            encoding="utf-8", errors="replace")
    except (OSError, TypeError, ValueError):
        return {"attiva": False, "tipo": "", "descrizione": ""}

    nuova = re.search(
        r"Attività corporea in corso \[(individuale|contatto|reciproca|condivisa)\] \((Emi(?:, Isola)?|Isola)\): ([^.]+)\.",
        testo, flags=re.IGNORECASE,
    )
    if nuova:
        partecipanti = [x.strip() for x in nuova.group(2).split(",")]
        meta = _leggi_meta_attivita_corporea(uploads_dir)
        stanza_corrente_match = re.search(r"Isola si trova in ([^.]+)\.", testo)
        stanza_corrente = stanza_corrente_match.group(1).strip() if stanza_corrente_match else ""
        stanza_inizio = str(meta.get("stanza_inizio") or "").strip()
        incoerente = bool(
            stanza_inizio and stanza_corrente
            and "Isola" in partecipanti
            and stanza_inizio.casefold() != stanza_corrente.casefold()
        )
        return {
            "attiva": True,
            "tipo": nuova.group(1).lower(),
            "partecipanti": partecipanti,
            "descrizione": nuova.group(3).strip(),
            "legacy": False,
            "stanza_inizio": stanza_inizio,
            "aggiornata_il": str(meta.get("aggiornata_il") or ""),
            "incoerente_spaziale": incoerente,
            "stanza_corrente": stanza_corrente,
        }
    legacy = re.search(r"Interazione fisica in corso: ([^.]+)\.", testo)
    if legacy:
        return {
            "attiva": True,
            "tipo": "contatto",
            "partecipanti": ["Emi", "Isola"],
            "descrizione": legacy.group(1).strip(),
            "legacy": True,
        }
    return {"attiva": False, "tipo": "", "descrizione": ""}


def aggiorna_interazione_corporea(
    uploads_dir, *, stato, chi="", azione="", parte_corpo="",
    destinatario="", tipo="contatto", descrizione="", partecipanti="",
) -> str:
    """Registra o conclude un'attività corporea, compatibile col formato 0.7.0.

    Tipi: individuale, contatto (unidirezionale), reciproca e condivisa.
    """
    stato = str(stato or "").strip().lower()
    chi = str(chi or "").strip().capitalize()
    destinatario = str(destinatario or "").strip().capitalize()
    tipo = str(tipo or "contatto").strip().lower()
    descrizione = " ".join(str(descrizione or "").split()).strip(" .")
    azione = " ".join(str(azione or "").split()).strip(" .")
    parte_corpo = " ".join(str(parte_corpo or "").split()).strip(" .")
    partecipanti_raw = str(partecipanti or "")
    partecipanti_norm = [
        nome for nome in ("Emi", "Isola")
        if re.search(rf"\b{nome}\b", partecipanti_raw, flags=re.IGNORECASE)
    ]

    tipi_validi = {"individuale", "contatto", "reciproca", "condivisa"}
    if stato not in {"inizia", "termina"}:
        return "Stato non valido."

    pattern_attivita = (
        r"\s*(?:Attività corporea in corso \[[^]]+\] \([^)]*\)|"
        r"Interazione fisica in corso): [^.]*\."
    )
    frase_inattiva = "Non sta compiendo alcuna azione fisica."

    if stato == "termina":
        precedente = leggi_interazione_corporea(uploads_dir)
        if not precedente.get("attiva"):
            return "Nessuna attività corporea attiva da concludere."

        def termina(testo):
            testo = re.sub(pattern_attivita, "", testo, count=1).strip()
            if frase_inattiva not in testo:
                testo = (testo + " " + frase_inattiva).strip()
            return testo

        risultato = modifica_stato_corporeo(uploads_dir, termina)
        if risultato is None:
            return "Non è stato possibile aggiornare lo stato corporeo."
        _scrivi_meta_attivita_corporea(uploads_dir, None)
        return "Attività corporea conclusa."

    if tipo not in tipi_validi:
        return "Tipo di attività corporea non valido."

    # Compatibilità con le chiamate 0.7.0: chi + azione + parte + destinatario.
    if tipo == "contatto":
        if (chi not in {"Emi", "Isola"}
                or destinatario not in {"Emi", "Isola"}
                or chi == destinatario):
            return "Soggetti dell'interazione non validi."
        if not descrizione:
            if not azione or not parte_corpo:
                return "Descrizione dell'interazione non valida."
            descrizione = f"{chi} sta {azione} {parte_corpo} di {destinatario}"
        partecipanti_norm = ["Emi", "Isola"]

    if tipo == "individuale":
        if chi not in {"Emi", "Isola"}:
            return "Per un'attività individuale indica chi la compie."
        partecipanti_norm = [chi]
    elif tipo in {"reciproca", "condivisa"}:
        partecipanti_norm = ["Emi", "Isola"]
    elif tipo == "contatto" and len(partecipanti_norm) != 2:
        partecipanti_norm = ["Emi", "Isola"]

    if not descrizione or len(descrizione) > 240:
        return "Descrizione dell'attività corporea non valida."
    if any(ch in descrizione for ch in ".\n\r"):
        return "La descrizione deve essere breve e senza punti o ritorni a capo."
    if not partecipanti_norm:
        return "Partecipanti dell'attività non validi."

    partecipanti_testo = ", ".join(partecipanti_norm)
    frase = (
        f"Attività corporea in corso [{tipo}] ({partecipanti_testo}): "
        f"{descrizione}."
    )

    def inizia(testo):
        testo = re.sub(pattern_attivita, "", testo, count=1).strip()
        testo = re.sub(
            r"\s*Non sta compiendo alcuna azione fisica\.", "", testo,
            count=1,
        ).strip()
        return (testo + " " + frase).strip()

    risultato = modifica_stato_corporeo(uploads_dir, inizia)
    if risultato is None:
        return "Non è stato possibile aggiornare lo stato corporeo."
    stanza = re.search(r"Isola si trova in ([^.]+)\.", risultato)
    _scrivi_meta_attivita_corporea(uploads_dir, {
        "stanza_inizio": stanza.group(1).strip() if stanza else "",
        "aggiornata_il": datetime.now(timezone.utc).isoformat(),
    })
    return frase


def interrompi_interazione_corporea_per_spostamento(
    uploads_dir, stanza_nuova: str, stanza_precedente: str = ""
) -> bool:
    """Interrompe l'attività di Isola quando un movimento la lascia nella stanza d'origine."""
    stato = leggi_interazione_corporea(uploads_dir)
    if not stato.get("attiva"):
        return False
    origine = str(stanza_precedente or stato.get("stanza_inizio") or "").strip()
    if not origine or origine.casefold() == str(stanza_nuova or "").strip().casefold():
        return False
    if "Isola" not in (stato.get("partecipanti") or []):
        return False
    partecipanti = ", ".join(stato.get("partecipanti") or [])
    frase = (
        f"Attività corporea interrotta per cambio stanza "
        f"[{stato.get('tipo')}] ({partecipanti}): "
        f"{stato.get('descrizione')}."
    )

    def interrompi(testo):
        testo = re.sub(
            r"\s*Attività corporea in corso \[[^]]+\] \([^)]*\): [^.]*\.",
            "", testo, count=1,
        ).strip()
        testo = re.sub(r"\s*Interazione fisica in corso: [^.]*\.", "", testo, count=1).strip()
        testo = re.sub(r"\s*Non sta compiendo alcuna azione fisica\.", "", testo, count=1).strip()
        return (testo + " " + frase + " Non sta compiendo alcuna azione fisica.").strip()

    risultato = modifica_stato_corporeo(uploads_dir, interrompi)
    if risultato is None:
        return False
    _scrivi_meta_attivita_corporea(uploads_dir, None)
    LOGGER.info("Attività corporea interrotta per spostamento in %s", stanza_nuova)
    return True


# --- i TRE stati della comunicazione ---
CONSENTITA = "consentita"
DIVERSE = "stanze_diverse"
SCONOSCIUTA = "posizione_sconosciuta"

# Stesso formato che usano isola_conversazione, isola_cognitive_engine
# e isola_azioni: una sola sintassi, nessuna divergenza.
_P_ISOLA = re.compile(r"Isola si trova in ([^.]+)\.")
_P_EMI = re.compile(r"Emi si trova in ([^.]+)\.")


@dataclass(frozen=True)
class Presenza:
    """Esito della lettura. `None` = non registrato (mai inventato)."""

    isola: Optional[str]
    emi: Optional[str]
    stato: str
    motivo: str

    @property
    def stessa_stanza(self) -> Optional[bool]:
        """True / False / None quando una delle due e' ignota."""
        if self.isola is None or self.emi is None:
            return None
        return self.isola.strip().lower() == self.emi.strip().lower()

    @property
    def consentita(self) -> bool:
        """Si puo' parlare SOLO se entrambe le posizioni esistono e coincidono."""
        return self.stato == CONSENTITA


def _estrai(testo: str, pattern: re.Pattern) -> Optional[str]:
    """Etichetta pulita, oppure None. Non riempie mai i buchi."""
    m = pattern.search(testo)
    if not m:
        return None
    valore = m.group(1).strip()
    return valore or None


def leggi_presenza_da_testo(testo: str) -> Presenza:
    """Interpreta uno snapshot già letto di isola_stato_corporeo.txt.

    Non accede al filesystem: consente a più componenti di usare
    esattamente lo stesso stato acquisito all'inizio del turno.
    """
    testo = str(testo or "")

    isola = _estrai(testo, _P_ISOLA)
    emi = _estrai(testo, _P_EMI)

    if isola is None or emi is None:
        mancanti = [n for n, v in (("Isola", isola), ("Emi", emi)) if v is None]
        return Presenza(
            isola, emi, SCONOSCIUTA,
            "posizione non registrata per " + " e ".join(mancanti),
        )

    # FASE 7c: entrambe le etichette devono essere una delle 8 stanze
    # REALI. Un nome non riconosciuto non sblocca il gate e non genera
    # percezioni sonore: si resta in "posizione_sconosciuta".
    # Import LOCALE: la fonte unica delle stanze e' isola_cognitive_engine
    # (che, a sua volta, non importa questo modulo a livello di modulo).
    try:
        from isola_cognitive_engine import HOUSE_ROOM_NAMES
        valide = {v.strip().lower() for v in HOUSE_ROOM_NAMES.values()}
    except Exception:  # noqa: BLE001 — senza validazione non si sblocca
        valide = None
    if (valide is None
            or isola.strip().lower() not in valide
            or emi.strip().lower() not in valide):
        # Come per i mancanti, si NOMINA chi e': altrimenti in chat si
        # legge "Isola o Emi" e non si capisce quale delle due.
        # Stato invariato: comunque posizione_sconosciuta, nessun sblocco.
        if valide is None:
            motivo = "elenco delle stanze non disponibile: nessuno sblocco"
        else:
            colpevoli = [
                nome for nome, valore in (("Isola", isola), ("Emi", emi))
                if valore is None or valore.strip().lower() not in valide
            ]
            motivo = ("etichetta non riconosciuta per "
                      + " e ".join(colpevoli or ["Isola o Emi"]))
        return Presenza(isola, emi, SCONOSCIUTA, motivo)

    if isola.strip().lower() == emi.strip().lower():
        return Presenza(isola, emi, CONSENTITA, f"stessa stanza: {isola}")

    return Presenza(
        isola, emi, DIVERSE,
        f"Isola in {isola}, Emi in {emi}",
    )



def leggi_presenza(uploads_dir) -> Presenza:
    """Legge il file autorevole e delega la validazione allo stesso parser."""
    try:
        percorso = Path(uploads_dir) / FILE_STATO
        testo = percorso.read_text(encoding="utf-8", errors="replace")
    except (OSError, TypeError, ValueError):
        return Presenza(
            None, None, SCONOSCIUTA,
            f"{FILE_STATO} assente o illeggibile",
        )
    return leggi_presenza_da_testo(testo)


def contesto_presenza(p: Optional[Presenza]) -> str:
    """Descrive a Isola solo cio' che la presenza rende verificabile.

    Se le stanze coincidono, comunica la presenza nella stessa stanza.
    Se sono diverse, non rivela la stanza di Emi. Se manca una posizione,
    dichiara esplicitamente l'incertezza senza inventare nulla.
    """
    if p is None or p.stato == SCONOSCIUTA:
        return (
            "Presenza non verificabile: non è noto se Emi si trovi "
            "nella tua stessa stanza."
        )
    if p.stato == CONSENTITA:
        return (
            "Presenza verificata: Emi si trova nella tua stessa stanza "
            + f"({p.isola})."
        )
    if p.stato == DIVERSE:
        return (
            "Presenza verificata: Emi si trova in una stanza diversa "
            "dalla tua. La stanza in cui si trova non è direttamente "
            "percepibile attraverso questo dato."
        )
    return "Presenza non verificabile: non è noto se Emi sia nella tua stessa stanza."


def avviso_blocco(p: Optional[Presenza]) -> str:
    """Testo da mostrare in chat quando la comunicazione e' bloccata.

    Mai un silenzio: si dice DOVE sono i due e perche' non si passa.
    Se l'esito non arriva (lettura fallita), vale comunque
    posizione_sconosciuta: non si inventa una posizione per sbloccare.
    """
    if p is None or p.stato == SCONOSCIUTA:
        return (
            "Non posso riceverti: non e' registrato dove si trova "
            "Isola o dove sei tu. Lo stato della presenza non e' "
            "verificabile — il messaggio non e' stato inviato."
        )
    if p.stato == DIVERSE:
        return (
            f"Non ti sento: sei in {p.emi}, io sono in {p.isola}. "
            "Siamo in stanze diverse — il messaggio non e' stato inviato. "
            "Se vuoi, posso raggiungerti."
        )
    return ""  # consentita: nessun avviso


# ---------------------------------------------------------------------
# FASE 3 — PRIMO COMPORTAMENTO: percezione locale di Isola
# (docs/VERIFICA.md sez.18)
#
# Il SISTEMA conosce entrambe le posizioni (e' lo stesso modulo che
# alimenta il gate). Qui esce SOLO cio' che Isola puo' percepire:
#   stanze diverse -> un RUMORE da indagare (mai "Emi e' li")
#   stessa stanza   -> la VISTA di Emi (l'arrivo la rende possibile)
#   ignoto          -> niente: nessuna percezione inventata
# ---------------------------------------------------------------------

# ---------------------------------------------------------------------
# EVENTI AMBIENTALI REALI (FASE 3 - secondo comportamento)
# Registro SOLO il cambio stanza che la UI ha effettivamente scritto.
# Conserviamo provenienza e arrivo, ma il suono viene localizzato nella
# stanza di arrivo. Nessuna identità o posizione di Emi viene consegnata a Gemma.
# ---------------------------------------------------------------------
_EVENTI: list = []          # un solo movimento reale ancora percepibile
_EVENTI_LOCK = threading.Lock()


def registra_spostamento_emi(provenienza, arrivo) -> None:
    """Registra un cambio stanza reale di Emi, una sola volta.

    Il movimento più recente sostituisce gli stimoli precedenti: un
    evento vecchio non deve poter richiamare Isola nella stanza lasciata.
    """
    from datetime import datetime

    origine = str(provenienza or "").strip()
    destinazione = str(arrivo or "").strip()
    if not origine or not destinazione or origine.casefold() == destinazione.casefold():
        return
    evento = {
        "id": uuid4().hex,
        "stanza": destinazione,
        "provenienza": origine,
        "arrivo": destinazione,
        "momento": datetime.now().isoformat(timespec="microseconds"),
    }
    with _EVENTI_LOCK:
        _EVENTI[:] = [evento]


def eventi_ambientali() -> list:
    """Copia degli stimoli di movimento ancora non consumati."""
    with _EVENTI_LOCK:
        return [dict(e) for e in _EVENTI]


def ultimo_evento_ambientale():
    """Ultimo movimento reale ancora percepibile, oppure None."""
    with _EVENTI_LOCK:
        return dict(_EVENTI[-1]) if _EVENTI else None


def consuma_evento_ambientale(evento) -> bool:
    """Consuma lo stimolo esatto, senza cancellare un movimento più nuovo."""
    if not isinstance(evento, dict) or not evento.get("id"):
        return False
    identita = str(evento.get("id"))
    with _EVENTI_LOCK:
        for i, corrente in enumerate(_EVENTI):
            if str(corrente.get("id")) == identita:
                del _EVENTI[i]
                return True
    return False


def percezione_sonora(uploads_dir, evento=None) -> str:
    """Stimolo uditivo derivato da un movimento reale e ancora attuale.

    Il rumore viene localizzato nella stanza di arrivo dei passi. Se Emi
    si è già spostata altrove, oppure Isola è nella stessa stanza, lo
    stimolo è scaduto e non può generare un movimento di ritorno.
    """
    p = leggi_presenza(uploads_dir)
    if p.stato != DIVERSE:
        return ""
    if evento is None:
        evento = ultimo_evento_ambientale()
    if not isinstance(evento, dict):
        return ""
    origine = str(evento.get("arrivo") or evento.get("stanza") or "").strip()
    arrivo = str(evento.get("arrivo") or "").strip()
    if not origine or not arrivo:
        return ""
    if not p.emi or p.emi.casefold() != arrivo.casefold():
        return ""
    return (
        f"Percezione uditiva: un rumore di passi proviene da {origine}. "
        "Da qui non vedi nulla: senti soltanto."
    )


def percezione_visiva(uploads_dir) -> str:
    """Percezione visiva LOCALE: disponibile solo nella stessa stanza.

    E' l'arrivo a rendere possibile la comunicazione (il gate la
    apre): prima non c'e' nulla da vedere, dopo si vede.
    """
    p = leggi_presenza(uploads_dir)
    if p.stato != CONSENTITA:
        return ""
    return "Percezione visiva: Emi e' in questa stanza."
