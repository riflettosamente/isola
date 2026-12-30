"""
ISOLA // Motore delle azioni (simulazione narrativa) - v0.12.11
version: 0.12.11

0.12.11 — RESIDUO CONDIVISO DALLA POSIZIONE AUTOREVOLE
  La stanza del residuo viene ricavata dallo stato corporeo, senza
  riutilizzare una posizione potenzialmente stantia nella matrice.

0.12.10 — CONTEGGIO DEGLI INGRESSI AFK NELLE STANZE
  Conta soltanto gli spostamenti completati durante episodi AFK di Isola,
  quando la stanza d'origine è nota e diversa dalla destinazione.

0.12.9 — PIANI MULTI-PASSO AFK GENERICI
  start_afk conserva i passi scelti da Isola nell'episodio AFK.

0.12.8 — MIGRAZIONE DEI VECCHI PASSAGGI AD ATTIVITÀ INTERROTTA
  I residui legacy con passaggio registrato vengono letti come interrotti,
  senza essere riproposti come attività aperte.

0.12.7 — RESIDUI INTERROTTI VISIBILI COME STORICO
  Le attività interrotte restano consultabili come contesto storico,
  ma non vengono presentate come attività attive da proseguire.

0.12.6 — MOVIMENTO CONDIVISO E INTERRUZIONE DEI RESIDUI
  I passi muovi possono aggiornare anche emi_room; un cambio stanza
  interrompe i residui corporei e condivisi incompatibili.

0.12.5 — TIPO STRUTTURATO DELLE ATTIVITÀ AFK
  Conserva nell’episodio il tipo di attività deciso dal Pianificatore.

0.12.4 — MOVIMENTO STRUTTURATO NELLE INIZIATIVE AFK
  start_afk accetta una destinazione esplicita e crea un passo muovi;
  senza destinazione conserva il comportamento locale, senza dedurre
  la posizione dal testo narrativo.

0.12.3 — METADATI E TEMPI DEGLI EPISODI AFK
  start_afk conserva separatamente decisione e frase; completamento e
  annullamento registrano finished_at. Il testo finale non presume un ritorno.

0.12.2 — SCRITTURA ATOMICA DELLA MATRICE
  _aggiorna_matrice() riutilizza _scrivi_matrice(), evitando la scrittura
  diretta del JSON con write_text().

0.12.1 — PRESERVA LE INTERAZIONI CORPOREE
  Gli aggiornamenti della posizione passano dalla scrittura condivisa
  dello stato corporeo, preservando i contatti fisici registrati dalla chat.

0.12.0 — DECISIONE UNICA E SOSTITUZIONE
  start_generated conserva la frase di Gemma per il TAB AZIONI.
  cancel() salva il residuo condiviso prima di interrompere un episodio.

0.11.0 — METODO AFK PER LE INIZIATIVE AUTONOME
  start_afk(goal, descrizione, condivisa): UN obiettivo, UN solo
  passo corrente, nessuna pianificazione progressiva. SEPARATO da
  start_generated (richieste di Emi), che restano
  invariati. Controlli di validazione IDENTICI: episodio gia'
  attivo rifiutato, obiettivo obbligatorio, passo costruito con
  _step_from_plan (nessuna scorciatoia).
0.10.3 — GOAL_MISMATCH SU RIFORMULAZIONE (test 2)
  _phase_matches_goal(): dopo il confronto esatto dei token,
  confronto dei PREFISSI di 4 caratteri. «osservazione» vs
  «osservare», «immagini» vs «immagine» non sono piu' un
  disallineamento: la fase che riformula il compito passa.
  Una fase davvero estranea resta rifiutata (nessun prefisso in
  comune). _phase_similarity (repeated_phase) INVARIATA.

0.10.1 — CICLO DI VITA: IL PASSAGGIO NON E' UNA CHIUSURA
  Chiarimento di Emi: una NUOVA AZIONE non chiude l'attivita' condivisa.
  - prosecuzione/ampliamento (piano con condivisa=true): resta aperta,
    nessun segnale; il residuo viene riscritto al completamento;
  - cambio di attivita' (piano con condivisa=false): nuova funzione di
    modulo segna_passaggio_attivita() aggiunge il campo "passaggio" al
    residuo CONSERVANDO tutto il resto: l'attivita' resta aperta;
  - conclusione: solo dichiarazione esplicita di Emi (isola_controllore),
    che toglie la chiave.
  Nessuna nuova chiave di stato alternativa: stesso file, stessa chiave.

0.10.0 — ATTIVITA' CONDIVISA CHE SOVVIVE ALL'EPISODIO (docs/VERIFICA.md, sez. 2.2)
  Il Pianificatore puo' dire che un'attivita' e' fatta INSIEME a Emi:
  il campo "condivisa" arriva sul piano e viene copiato sull'episodio
  da start_generated() . Quando l'episodio FINISCE,
  _salva_attivita_condivisa() scrive lo stato residuo nella CHIAVE
  "attivita_condivisa" di isola_azione_stato.json — il file gia'
  esistente, nessun file nuovo, nessuna tabella, nessun worker.
  La conclusione di un episodio operativo NON chiude l'attivita'
  condivisa: la chiude SOLO il Controllore, e soltanto su dichiarazione
  ESPPLICITA di Emi, togliendo la chiave. (La seconda via che questa
  riga citava in origine — "o nuova azione esplicita di Emi" — e' stata
  REVOCATA: vedi 0.10.1 e docs/VERIFICA.md sez. 3.)
  Nuove funzioni di modulo: leggi_attivita_condivisa(),
  chiudi_attivita_condivisa() (scrittura atomica temp + os.replace).

0.9.8 — STATO CORPOREO CONDIVISO E INTERAZIONI (docs/VERIFICA.md, A1)
  _aggiorna_stanza() scrive isola_stato_corporeo.txt con temp + fsync +
  os.replace, lo stesso schema di isola_memoria. Prima si usava
  write_text, che TRONCA prima di scrivere: un lettore su un altro
  thread (ponte, rumore, rivalutazione) poteva osservare un file vuoto
  e tornare "posizione_sconosciuta" pur con Isola nel file.
  Nessun cambi a logica, movimenti o matrice.

FASE 4 / Punto 2: il motore aggiorna isola_stato_corporeo.txt quando un
passo nomina una stanza (vedi _aggiorna_stanza). Senza uploads_dir non
scrive nulla (uso standalone).
"""
# =====================================================================
# Modulo autonomo: nessun inventario del mondo, nessuna persistenza di
# oggetti, nessuna dipendenza esterna oltre la libreria standard.
#
# Le azioni NON verificano uno stato fisico reale: vengono raccontate.
# Il motore è GENERICO: non conosce scenari specifici (niente caffè
# cablato). Riceve un piano gia' pronto dal pianificatore (Gemma via
# isola_pianificatore) e lo esegue passo per passo. L'eventuale
# imprevisto è descritto dal piano stesso e scatta in modo simulato.
#
# L'episodio vive in memoria: a ogni avvio Isola riparte pulita.
#
# Contratto per l'interfaccia (invariato):
#   begin_current_step()    -> mostra l'azione e dà la durata reale
#   complete_current_step() -> conclude il passo e avanza
#
# Forma del piano (prodotto e validato da isola_pianificatore):
#   {
#     "obiettivo": "Portare un bicchiere d'acqua a Emi",
#     "passi": [{"testo": "...", "durata": 3, "intent": "muovi",
#                "oggetto": "", "luogo": "cucina"}, ...],
#     "imprevisto": {"dopo_passo": 3, "probabilita": 0.3,
#                    "domanda": "...", "passi_dopo": [ ... ]}  | None,
#     "conclusione": "..."
#   }
# =====================================================================

from __future__ import annotations

import json
import logging
import os
import random
import re
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

from isola_cognitive_engine import HOUSE_ROOM_NAMES, resolve_house_room, room_chat_label
from isola_posizioni import leggi_presenza

# ---------------------------------------------------------------------
# ATTIVITA' CONDIVISA — stato residuo in isola_azione_stato.json
# (docs/VERIFICA.md sez. 2.2). Il FILE e' gia' esistente (la matrice
# che leggono audit e UI): qui si aggiunge UNA chiave, si legge e si
# toglie. Nessun archivio nuovo.
# ---------------------------------------------------------------------
CHIAVE_ATTIVITA_CONDIVISA = "attivita_condivisa"
FILE_STATO_AZIONE = "isola_azione_stato.json"


def _percorso_stato(uploads_dir: Any) -> Optional[Path]:
    if uploads_dir is None:
        return None
    try:
        return Path(uploads_dir) / FILE_STATO_AZIONE
    except (TypeError, ValueError):
        return None


def _leggi_matrice(percorso: Optional[Path]) -> Dict[str, Any]:
    """Legge la matrice; dict vuoto se assente o corrotto."""
    if percorso is None:
        return {}
    try:
        dati = json.loads(percorso.read_text(encoding="utf-8",
                                             errors="replace"))
    except (OSError, ValueError, TypeError):
        return {}
    return dati if isinstance(dati, dict) else {}


def _scrivi_matrice(percorso: Optional[Path], dati: Dict[str, Any]) -> bool:
    """Scrittura atomica (temp + os.replace): nessun file troncato."""
    if percorso is None:
        return False
    try:
        percorso.parent.mkdir(parents=True, exist_ok=True)
        tmp = percorso.with_name(percorso.name + ".tmp")
        tmp.write_text(json.dumps(dati, ensure_ascii=False),
                       encoding="utf-8")
        os.replace(tmp, percorso)
        return True
    except OSError:
        LOGGER.exception("Matrice azione non aggiornata: %s", percorso)
        try:
            tmp.unlink(missing_ok=True)  # noqa: F821 — defensivo
        except (OSError, UnboundLocalError):
            pass
        return False


def leggi_attivita_condivisa(uploads_dir: Any) -> Dict[str, Any]:
    """Stato residuo condiviso ancora attivo, oppure {}.

    I residui marcati come interrotti restano nella matrice come traccia,
    ma non vengono più presentati al Planner come attività da proseguire.
    """
    dati = _leggi_matrice(_percorso_stato(uploads_dir))
    residuo = dati.get(CHIAVE_ATTIVITA_CONDIVISA)
    if not isinstance(residuo, dict):
        return {}
    risultato = dict(residuo)
    passaggio = risultato.get("passaggio")
    if isinstance(passaggio, dict) and risultato.get("stato") != "interrotta":
        # Compatibilità con i residui precedenti: il vecchio runtime
        # registrava il passaggio senza marcare l'attività come superata.
        risultato["stato"] = "interrotta"
        risultato.setdefault("interrotta_il", passaggio.get("dal") or "")
        risultato.setdefault("interrotta_per", passaggio.get("nuova") or "")
    return risultato


def chiudi_attivita_condivisa(uploads_dir: Any, motivo: str = "") -> bool:
    """Toglie la chiave: e' L'UNICA via di chiusura dell'attivita'.

    Non tocca gli altri campi (room, presence, ...). Ritorna True solo
    se qualcosa e' stato effettivamente rimosso.
    """
    percorso = _percorso_stato(uploads_dir)
    if percorso is None:
        return False
    dati = _leggi_matrice(percorso)
    if CHIAVE_ATTIVITA_CONDIVISA not in dati:
        return False
    del dati[CHIAVE_ATTIVITA_CONDIVISA]
    ok = _scrivi_matrice(percorso, dati)
    if ok:
        LOGGER.info("Attivita' condivisa chiusa%s",
                    (": " + motivo[:80]) if motivo else "")
    return ok


def segna_passaggio_attivita(uploads_dir: Any, nuova: str) -> bool:
    """Segna come interrotta un'attività superata da un nuovo obiettivo.

    Non la dichiara conclusa: conserva il residuo e il motivo nella stessa
    chiave persistente, ma la esclude dai contesti delle attività attive.
    Una pausa o una semplice prosecuzione non chiamano questa funzione.
    """
    percorso = _percorso_stato(uploads_dir)
    if percorso is None:
        return False
    dati = _leggi_matrice(percorso)
    residuo = dati.get(CHIAVE_ATTIVITA_CONDIVISA)
    if (not isinstance(residuo, dict) or not residuo
            or residuo.get("stato") == "interrotta"):
        return False
    nuovo_residuo = dict(residuo)
    momento = utc_now()
    nuovo_residuo["stato"] = "interrotta"
    nuovo_residuo["interrotta_il"] = momento
    nuovo_residuo["interrotta_per"] = str(nuova or "").strip()[:160]
    nuovo_residuo["passaggio"] = {
        "nuova": str(nuova or "").strip()[:160],
        "dal": momento,
    }
    dati[CHIAVE_ATTIVITA_CONDIVISA] = nuovo_residuo
    ok = _scrivi_matrice(percorso, dati)
    if ok:
        LOGGER.info("Attivita' condivisa: segnato il passaggio a %r",
                    str(nuova or "")[:80])
    return ok

LOGGER = logging.getLogger("isola.azioni")


ACTION_ENGINE_VERSION = "v0.12.11"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class EpisodeStatus(str, Enum):
    IN_PROGRESS = "IN_CORSO"
    WAITING_EMI = "IN_ATTESA_DI_EMI"
    COMPLETED = "COMPLETATO"
    CANCELLED = "ANNULLATO"


TERMINAL_STATUSES = {EpisodeStatus.COMPLETED.value, EpisodeStatus.CANCELLED.value}
@dataclass
class ActionStep:
    kind: str
    display: str
    duration: float
    id: str = field(default_factory=lambda: uuid.uuid4().hex)
    # Facoltativo: intent/oggetto/luogo del passo. Oggi ignorato, domani
    # lo leggera' l'ambiente virtuale (Python Arcade).
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ActionEvent:
    ok: bool
    event_type: str
    status: str
    display: str
    episode_id: Optional[str] = None
    step_id: Optional[str] = None
    duration_simulated: float = 0.0
    duration_real: Optional[float] = 0.0
    progress_current: int = 0
    progress_total: int = 0
    reason: str = ""
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class IsolaActionEngine:
    """Sequenziatore narrativo generico: esegue i piani del pianificatore."""

    def __init__(
        self,
        *,
        time_scale: float = 8.0,
        rng: Optional[random.Random] = None,
        uploads_dir: Optional[Path] = None,
    ):
        # time_scale: quanti secondi simulati passano per ogni secondo reale.
        self.time_scale = max(0.1, float(time_scale))
        self.rng = rng or random.Random()
        self._sim_seconds = 0.0
        self._episode: Optional[Dict[str, Any]] = None
        # cartella di uploads: serve per aggiornare la posizione di Isola
        # quando un passo nomina una stanza (vedi _aggiorna_stanza).
        # None = nessuna scrittura (uso standalone, senza shell).
        self.uploads_dir = Path(uploads_dir) if uploads_dir else None

    # -----------------------------------------------------------------
    # Accesso e tempo
    # -----------------------------------------------------------------
    @property
    def episode(self) -> Optional[Dict[str, Any]]:
        return self._episode

    @property
    def sim_seconds(self) -> float:
        return self._sim_seconds

    def real_seconds_for(self, simulated_seconds: float) -> float:
        return max(0.0, float(simulated_seconds)) / self.time_scale

    # -----------------------------------------------------------------
    # Vista corrente per l'interfaccia
    # -----------------------------------------------------------------
    def current_view(self) -> Dict[str, Any]:
        episode = self._episode
        if not episode:
            return {
                "status": "NESSUNA_AZIONE",
                "display": "Nessuna azione fisica in corso.",
                "episode_id": None,
                "goal": None,
                "progress_current": 0,
                "progress_total": 0,
                "waiting": None,
            }
        waiting = episode.get("waiting")
        status = episode.get("status", "SCONOSCIUTO")
        step = None if waiting else self._current_step()
        display = waiting.get("display", "Attendo Emi.") if waiting else (
            step.display if step else episode.get("final_display", "Azione conclusa.")
        )
        indice = int(episode.get("current_index", 0))
        totale = len(episode.get("plan", []))
        return {
            "status": status, "display": display,
            "episode_id": episode["id"], "goal": episode["goal"],
            "progress_current": min(indice + (0 if waiting else 1), totale),
            "progress_total": totale, "waiting": waiting,
            "meta": dict(step.meta) if step else {},
        }

    # -----------------------------------------------------------------
    # Costruzione dei passi
    # -----------------------------------------------------------------
    @staticmethod
    def _step(kind: str, display: str, duration: float) -> Dict[str, Any]:
        return ActionStep(kind=kind, display=display, duration=duration).to_dict()

    @staticmethod
    def _step_from_plan(raw: Dict[str, Any]) -> Dict[str, Any]:
        return ActionStep(
            kind="racconto",
            display=str(raw.get("testo", "")),
            duration=float(raw.get("durata", 3.0)),
            meta={
                "intent": raw.get("intent", "altro"),
                "oggetto": raw.get("oggetto", ""),
                "luogo": raw.get("luogo", ""),
                "con_emi": raw.get("con_emi") is True,
            },
        ).to_dict()

    def _event(
        self,
        ok: bool,
        event_type: str,
        display: str,
        *,
        reason: str = "",
        step: Optional[ActionStep] = None,
    ) -> ActionEvent:
        episode = self._episode
        total = len(episode.get("plan", [])) if episode else 0
        current = int(episode.get("current_index", 0)) if episode else 0
        completed = event_type in {
            "STEP_COMPLETED",
            "WAITING_EMI",
            "EPISODE_COMPLETED",
            "EPISODE_CANCELLED",
        }
        progress = current if completed else current + 1
        return ActionEvent(
            ok=ok,
            event_type=event_type,
            status=episode.get("status", "NESSUNA_AZIONE") if episode else "NESSUNA_AZIONE",
            display=display,
            episode_id=episode.get("id") if episode else None,
            step_id=step.id if step else None,
            duration_simulated=step.duration if step else 0.0,
            duration_real=self.real_seconds_for(step.duration) if step else 0.0,
            progress_current=min(progress, total) if total else 0,
            progress_total=total,
            reason=reason,
            meta=dict(step.meta) if step else {},
        )

    # -----------------------------------------------------------------
    # Avvio di un'azione da un piano generato (e gia' validato)
    # -----------------------------------------------------------------
    def start_generated(self, plan: Dict[str, Any], requester: str = "emi",
                        richiesta: str = "") -> ActionEvent:
        # FASE 7: la richiesta ORIGINALE viaggia con l'episodio, cosi' il
        # resoconto salvato in memoria resta fedele ai dati reali.
        """Avvia un episodio da un piano gia' validato dal pianificatore.

        L'eventuale imprevisto e' deciso ORA, in modo simulato: se scatta,
        l'episodio si ferma dopo il passo indicato e fa la domanda a Emi.
        """
        if self._episode and self._episode.get("status") not in TERMINAL_STATUSES:
            return self._event(
                False, "EPISODE_REJECTED",
                "Sto già facendo qualcosa: finisco prima questo.",
                reason="active_episode",
            )
        steps = [self._step_from_plan(item) for item in plan.get("passi", [])]
        if not steps:
            return self._event(
                False, "EPISODE_REJECTED", "Non so da dove cominciare.", reason="empty_plan"
            )

        obstacle = None
        raw_obstacle = plan.get("imprevisto")
        if isinstance(raw_obstacle, dict):
            # Difensivo: il pianificatore valida gia', ma non ci fidiamo ciecamente.
            try:
                after = int(raw_obstacle.get("dopo_passo"))
            except (TypeError, ValueError):
                after = 0
            question = str(raw_obstacle.get("domanda") or "").strip()
            if question and 1 <= after <= len(steps) - 1:
                if self.rng.random() < float(raw_obstacle.get("probabilita", 0.3)):
                    resume = [
                        self._step_from_plan(item)
                        for item in raw_obstacle.get("passi_dopo", [])
                    ] or steps[after:]
                    obstacle = {
                        "after": after,
                        "question": question,
                        "resume_plan": resume,
                        "fired": False,
                    }
                    steps = steps[:after]

        # FASE 3: `requester` distingue le azioni GENERATE DA ISOLA da
        # quelle richieste da Emi. Un'azione nata da una percezione non
        # e' la risposta a una richiesta: il testo non puo' dirla.
        autonomo = requester != "emi"
        goal = str(plan.get("obiettivo") or "").strip() or (
            "Compiere l'azione decisa da Isola" if autonomo
            else "Compiere l'azione richiesta da Emi"
        )
        self._episode = {
            "id": uuid.uuid4().hex,
            "type": "GENERATA",
            "goal": goal,
            "requester": requester,
            "richiesta": str(richiesta or ""),
            "status": EpisodeStatus.IN_PROGRESS.value,
            "created_at": utc_now(),
            "plan": steps,
            "current_index": 0,
            "step_started": False,
            "waiting": None,
            "obstacle": obstacle,
            "completion_text": plan.get("conclusione") or None,
            "final_display": None,
            "frase": str(plan.get("frase") or "").strip(),
            # 0.10.0 — attivita' condivisa: copiata dal piano. L'obiettivo
            # e' gia' in "goal" sopra. Default False: senza campo nessuna
            # attivita' sopravvive alla fine dell'episodio.
            "condivisa": bool(plan.get("condivisa", False)),
        }
        avvio = (f"Vado a vedere: {goal}" if autonomo
                 else f"Accolgo la richiesta di Emi: {goal}")
        return self._event(True, "EPISODE_CREATED", avvio)

    def start_afk(self, goal: str, descrizione: str = "",
                  condivisa: bool = False,
                  decisione: str = "tempo_libero",
                  luogo: str = "",
                  attivita_tipo: str = "generica",
                  passi: Optional[List[Dict[str, Any]]] = None) -> ActionEvent:
        """Avvia un episodio AFK; le attività generiche possono avere più passi.

        Il Giardino mantiene il proprio worker: per quel tipo viene ignorato
        qualsiasi piano ricevuto e resta il singolo passo operativo storico.
        """
        if self._episode and self._episode.get("status") not in TERMINAL_STATUSES:
            return self._event(
                False, "EPISODE_REJECTED",
                "Sto già facendo qualcosa: finisco prima questo.",
                reason="active_episode",
            )
        obiettivo = str(goal or "").strip()
        if not obiettivo:
            return self._event(
                False, "EPISODE_REJECTED",
                "Non ho un obiettivo da conservare.", reason="empty_goal",
            )
        testo = str(descrizione or "").strip() or obiettivo
        destinazione = str(luogo or "").strip()
        tipo = "giardino" if str(attivita_tipo).strip().lower() == "giardino" else "generica"
        steps = []
        if tipo == "generica" and isinstance(passi, list):
            steps = [
                self._step_from_plan(item)
                for item in passi
                if isinstance(item, dict) and str(item.get("testo") or "").strip()
            ][:24]
            # Il movimento dichiarato nel campo legacy resta compatibile:
            # se il piano non lo contiene già, viene inserito una sola volta.
            if destinazione and not any(
                str((item.get("meta") or {}).get("intent") or "").lower() == "muovi"
                and str((item.get("meta") or {}).get("luogo") or "").strip().casefold()
                    == destinazione.casefold()
                for item in steps
            ):
                steps.insert(0, self._step_from_plan({
                    "testo": f"Mi sposto verso {destinazione}.",
                    "durata": 3, "intent": "muovi", "luogo": destinazione,
                }))
        if not steps:
            steps = [self._step_from_plan({
                "testo": testo, "durata": 3,
                "intent": "muovi" if destinazione else "altro",
                "oggetto": "", "luogo": destinazione,
            })]
        if not steps or any(not item.get("display") for item in steps):
            return self._event(
                False, "EPISODE_REJECTED",
                "Non so da dove cominciare.", reason="empty_plan",
            )
        iniziato = utc_now()
        self._episode = {
            "id": uuid.uuid4().hex,
            "type": "AFK",
            "goal": obiettivo,
            "requester": "isola",
            "richiesta": "",
            "condivisa": bool(condivisa),
            "decisione_afk": (
                "condivisa" if str(decisione) == "condivisa"
                else "tempo_libero"
            ),
            "frase_afk": testo,
            "attivita_tipo": tipo,
            "status": EpisodeStatus.IN_PROGRESS.value,
            "created_at": iniziato,
            "plan": steps,
            "current_index": 0,
            "step_started": False,
            "waiting": None,
            "obstacle": None,
            "completion_text": "Ho concluso questa attività.",
            "final_display": None,
            "finished_at": None,
        }
        return self._event(True, "EPISODE_CREATED", testo)

    def resume_generated(self, note: str = "") -> ActionEvent:
        """Emi ha risolto l'imprevisto di un'azione: si riprende."""
        episode = self._episode
        waiting = (episode or {}).get("waiting") or {}
        if (
            not episode
            or episode.get("status") != EpisodeStatus.WAITING_EMI.value
            or waiting.get("type") != "RISOLUZIONE"
        ):
            return self._event(
                False, "RESUME_REJECTED",
                "Non sto aspettando nulla in questo momento.",
                reason="not_waiting",
            )
        obstacle = episode.get("obstacle") or {}
        if note:
            episode["plan"].append(self._step("racconto", note, 2.0))
        episode["plan"].extend(obstacle.get("resume_plan") or [])
        episode["waiting"] = None
        episode["status"] = EpisodeStatus.IN_PROGRESS.value
        return self._event(
            True, "RESUMED",
            note or "Emi mi aiuta: riprendo da dove mi ero fermata.",
        )

    def cancel(self, reason: str = "Annullato da Emi") -> ActionEvent:
        episode = self._episode
        if not episode or episode.get("status") in TERMINAL_STATUSES:
            return self._event(
                False, "CANCEL_REJECTED",
                "Non c'è un'azione da annullare.",
                reason="nothing_active",
            )
        # Anche un episodio interrotto conserva il residuo condiviso:
        # la chiusura dell'attività resta una scelta esplicita di Emi.
        self._salva_attivita_condivisa(episode)
        episode["status"] = EpisodeStatus.CANCELLED.value
        episode["finished_at"] = utc_now()
        episode["waiting"] = None
        episode["step_started"] = False
        episode["final_display"] = "Interrompo l'azione e resto in attesa."
        return self._event(True, "EPISODE_CANCELLED", episode["final_display"], reason=reason)

    # -----------------------------------------------------------------
    # Esecuzione non bloccante
    # -----------------------------------------------------------------
    def _current_step(self) -> Optional[ActionStep]:
        episode = self._episode
        if not episode:
            return None
        index = int(episode.get("current_index", 0))
        plan = episode.get("plan", [])
        if 0 <= index < len(plan):
            return ActionStep(**plan[index])
        return None

    def begin_current_step(self) -> ActionEvent:
        episode = self._episode
        if not episode:
            return self._event(False, "NO_EPISODE", "Nessuna azione da eseguire.")
        if episode["status"] == EpisodeStatus.WAITING_EMI.value:
            return self._event(
                False, "WAITING_EMI", episode["waiting"]["display"], reason="waiting_emi"
            )
        if episode["status"] != EpisodeStatus.IN_PROGRESS.value:
            return self._event(
                False, "EPISODE_NOT_RUNNABLE",
                "L'episodio non può avanzare nel suo stato attuale.",
                reason=episode["status"],
            )
        step = self._current_step()
        if not step:
            return self._complete_episode()
        if episode.get("step_started"):
            return self._event(True, "STEP_ALREADY_STARTED", step.display, step=step)
        episode["step_started"] = True
        return self._event(True, "STEP_STARTED", step.display, step=step)

    def _aggiorna_stanza(self, step: "ActionStep") -> None:
        """La posizione di Isola cambia SOLO con un passo di MOVIMENTO.

        Regole (docs/VERIFICA.md sez.24):
          1. solo intent == "muovi" puo' muovere Isola;
          2. la destinazione viene SOLO da meta["luogo"];
          3. MAI dedotta dal testo descrittivo del passo;
          4. luogo vuoto o non riconosciuto -> posizione INVARIATA;
          5. per i passi locali (prendi, posa, usa...) luogo e' il posto
             in cui si svolge l'azione, NON una destinazione: qui viene
             ignorato del tutto.

        Aggiorna isola_stato_corporeo.txt e la matrice persistente.
        La posizione di Emi cambia soltanto con meta["con_emi"] is True.
        Un cambio reale di stanza interrompe le attività registrate nella
        stanza d'origine, senza dichiararle concluse.
        """
        if self.uploads_dir is None:
            return                      # uso standalone: nessun file
        meta = getattr(step, "meta", None) or {}
        if str(meta.get("intent") or "").strip().lower() != "muovi":
            return                      # non e' un movimento: niente moto
        luogo = str(meta.get("luogo") or "").strip()
        if not luogo:
            return                      # destinazione non dichiarata
        # nessuna rete di sicurezza sul testo: la regola dice SOLO luogo
        stanza = resolve_house_room(luogo, "")
        if not stanza:
            return                      # destinazione non riconosciuta
        etichetta = room_chat_label(stanza)
        con_emi = meta.get("con_emi") is True
        try:
            stato_precedente = (
                self.uploads_dir / "isola_stato_corporeo.txt"
            ).read_text(encoding="utf-8", errors="replace")
        except OSError:
            stato_precedente = ""
        isola_precedente = re.search(
            r"Isola si trova in ([^.]+)\.", stato_precedente
        )
        emi_precedente = re.search(
            r"Emi si trova in ([^.]+)\.", stato_precedente
        )
        cambio_stanza = bool(
            (isola_precedente and isola_precedente.group(1).strip().casefold()
             != etichetta.casefold())
            or (con_emi and emi_precedente
                and emi_precedente.group(1).strip().casefold() != etichetta.casefold())
        )
        try:
            from isola_posizioni import (
                modifica_stato_corporeo,
                interrompi_interazione_corporea_per_spostamento,
            )

            def aggiorna(testo):
                testo = (
                    re.sub(
                        r"Isola si trova in [^.]+\.",
                        f"Isola si trova in {etichetta}.",
                        testo, count=1,
                    )
                    if re.search(r"Isola si trova in [^.]+\.", testo)
                    else f"Isola si trova in {etichetta}. {testo}".strip()
                )
                if con_emi:
                    testo = (
                        re.sub(
                            r"Emi si trova in [^.]+\.",
                            f"Emi si trova in {etichetta}.",
                            testo, count=1,
                        )
                        if re.search(r"Emi si trova in [^.]+\.", testo)
                        else f"Emi si trova in {etichetta}. {testo}".strip()
                    )
                return testo

            nuovo = modifica_stato_corporeo(self.uploads_dir, aggiorna)
        except Exception:  # noqa: BLE001 — la posizione non va persa
            LOGGER.exception("Posizione non aggiornata: %s", self.uploads_dir)
            return
        if nuovo is None:
            return
        LOGGER.info("Isola spostata in %s (azione; con_emi=%s)", etichetta, con_emi)
        self._aggiorna_matrice(stanza, con_emi=con_emi)
        episodio = getattr(self, "_episode", None)
        statistiche = getattr(self, "statistiche_afk", None)
        if (
            isinstance(episodio, dict)
            and str(episodio.get("type") or "").upper() == "AFK"
            and str(episodio.get("requester") or "").strip().lower() == "isola"
            and isola_precedente is not None
            and isola_precedente.group(1).strip().casefold() != etichetta.casefold()
            and statistiche is not None
        ):
            # Conta soltanto un ingresso AFK completato con stanza d'origine
            # verificata; una posizione ignota non produce un cambio presunto.
            try:
                statistiche.incrementa_stanza(stanza)
            except Exception:  # noqa: BLE001 — le statistiche non governano il movimento
                LOGGER.exception("Conteggio della stanza AFK non riuscito: %s", stanza)
        try:
            if cambio_stanza:
                residuo_condiviso = leggi_attivita_condivisa(self.uploads_dir)
                stanza_attivita = str(residuo_condiviso.get("stanza") or "").strip()
                if (residuo_condiviso
                        and (not stanza_attivita
                             or stanza_attivita.casefold() != stanza.casefold())):
                    segna_passaggio_attivita(
                        self.uploads_dir, f"spostamento in {etichetta}"
                    )
            interrompi_interazione_corporea_per_spostamento(
                self.uploads_dir,
                etichetta,
                isola_precedente.group(1).strip() if isola_precedente else "",
            )
        except Exception:  # noqa: BLE001 — il movimento resta valido
            LOGGER.exception("Riconciliazione attività dopo il movimento fallita")

    def _aggiorna_matrice(self, stanza: str, *, con_emi: bool = False) -> None:
        """Aggiorna solo "room" in isola_azione_stato.json.

        Nessun campo viene cancellato: se il file non esiste o e'
        corrotto, si riparte da un dict vuoto e si scrive solo room.
        """
        if self.uploads_dir is None:
            return
        percorso = self.uploads_dir / "isola_azione_stato.json"
        try:
            dati = (json.loads(percorso.read_text(encoding="utf-8",
                                                   errors="replace"))
                    if percorso.exists() else {})
        except (OSError, ValueError, TypeError):
            dati = {}
        if not isinstance(dati, dict):
            dati = {}
        invariata = str(dati.get("room") or "") == stanza
        emi_invariata = str(dati.get("emi_room") or "") == stanza
        if invariata and (not con_emi or emi_invariata):
            return                      # gia' coerente: nessuna scrittura
        dati["room"] = stanza
        if con_emi:
            dati["emi_room"] = stanza
        _scrivi_matrice(percorso, dati)

    def complete_current_step(self) -> ActionEvent:
        episode = self._episode
        if not episode:
            return self._event(False, "NO_EPISODE", "Nessuna azione da completare.")
        step = self._current_step()
        if not step:
            return self._complete_episode()
        if not episode.get("step_started"):
            begin = self.begin_current_step()
            if not begin.ok:
                return begin

        # Il passo "si compie" narrativamente: nessuna verifica fisica.
        self._sim_seconds += step.duration
        episode["step_started"] = False
        episode["current_index"] = int(episode["current_index"]) + 1

        # la posizione segue SOLO un passo di movimento: la destinazione
        # viene da meta["luogo"], mai dal testo (docs/VERIFICA.md sez.24)
        self._aggiorna_stanza(step)

        # Imprevisto simulato: Isola si ferma dopo il passo indicato e
        # chiede aiuto a Emi. Generico, descritto dal piano.
        obstacle = episode.get("obstacle")
        if (
            obstacle
            and not obstacle.get("fired")
            and int(episode["current_index"]) == int(obstacle.get("after", -1))
        ):
            obstacle["fired"] = True
            episode["status"] = EpisodeStatus.WAITING_EMI.value
            episode["waiting"] = {
                "type": "RISOLUZIONE",
                "since": utc_now(),
                "display": obstacle["question"],
            }
            return self._event(True, "WAITING_EMI", obstacle["question"], step=step)

        if int(episode["current_index"]) >= len(episode["plan"]):
            return self._complete_episode()
        return self._event(True, "STEP_COMPLETED", step.display, step=step)

    def advance(self) -> ActionEvent:
        begin = self.begin_current_step()
        if not begin.ok:
            return begin
        if begin.event_type == "EPISODE_COMPLETED":
            return begin
        return self.complete_current_step()

    # PULIZIA CONTROLLATA — LOTTO 1 (16-12-2026):
    # rimosso run_until_blocked(max_steps): nessuna chiamata diretta o
    # indiretta nel repository (0 riferimenti in isola/, tools/, src/,
    # archivi/; solo menzioni storiche in ANALISI e negli archivi di
    # VERIFICA, piu' la copia scaricabile in public/files/).
    # advance() resta INVARIATO ed e' ancora usato da tools/test_condivisa.

    def _salva_attivita_condivisa(self, episode: Dict[str, Any]) -> bool:
        """Stato residuo dell'attivita' condivisa -> isola_azione_stato.json.

        Chiamato PRIMA di chiudere l'episodio (0.10.0). Regola centrale
        di docs/VERIFICA.md sez. 2.2: la conclusione di un episodio
        operativo NON chiude l'attivita' condivisa — qui si scrive, non
        si toglie. La chiave la rimuove solo il Controllore.

        Resta fuori se l'episodio non e' condiviso, se manca uploads_dir
        o se la scrittura fallisce: nessun errore si propaga al motore.
        """
        if not isinstance(episode, dict) or not episode.get("condivisa"):
            return False
        percorso = _percorso_stato(self.uploads_dir)
        if percorso is None:
            return False
        piano = list(episode.get("plan") or [])
        try:
            indice = max(0, min(int(episode.get("current_index") or 0),
                                len(piano)))
        except (TypeError, ValueError):
            indice = 0
        fatti = [p for p in piano[:indice] if isinstance(p, dict)]
        rimanenti = [p for p in piano[indice:] if isinstance(p, dict)]

        def _testo(p: Dict[str, Any]) -> str:
            return str(p.get("display") or "").strip()

        def _intent(p: Dict[str, Any]) -> str:
            return str((p.get("meta") or {}).get("intent") or "").strip()

        # Natura dell'attivita': gli intent dei passi, in ordine, senza
        # duplicati. Serve alla ripresa: passi con intent incompatibili
        # con la natura non vengono ripresi (docs/VERIFICA.md sez. 2.4).
        intenti: List[str] = []
        for p in rimanenti + fatti:
            voce = _intent(p)
            if voce and voce not in intenti:
                intenti.append(voce)

        residuo = {
            "obiettivo": str(episode.get("goal") or ""),
            "passi_fatti": [_testo(p) for p in fatti if _testo(p)],
            "passi_rimanenti": [_testo(p) for p in rimanenti if _testo(p)],
            "intent": intenti,
            "inizio": str(episode.get("created_at") or ""),
            "ultimo": utc_now(),
        }
        # La stanza del residuo proviene dalla fonte autorevole. Se la
        # posizione non è registrata o valida, resta vuota: la matrice
        # secondaria non viene usata come fallback per inventare lo stato.
        presenza = leggi_presenza(self.uploads_dir)
        etichetta = str(presenza.isola or "").strip()
        id_per_label = {
            str(label).strip().casefold(): room_id
            for room_id, label in HOUSE_ROOM_NAMES.items()
        }
        residuo["stanza"] = id_per_label.get(etichetta.casefold(), "")
        dati = _leggi_matrice(percorso)
        residuo["stato"] = "attiva"
        dati[CHIAVE_ATTIVITA_CONDIVISA] = residuo
        return _scrivi_matrice(percorso, dati)

    def _complete_episode(self) -> ActionEvent:
        episode = self._episode
        if not episode:
            return self._event(False, "NO_EPISODE", "Nessun episodio da completare.")
        # 0.10.0 — PRIMA di chiudere: se l'attivita' e' condivisa, il
        # suo stato residuo resta nella matrice (non qui in RAM).
        self._salva_attivita_condivisa(episode)
        episode["status"] = EpisodeStatus.COMPLETED.value
        episode["finished_at"] = utc_now()
        episode["waiting"] = None
        episode["step_started"] = False
        episode["final_display"] = (
            episode.get("completion_text") or "Ho finito: torno da Emi."
        )
        return self._event(True, "EPISODE_COMPLETED", episode["final_display"])
