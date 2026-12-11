"""
isola_posizioni.py — presenza (FASE 1) + percezioni locali (FASE 3)
version: 0.3.0

Legge e interpreta isola_stato_corporeo.txt, l'UNICA fonte di verita'
sulle posizioni di Isola ed Emi (vedi docs/VERIFICA.md sez.12).
Il SISTEMA puo' conoscere entrambe; qui esce solo cio' che serve.

PRINCIPI
  1. NON inventa mai una posizione mancante: file assente, frase
     assente o etichetta vuota -> posizione IGNOTA.
  2. Nessuno stato proprio, nessuna scrittura: si legge e basta.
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

NON MODIFICA: motore cognitivo, pianificatore, motore azioni, archivi.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

VERSION = "0.2.0"   # riallineato all'intestazione (version: 0.2.0)

FILE_STATO = "isola_stato_corporeo.txt"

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


def leggi_presenza(uploads_dir) -> Presenza:
    """Legge il file di verita' e restituisce le due posizioni.

    uploads_dir: cartella che contiene isola_stato_corporeo.txt
    (nella shell e' cognizione.uploads_dir). File assente, illeggibile,
    incompleto o con etichetta vuota -> posizione ignota, stato
    posizione_sconosciuta. Nessuna posizione di default.
    """
    try:
        percorso = Path(uploads_dir) / FILE_STATO
        testo = percorso.read_text(encoding="utf-8", errors="replace")
    except (OSError, TypeError, ValueError):
        return Presenza(
            None, None, SCONOSCIUTA,
            f"{FILE_STATO} assente o illeggibile",
        )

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
        return Presenza(
            isola, emi, SCONOSCIUTA,
            "etichetta non riconosciuta (Isola o Emi)",
        )

    if isola.strip().lower() == emi.strip().lower():
        return Presenza(isola, emi, CONSENTITA, f"stessa stanza: {isola}")

    return Presenza(
        isola, emi, DIVERSE,
        f"Isola in {isola}, Emi in {emi}",
    )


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

def percezione_sonora(uploads_dir) -> str:
    """Stimolo uditivo simulato: rumori provenienti dall'altra stanza.

    Non contiene MAI l'informazione che Emi e' in quella stanza: solo
    un suono e la stanza da cui arriva (che e' cio' che serve al
    pianificatore per orientarsi). Stessa stanza o posizione ignota ->
    stringa vuota: nessun rumore inventato, nessuna esplorazione.
    """
    p = leggi_presenza(uploads_dir)
    if p.stato != DIVERSE:
        return ""
    return (
        f"Percezione uditiva: un rumore proviene da {p.emi} — passi, "
        "un fruscio di stoffa, uno scricchiolio. Da qui non vedi nulla: "
        "senti soltanto."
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
