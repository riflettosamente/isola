"""
isola_posizioni.py — lettore centralizzato della presenza (FASE 1)
version: 0.1.0

Legge e interpreta isola_stato_corporeo.txt, l'UNICA fonte di verita'
sulle posizioni di Isola ed Emi (vedi docs/VERIFICA.md sez.12).

PRINCIPI
  1. NON inventa mai una posizione mancante: file assente, frase
     assente o etichetta vuota -> posizione IGNOTA.
  2. Nessuno stato proprio, nessuna scrittura: si legge e basta.
  3. Tre condizioni esplicite:
        consentita          stessa stanza -> si puo' parlare
        stanze_diverse      stanze diverse -> comunicazione bloccata
        posizione_sconosciuta una delle due non e' registrata ->
                             comunicazione bloccata, non verificabile

USO (FASE 1)
    from isola_posizioni import avviso_blocco, leggi_presenza
    p = leggi_presenza(uploads_dir)
    if not p.consentita:
        mostra(avviso_blocco(p))
        return
    ...

NON MODIFICA: motore cognitivo, pianificatore, motore azioni, archivi.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

VERSION = "0.1.0"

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
