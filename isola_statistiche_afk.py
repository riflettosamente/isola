"""Statistiche AFK cumulative, senza cronologia delle singole attività.
version: 0.3.1

0.3.1 — DIAGNOSTICA DEI DATI AFK NON VALIDI
  I contatori malformati restano al valore predefinito ma vengono segnalati;
  un file assente resta una condizione normale di prima esecuzione.
"""
from __future__ import annotations

import json
import logging
import os
import threading
from pathlib import Path
from typing import Any

LOGGER = logging.getLogger("isola.statistiche_afk")

CATEGORIE = (
    "attivita_generica", "riposo", "mantenimento_attivita_condivisa",
    "creazione_suggestione", "annotazione_sensazione",
    "osservazione_immagine_gdp", "creazione_racconto",
    "consultazione_gdp", "ricerca_web", "memoryvision",
    "nessuna_iniziativa",
)
STANZE = (
    "soggiorno", "cucina", "bagno", "camera", "studio",
    "biblioteca", "giardino", "ingresso",
)


class StatisticheAFK:
    """Un solo oggetto JSON su una sola riga, aggiornato atomicamente."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self._lock = threading.RLock()
        self._dati = self._carica()

    @staticmethod
    def _vuoto() -> dict[str, Any]:
        return {
            "versione": 1,
            "tempo_afk_totale_secondi": 0,
            "memoryvision_osservazioni_pixel": 0,
            "memoryvision_note_testuali_consultate": 0,
            "azioni": {chiave: 0 for chiave in CATEGORIE},
            "stanze_visitate": {chiave: 0 for chiave in STANZE},
            "attivita_generica_per_stanza": {chiave: 0 for chiave in STANZE},
        }

    def _carica(self) -> dict[str, Any]:
        dati = self._vuoto()
        try:
            righe = self.path.read_text(encoding="utf-8").splitlines()
            if righe:
                esistente = json.loads(righe[0])
                if isinstance(esistente, dict):
                    dati["tempo_afk_totale_secondi"] = max(
                        0, int(esistente.get("tempo_afk_totale_secondi", 0))
                    )
                    for chiave in (
                        "memoryvision_osservazioni_pixel",
                        "memoryvision_note_testuali_consultate",
                    ):
                        try:
                            dati[chiave] = max(0, int(esistente.get(chiave, 0)))
                        except (TypeError, ValueError) as errore:
                            LOGGER.warning(
                                "Contatore AFK %s non valido; uso 0: %s",
                                chiave, errore,
                            )
                    for gruppo in (
                        "azioni", "stanze_visitate",
                        "attivita_generica_per_stanza",
                    ):
                        valori = esistente.get(gruppo)
                        if isinstance(valori, dict):
                            for chiave in dati[gruppo]:
                                try:
                                    dati[gruppo][chiave] = max(
                                        0, int(valori.get(chiave, 0))
                                    )
                                except (TypeError, ValueError) as errore:
                                    LOGGER.warning(
                                        "Valore statistiche AFK %s.%s non valido; uso 0: %s",
                                        gruppo, chiave, errore,
                                    )
        except FileNotFoundError:
            # Il file viene creato al primo aggiornamento delle statistiche.
            pass
        except (OSError, ValueError, TypeError) as errore:
            LOGGER.warning(
                "Statistiche AFK non leggibili da %s; uso i valori iniziali: %s",
                self.path, errore,
            )
        return dati

    def _salva(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporaneo = self.path.with_name(self.path.name + ".tmp")
        testo = json.dumps(self._dati, ensure_ascii=False, separators=(",", ":"))
        with temporaneo.open("w", encoding="utf-8", newline="\n") as file:
            file.write(testo + "\n")
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporaneo, self.path)

    def aggiungi_tempo(self, secondi: int) -> None:
        valore = max(0, int(secondi))
        if not valore:
            return
        with self._lock:
            self._dati["tempo_afk_totale_secondi"] += valore
            self._salva()

    def incrementa_azione(self, categoria: str) -> None:
        chiave = str(categoria or "").strip().lower()
        if chiave not in CATEGORIE:
            return
        with self._lock:
            self._dati["azioni"][chiave] += 1
            self._salva()

    def incrementa_attivita_generica(self, stanza: str = "") -> None:
        """Conta un'attività generica e, se nota, la stanza finale in un'unica scrittura."""
        chiave = str(stanza or "").strip().lower()
        with self._lock:
            self._dati["azioni"]["attivita_generica"] += 1
            if chiave in STANZE:
                self._dati["attivita_generica_per_stanza"][chiave] += 1
            self._salva()

    def incrementa_memoryvision_dettagli(
        self, osservazioni_pixel: int = 0, note_testuali_consultate: int = 0
    ) -> None:
        """Accumula separatamente le nuove analisi pixel e le note consultate."""
        pixel = max(0, int(osservazioni_pixel))
        note = max(0, int(note_testuali_consultate))
        if not pixel and not note:
            return
        with self._lock:
            self._dati["memoryvision_osservazioni_pixel"] += pixel
            self._dati["memoryvision_note_testuali_consultate"] += note
            self._salva()

    def incrementa_stanza(self, stanza: str) -> None:
        chiave = str(stanza or "").strip().lower()
        if chiave not in STANZE:
            return
        with self._lock:
            self._dati["stanze_visitate"][chiave] += 1
            self._salva()
