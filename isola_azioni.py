# =====================================================================
# ISOLA // Motore delle azioni (simulazione narrativa) - v0.5.0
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

import random
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional


ACTION_ENGINE_VERSION = "v0.5.0"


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
    ):
        # time_scale: quanti secondi simulati passano per ogni secondo reale.
        self.time_scale = max(0.1, float(time_scale))
        self.rng = rng or random.Random()
        self._sim_seconds = 0.0
        self._episode: Optional[Dict[str, Any]] = None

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
        step = None if waiting else self._current_step()
        if waiting:
            display = waiting.get("display", "Attendo Emi.")
        else:
            display = step.display if step else episode.get("final_display", "Azione conclusa.")
        return {
            "status": episode["status"],
            "display": display,
            "episode_id": episode["id"],
            "goal": episode["goal"],
            "progress_current": min(
                int(episode.get("current_index", 0)) + (0 if waiting else 1),
                len(episode.get("plan", [])),
            ),
            "progress_total": len(episode.get("plan", [])),
            "waiting": waiting,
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
    def start_generated(self, plan: Dict[str, Any], requester: str = "emi") -> ActionEvent:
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

        goal = str(plan.get("obiettivo") or "").strip() or "Compiere l'azione richiesta da Emi"
        self._episode = {
            "id": uuid.uuid4().hex,
            "type": "GENERATA",
            "goal": goal,
            "requester": requester,
            "status": EpisodeStatus.IN_PROGRESS.value,
            "created_at": utc_now(),
            "plan": steps,
            "current_index": 0,
            "step_started": False,
            "waiting": None,
            "obstacle": obstacle,
            "completion_text": plan.get("conclusione") or None,
            "final_display": None,
        }
        return self._event(
            True, "EPISODE_CREATED",
            f"Accolgo la richiesta di Emi: {goal}",
        )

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
        episode["status"] = EpisodeStatus.CANCELLED.value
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

    def run_until_blocked(self, max_steps: int = 200) -> List[ActionEvent]:
        events: List[ActionEvent] = []
        for _ in range(max_steps):
            episode = self._episode
            if not episode or episode.get("status") != EpisodeStatus.IN_PROGRESS.value:
                break
            event = self.advance()
            events.append(event)
            if not event.ok or event.status != EpisodeStatus.IN_PROGRESS.value:
                break
        return events

    def _complete_episode(self) -> ActionEvent:
        episode = self._episode
        if not episode:
            return self._event(False, "NO_EPISODE", "Nessun episodio da completare.")
        episode["status"] = EpisodeStatus.COMPLETED.value
        episode["waiting"] = None
        episode["step_started"] = False
        episode["final_display"] = (
            episode.get("completion_text") or "Ho finito: torno da Emi."
        )
        return self._event(True, "EPISODE_COMPLETED", episode["final_display"])
