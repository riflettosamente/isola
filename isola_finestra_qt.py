"""
isola_finestra_qt.py — la finestra di Isola in Qt (PySide6)
version: 0.1.0

Migrazione della UI: stessi pannelli, stessi servizi, stesso Controllore
(isola_controllore.py). Nessun nuovo motore, nessuna architettura nuova:
si leggono gli stessi metodi del Controllore e gli stessi archivi.

PANNELLI (stessi della versione CustomTkinter)
  SEZ-00 header      SEZ-01 stato      SEZ-02 modalita'
  SEZ-03 pensieri    SEZ-04 provenienza SEZ-05/06 casa (EMI cliccabile)
  SEZ-07 azioni      SEZ-11 chat        SEZ-08/09/10 intuizioni/desideri/memoria
  SEZ-12 status bar

THREAD E CALLBACK
  Il Controllore chiama i callback da thread propri: in Qt si toccano
  i widget SOLO dal thread GUI, quindi i callback emettono Signal
  (connessione automatica cross-thread) e lo slot aggiorna il widget.

EMOJI
  Testo normale in QTextEdit: PySide6 disegna con DirectWrite, quindi
  Segoe UI Emoji appare a colori e il testo resta selezionabile.

AVVIO (la versione CustomTkinter resta disponibile e invariata)
    python isola_finestra_qt.py [base_dir]
"""

from __future__ import annotations

import importlib.machinery
import importlib.util
import sys
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QTextCursor
from PySide6.QtWidgets import (
    QApplication, QFrame, QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QScrollArea, QTabWidget, QTextEdit, QVBoxLayout, QWidget,
)

import isola_ui as _ui
from isola_cognitive_engine import HOUSE_ROOMS, HOUSE_ROOM_NAMES

# --- costanti di presentazione: prese dalla UI esistente, mai duplicate
def _c(nome: str, predefinito: Any) -> Any:
    return getattr(_ui, nome, predefinito)


TICK_MS = _c("TICK_MS", 500)
TICK_PANNELLI = _c("TICK_PANNELLI", 6)
ANIM_VEL_MS = _c("ANIMAZIONE_VEL_MS", 16)
ANIM_PASSO = _c("ANIMAZIONE_PASSO", 4)
MAX_SCHEDE_INTUIZIONI = _c("MAX_SCHEDE_INTUIZIONI", 12)
NOTTE = _c("NOTTE", "#08171a")
TESTO = _c("TESTO", "#efe6d4")
OFF = _c("OFF", "#7f8c8d")
MUTED = _c("MUTED", "#8d9a97")
ACCENTO = _c("ACCENTO", "#b08a55")
ACCENTO_BG = _c("ACCENTO_BG", "#2a2118")
TRACCIA = _c("TRACCIA", "#26383d")
FUMETTO_ISOLA = _c("FUMETTO_ISOLA", "#12262b")
FUMETTO_TU = _c("FUMETTO_TU", "#1a2f33")
GEOMETRIA = _c("GEOMETRIA", "1280x820")

# stessi gruppi della versione CTk: DISPONIBILI / A RIPOSO / ARCHIVIATE
STATI_INTUIZIONE = _c("STATI_INTUIZIONE",
                      ("AVAILABLE", "RESTING", "ARCHIVED"))
STILE_STATO_INTUIZIONE = _c("STILE_STATO_INTUIZIONE", {
    "AVAILABLE": (ACCENTO, "DISPONIBILI"),
    "RESTING": (ACCENTO, "A RIPOSO"),
    "ARCHIVED": (OFF, "ARCHIVIATE"),
})

# =====================================================================
# SCRITTURA DELLA POSIZIONE — specchio delle regole di isola_ui
# (FASE 2/3): nessun default, nessuna sovrascrittura, matrice allineata.
# Funzione PURA sulle stringhe: testabile senza finestra.
# =====================================================================
def componi_stato(letto: str, chi: str, stanza_nuova: str) -> str:
    """Nuovo contenuto di isola_stato_corporeo.txt.

    Regole (uguali a isola_ui._aggiorna_stato_corporeo):
      - la posizione di chi NON ha cliccato viene presa DAL FILE;
      - una frase si scrive solo se esiste nel file o e' quella cliccata;
      - la frase di stato (la terza) viene conservata;
      - nessuna stanza predefinita: un valore mancante resta fuori.
    """
    import re

    m_isola = re.search(r"Isola si trova in ([^.]+)\.", letto or "")
    m_emi = re.search(r"Emi si trova in ([^.]+)\.", letto or "")
    m_stato = re.search(r"(Non sta compiendo[^.]*\.)", letto or "")
    if chi == "emi":
        etichetta_emi = (stanza_nuova or "").strip()
        etichetta_isola = m_isola.group(1).strip() if m_isola else ""
    else:
        etichetta_isola = (stanza_nuova or "").strip()
        etichetta_emi = m_emi.group(1).strip() if m_emi else ""

    parti = []
    if etichetta_isola:
        parti.append(f"Isola si trova in {etichetta_isola}.")
    if etichetta_emi:
        parti.append(f"Emi si trova in {etichetta_emi}.")
    if m_stato:
        parti.append(m_stato.group(1).strip())
    return " ".join(parti)


def scrivi_posizione(uploads_dir, chi: str, stanza_nuova: str) -> str:
    """Scrive il file di posizione e allinea la matrice. Ritorna il testo."""
    import json
    import re

    percorso = Path(uploads_dir) / "isola_stato_corporeo.txt"
    try:
        letto = percorso.read_text(encoding="utf-8", errors="replace") \
            if percorso.exists() else ""
    except OSError:
        letto = ""
    nuovo = componi_stato(letto, chi, stanza_nuova)
    if not nuovo:
        return letto                      # niente da dire: non si inventa
    try:
        percorso.write_text(nuovo, encoding="utf-8")
    except OSError:
        return letto

    # matrice: solo i campi verificati, mai un valore della UI
    try:
        mp = Path(uploads_dir) / "isola_azione_stato.json"
        dati = {}
        if mp.exists():
            dati = json.loads(mp.read_text(encoding="utf-8", errors="replace"))
        if not isinstance(dati, dict):
            dati = {}
        id_per_label = {v: k for k, v in HOUSE_ROOM_NAMES.items()}
        cambiato = False
        for trovato, campo in (
                (re.search(r"Isola si trova in ([^.]+)\.", nuovo), "room"),
                (re.search(r"Emi si trova in ([^.]+)\.", nuovo), "emi_room")):
            valore = trovato.group(1).strip() if trovato else ""
            id_stanza = id_per_label.get(valore)
            if id_stanza:
                if dati.get(campo) != id_stanza:
                    dati[campo] = id_stanza
                    cambiato = True
            elif campo in dati:
                del dati[campo]            # posizione non verificata
                cambiato = True
        if cambiato:
            mp.write_text(json.dumps(dati, ensure_ascii=False),
                          encoding="utf-8")
    except Exception:  # noqa: BLE001 — la matrice non blocca la UI
        pass
    return nuovo


# =====================================================================
# FINESTRA QT
# =====================================================================
class FinestraQt(QMainWindow):
    """Stessi pannelli della versione CustomTkinter, sopra lo stesso
    Controllore. I callback emettono Signal: i widget vengono toccati
    SOLO dal thread GUI."""

    segnale_pensiero = Signal(str, str, str)      # colore, emozione, testo
    segnale_chat = Signal(str)                    # battuta di Isola
    segnale_stato = Signal(str)                   # riga di servizio

    def __init__(self, controllore: Any) -> None:
        super().__init__()
        self.ctrl = controllore
        self._coda_pensieri: list = []
        self._provenienza_mostrata: Any = None
        self._tick_n = 0

        self.setWindowTitle("Isola // Motore Cognitivo (Qt)")
        self.resize(*[int(x) for x in GEOMETRIA.split("x")])
        self.setStyleSheet(
            f"QMainWindow, QWidget {{ background-color: {NOTTE}; "
            f"color: {TESTO}; }}"
            "QLabel { background: transparent; }"
        )

        # callback: dal thread del Controllore al thread GUI
        self.segnale_pensiero.connect(self._su_pensiero)
        self.segnale_chat.connect(self._su_chat)
        self.segnale_stato.connect(self._su_stato)
        controllore._mostra_pensiero = self._cb_pensiero
        controllore._mostra_risposta = self._cb_chat
        controllore._mostra_stato = self._cb_stato

        self._anim_timer = QTimer(self)
        self._anim_timer.setInterval(ANIM_VEL_MS)
        self._anim_timer.timeout.connect(self._passo_animazione)
        self._animazione: list = []
        self._anim_pos = 0

        self._costruisci()

        self._timer = QTimer(self)
        self._timer.setInterval(TICK_MS)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

    # ------------------------------------------------------------------
    # callback (chiamati dai thread del Controllore) -> Signal
    # ------------------------------------------------------------------
    def _cb_pensiero(self, emozione: str, colore: str, testo: str,
                     categoria: str = "", provenienza: Any = None) -> None:
        self._provenienza_mostrata = provenienza
        self.segnale_pensiero.emit(str(colore or MUTED),
                                   str(emozione or ""),
                                   str(testo or ""))

    def _cb_chat(self, testo: str) -> None:
        self.segnale_chat.emit(str(testo or ""))

    def _cb_stato(self, testo: str) -> None:
        self.segnale_stato.emit(str(testo or ""))

    def _su_pensiero(self, colore: str, emozione: str, testo: str) -> None:
        # SOLO IL PENSIERO PRESENTE: quello vecchio sparisce (come in
        # isola_ui): la finestra non ha cronologia.
        self.area_pensieri.clear()
        self.area_pensieri.setTextColor(QColor(colore))
        if emozione:
            self.area_pensieri.setTextColor(QColor(MUTED))
            self.area_pensieri.insertPlainText(f"{emozione} · ")
            self.area_pensieri.setTextColor(QColor(colore))
        self._animazione = list(testo)
        self._anim_pos = 0
        self._anim_timer.start(ANIM_VEL_MS)

    def _su_chat(self, testo: str) -> None:
        self.area_chat.append(testo)
        self.area_chat.moveCursor(QTextCursor.End)

    def _su_stato(self, testo: str) -> None:
        self.etichetta_stato.setText(str(testo))

    # ------------------------------------------------------------------
    # costruzione
    # ------------------------------------------------------------------
    def _costruisci(self) -> None:
        centrale = QWidget()
        self.setCentralWidget(centrale)
        root = QVBoxLayout(centrale)
        root.setContentsMargins(10, 8, 10, 8)
        root.setSpacing(8)

        # --- SEZ-00 header ---
        testa = QHBoxLayout()
        self.etichetta_titolo = QLabel("Isola")
        self.etichetta_titolo.setFont(QFont("Segoe UI", 16,
                                            QFont.Weight.Bold))
        testa.addWidget(self.etichetta_titolo)
        testa.addStretch()
        self.etichetta_versione = QLabel("registro · Qt")
        self.etichetta_versione.setStyleSheet(f"color: {OFF};")
        testa.addWidget(self.etichetta_versione)
        root.addLayout(testa)

        corpo = QHBoxLayout()
        corpo.setSpacing(8)
        root.addLayout(corpo, 1)

        # --- colonna SINISTRA: stato, pensieri, provenienza, casa, azioni
        sinistra = QVBoxLayout()
        sinistra.setSpacing(6)
        corpo.addLayout(sinistra, 2)

        self.etichetta_stato = QLabel("—")
        self.etichetta_stato.setStyleSheet(f"color: {MUTED};")
        sinistra.addWidget(self._sezione("SEZ-01 · STATO", self.etichetta_stato))

        self.area_pensieri = QTextEdit()
        self.area_pensieri.setReadOnly(True)
        self.area_pensieri.setStyleSheet(
            f"QTextEdit {{ background: {FUMETTO_ISOLA}; "
            f"border: 1px solid {TRACCIA}; border-radius: 8px; "
            f"padding: 8px; color: {TESTO}; }}")
        sinistra.addWidget(self._sezione("SEZ-03 · PENSIERI DI ISOLA",
                                         self.area_pensieri, espandi=True))

        self.etichetta_provenienza = QLabel("provenienza: —")
        self.etichetta_provenienza.setWordWrap(True)
        sinistra.addWidget(
            self._sezione("SEZ-04 · PROVENIENZA", self.etichetta_provenienza))

        # SEZ-05/06 casa: due righe di pillole, EMI cliccabile
        self._righe_casa = QVBoxLayout()
        self._pillole: dict[str, dict] = {"isola": {}, "emi": {}}
        casa = QWidget()
        casa.setLayout(self._righe_casa)
        sinistra.addWidget(self._sezione("SEZ-05/06 · POSIZIONE", casa))

        self.etichetta_azione = QLabel("Nessuna azione fisica in corso.")
        self.etichetta_azione.setWordWrap(True)
        sinistra.addWidget(
            self._sezione("SEZ-07 · AZIONE", self.etichetta_azione))

        # --- colonna CENTRALE: chat (SEZ-11)
        centro = QVBoxLayout()
        centro.setSpacing(6)
        corpo.addLayout(centro, 3)

        self.area_chat = QTextEdit()
        self.area_chat.setReadOnly(True)
        self.area_chat.setStyleSheet(
            f"QTextEdit {{ background: {FUMETTO_ISOLA}; "
            f"border: 1px solid {TRACCIA}; border-radius: 8px; "
            f"padding: 10px; color: {TESTO}; }}")
        centro.addWidget(self._sezione("SEZ-11 · CHAT CON ISOLA",
                                       self.area_chat, espandi=True))

        riga_invio = QHBoxLayout()
        self.campo = QLineEdit()
        self.campo.setPlaceholderText("Scrivi a Isola…")
        self.campo.setStyleSheet(
            f"QLineEdit {{ background: {FUMETTO_TU}; "
            f"border: 1px solid {TRACCIA}; border-radius: 8px; "
            f"padding: 8px; color: {TESTO}; }}")
        self.campo.returnPressed.connect(self._invia)
        btn = QPushButton("Invia")
        btn.clicked.connect(self._invia)
        riga_invio.addWidget(self.campo, 1)
        riga_invio.addWidget(btn)
        centro.addLayout(riga_invio)

        # --- colonna DESTRA: intuizioni / desideri / memoria (tab)
        self.tab = QTabWidget()
        self.tab.setStyleSheet(
            f"QTabWidget::pane {{ border: 1px solid {TRACCIA}; }}")
        self.lista_intuizioni = QScrollArea()
        self.lista_intuizioni.setWidgetResizable(True)
        self.lista_intuizioni.setWidget(self._contenitore())
        self.lista_desideri = QScrollArea()
        self.lista_desideri.setWidgetResizable(True)
        self.lista_desideri.setWidget(self._contenitore())
        self.lista_memoria = QTextEdit()
        self.lista_memoria.setReadOnly(True)
        self.tab.addTab(self.lista_intuizioni, "INTUIZIONI")
        self.tab.addTab(self.lista_desideri, "DESIDERI")
        self.tab.addTab(self.lista_memoria, "MEMORIA")
        corpo.addWidget(self.tab, 2)

        # --- SEZ-12 status
        self.barra = QLabel("pronto")
        self.barra.setStyleSheet(f"color: {OFF};")
        root.addWidget(self.barra)

        self._costruisci_pillole()
        self._aggiorna_pannelli(forza=True)

    def _sezione(self, titolo: str, contenuto: QWidget,
                 espandi: bool = False) -> QFrame:
        """Box con titolo in piccolo maiuscolo, come le SEZ-* della CTk."""
        box = QFrame()
        box.setStyleSheet(
            f"QFrame {{ background: #0b1e22; border: 1px solid {TRACCIA}; "
            "border-radius: 8px; }")
        lay = QVBoxLayout(box)
        lay.setContentsMargins(8, 6, 8, 8)
        lay.setSpacing(4)
        et = QLabel(titolo)
        et.setFont(QFont("Consolas", 8))
        et.setStyleSheet(f"color: {ACCENTO}; letter-spacing: 1px;")
        lay.addWidget(et)
        lay.addWidget(contenuto, 1 if espandi else 0)
        return box

    def _contenitore(self) -> QWidget:
        w = QWidget()
        lay = QVBoxLayout(w)
        lay.setContentsMargins(4, 4, 4, 4)
        lay.setSpacing(4)
        lay.addStretch()
        w._lay = lay
        return w

    def _costruisci_pillole(self) -> None:
        """Le 8 stanze per riga: ISOLA (sola lettura) e EMI (cliccabile)."""
        for chi, etichetta in (("isola", "Isola"), ("emi", "Emi")):
            riga = QHBoxLayout()
            riga.setSpacing(4)
            et = QLabel(etichetta)
            et.setFixedWidth(38)
            et.setStyleSheet(f"color: {MUTED};")
            riga.addWidget(et)
            for room_id, room_label, _kw in HOUSE_ROOMS:
                b = QPushButton(room_label)
                b.setCheckable(True)
                b.setCursor(Qt.CursorShape.PointingHandCursor)
                b.setStyleSheet(self._stile_pillola(False))
                if chi == "emi":
                    b.clicked.connect(
                        lambda _checked=False, r=room_id:
                            self._set_stanza("emi", r))
                else:
                    b.setEnabled(False)   # Isola si muove col motore azioni
                self._pillole[chi][room_id] = b
                riga.addWidget(b)
            riga.addStretch()
            self._righe_casa.addLayout(riga)

    @staticmethod
    def _stile_pillola(attivo: bool) -> str:
        if attivo:
            return (f"QPushButton {{ background: {ACCENTO_BG}; "
                    f"color: {ACCENTO}; border: 1px solid {ACCENTO}; "
                    "border-radius: 12px; padding: 3px 8px; }}")
        return (f"QPushButton {{ background: transparent; color: {OFF}; "
                f"border: 1px solid {TRACCIA}; border-radius: 12px; "
                "padding: 3px 8px; }"
                f"QPushButton:hover {{ border-color: {ACCENTO}; }}")

    # ------------------------------------------------------------------
    # posizione (regole identiche a isola_ui: nessun default)
    # ------------------------------------------------------------------
    def _set_stanza(self, chi: str, room_id: str) -> None:
        """Click su EMI: dichiara la posizione, con le regole FASE 2/3."""
        try:
            uploads = Path(self.ctrl.cognizione.uploads_dir)
            scrivi_posizione(uploads, chi, room_id)
        except Exception:  # noqa: BLE001
            return
        self._aggiorna_pannelli(forza=True)

    # ------------------------------------------------------------------
    # invio della chat (stesso percorso della versione CTk)
    # ------------------------------------------------------------------
    def _invia(self) -> None:
        testo = self.campo.text().strip()
        if not testo:
            return
        self.campo.clear()
        self.area_chat.append(f"Tu: {testo}")
        self.ctrl.invia_in_thread(testo)

    # ------------------------------------------------------------------
    # animazione a caratteri (stesso ritmo: ANIM_VEL_MS x ANIM_PASSO)
    # ------------------------------------------------------------------
    def _passo_animazione(self) -> None:
        if not self._animazione:
            self._anim_timer.stop()
            return
        fine = min(len(self._animazione), self._anim_pos + ANIM_PASSO)
        pezzo = "".join(self._animazione[self._anim_pos:fine])
        self._anim_pos = fine
        cur = self.area_pensieri.textCursor()
        cur.movePosition(QTextCursor.MoveOperation.End)
        cur.insertText(pezzo)
        self.area_pensieri.setTextCursor(cur)
        if self._anim_pos >= len(self._animazione):
            self._anim_timer.stop()

    # ------------------------------------------------------------------
    # tick: stesso ritmo della versione precedente
    # ------------------------------------------------------------------
    def _tick(self) -> None:
        try:
            self.ctrl.tick()
            for pacco in self.ctrl.svuota_pensieri():
                try:
                    emozione, colore, testo, categoria, provenienza = pacco
                except (TypeError, ValueError):
                    continue
                self._cb_pensiero(emozione, colore, testo, categoria,
                                  provenienza)
        except Exception:  # noqa: BLE001 — il ciclo della finestra vive
            pass
        self._tick_n += 1
        if self._tick_n % TICK_PANNELLI == 0:
            self._aggiorna_pannelli()

    # ------------------------------------------------------------------
    # pannelli: stessi dati della versione CTk
    # ------------------------------------------------------------------
    def _aggiorna_pannelli(self, forza: bool = False) -> None:
        try:
            self._aggiorna_stato()
            self._aggiorna_provenienza()
            self._aggiorna_azione()
            self._aggiorna_casa()
            self._aggiorna_intuizioni()
            self._aggiorna_desideri()
            self._aggiorna_memoria()
        except Exception:  # noqa: BLE001
            pass

    def _aggiorna_stato(self) -> None:
        try:
            s = self.ctrl.stato()
        except Exception:  # noqa: BLE001
            return
        parti = []
        if s.get("chat_attiva"):
            parti.append("chat attiva")
        if s.get("pensiero_in_corso"):
            parti.append("pensiero in corso")
        parti.append(f"in coda {s.get('in_coda', 0)}")
        if s.get("proiezione_attiva"):
            parti.append("proiezione attiva")
        self.etichetta_stato.setText("  ·  ".join(parti) or "—")

    def _aggiorna_provenienza(self) -> None:
        prov = self._provenienza_mostrata
        if not isinstance(prov, dict):
            self.etichetta_provenienza.setText("provenienza: —")
            return
        attivi = [k for k, v in prov.items() if str(v) == "on"]
        self.etichetta_provenienza.setText(
            "provenienza: " + (" · ".join(attivi) if attivi else "nessuna"))

    def _aggiorna_azione(self) -> None:
        azioni = getattr(self.ctrl, "azioni", None)
        if azioni is None:
            self.etichetta_azione.setText("· modulo assente")
            return
        try:
            vista = azioni.current_view()
        except Exception:  # noqa: BLE001
            self.etichetta_azione.setText("· errore")
            return
        stato = str(vista.get("status") or "NESSUNA_AZIONE")
        display = str(vista.get("display")
                      or "Nessuna azione fisica in corso.")
        corrente = vista.get("progress_current") or 0
        totale = vista.get("progress_total") or 0
        if totale:
            display = f"[{corrente}/{totale}]  {display}"
        self.etichetta_azione.setText(f"· {stato}   {display}")

    def _aggiorna_casa(self) -> None:
        try:
            from isola_posizioni import leggi_presenza
            p = leggi_presenza(self.ctrl.cognizione.uploads_dir)
        except Exception:  # noqa: BLE001
            return
        # nessuna posizione ignota evidenziata (regola FASE 7)
        id_per_label = {str(v).lower(): k for k, v in HOUSE_ROOM_NAMES.items()}
        for chi, valore in (("isola", p.isola), ("emi", p.emi)):
            id_stanza = id_per_label.get(str(valore or "").strip().lower())
            for room_id, b in self._pillole.get(chi, {}).items():
                attivo = id_stanza is not None and room_id == id_stanza
                b.setChecked(attivo)
                b.setStyleSheet(self._stile_pillola(attivo))

    def _aggiorna_intuizioni(self) -> None:
        try:
            records = self.ctrl.intuizioni()
        except Exception:  # noqa: BLE001
            return
        lay = self.lista_intuizioni.widget()._lay
        while lay.count():
            item = lay.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()
        gruppi: dict[str, list] = {s: [] for s in STATI_INTUIZIONE}
        for r in reversed(records):
            stato = str(r.get("status") or "AVAILABLE")
            gruppi.setdefault(stato, []).append(r)
        for stato, voci in gruppi.items():
            if not voci:
                continue
            colore, titolo = STILE_STATO_INTUIZIONE.get(stato, (MUTED, stato))
            testo_titolo = f"{titolo}  ·  {len(voci)}"
            if stato == "ARCHIVED":
                testo_titolo += "  ▾"
            et = QLabel(testo_titolo)
            et.setStyleSheet(f"color: {colore}; font-weight: bold;")
            lay.addWidget(et)
            for r in voci[:MAX_SCHEDE_INTUIZIONI]:
                # FASE 5: nessun taglio a260, la frase resta completa
                testo = " ".join(str(r.get("intuition_desire") or "").split())
                scheda = QLabel(testo or "(senza testo)")
                scheda.setWordWrap(True)
                scheda.setStyleSheet(
                    f"background: {TESTO}; color: #0b1e22; "
                    "border-radius: 6px; padding: 6px;")
                lay.addWidget(scheda)
        lay.addStretch()

    def _aggiorna_desideri(self) -> None:
        try:
            records = self.ctrl.desideri()
        except Exception:  # noqa: BLE001
            return
        lay = self.lista_desideri.widget()._lay
        while lay.count():
            item = lay.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()
        if not records:
            lay.addWidget(QLabel("(nessun desiderio aperto)"))
        for r in records[:12]:
            tid = str(r.get("id") or "")
            fonte = " ".join(str(r.get("intuition_desire") or "").split())
            try:
                sintesi = self.ctrl.sintesi_di(tid) if tid else ""
            except Exception:  # noqa: BLE001
                sintesi = ""
            if not sintesi and fonte:
                try:
                    self.ctrl.chiedi_sintesi([(tid, fonte)])
                except Exception:  # noqa: BLE001
                    pass
            scheda = QLabel(sintesi or fonte or "(senza testo)")
            scheda.setWordWrap(True)
            scheda.setStyleSheet(
                f"background: {TESTO}; color: #0b1e22; "
                "border-radius: 6px; padding: 6px;")
            lay.addWidget(scheda)
        lay.addStretch()

    def _aggiorna_memoria(self) -> None:
        try:
            stats = self.ctrl.statistiche_memoria()
        except Exception:  # noqa: BLE001
            return
        righe = [f"{k}: {v}" for k, v in stats.items()]
        self.lista_memoria.setPlainText(
            "\n".join(righe) if righe else "(nessun dato)")

    # ------------------------------------------------------------------
    def chiudi(self) -> None:
        try:
            self.ctrl.chiudi()
        except Exception:  # noqa: BLE001
            pass


# =====================================================================
# AVVIO — la versione CustomTkinter resta il riferimento
# =====================================================================
def carica_shell(base_dir: Optional[str] = None):
    """Costruisce i pezzi con la STESSA shell di CustomTkinter."""
    percorso = Path(__file__).resolve().parent / "isola_customtkinter.pyw"
    loader = importlib.machinery.SourceFileLoader("isola_customtkinter",
                                                  str(percorso))
    spec = importlib.util.spec_from_loader("isola_customtkinter", loader)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["isola_customtkinter"] = modulo
    loader.exec_module(modulo)
    return modulo.costruisci(base_dir=base_dir)


def main(argv: Optional[list] = None) -> int:
    argv = list(argv if argv is not None else sys.argv)
    app = QApplication(argv)
    app.setApplicationName("Isola")
    pezzi = carica_shell(argv[1] if len(argv) > 1 else None)
    controllore = pezzi["controllore"]
    finestra = FinestraQt(controllore)
    finestra.show()
    try:
        controllore.avvia()
    except Exception:  # noqa: BLE001
        pass
    ciclo = pezzi.get("ciclo_ponte")
    if ciclo is not None:
        try:
            ciclo.avvia()
        except Exception:  # noqa: BLE001
            pass
    codice = app.exec()
    try:
        if ciclo is not None:
            ciclo.chiudi()
        controllore.chiudi()
    except Exception:  # noqa: BLE001
        pass
    return int(codice)


if __name__ == "__main__":
    raise SystemExit(main())
