"""Coordinamento leggero delle sessioni di Ricerca Web di Isola.
version: 0.1.25

0.1.25 — INDICE WEB ORDINATO PER TIMESTAMP
  Ricostruisce lo stato delle ricerche nell'ordine cronologico degli eventi,
  senza dipendere dall'ordine fisico delle righe JSONL.

0.1.24 — INTERRUZIONI DISTINTE DALLE CONCLUSIONI
  Registra le chiusure imposte dal runtime come RICERCA_INTERROTTA;
  riconosce in lettura i tre motivi legacy di chiusura tecnica.


0.1.23 — TITOLO BREVE PERSISTENTE DELLA RICERCA
  Separa il titolo sintetico dalla motivazione originale e lo conserva
  attraverso le sessioni collegate, senza migrare gli eventi storici.

0.1.22 — CONSERVAZIONE DELLE CONCLUSIONI E INDICE COERENTE
  Mantiene una conclusione valida anche in presenza di eventi successivi
  nella stessa sessione e corregge i contatori e l'ordine dell'indice.

0.1.21 — ELENCO FEDELE DELLE RICERCHE CONCLUSE
  Aggiunge un elenco completo read-only delle ricerche con almeno una
  conclusione persistita, conserva le conclusioni attraverso le riprese
  e ricostruisce gli eventi in ordine cronologico.

0.1.20 — IMPORT DEL NORMALIZZATORE URL COMPLETO
  Importa urlunsplit, già usato nella normalizzazione degli URL dei preferiti,
  evitando NameError durante il controllo di appartenenza all'archivio.

0.1.19 — ARCHIVIO SITI WEB PREFERITI
  Aggiunge un archivio JSON indipendente, con URL HTTP/HTTPS validati,
  deduplicazione, CRUD sincronizzato e scrittura atomica.

0.1.18 — CONSULTAZIONE STORICA IN SOLA LETTURA\n  Aggiunti ricerca semantica compatta e recupero del dossier completo per ID,\n  senza creare sessioni né modificare lo stato operativo.\n\n0.1.17 — CANCELLAZIONE RICERCHE SENZA PERDERE LA MEMORIA 403
  Gli eventi di accesso negato diventano indipendenti dalla ricerca che li ha
  rilevati e restano nella memoria dei domini anche quando la ricerca è eliminata.

0.1.16 — MEMORIA PERSISTENTE DEGLI ACCESSI NEGATI
  Registra i 403 per dominio e metodo nell'archivio eventi e impedisce di
  ripetere la stessa consultazione diretta nelle ricerche successive.

0.1.15 — OBIETTIVO INIZIALE IMMUTABILE E RIEPILOGHI COMPATTI
  Conserva l'intento originario, separa gli esiti delle riprese e limita i
  payload restituiti; consente la rilettura integrale di una singola pagina.

0.1.14 — INVALIDAZIONE STORICO SU CAMBIO SESSIONE IN MEMORIA
  La firma della cache include l'identità e lo stato della sessione attiva,
  così un reset in memoria non restituisce lo stato IN_CORSO obsoleto.

0.1.13 — RECUPERO DELLE RICERCHE INTERROTTE E STORICO AGGIORNATO
  Le sessioni non più attive vengono classificate come INTERROTTE; lo storico
  segue l'ultimo aggiornamento e l'indice conserva la motivazione della ricerca.

0.1.12 — IL LIMITE WEB NON BLOCCA NUOVE RICERCHE
  Se tutte le ricerche presenti sono ancora in lavorazione, consente comunque
  di avviarne un'altra. Il tetto di dieci resta un obiettivo: la potatura
  riprende alla successiva creazione quando esiste una ricerca conclusa
  eliminabile in sicurezza.

0.1.8 — RICOSTRUZIONE IN SOLA LETTURA DELLO STORICO
  Le sessioni vengono ricomposte dagli eventi JSONL senza ripristinare
  una sessione operativa né modificare i record persistiti.


0.1.7 — MOTIVO E VALUTAZIONE ESPLICITA DELLE PAGINE
  Ogni pagina conserva il motivo espresso da Isola per la visita e una
  valutazione successiva con l'informazione effettivamente ritenuta valida.

0.1.6 — PAGINE VUOTE DISTINTE DALLE PAGINE CONSULTATE
  Una risposta HTTP formalmente riuscita ma priva di testo leggibile e
  immagini individuabili resta NON_CONSULTATA.

0.1.5 — ESITI REALI DELLE PAGINE E RIFERIMENTI IMMAGINE COMPLETI
  Le fonti diventano consultate solo dopo una lettura riuscita; i riferimenti
  immagine vengono estratti prima del limite applicato al testo della pagina.

0.1.4 — CONSISTENZA TRA ARCHIVIO E STATO IN MEMORIA
  Le transizioni persistono l'evento prima di pubblicare il nuovo stato;
  un errore di append non lascia una sessione bloccata o falsamente conclusa.

0.1.3 — CAMPI COMPATIBILI CON LO STORICO JSONL
  I nuovi eventi mantengono anche i campi legacy source_file, query,
  snippets e injected_context; il payload strutturato resta in data.


Il modulo non decide cosa cercare: conserva le intenzioni espresse da Gemma4,
i risultati realmente ottenuti, le pagine lette e le osservazioni dei pixel.
I nuovi record vengono aggiunti a isola_web_searches.jsonl senza riscrivere
né migrare i record storici.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
import threading
import uuid
from urllib.parse import urlsplit, urlunsplit
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class RicercatoreWeb:
    """Stato operativo e archivio append-only di una sessione di ricerca."""

    def __init__(self, archivio: str | Path) -> None:
        self.archivio = Path(archivio)
        self._lock = threading.RLock()
        self._sessione: dict[str, Any] | None = None
        self._firma_storico: tuple[Any, ...] | None = None
        self._cache_storico: list[dict[str, Any]] = []
        self._firma_memoria_fonti: tuple[int, int] | None = None
        self._cache_memoria_fonti: list[dict[str, Any]] = []

    @staticmethod
    def _ora() -> str:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    @staticmethod
    def _testo(valore: Any, limite: int = 12000) -> str:
        return str(valore or "").strip()[:limite]

    def _append(self, evento: str, dati: dict[str, Any]) -> None:
        fonti = dati.get("fonti") if isinstance(dati, dict) else []
        record = {
            "timestamp": self._ora(),
            "source_file": "ricerca_web",
            "query": str(dati.get("query") or "") if isinstance(dati, dict) else "",
            "snippets": [
                str(voce.get("snippet") or "")
                for voce in (fonti if isinstance(fonti, list) else [])
                if isinstance(voce, dict) and voce.get("snippet")
            ],
            "injected_context": "",
            "record_type": "ricerca_web_event",
            "session_id": "" if evento == "FONTE_ACCESSO_NEGATO" else (
                self._sessione["id"] if self._sessione else ""
            ),
            "ricerca_id": "" if evento == "FONTE_ACCESSO_NEGATO" else (
                (self._sessione.get("ricerca_id") or self._sessione["id"])
                if self._sessione else ""
            ),
            "event_type": evento,
            "data": dati,
        }
        self.archivio.parent.mkdir(parents=True, exist_ok=True)
        with self.archivio.open("a", encoding="utf-8", newline="\n") as file:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")
            file.flush()


    @staticmethod
    def _dominio_fonte(url: str) -> str:
        """Normalizza l'host; www e dominio nudo condividono la stessa regola."""
        try:
            host = (urlsplit(str(url or "").strip()).hostname or "").casefold().rstrip(".")
        except ValueError:
            return ""
        return host[4:] if host.startswith("www.") else host

    def memoria_fonti(self, limite: int = 20) -> list[dict[str, Any]]:
        """Legge le limitazioni persistenti per dominio e metodo dall'archivio eventi."""
        try:
            stat_archivio = self.archivio.stat()
            firma = (stat_archivio.st_mtime_ns, stat_archivio.st_size)
        except OSError:
            return []
        with self._lock:
            if firma != self._firma_memoria_fonti:
                ultime: dict[tuple[str, str], dict[str, Any]] = {}
                try:
                    with self.archivio.open("r", encoding="utf-8") as file:
                        for riga in file:
                            try:
                                record = json.loads(riga)
                            except (json.JSONDecodeError, TypeError):
                                continue
                            if not isinstance(record, dict) or record.get("record_type") != "ricerca_web_event":
                                continue
                            if record.get("event_type") != "FONTE_ACCESSO_NEGATO":
                                continue
                            dati = record.get("data")
                            if not isinstance(dati, dict):
                                continue
                            dominio = self._dominio_fonte(dati.get("url", ""))
                            metodo = self._testo(dati.get("metodo"), 80)
                            if not dominio or not metodo:
                                continue
                            ultime[(dominio, metodo)] = {
                                "dominio": dominio,
                                "metodo": metodo,
                                "stato_http": int(dati.get("stato_http") or 403),
                                "motivo": self._testo(dati.get("motivo"), 240),
                                "url_esempio": self._testo(dati.get("url"), 500),
                                "registrato_il": self._testo(record.get("timestamp"), 80),
                                "regola": "EVITA_METODO",
                            }
                except OSError:
                    return []
                self._cache_memoria_fonti = list(ultime.values())
                self._firma_memoria_fonti = firma
            risultato = list(self._cache_memoria_fonti)
        risultato.sort(key=lambda voce: str(voce.get("registrato_il") or ""), reverse=True)
        try:
            massimo = max(1, min(int(limite), 50))
        except (TypeError, ValueError):
            massimo = 20
        return risultato[:massimo]

    def fonte_da_evitare(
        self, url: str, metodo: str = "lettura_http_diretta"
    ) -> dict[str, Any] | None:
        """Restituisce la regola persistente applicabile all'host e al metodo."""
        dominio = self._dominio_fonte(url)
        if not dominio:
            return None
        metodo = self._testo(metodo, 80)
        return next((
            voce for voce in self.memoria_fonti(50)
            if voce.get("dominio") == dominio and voce.get("metodo") == metodo
        ), None)

    def registra_accesso_negato(
        self, url: str, stato_http: int, metodo: str = "lettura_http_diretta",
        motivo: str = "",
    ) -> dict[str, Any] | None:
        """Memorizza un 403 come divieto persistente per quel metodo sul dominio."""
        try:
            codice = int(stato_http)
        except (TypeError, ValueError):
            return None
        dominio = self._dominio_fonte(url)
        metodo = self._testo(metodo, 80)
        if codice != 403 or not dominio or not metodo:
            return None
        dati = {
            "url": self._testo(url, 2000),
            "dominio": dominio,
            "metodo": metodo,
            "stato_http": codice,
            "motivo": self._testo(motivo or "Accesso negato dal server (HTTP 403).", 240),
            "regola": "EVITA_METODO",
        }
        with self._lock:
            self._append("FONTE_ACCESSO_NEGATO", dati)
            self._firma_memoria_fonti = None
        return {
            "dominio": dominio, "metodo": metodo, "stato_http": codice,
            "motivo": dati["motivo"], "url_esempio": dati["url"],
            "regola": "EVITA_METODO",
        }

    def inizia(
        self, motivazione: str, domande: str = "", utilizzo: str = "",
        stanza: str = "Biblioteca", ricerca_id: str = "", titolo: str = "",
    ) -> dict[str, Any]:
        motivazione = self._testo(motivazione, 2000)
        if not motivazione:
            raise ValueError("La motivazione della ricerca non può essere vuota.")
        ricerca_precedente = None
        if ricerca_id:
            ricerca_precedente = next((
                voce for voce in self.storico(100)
                if str(voce.get("ricerca_id") or voce.get("id") or "") == str(ricerca_id)
            ), None)
            if ricerca_precedente is None:
                raise ValueError("La ricerca da riprendere non esiste nell’archivio.")
        domande_correnti = self._testo(domande, 3000)
        utilizzo_corrente = self._testo(utilizzo, 2000)
        if ricerca_precedente:
            if not domande_correnti:
                domande_correnti = self._testo(ricerca_precedente.get("domande"), 3000)
            if not utilizzo_corrente:
                utilizzo_corrente = self._testo(ricerca_precedente.get("utilizzo"), 2000)
        pensieri_precedenti = list((ricerca_precedente or {}).get("pensieri") or [])
        primo_pensiero = pensieri_precedenti[0] if pensieri_precedenti else {}
        motivazione_iniziale = self._testo(
            (ricerca_precedente or {}).get("motivazione_iniziale")
            or primo_pensiero.get("motivazione") or motivazione, 2000
        )
        domande_iniziali = self._testo(
            (ricerca_precedente or {}).get("domande_iniziali")
            if "domande_iniziali" in (ricerca_precedente or {})
            else primo_pensiero.get("domande", domande_correnti), 3000
        )
        utilizzo_iniziale = self._testo(
            (ricerca_precedente or {}).get("utilizzo_iniziale")
            if "utilizzo_iniziale" in (ricerca_precedente or {})
            else primo_pensiero.get("utilizzo", utilizzo_corrente), 2000
        )
        titolo_ricerca = self._testo(
            (ricerca_precedente or {}).get("titolo") if ricerca_precedente else titolo,
            120,
        )
        if not ricerca_precedente and not titolo_ricerca:
            titolo_ricerca = motivazione[:120]
        with self._lock:
            if self._sessione and self._sessione.get("stato") == "IN_CORSO":
                raise RuntimeError("Esiste già una ricerca web in corso.")
            if not ricerca_id:
                self._assicura_spazio_ricerca()
            id_ricerca = str(ricerca_id or uuid.uuid4().hex)
            id_sessione = uuid.uuid4().hex
            numero_sessione = len((ricerca_precedente or {}).get("sessioni") or []) + 1
            self._sessione = {
                "id": id_sessione, "ricerca_id": id_ricerca, "stato": "IN_CORSO",
                "iniziata_il": self._ora(), "conclusa_il": "",
                "titolo": titolo_ricerca,
                "motivazione_iniziale": motivazione_iniziale,
                "domande_iniziali": domande_iniziali,
                "utilizzo_iniziale": utilizzo_iniziale,
                "motivazione": motivazione, "domande": domande_correnti,
                "utilizzo": utilizzo_corrente, "esito_obiettivo": "", "nuova_pista": "",
                "stanza": self._testo(stanza, 80) or "Biblioteca",
                "pensieri": pensieri_precedenti + [{
                    "timestamp": self._ora(), "motivazione": motivazione,
                    "domande": domande_correnti, "utilizzo": utilizzo_corrente,
                    "sessione_id": id_sessione, "sessione_numero": numero_sessione,
                    "inizio_sessione": True,
                }],
                "ricerche": list((ricerca_precedente or {}).get("ricerche") or []),
                "risultati": list((ricerca_precedente or {}).get("risultati") or []),
                "pagine": list((ricerca_precedente or {}).get("pagine") or []),
                "osservazioni": list((ricerca_precedente or {}).get("osservazioni") or []),
                "ultimo_evento": "RICERCA_AVVIATA",
            }
            try:
                self._append("RICERCA_AVVIATA", {
                    "motivazione": motivazione, "domande": domande_correnti,
                    "utilizzo_previsto": utilizzo_corrente,
                    "titolo": titolo_ricerca,
                    "motivazione_iniziale": motivazione_iniziale,
                    "domande_iniziali": domande_iniziali,
                    "utilizzo_iniziale": utilizzo_iniziale,
                    "stanza": self._sessione["stanza"],
                })
            except Exception:
                self._sessione = None
                raise
            return self.riepilogo()

    def aggiorna_pensieri(
        self, motivazione: str = "", domande: str = "", utilizzo: str = ""
    ) -> dict[str, Any]:
        """Registra un nuovo pensiero espresso da Isola durante l'esplorazione."""
        pensiero = {
            "timestamp": self._ora(),
            "motivazione": self._testo(motivazione, 2000),
            "domande": self._testo(domande, 3000),
            "utilizzo": self._testo(utilizzo, 2000),
        }
        if not any(pensiero[k] for k in ("motivazione", "domande", "utilizzo")):
            raise ValueError("Il nuovo pensiero della ricerca è vuoto.")
        with self._lock:
            sessione = self._attiva()
            self._append("PENSIERO_AGGIORNATO", pensiero)
            sessione.setdefault("pensieri", []).append(pensiero)
            if pensiero["motivazione"]:
                sessione["motivazione"] = pensiero["motivazione"]
            if pensiero["domande"]:
                sessione["domande"] = pensiero["domande"]
            if pensiero["utilizzo"]:
                sessione["utilizzo"] = pensiero["utilizzo"]
            sessione["ultimo_evento"] = "PENSIERO_AGGIORNATO"
            return self.snapshot()

    def _storico_sessioni(self, limite: int | None = None) -> list[dict[str, Any]]:
        """Ricostruisce tutte le sessioni persistite senza modificare lo stato operativo."""
        massimo = None
        if limite is not None:
            try:
                massimo = max(1, int(limite))
            except (TypeError, ValueError):
                massimo = 15
        try:
            stat_archivio = self.archivio.stat()
            firma_file = (stat_archivio.st_mtime_ns, stat_archivio.st_size)
        except OSError:
            return []
        with self._lock:
            sessione_attiva = self._sessione or {}
            firma_sessione = (
                str(sessione_attiva.get("id") or ""),
                str(sessione_attiva.get("stato") or ""),
            )
        firma_archivio = (*firma_file, *firma_sessione)
        if firma_archivio == self._firma_storico:
            return self._cache_storico if massimo is None else self._cache_storico[:massimo]
        sessioni: dict[str, dict[str, Any]] = {}
        try:
            with self.archivio.open("r", encoding="utf-8") as file:
                record_archivio = []
                for riga in file:
                    try:
                        record = json.loads(riga)
                    except (json.JSONDecodeError, TypeError):
                        continue
                    if isinstance(record, dict) and record.get("record_type") == "ricerca_web_event":
                        record_archivio.append(record)
                # L'ordine cronologico, non l'ordine fisico delle righe, determina
                # l'ultimo evento di ogni sessione. Il sort è stabile a parità di timestamp.
                for record in sorted(
                    record_archivio,
                    key=lambda voce: str(voce.get("timestamp") or ""),
                ):
                    if not isinstance(record, dict):
                        continue
                    if record.get("record_type") != "ricerca_web_event":
                        continue
                    session_id = self._testo(record.get("session_id"), 128)
                    evento = self._testo(record.get("event_type"), 80)
                    dati = record.get("data")
                    if not session_id or not evento or not isinstance(dati, dict):
                        continue
                    timestamp = self._testo(record.get("timestamp"), 80)
                    sessione = sessioni.get(session_id)
                    if sessione is None:
                        sessione = {
                            "id": session_id,
                            "ricerca_id": self._testo(record.get("ricerca_id"), 128) or session_id,
                            "avviata": False, "stato": "INTERROTTA",
                            "iniziata_il": timestamp, "conclusa_il": "",
                            "motivazione": "", "domande": "", "utilizzo": "",
                            "titolo": "", "motivazione_iniziale": "",
                            "domande_iniziali": "", "utilizzo_iniziale": "",
                            "esito_obiettivo": "",
                            "nuova_pista": "",
                            "ultimo_aggiornamento": timestamp,
                            "stanza": "Biblioteca", "pensieri": [],
                            "ricerche": [], "risultati": [], "pagine": [],
                            "osservazioni": [], "conclusioni": [], "ultimo_evento": "",
                        }
                        sessioni[session_id] = sessione
                    sessione["ultimo_evento"] = evento
                    if timestamp:
                        sessione["ultimo_aggiornamento"] = timestamp
                    if evento == "RICERCA_AVVIATA":
                        sessione["avviata"] = True
                        sessione["iniziata_il"] = timestamp or sessione["iniziata_il"]
                        sessione["stato"] = "INTERROTTA"
                        sessione["motivazione"] = self._testo(dati.get("motivazione"), 2000)
                        sessione["domande"] = self._testo(dati.get("domande"), 3000)
                        sessione["utilizzo"] = self._testo(
                            dati.get("utilizzo") or dati.get("utilizzo_previsto"), 2000
                        )
                        sessione["titolo"] = self._testo(
                            dati.get("titolo") or sessione.get("titolo"), 120
                        )
                        sessione["motivazione_iniziale"] = self._testo(
                            dati.get("motivazione_iniziale") or sessione["motivazione"], 2000
                        )
                        sessione["domande_iniziali"] = self._testo(
                            dati.get("domande_iniziali") if "domande_iniziali" in dati
                            else sessione["domande"], 3000
                        )
                        sessione["utilizzo_iniziale"] = self._testo(
                            dati.get("utilizzo_iniziale") if "utilizzo_iniziale" in dati
                            else sessione["utilizzo"], 2000
                        )
                        sessione["esito_obiettivo"] = ""
                        sessione["nuova_pista"] = ""
                        sessione["stanza"] = self._testo(dati.get("stanza"), 80) or "Biblioteca"
                        sessione["pensieri"].append({
                            "timestamp": timestamp,
                            "motivazione": sessione["motivazione"],
                            "domande": sessione["domande"],
                            "utilizzo": sessione["utilizzo"],
                        })
                    elif evento == "PENSIERO_AGGIORNATO":
                        pensiero = {
                            "timestamp": timestamp,
                            "motivazione": self._testo(dati.get("motivazione"), 2000),
                            "domande": self._testo(dati.get("domande"), 3000),
                            "utilizzo": self._testo(dati.get("utilizzo"), 2000),
                        }
                        sessione["pensieri"].append(pensiero)
                        for campo in ("motivazione", "domande", "utilizzo"):
                            if pensiero[campo]:
                                sessione[campo] = pensiero[campo]
                    elif evento == "RICERCA_ESEGUITA":
                        ricerca = dict(dati)
                        ricerca["timestamp"] = timestamp or ricerca.get("timestamp", "")
                        fonti = ricerca.get("fonti")
                        if not isinstance(fonti, list):
                            fonti = []
                        sessione["ricerche"].append(ricerca)
                        sessione["risultati"].extend(
                            dict(voce) for voce in fonti if isinstance(voce, dict)
                        )
                    elif evento == "PAGINA_LETTA":
                        pagina = dict(dati)
                        pagina.setdefault("timestamp", timestamp)
                        pagina.setdefault("immagini_individuate", [])
                        pagina.setdefault("valutazione", (
                            "IN_ATTESA" if pagina.get("stato") == "CONSULTATA"
                            else "NON_CONSULTABILE"
                        ))
                        sessione["pagine"].append(pagina)
                        if pagina.get("stato") == "CONSULTATA":
                            url_pagina = pagina.get("url")
                            for fonte in sessione["risultati"]:
                                if fonte.get("url") == url_pagina:
                                    fonte["stato"] = "CONSULTATA"
                    elif evento == "PAGINA_VALUTATA":
                        url = self._testo(dati.get("url"), 2000).casefold()
                        pagina = next((
                            voce for voce in reversed(sessione["pagine"])
                            if url and url in {
                                str(voce.get("url") or "").casefold(),
                                str(voce.get("url_richiesto") or "").casefold(),
                            }
                        ), None)
                        if pagina is not None:
                            pagina["informazione_valida"] = self._testo(
                                dati.get("informazione_valida"), 6000
                            )
                            pagina["valutazione"] = self._testo(
                                dati.get("valutazione"), 40
                            ).upper() or "IN_ATTESA"
                            pagina["valutata_il"] = timestamp
                            pagina["riferimento_obiettivo"] = self._testo(
                                dati.get("riferimento_obiettivo"), 80
                            )
                    elif evento == "IMMAGINE_ANALIZZATA":
                        osservazione = dict(dati)
                        osservazione.setdefault("stato", "OSSERVATA")
                        sessione["osservazioni"].append(osservazione)
                        url = self._testo(osservazione.get("url"), 2000)
                        for pagina in reversed(sessione["pagine"]):
                            trovata = False
                            for immagine in pagina.get("immagini_individuate") or []:
                                if isinstance(immagine, dict) and immagine.get("url") == url:
                                    immagine["stato"] = "OSSERVATA"
                                    trovata = True
                                    break
                            if trovata:
                                break
                    elif evento == "RICERCA_CONCLUSA":
                        motivo = self._testo(dati.get("motivo"), 1000)
                        motivo_tecnico = motivo.casefold().startswith((
                            "interrotta perché emi è tornato.",
                            "sessione chiusa dal runtime senza conclusione esplicita di isola.",
                            "sessione interrotta prima della conclusione.",
                        ))
                        if motivo_tecnico:
                            # Compatibilità: i vecchi runtime scrivevano una
                            # conclusione anche quando la sessione era interrotta.
                            sessione["stato"] = "INTERROTTA"
                            sessione["interrotta_il"] = timestamp
                            sessione["motivo_interruzione"] = motivo
                        else:
                            sessione["stato"] = "CONCLUSA"
                            sessione["conclusa_il"] = timestamp
                            sessione["motivo_conclusione"] = motivo
                            sessione["esito_obiettivo"] = self._testo(dati.get("esito_obiettivo"), 120)
                            sessione["nuova_pista"] = self._testo(dati.get("nuova_pista"), 500)
                            sessione.setdefault("conclusioni", []).append({
                                "sessione_id": session_id,
                                "conclusa_il": timestamp,
                                "motivo_conclusione": sessione["motivo_conclusione"],
                                "esito_obiettivo": sessione["esito_obiettivo"],
                                "nuova_pista": sessione["nuova_pista"],
                            })
                    elif evento == "RICERCA_INTERROTTA":
                        sessione["stato"] = "INTERROTTA"
                        sessione["interrotta_il"] = timestamp
                        sessione["motivo_interruzione"] = self._testo(
                            dati.get("motivo"), 1000
                        )
            risultati = [voce for voce in sessioni.values() if voce.get("avviata")]
            id_sessione_attiva = str(
                (self._sessione or {}).get("id") or ""
            ) if (self._sessione or {}).get("stato") == "IN_CORSO" else ""
            for voce in risultati:
                voce.pop("avviata", None)
                if voce.get("id") == id_sessione_attiva:
                    voce["stato"] = "IN_CORSO"
                elif voce.get("ultimo_evento") == "RICERCA_INTERROTTA":
                    voce["stato"] = "INTERROTTA"
                elif voce.get("conclusioni"):
                    # Gli eventi accessori non annullano una conclusione reale.
                    voce["stato"] = "CONCLUSA"
                elif voce.get("stato") != "CONCLUSA":
                    voce["stato"] = "INTERROTTA"
            risultati.sort(
                key=lambda voce: str(voce.get("ultimo_aggiornamento") or voce.get("iniziata_il") or "")
            )
            self._cache_storico = risultati[::-1]
            self._firma_storico = firma_archivio
            return self._cache_storico if massimo is None else self._cache_storico[:massimo]
        except OSError:
            return []

    def _indice_ricerche_completo(self) -> dict[str, dict[str, Any]]:
        """Conta e valuta tutte le ricerche direttamente dal JSONL, senza limiti di storico."""
        indice: dict[str, dict[str, Any]] = {}
        try:
            with self.archivio.open("r", encoding="utf-8") as file:
                righe = file.readlines()

                def _timestamp_riga(riga: str) -> str:
                    try:
                        record = json.loads(riga)
                    except (json.JSONDecodeError, TypeError):
                        return ""
                    return self._testo(
                        record.get("timestamp") if isinstance(record, dict) else "",
                        80,
                    )

                for riga in sorted(righe, key=_timestamp_riga):
                    try:
                        record = json.loads(riga)
                    except (json.JSONDecodeError, TypeError):
                        continue
                    if not isinstance(record, dict) or record.get("record_type") != "ricerca_web_event":
                        continue
                    session_id = self._testo(record.get("session_id"), 128)
                    ricerca_id = self._testo(record.get("ricerca_id"), 128) or session_id
                    evento = self._testo(record.get("event_type"), 80)
                    dati = record.get("data")
                    if not ricerca_id or not session_id or not isinstance(dati, dict):
                        continue
                    voce = indice.setdefault(ricerca_id, {
                        "ricerca_id": ricerca_id, "session_ids": set(),
                        "stato": "INTERROTTA", "iniziata_il": "",
                        "ultimo_aggiornamento": "", "ultimo_evento": "",
                        "motivazione": "", "titolo": "", "ricerche": 0,
                        "risultati": 0, "pagine_consultate": 0,
                        "informazioni_valide": 0, "caratteri_validi": 0,
                        "osservazioni": 0, "pensieri": 0,
                        "_ultimo_evento_timestamp": "",
                    })
                    voce["session_ids"].add(session_id)
                    timestamp = self._testo(record.get("timestamp"), 80)
                    if timestamp:
                        if not voce["iniziata_il"] or timestamp < voce["iniziata_il"]:
                            voce["iniziata_il"] = timestamp
                        if timestamp > voce["ultimo_aggiornamento"]:
                            voce["ultimo_aggiornamento"] = timestamp
                    if timestamp >= voce["_ultimo_evento_timestamp"]:
                        voce["ultimo_evento"] = evento
                        voce["_ultimo_evento_timestamp"] = timestamp
                    if evento == "RICERCA_AVVIATA":
                        voce["stato"] = "INTERROTTA"
                        if not voce.get("titolo"):
                            voce["titolo"] = self._testo(dati.get("titolo"), 120)
                        voce["motivazione"] = self._testo(dati.get("motivazione"), 2000)
                    elif evento == "PENSIERO_AGGIORNATO":
                        motivazione = self._testo(dati.get("motivazione"), 2000)
                        if motivazione:
                            voce["motivazione"] = motivazione
                        voce["pensieri"] += 1
                    elif evento == "RICERCA_CONCLUSA":
                        motivo = self._testo(dati.get("motivo"), 1000).casefold()
                        voce["stato"] = (
                            "INTERROTTA" if motivo.startswith((
                                "interrotta perché emi è tornato.",
                                "sessione chiusa dal runtime senza conclusione esplicita di isola.",
                                "sessione interrotta prima della conclusione.",
                            )) else "CONCLUSA"
                        )
                    elif evento == "RICERCA_INTERROTTA":
                        voce["stato"] = "INTERROTTA"
                    elif evento == "RICERCA_ESEGUITA":
                        voce["ricerche"] += 1
                        fonti = dati.get("fonti")
                        if isinstance(fonti, list):
                            voce["risultati"] += len(fonti)
                    elif evento == "PAGINA_LETTA" and str(dati.get("stato") or "").upper() == "CONSULTATA":
                        voce["pagine_consultate"] += 1
                    elif evento == "PAGINA_VALUTATA":
                        informazione = self._testo(dati.get("informazione_valida"), 6000)
                        if informazione:
                            voce["informazioni_valide"] += 1
                            voce["caratteri_validi"] += len(informazione)
                    elif evento == "IMMAGINE_ANALIZZATA":
                        voce["osservazioni"] += 1
        except FileNotFoundError:
            return {}
        sessione_attiva = self._sessione or {}
        id_sessione_attiva = (
            str(sessione_attiva.get("id") or "")
            if sessione_attiva.get("stato") == "IN_CORSO" else ""
        )
        ricerca_attiva = str(
            sessione_attiva.get("ricerca_id") or sessione_attiva.get("id") or ""
        )
        for ricerca_id, voce in indice.items():
            voce.pop("_ultimo_evento_timestamp", None)
            ultimo_session_id = ""
            # L'ultimo evento della ricerca identifica la sessione più recente.
            # Il confronto con la sessione in memoria distingue il lavoro vivo
            # da quello rimasto aperto nel JSONL dopo un arresto anomalo.
            for session_id in voce.get("session_ids") or ():
                if session_id == id_sessione_attiva and ricerca_id == ricerca_attiva:
                    ultimo_session_id = session_id
                    break
            if ultimo_session_id:
                voce["stato"] = "IN_CORSO"
        return indice

    def _punteggio_conservazione_ricerca(self, voce: dict[str, Any]) -> int:
        """Premia soprattutto informazioni validate e pagine realmente consultate."""
        return (
            int(voce.get("informazioni_valide") or 0) * 5000
            + int(voce.get("caratteri_validi") or 0)
            + int(voce.get("pagine_consultate") or 0) * 1000
            + int(voce.get("osservazioni") or 0) * 500
            + int(voce.get("risultati") or 0) * 100
            + int(voce.get("pensieri") or 0) * 50
            + int(voce.get("ricerche") or 0) * 100
            + len(voce.get("session_ids") or []) * 200
        )

    def elimina_ricerca(self, ricerca_id: str) -> dict[str, Any]:
        """Rimuove definitivamente dal JSONL tutti gli eventi di una ricerca."""
        identificativo = self._testo(ricerca_id, 128)
        if not identificativo:
            raise ValueError("Identificativo della ricerca non valido.")
        with self._lock:
            indice = self._indice_ricerche_completo()
            voce = indice.get(identificativo)
            if voce is None:
                raise FileNotFoundError("La ricerca da eliminare non esiste nell'archivio.")
            if voce.get("stato") == "IN_CORSO" or (
                self._sessione
                and self._sessione.get("stato") == "IN_CORSO"
                and str(self._sessione.get("ricerca_id") or self._sessione.get("id")) == identificativo
            ):
                raise RuntimeError("La ricerca è ancora in lavorazione e non può essere eliminata.")
            session_ids = set(voce.get("session_ids") or ())
            self.archivio.parent.mkdir(parents=True, exist_ok=True)
            fd, temporaneo = tempfile.mkstemp(
                prefix=self.archivio.name + ".", suffix=".tmp",
                dir=str(self.archivio.parent),
            )
            rimossi = 0
            try:
                with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as destinazione:
                    with self.archivio.open("r", encoding="utf-8") as origine:
                        for riga in origine:
                            try:
                                record = json.loads(riga)
                            except (json.JSONDecodeError, TypeError):
                                record = None
                            if isinstance(record, dict) and record.get("record_type") == "ricerca_web_event":
                                record_ricerca = self._testo(record.get("ricerca_id"), 128)
                                record_sessione = self._testo(record.get("session_id"), 128)
                                associato = record_ricerca == identificativo or (
                                    not record_ricerca and record_sessione in session_ids
                                )
                                if associato and record.get("event_type") == "FONTE_ACCESSO_NEGATO":
                                    # La memoria 403 è globale: scollega il record
                                    # dalla ricerca eliminata, senza cancellarlo.
                                    record["session_id"] = ""
                                    record["ricerca_id"] = ""
                                    destinazione.write(
                                        json.dumps(record, ensure_ascii=False) + "\n"
                                    )
                                    continue
                                if associato:
                                    rimossi += 1
                                    continue
                            destinazione.write(riga)
                    destinazione.flush()
                    os.fsync(destinazione.fileno())
                os.replace(temporaneo, self.archivio)
            except Exception:
                try:
                    os.unlink(temporaneo)
                except OSError:
                    pass
                raise
            self._firma_storico = None
            self._cache_storico = []
            self._firma_memoria_fonti = None
            self._cache_memoria_fonti = []
            return {
                "ricerca_id": identificativo,
                "eventi_eliminati": rimossi,
                "titolo": str(voce.get("motivazione") or ""),
            }

    def _assicura_spazio_ricerca(self) -> None:
        """Mantiene al massimo dieci ricerche prima di crearne una nuova."""
        indice = self._indice_ricerche_completo()
        while len(indice) >= 10:
            candidati = [
                voce for voce in indice.values()
                if voce.get("stato") != "IN_CORSO"
            ]
            if not candidati:
                # Il limite è un obiettivo di contenimento, mai un blocco
                # dell'attività autonoma: si tollera un superamento temporaneo.
                return
            meno_rilevante = min(
                candidati,
                key=lambda voce: (
                    self._punteggio_conservazione_ricerca(voce),
                    str(voce.get("ultimo_aggiornamento") or ""),
                ),
            )
            self.elimina_ricerca(str(meno_rilevante["ricerca_id"]))
            indice = self._indice_ricerche_completo()

    def storico(self, limite: int | None = 15) -> list[dict[str, Any]]:
        """Restituisce le ricerche persistenti, aggregando tutte le sessioni collegate.

        Con limite=None non applica un tetto: uso riservato ai recuperi storici
        che devono essere completi. Il comportamento predefinito resta invariato.
        """
        sessioni = self._storico_sessioni(None)
        ricerche: dict[str, dict[str, Any]] = {}
        for sessione in reversed(sessioni):
            ricerca_id = self._testo(sessione.get("ricerca_id"), 128) or sessione["id"]
            ricerca = ricerche.get(ricerca_id)
            if ricerca is None:
                ricerca = {
                    "id": ricerca_id, "ricerca_id": ricerca_id,
                    "stato": sessione.get("stato", "INTERROTTA"),
                    "iniziata_il": sessione.get("iniziata_il", ""),
                    "ultimo_aggiornamento": sessione.get("ultimo_aggiornamento", sessione.get("iniziata_il", "")),
                    "conclusa_il": "", "motivo_conclusione": "",
                    "motivazione": sessione.get("motivazione", ""),
                    "titolo": sessione.get("titolo", ""),
                    "domande": sessione.get("domande", ""),
                    "utilizzo": sessione.get("utilizzo", ""),
                    "motivazione_iniziale": sessione.get("motivazione_iniziale", ""),
                    "domande_iniziali": sessione.get("domande_iniziali", ""),
                    "utilizzo_iniziale": sessione.get("utilizzo_iniziale", ""),
                    "esito_obiettivo": "", "nuova_pista": "",
                    "stanza": sessione.get("stanza", "Biblioteca"),
                    "pensieri": [], "ricerche": [], "risultati": [],
                    "pagine": [], "osservazioni": [], "sessioni": [],
                    "conclusioni": [], "ultimo_evento": sessione.get("ultimo_evento", ""),
                }
                ricerche[ricerca_id] = ricerca
            ricerca["stato"] = sessione.get("stato", ricerca["stato"])
            ricerca["ultimo_aggiornamento"] = sessione.get(
                "ultimo_aggiornamento", sessione.get("iniziata_il", "")
            )
            if not ricerca.get("titolo") and sessione.get("titolo"):
                ricerca["titolo"] = sessione.get("titolo")
            ricerca["motivazione"] = sessione.get("motivazione") or ricerca["motivazione"]
            ricerca["domande"] = sessione.get("domande") or ricerca["domande"]
            ricerca["utilizzo"] = sessione.get("utilizzo") or ricerca["utilizzo"]
            if not ricerca.get("motivazione_iniziale"):
                ricerca["motivazione_iniziale"] = sessione.get("motivazione_iniziale") or ricerca["motivazione"]
                ricerca["domande_iniziali"] = sessione.get("domande_iniziali", "")
                ricerca["utilizzo_iniziale"] = sessione.get("utilizzo_iniziale", "")
            if sessione.get("conclusioni"):
                ricerca["conclusioni"].extend(
                    dict(voce) for voce in (sessione.get("conclusioni") or [])
                    if isinstance(voce, dict)
                )
            ricerca["ultimo_evento"] = sessione.get("ultimo_evento") or ricerca["ultimo_evento"]
            numero_sessione = len(ricerca["sessioni"]) + 1
            pensieri_sessione = []
            for indice_pensiero, pensiero in enumerate(sessione.get("pensieri") or []):
                voce_pensiero = dict(pensiero)
                voce_pensiero["sessione_id"] = sessione.get("id")
                voce_pensiero["sessione_numero"] = numero_sessione
                voce_pensiero["inizio_sessione"] = indice_pensiero == 0
                pensieri_sessione.append(voce_pensiero)
            ricerca["pensieri"].extend(pensieri_sessione)
            ricerca["ricerche"].extend(sessione.get("ricerche") or [])
            ricerca["risultati"].extend(sessione.get("risultati") or [])
            ricerca["pagine"].extend(sessione.get("pagine") or [])
            ricerca["osservazioni"].extend(sessione.get("osservazioni") or [])
            ricerca["sessioni"].append({
                "id": sessione.get("id"), "stato": sessione.get("stato"),
                "iniziata_il": sessione.get("iniziata_il"),
                "conclusa_il": sessione.get("conclusa_il"),
            })
            if sessione.get("iniziata_il") and (
                not ricerca["iniziata_il"] or sessione["iniziata_il"] < ricerca["iniziata_il"]
            ):
                ricerca["iniziata_il"] = sessione["iniziata_il"]

        risultati = list(ricerche.values())
        for ricerca in risultati:
            ricerca["conclusioni"].sort(
                key=lambda voce: str(voce.get("conclusa_il") or "")
            )
            if ricerca["conclusioni"]:
                ultima = ricerca["conclusioni"][-1]
                ricerca["conclusa_il"] = ultima.get("conclusa_il", "")
                ricerca["motivo_conclusione"] = ultima.get("motivo_conclusione", "")
                ricerca["esito_obiettivo"] = ultima.get("esito_obiettivo", "")
                ricerca["nuova_pista"] = ultima.get("nuova_pista", "")
            ricerca["sessioni"].sort(
                key=lambda voce: str(voce.get("iniziata_il") or "")
            )
            indice_ultima_conclusione = next((
                indice for indice, sessione in enumerate(ricerca["sessioni"])
                if sessione.get("id") == ricerca["conclusioni"][-1].get("sessione_id")
            ), -1) if ricerca["conclusioni"] else -1
            ricerca["ripresa_successiva"] = (
                indice_ultima_conclusione >= 0
                and indice_ultima_conclusione < len(ricerca["sessioni"]) - 1
            ) or bool(
                indice_ultima_conclusione < 0
                and ricerca["conclusa_il"]
                and any(
                    str(sessione.get("iniziata_il") or "") > str(ricerca["conclusa_il"])
                    for sessione in ricerca["sessioni"]
                )
            )
        risultati.sort(
            key=lambda voce: str(voce.get("ultimo_aggiornamento") or voce.get("iniziata_il") or ""),
            reverse=True,
        )
        if limite is None:
            return risultati
        try:
            massimo = max(1, min(int(limite), 100))
        except (TypeError, ValueError):
            massimo = 15
        return risultati[:massimo]

    def elenca_concluse(self) -> dict[str, Any]:
        """Elenca tutte le ricerche con almeno una conclusione persistita, in sola lettura."""
        try:
            with self.archivio.open("r", encoding="utf-8") as archivio:
                archivio.read(1)
        except OSError as errore:
            return {
                "disponibile": False, "totale_concluse": 0, "ricerche": [],
                "messaggio": f"Archivio delle ricerche non disponibile: {type(errore).__name__}.",
            }

        elenco = []
        for ricerca in self.storico(None):
            conclusioni = ricerca.get("conclusioni") or []
            if not conclusioni and not ricerca.get("conclusa_il"):
                continue
            query_effettuate = []
            viste = set()
            for voce in ricerca.get("ricerche") or []:
                query = self._testo(voce.get("query"), 12000)
                if query and query not in viste:
                    viste.add(query)
                    query_effettuate.append(query)
            pagine = ricerca.get("pagine") or []
            elenco.append({
                "ricerca_id": ricerca.get("ricerca_id") or ricerca.get("id", ""),
                "titolo": self._testo(ricerca.get("titolo"), 120),
                "motivazione_iniziale": self._testo(
                    ricerca.get("motivazione_iniziale") or ricerca.get("motivazione"), 2000
                ),
                "conclusa_il": ricerca.get("conclusa_il", ""),
                "query_effettuate": query_effettuate,
                "totale_query": len(query_effettuate),
                "esito_obiettivo": ricerca.get("esito_obiettivo", ""),
                "motivo_conclusione": ricerca.get("motivo_conclusione", ""),
                "nuova_pista": ricerca.get("nuova_pista", ""),
                "sessioni": len(ricerca.get("sessioni") or []),
                "pagine_consultate": sum(
                    1 for pagina in pagine
                    if isinstance(pagina, dict) and pagina.get("stato") == "CONSULTATA"
                ),
                "stato_attuale": ricerca.get("stato", ""),
                "ripresa_successiva": bool(ricerca.get("ripresa_successiva")),
                "conclusioni": [{
                    "conclusa_il": voce.get("conclusa_il", ""),
                    "motivo_conclusione": voce.get("motivo_conclusione", ""),
                    "esito_obiettivo": voce.get("esito_obiettivo", ""),
                    "nuova_pista": voce.get("nuova_pista", ""),
                } for voce in conclusioni],
            })
        elenco.sort(key=lambda voce: str(voce.get("conclusa_il") or ""), reverse=True)
        return {
            "disponibile": True,
            "totale_concluse": len(elenco),
            "ricerche": elenco,
        }

    def elenca_ricerche(self, limite: int = 15) -> list[dict[str, Any]]:
        """Indice semantico compatto, con origine e stato attuale distinti."""
        try:
            massimo = max(1, min(int(limite), 50))
        except (TypeError, ValueError):
            massimo = 15
        indice = []
        for ricerca in self.storico(massimo):
            pagine = ricerca.get("pagine") or []
            pensieri = [{
                "motivazione": self._testo(p.get("motivazione"), 240),
                "domande": self._testo(p.get("domande"), 240),
                "utilizzo": self._testo(p.get("utilizzo"), 180),
                "timestamp": p.get("timestamp", ""),
            } for p in (ricerca.get("pensieri") or [])[-2:]]
            query, viste = [], set()
            for voce in ricerca.get("ricerche") or []:
                q = self._testo(voce.get("query"), 120)
                if q and q not in viste:
                    viste.add(q)
                    query.append(q)
            primo = (ricerca.get("pensieri") or [{}])[0]
            indice.append({
                "ricerca_id": ricerca.get("ricerca_id") or ricerca.get("id"),
                "titolo": self._testo(ricerca.get("titolo"), 120),
                "motivazione_iniziale": self._testo(ricerca.get("motivazione_iniziale") or primo.get("motivazione") or ricerca.get("motivazione"), 240),
                "domande_iniziali": self._testo(ricerca.get("domande_iniziali") if "domande_iniziali" in ricerca else primo.get("domande", ""), 300),
                "utilizzo_iniziale": self._testo(ricerca.get("utilizzo_iniziale") if "utilizzo_iniziale" in ricerca else primo.get("utilizzo", ""), 180),
                "motivazione_attuale": self._testo(ricerca.get("motivazione"), 240),
                "domande_attuali": self._testo(ricerca.get("domande"), 300),
                "ultimo_aggiornamento": ricerca.get("ultimo_aggiornamento") or ricerca.get("conclusa_il") or ricerca.get("iniziata_il") or "",
                "stato": ricerca.get("stato", ""),
                "sessioni": len(ricerca.get("sessioni") or []),
                "query_effettuate": query[-8:],
                "ricerche_eseguite": len(ricerca.get("ricerche") or []),
                "pagine_consultate": sum(1 for p in pagine if p.get("stato") == "CONSULTATA"),
                "ultimi_pensieri": pensieri,
                "ultime_informazioni_valide": [
                    {"titolo": self._testo(p.get("titolo"), 120),
                     "informazione_valida": self._testo(p.get("informazione_valida"), 280)}
                    for p in pagine if p.get("informazione_valida")
                ][-3:],
                "esito_obiettivo": self._testo(ricerca.get("esito_obiettivo"), 100),
                "nuova_pista": self._testo(ricerca.get("nuova_pista"), 240),
            })
        return indice

    def cerca_storico(self, query: str = "", limite: int = 5) -> list[dict[str, Any]]:
        """Cerca nell'archivio persistente senza aprire o modificare sessioni."""
        try:
            massimo = max(1, min(int(limite), 10))
        except (TypeError, ValueError):
            massimo = 5
        termine = self._testo(query, 500).casefold()
        indice = self.elenca_ricerche(50)
        if termine:
            parole = [p for p in termine.split() if len(p) > 1]
            indice = [
                voce for voce in indice
                if all(
                    parola in json.dumps(voce, ensure_ascii=False).casefold()
                    for parola in parole
                )
            ]
        return indice[:massimo]

    def dettaglio_storico(self, ricerca_id: str) -> dict[str, Any]:
        """Restituisce il dossier persistente di una ricerca, in sola lettura."""
        identificativo = self._testo(ricerca_id, 128)
        if not identificativo:
            raise ValueError("Indica l'identificativo esatto della ricerca.")
        for ricerca in self.storico(None):
            if str(ricerca.get("ricerca_id") or ricerca.get("id") or "") == identificativo:
                return ricerca
        raise FileNotFoundError("Nessuna ricerca storica corrisponde all'identificativo.")

    def riprendi(
        self, ricerca_id: str, motivazione: str, domande: str = "",
        utilizzo: str = "", stanza: str = "Biblioteca",
    ) -> dict[str, Any]:
        """Apre una nuova sessione collegata a una ricerca persistente esistente."""
        identificativo = self._testo(ricerca_id, 128)
        if not identificativo:
            raise ValueError("Indica l'identificativo della ricerca da riprendere.")
        return self.inizia(motivazione, domande, utilizzo, stanza, identificativo)

    def riepilogo(
        self, includi_testo_pagine: bool = False, url_pagina: str = ""
    ) -> dict[str, Any]:
        """Riepilogo compatto; il testo integrale è disponibile per una pagina mirata."""
        url_richiesto = self._testo(url_pagina, 2000).casefold().rstrip("/")
        with self._lock:
            if self._sessione is None:
                return {"stato": "INATTIVA"}
            s = self._sessione
            pagine = []
            pagine_da_mostrare = list((s.get("pagine") or [])[-15:])
            if includi_testo_pagine and url_richiesto:
                pagina_mirata = next((
                    p for p in reversed(s.get("pagine") or [])
                    if url_richiesto in {
                        str(p.get("url") or "").casefold().rstrip("/"),
                        str(p.get("url_richiesto") or "").casefold().rstrip("/"),
                    }
                ), None)
                if pagina_mirata is not None and pagina_mirata not in pagine_da_mostrare:
                    pagine_da_mostrare.append(pagina_mirata)
            for p in pagine_da_mostrare:
                pagina = {
                    "titolo": self._testo(p.get("titolo"), 300), "url": p.get("url", ""),
                    "stato": p.get("stato", ""),
                    "motivo_visita": self._testo(p.get("motivo_visita"), 300),
                    "informazione_valida": self._testo(p.get("informazione_valida"), 500),
                    "valutazione": p.get("valutazione", ""),
                    "riferimento_obiettivo": p.get("riferimento_obiettivo", ""),
                    "timestamp": p.get("timestamp", ""),
                    "immagini_individuate": [
                        {k: i.get(k, "") for k in ("url", "alt", "caption", "stato")}
                        for i in (p.get("immagini_individuate") or [])[:8]
                    ],
                }
                urls = {str(p.get("url") or "").casefold().rstrip("/"),
                        str(p.get("url_richiesto") or "").casefold().rstrip("/")}
                if includi_testo_pagine and url_richiesto and url_richiesto in urls:
                    pagina["testo_letto"] = str(p.get("contenuto") or "")[:24000]
                pagine.append(pagina)
            ricerche = [{
                "query": self._testo(r.get("query"), 180), "timestamp": r.get("timestamp", ""),
                "fonti": [{k: self._testo(f.get(k), 300) for k in ("titolo", "url", "snippet", "stato")}
                          for f in (r.get("fonti") or [])[:3]],
            } for r in (s.get("ricerche") or [])[-15:]]
            return {
                "id": s["id"], "id_sessione": s["id"],
                "ricerca_id": s.get("ricerca_id") or s["id"], "stato": s["stato"],
                "motivazione_iniziale": self._testo(s.get("motivazione_iniziale"), 500),
                "domande_iniziali": self._testo(s.get("domande_iniziali"), 500),
                "utilizzo_iniziale": self._testo(s.get("utilizzo_iniziale"), 300),
                "motivazione": self._testo(s.get("motivazione"), 500),
                "domande": self._testo(s.get("domande"), 500),
                "utilizzo": self._testo(s.get("utilizzo"), 300),
                "esito_obiettivo": self._testo(s.get("esito_obiettivo"), 100),
                "nuova_pista": self._testo(s.get("nuova_pista"), 240),
                "pensieri": [{k: (self._testo(p.get(k), 300) if k != "timestamp" else p.get(k, ""))
                              for k in ("motivazione", "domande", "utilizzo", "timestamp")}
                             for p in (s.get("pensieri") or [])[-5:]],
                "ricerche": ricerche,
                "fonti": [{k: self._testo(v.get(k), 300) for k in ("query", "titolo", "url", "snippet", "stato")}
                          for v in (s.get("risultati") or [])[-15:]],
                "pagine": pagine,
                "osservazioni": [{"url": self._testo(o.get("url"), 500),
                                  "descrizione": self._testo(o.get("descrizione"), 500),
                                  "stato": o.get("stato", "")}
                                 for o in (s.get("osservazioni") or [])[-10:]],
                "ultimo_evento": s["ultimo_evento"],
            }

    def _attiva(self) -> dict[str, Any]:
        if not self._sessione or self._sessione.get("stato") != "IN_CORSO":
            raise RuntimeError("Non c'è una sessione di ricerca web attiva.")
        return self._sessione

    def registra_ricerca(self, query: str, risultato: str) -> dict[str, Any]:
        query = self._testo(query, 1000)
        risultato = self._testo(risultato, 16000)
        with self._lock:
            sessione = self._attiva()
            fonti = []
            blocchi = re.split(r"(?=Titolo:\s*)", risultato)
            for blocco in blocchi:
                titolo = re.search(r"Titolo:\s*(.+)", blocco)
                link = re.search(r"Link:\s*(https?://\S+)", blocco)
                snippet = re.search(r"Snippet:\s*(.*)", blocco)
                if link:
                    fonte = {
                        "query": query,
                        "titolo": self._testo(titolo.group(1), 500) if titolo else "",
                        "url": link.group(1).strip(),
                        "snippet": self._testo(snippet.group(1), 1500) if snippet else "",
                        "stato": "TROVATA",
                    }
                    fonti.append(fonte)
            ricerca = {
                "timestamp": self._ora(),
                "query": query,
                "risultato": risultato,
                "fonti": fonti,
            }
            self._append("RICERCA_ESEGUITA", ricerca)
            sessione.setdefault("ricerche", []).append(ricerca)
            sessione["risultati"].extend(fonti)
            sessione["ultimo_evento"] = "RICERCA_ESEGUITA"
            return {"query": query, "fonti": fonti, "risultato": risultato}

    def registra_pagina(
        self, url_richiesto: str, contenuto: str, motivo_visita: str = ""
    ) -> dict[str, Any]:
        url_richiesto = self._testo(url_richiesto, 2000)
        motivo_visita = self._testo(motivo_visita, 2000)
        contenuto_integrale = str(contenuto or "").strip()
        # I riferimenti alle immagini vengono estratti prima del limite
        # applicato al testo mostrato e conservato nella scheda della pagina.
        immagini = []
        for match in re.finditer(
            r"(?m)^\d+\. URL:\s*(https?://\S+)(.*)$", contenuto_integrale
        ):
            extra = match.group(2)
            alt = re.search(r"\bALT:\s*(.*?)(?=\s\|\sDIDASCALIA:|$)", extra)
            didascalia = re.search(r"\bDIDASCALIA:\s*(.*)$", extra)
            immagini.append({
                "url": match.group(1).strip(),
                "alt": self._testo(alt.group(1), 300) if alt else "",
                "caption": self._testo(didascalia.group(1), 300) if didascalia else "",
                "stato": "INDIVIDUATA_NON_OSSERVATA",
            })
        contenuto = contenuto_integrale[:24000]
        titolo_match = re.search(r"(?m)^PAGINA:\s*(.+)$", contenuto)
        url_match = re.search(r"(?m)^URL:\s*(https?://\S+)", contenuto)
        pagina_riuscita = bool(contenuto_integrale) and not contenuto_integrale.lower().startswith(
            ("download non riuscito", "indirizzo non consentito",
             "la pagina ha risposto", "formato non leggibile", "pagina vuota",
             "la pagina non contiene testo leggibile né immagini individuabili",
             "fonte evitata in base alla memoria di accesso",
             "troppi redirect", "redirect senza destinazione")
        )
        pagina = {
            "timestamp": self._ora(),
            "url_richiesto": url_richiesto,
            "motivo_visita": motivo_visita,
            "informazione_valida": "",
            "valutazione": "IN_ATTESA" if pagina_riuscita else "NON_CONSULTABILE",
            "titolo": self._testo(titolo_match.group(1), 500) if titolo_match else "",
            "url": url_match.group(1).strip() if url_match else url_richiesto,
            "contenuto": contenuto,
            "immagini_individuate": immagini,
            "stato": "CONSULTATA" if pagina_riuscita else "NON_CONSULTATA",
        }
        with self._lock:
            sessione = self._attiva()
            self._append("PAGINA_LETTA", pagina)
            if pagina["stato"] == "CONSULTATA":
                for fonte in sessione["risultati"]:
                    if fonte.get("url") == pagina["url"]:
                        fonte["stato"] = "CONSULTATA"
            sessione["pagine"].append(pagina)
            sessione["ultimo_evento"] = "PAGINA_LETTA"
            return pagina

    def valuta_pagina(
        self, url: str, informazione_valida: str = "", valutazione: str = "",
        riferimento: str = "",
    ) -> dict[str, Any]:
        """Registra la valutazione di Isola sulla pagina appena consultata."""
        url = self._testo(url, 2000)
        informazione = self._testo(informazione_valida, 6000)
        riferimento = self._testo(riferimento, 80)
        esito = self._testo(valutazione, 40).upper()
        esiti_ammessi = {"TROVATA", "PARZIALE", "NON_TROVATA", "NON_CONSULTABILE"}
        if esito not in esiti_ammessi:
            raise ValueError("Valutazione non riconosciuta.")
        if esito in {"TROVATA", "PARZIALE"} and not informazione:
            raise ValueError("Indica l'informazione effettivamente recuperata.")
        with self._lock:
            sessione = self._attiva()
            pagina = next((
                p for p in reversed(sessione.get("pagine", []))
                if url.casefold() in {
                    str(p.get("url") or "").casefold(),
                    str(p.get("url_richiesto") or "").casefold(),
                }
            ), None)
            if pagina is None:
                raise ValueError("La pagina indicata non appartiene alla sessione attiva.")
            if pagina.get("stato") != "CONSULTATA":
                esito = "NON_CONSULTABILE"
                informazione = ""
            elif esito == "NON_CONSULTABILE":
                raise ValueError("La pagina risulta consultata: scegli l'esito della valutazione.")
            record = {
                "url": pagina.get("url") or url,
                "informazione_valida": informazione,
                "valutazione": esito,
                "riferimento_obiettivo": riferimento,
                "timestamp": self._ora(),
            }
            self._append("PAGINA_VALUTATA", record)
            pagina.update({
                "informazione_valida": informazione,
                "valutazione": esito,
                "riferimento_obiettivo": riferimento,
                "valutata_il": record["timestamp"],
            })
            sessione["ultimo_evento"] = "PAGINA_VALUTATA"
            return dict(pagina)

    def registra_osservazione(self, url: str, descrizione: str) -> dict[str, Any]:
        url = self._testo(url, 2000)
        descrizione = self._testo(descrizione, 6000)
        riuscita = bool(descrizione) and not descrizione.lower().startswith(
            ("impossibile", "analisi visiva non riuscita", "errore")
        )
        with self._lock:
            sessione = self._attiva()
            osservazione = {
                "url": url,
                "descrizione": descrizione,
                "stato": "OSSERVATA" if riuscita else "OSSERVAZIONE_NON_RIUSCITA",
            }
            self._append("IMMAGINE_ANALIZZATA" if riuscita else "ANALISI_IMMAGINE_NON_RIUSCITA", osservazione)
            if riuscita:
                sessione["osservazioni"].append(osservazione)
                for pagina in reversed(sessione["pagine"]):
                    for immagine in pagina["immagini_individuate"]:
                        if immagine["url"] == url:
                            immagine["stato"] = "OSSERVATA"
                            break
            sessione["ultimo_evento"] = "IMMAGINE_ANALIZZATA" if riuscita else "ANALISI_IMMAGINE_NON_RIUSCITA"
            return osservazione

    def interrompi(self, motivo: str = "") -> dict[str, Any]:
        """Registra una chiusura tecnica/interruzione senza dichiarare conclusa la ricerca."""
        with self._lock:
            sessione = self._attiva()
            motivo_finale = self._testo(motivo, 1000)
            self._append("RICERCA_INTERROTTA", {"motivo": motivo_finale})
            sessione["stato"] = "INTERROTTA"
            sessione["interrotta_il"] = self._ora()
            sessione["motivo_interruzione"] = motivo_finale
            sessione["ultimo_evento"] = "RICERCA_INTERROTTA"
            return self.snapshot()

    def concludi(
        self, motivo: str = "", esito_obiettivo: str = "", nuova_pista: str = ""
    ) -> dict[str, Any]:
        with self._lock:
            sessione = self._attiva()
            conclusa_il = self._ora()
            motivo_finale = self._testo(motivo, 1000)
            self._append("RICERCA_CONCLUSA", {
                "motivo": motivo_finale,
                "esito_obiettivo": self._testo(esito_obiettivo, 120),
                "nuova_pista": self._testo(nuova_pista, 500),
                "fonti_trovate": len(sessione["risultati"]),
                "pagine_consultate": sum(
                    1 for pagina in sessione["pagine"] if pagina["stato"] == "CONSULTATA"
                ),
                "immagini_osservate": len(sessione["osservazioni"]),
            })
            sessione["stato"] = "CONCLUSA"
            sessione["conclusa_il"] = conclusa_il
            sessione["motivo_conclusione"] = motivo_finale
            sessione["esito_obiettivo"] = self._testo(esito_obiettivo, 120)
            sessione["nuova_pista"] = self._testo(nuova_pista, 500)
            sessione["ultimo_evento"] = "RICERCA_CONCLUSA"
            return self.snapshot()

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            if self._sessione is None:
                return {"stato": "INATTIVA"}
            return json.loads(json.dumps(self._sessione, ensure_ascii=False))


def normalizza_url_preferito(url: str) -> str:
    """Valida e normalizza localmente un URL HTTP/HTTPS per l'archivio preferiti."""
    valore = str(url or "").strip()
    if not valore or any(ord(carattere) < 32 or carattere.isspace() for carattere in valore):
        raise ValueError("Inserisci un URL senza spazi o caratteri di controllo.")
    try:
        parti = urlsplit(valore)
        schema = parti.scheme.casefold()
        host = parti.hostname
        porta = parti.port
    except ValueError as errore:
        raise ValueError(f"URL non valido: {errore}") from errore
    if schema not in {"http", "https"} or not host:
        raise ValueError("Sono ammessi soltanto URL completi con schema http:// o https://.")
    if parti.username is not None or parti.password is not None:
        raise ValueError("Gli URL con credenziali incorporate non sono ammessi.")
    host = host.casefold().rstrip(".")
    if not host:
        raise ValueError("L'URL deve contenere un host valido.")
    host_netloc = f"[{host}]" if ":" in host else host
    porta_default = (schema == "http" and porta == 80) or (schema == "https" and porta == 443)
    netloc = host_netloc + (f":{porta}" if porta is not None and not porta_default else "")
    percorso = parti.path.rstrip("/")
    if not percorso:
        percorso = ""
    return urlunsplit((schema, netloc, percorso, parti.query, ""))


def chiave_url_preferito(url: str) -> str:
    """Chiave conservativa: schema e query restano distinti, host www viene unificato."""
    normalizzato = normalizza_url_preferito(url)
    parti = urlsplit(normalizzato)
    host = (parti.hostname or "").casefold()
    if host.startswith("www."):
        host = host[4:]
    host_netloc = f"[{host}]" if ":" in host else host
    if parti.port is not None:
        host_netloc += f":{parti.port}"
    return urlunsplit((
        parti.scheme.casefold(), host_netloc,
        parti.path.casefold(), parti.query, ""
    ))


class ArchivioPreferitiWeb:
    """Archivio JSON dei siti preferiti, separato dallo storico delle ricerche."""

    VERSIONE = 1

    def __init__(self, percorso: str | Path) -> None:
        self.percorso = Path(percorso)
        self._lock = threading.RLock()
        self._firma_cache: tuple[int, int] | None = None
        self._cache: list[dict[str, Any]] = []

    def _leggi(self) -> list[dict[str, Any]]:
        try:
            with self.percorso.open("r", encoding="utf-8") as file:
                dati = json.load(file)
        except FileNotFoundError:
            return []
        except (json.JSONDecodeError, UnicodeDecodeError) as errore:
            raise ValueError(
                f"L'archivio dei siti preferiti è danneggiato e non è stato modificato: {errore}"
            ) from errore
        if not isinstance(dati, dict) or dati.get("version") != self.VERSIONE or not isinstance(dati.get("preferiti"), list):
            raise ValueError("La struttura dell'archivio dei siti preferiti non è valida; il file originale è stato conservato.")
        voci = []
        chiavi_presenti: set[str] = set()
        for voce in dati["preferiti"]:
            if not isinstance(voce, dict):
                raise ValueError("L'archivio contiene una voce non valida; il file originale è stato conservato.")
            try:
                url = normalizza_url_preferito(voce.get("url", ""))
            except ValueError as errore:
                raise ValueError(
                    f"Una voce dell'archivio contiene un URL non valido: {errore}"
                ) from errore
            identificativo = str(voce.get("id") or "").strip()
            nome = str(voce.get("nome") or "").strip()
            if not identificativo or not nome:
                raise ValueError("Una voce dell'archivio è priva di ID o nome; il file originale è stato conservato.")
            chiave = chiave_url_preferito(url)
            if chiave in chiavi_presenti:
                raise ValueError("L'archivio contiene URL duplicati; il file originale è stato conservato.")
            chiavi_presenti.add(chiave)
            voci.append({
                "id": identificativo,
                "nome": nome[:120],
                "url": url,
                "descrizione": str(voce.get("descrizione") or "")[:600],
                "categoria": str(voce.get("categoria") or "")[:80],
                "aggiunto_il": str(voce.get("aggiunto_il") or ""),
            })
        return voci

    def _voci(self) -> list[dict[str, Any]]:
        try:
            stat = self.percorso.stat()
            firma = (stat.st_mtime_ns, stat.st_size)
        except FileNotFoundError:
            self._firma_cache = None
            self._cache = []
            return []
        if firma != self._firma_cache:
            self._cache = self._leggi()
            self._firma_cache = firma
        return self._cache

    def _salva(self, voci: list[dict[str, Any]]) -> None:
        self.percorso.parent.mkdir(parents=True, exist_ok=True)
        fd, temporaneo = tempfile.mkstemp(
            prefix=self.percorso.name + ".", suffix=".tmp",
            dir=str(self.percorso.parent),
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as file:
                json.dump(
                    {"version": self.VERSIONE, "preferiti": voci},
                    file, ensure_ascii=False, indent=2,
                )
                file.write("\n")
                file.flush()
                os.fsync(file.fileno())
            os.replace(temporaneo, self.percorso)
        except Exception:
            try:
                os.unlink(temporaneo)
            except OSError:
                pass
            raise
        self._firma_cache = None
        self._cache = []

    @staticmethod
    def _campo(valore: Any, limite: int, obbligatorio: bool = False) -> str:
        testo = str(valore or "").strip()
        if obbligatorio and not testo:
            raise ValueError("Il nome del sito è obbligatorio.")
        return testo[:limite]

    def elenca(
        self, categoria: str = "", query: str = "", limite: int | None = None
    ) -> list[dict[str, Any]]:
        with self._lock:
            voci = [dict(voce) for voce in self._voci()]
            filtro_categoria = str(categoria or "").strip().casefold()
            filtro = str(query or "").strip().casefold()
            if filtro_categoria:
                voci = [v for v in voci if v["categoria"].casefold() == filtro_categoria]
            if filtro:
                voci = [v for v in voci if filtro in " ".join(
                    (v["nome"], v["url"], v["descrizione"], v["categoria"])
                ).casefold()]
            voci.sort(key=lambda v: (v["categoria"].casefold(), v["nome"].casefold()))
            if limite is not None:
                voci = voci[:max(1, min(int(limite), 100))]
            return voci

    def firma(self) -> tuple[int, int] | None:
        with self._lock:
            try:
                stat = self.percorso.stat()
                return stat.st_mtime_ns, stat.st_size
            except OSError:
                return None

    def mappa_chiavi(self) -> dict[str, str]:
        with self._lock:
            return {chiave_url_preferito(v["url"]): v["id"] for v in self._voci()}

    def contiene_url(self, url: str) -> bool:
        chiave = chiave_url_preferito(url)
        with self._lock:
            return any(chiave_url_preferito(v["url"]) == chiave for v in self._voci())

    def aggiungi(
        self, nome: str, url: str, descrizione: str = "", categoria: str = ""
    ) -> dict[str, Any]:
        voce = {
            "id": uuid.uuid4().hex,
            "nome": self._campo(nome, 120, True),
            "url": normalizza_url_preferito(url),
            "descrizione": self._campo(descrizione, 600),
            "categoria": self._campo(categoria, 80),
            "aggiunto_il": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        chiave = chiave_url_preferito(voce["url"])
        with self._lock:
            voci = self._voci()
            if any(chiave_url_preferito(v["url"]) == chiave for v in voci):
                raise ValueError("Questo indirizzo è già presente nei siti preferiti.")
            self._salva(voci + [voce])
        return dict(voce)

    def modifica(
        self, preferito_id: str, nome: str, url: str,
        descrizione: str = "", categoria: str = "",
    ) -> dict[str, Any]:
        identificativo = str(preferito_id or "").strip()
        aggiornati = None
        with self._lock:
            voci = self._voci()
            for indice, voce in enumerate(voci):
                if voce["id"] == identificativo:
                    aggiornati = {
                        **voce,
                        "nome": self._campo(nome, 120, True),
                        "url": normalizza_url_preferito(url),
                        "descrizione": self._campo(descrizione, 600),
                        "categoria": self._campo(categoria, 80),
                    }
                    chiave = chiave_url_preferito(aggiornati["url"])
                    if any(
                        altra["id"] != identificativo
                        and chiave_url_preferito(altra["url"]) == chiave
                        for altra in voci
                    ):
                        raise ValueError("Questo indirizzo è già presente nei siti preferiti.")
                    voci[indice] = aggiornati
                    self._salva(voci)
                    break
            if aggiornati is None:
                raise FileNotFoundError("Il sito preferito da modificare non esiste.")
        return dict(aggiornati)

    def elimina(self, preferito_id: str) -> dict[str, Any]:
        identificativo = str(preferito_id or "").strip()
        with self._lock:
            voci = self._voci()
            rimossi = [v for v in voci if v["id"] == identificativo]
            if not rimossi:
                raise FileNotFoundError("Il sito preferito da eliminare non esiste.")
            self._salva([v for v in voci if v["id"] != identificativo])
        return dict(rimossi[0])
