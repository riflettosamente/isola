"""
isola_giardino.py — persistenza del Giardino delle Possibilità.

Versione 1.54.0
La creazione delle Sensazioni riconosce contenuti già presenti anche nell'archivio; il confronto normalizza intestazioni e spaziatura.

Versione 1.53.0
La lettura testuale della coda JSONL è condivisa con la shell tramite isola_memoria.py.
Il registro attività amplia progressivamente la coda letta finché raccoglie
il numero richiesto di record JSONL validi o raggiunge l'inizio del file.

Versione 1.51.0
Il registro attività usa la firma (mtime_ns, size) e legge soltanto la coda
necessaria; i risultati invariati vengono riutilizzati dalla cache in memoria.
La UI può verificare i file di un racconto senza rileggerne manoscritto e metadati.

Versione 1.50.0
Applica un tetto di 10 racconti complessivi. Prima di crearne uno nuovo,
elimina definitivamente il progetto meno sviluppato tra quelli completati
o archiviati, proteggendo bozze e lavorazioni ancora attive.

Versione 1.48.0
La scelta AFK può puntare un racconto preciso tramite ID; il contesto espone
progetti attivi, fase, revisione pendente e punto di ripresa.

Versione 1.46.0
I riferimenti della scaletta validano e deduplicano i progressivi; il successivo usa max+1.
La sostituzione mirata normalizza anche spazi e tab finali del blocco.
La conservazione dei collegamenti scarta duplicati e sovrapposizioni senza perdere il blocco revisionato.
La registrazione della rilettura critica ripristina metadati e diario se una delle scritture fallisce.

Versione 1.42.0
La creazione di una versione elimina gli artefatti incompleti se la nota non viene salvata;
la pulizia degli snapshot conserva tutti gli errori riscontrati.
Ogni passaggio scritto registra intervalli verificabili collegati all'ID della parte narrativa;
le revisioni integrali invalidano gli intervalli precedenti senza alterare la scaletta.

Versione 1.39.0
La scrittura conserva una scaletta narrativa strutturata nei metadati, con
stati e sintesi delle parti sviluppate; il salvataggio è compensabile.

Versione 1.37.3
Le note registrano quando Isola le ha lette, la valutazione in corso e gli eventuali impedimenti.
Il feedback resta visibile anche se la valutazione non viene completata.

Versione 1.37.2
Le note di Emi non sospendono il lavoro: anche un confronto desiderato resta facoltativo.
Le note già valutate con la vecchia attesa vengono normalizzate senza alterarne decisione o testo.

Versione 1.37.1
La scrittura dei racconti registra la parte della struttura narrativa sviluppata.

Versione 1.37.0
Le schede immagine conservano separatamente osservazione visiva e impressione personale; annotazione e registro Attività vengono compensati insieme.

Versione 1.36.1
Il registro Attività riconosce la creazione e il salvataggio di nuove suggestioni AFK.

Versione 1.36.0
Il riepilogo AFK espone solo suggestioni e racconti narrativi ancora lavorabili.
La consultazione casuale esclude archivi, stati terminali e materiali non sviluppabili.

Versione 1.35.0
Il registro attività mantiene le ultime 500 righe con append atomico a coda limitata.

Versione 1.34.0
La validazione finale registra metadati e attività in un'unica operazione compensabile.

Versione 1.33.1
La riflessione ricontrolla sotto lock la critica corrente e conserva il confronto sull'hash integrale.

Versione 1.30.0
La richiesta di validazione e la relativa attività vengono persistite insieme, con rollback in caso di errore.
Registra la decisione autoriale e porta il manoscritto in VALIDAZIONE su richiesta esplicita di Isola.

Versione 1.27.0
Verifica nell'Archivio le sei categorie editoriali e le criticità della validazione finale.

Versione 1.26.0
Registra nel diario la validazione finale e il completamento autorizzato.

Versione 1.25.0
Introduce la certificazione finale del manoscritto e protegge COMPLETATO.

Versione 1.24.0
Registra la valutazione delle note di Emi e sincronizza il confronto sotto lock.

Versione 1.23.0
Coordina la registrazione della consultazione con il gate atomico delle scritture AFK.

Versione 1.22.0
Sincronizza le note di Emi, crea il dossier di innesco e protegge le transizioni autoriali.

Versione 1.20.0
Registra i contributi di Emi con ID e stato di valutazione autoriale.

Versione 1.19.0
Conserva la riflessione autoriale dopo ogni passaggio e registra il prossimo intervento.

Versione 1.18.0
Aggiunge il salvataggio verificato del dossier di ideazione prima della fase BOZZETTO.

Versione 1.17.0
Corregge il registro delle revisioni e rende disponibile il dossier di innesco in ogni lettura del racconto.

Versione 1.9.1
Rende esplicita la sola lettura dei contesti e registra valutazione/applicazione delle suggestioni.

Versione 1.9.0
Applica in modo tracciato e idempotente le valutazioni delle suggestioni.

Versione 1.8.0
Conserva proposte narrative come suggestioni autonome, con provenienza e diario.

Versione 1.7.0
Aggiunge API autoriali per aggiornare titolo/descrizione e annotare il diario di lavoro.

Versione 1.6.0
Prepara il contesto completo per rileggere un racconto in pausa, senza modificarlo.

Versione 1.3.0
Aggiunge il ciclo di lavoro dei racconti: fasi esplicite, pausa con punto di ripresa
e ripresa dalla fase precedente. Nessuna generazione automatica o chiamata LLM.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import random
import re
import shutil
import tempfile
import threading
import unicodedata
import uuid
from functools import wraps
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

from isola_memoria import _ultime_righe_file


VERSIONE = "1.54.0"
LIMITE_RACCONTI = 10
STATI_SCALLETTA_RACCONTO = frozenset({
    "DA_SCRIVERE", "BOZZA", "RIVISTA", "COMPLETATA",
})
FASI_RACCONTO = frozenset({
    "INNESCO",
    "IDEAZIONE",
    "BOZZETTO",
    "SCRITTURA",
    "REVISIONE",
    "VALIDAZIONE",
    "COMPLETATO",
})
STATI_SUGGESTIONE = frozenset({
    "NUOVA",
    "IN_MATURAZIONE",
    "RIELABORATA",
    "COLLEGATA",
    "SVILUPPATA",
    "IN_DISPARTE",
    "CONCLUSA",
})


class ErroreGiardino(Exception):
    """Errore esplicito nella gestione dell'archivio creativo."""


def _ora_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def _slug(testo: str) -> str:
    normalizzato = unicodedata.normalize("NFKD", str(testo or ""))
    ascii_testo = normalizzato.encode("ascii", "ignore").decode("ascii")
    risultato = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_testo).strip("-").lower()
    return risultato[:64].strip("-") or "senza-titolo"


_LOCK_ARCHIVI_GIARDINO: dict[str, threading.RLock] = {}
_LOCK_ARCHIVI_GIARDINO_GUARD = threading.Lock()
_LOGGER = logging.getLogger(__name__)


def _lock_condiviso_archivio(radice: Path) -> threading.RLock:
    """Restituisce il lock condiviso dalle istanze che usano la stessa radice."""
    chiave = os.path.normcase(str(radice.expanduser().resolve()))
    with _LOCK_ARCHIVI_GIARDINO_GUARD:
        lock = _LOCK_ARCHIVI_GIARDINO.get(chiave)
        if lock is None:
            lock = threading.RLock()
            _LOCK_ARCHIVI_GIARDINO[chiave] = lock
        return lock


def _sincronizzato(metodo):
    """Serializza letture e scritture di un archivio, consentendo chiamate annidate."""
    @wraps(metodo)
    def esegui(self, *args, **kwargs):
        with self._lock_archivio:
            return metodo(self, *args, **kwargs)
    return esegui


def _scrivi_atomico(percorso: Path, contenuto: str) -> None:
    percorso.parent.mkdir(parents=True, exist_ok=True)
    fd, temporaneo = tempfile.mkstemp(
        prefix=f".{percorso.name}.",
        suffix=".tmp",
        dir=str(percorso.parent),
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as file:
            file.write(str(contenuto))
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporaneo, percorso)
    except Exception:
        try:
            os.unlink(temporaneo)
        except OSError:
            pass
        raise


def _leggi_json(percorso: Path) -> dict[str, Any]:
    try:
        valore = json.loads(percorso.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ErroreGiardino(
            f"Metadati non leggibili: {percorso.name}"
        ) from exc
    if not isinstance(valore, dict):
        raise ErroreGiardino(f"Formato metadati non valido: {percorso.name}")
    return valore


def _scrivi_json(percorso: Path, valore: dict[str, Any]) -> None:
    testo = json.dumps(valore, ensure_ascii=False, indent=2, sort_keys=True)
    _scrivi_atomico(percorso, testo + "\n")


class ArchivioGiardino:
    """Accesso ai documenti persistenti del Giardino.

    La cartella predefinita è 'Racconti' accanto ai moduli dell'applicazione.
    ISOLA_RACCONTI_DIR può indicare una cartella diversa. La costruzione
    dell'oggetto non crea cartelle: la creazione è esplicita con inizializza().
    """

    def __init__(self, radice: Optional[str | Path] = None) -> None:
        configurata = radice or os.environ.get("ISOLA_RACCONTI_DIR")
        self.radice = (
            Path(configurata).expanduser()
            if configurata
            else Path(__file__).resolve().parent / "Racconti"
        )
        self._lock_archivio = _lock_condiviso_archivio(self.radice)
        # Alias mantenuti per compatibilità interna: tutte le entità della
        # stessa radice condividono la medesima sezione critica rientrante.
        self._lock_attivita = self._lock_archivio
        self._lock_suggestioni = self._lock_archivio
        self._lock_immagini = self._lock_archivio
        self._cache_attivita_isola_firma = None
        self._cache_attivita_isola_limite = None
        self._cache_attivita_isola_record: list[dict[str, Any]] = []

    @property
    @_sincronizzato
    def registro_attivita_isola(self) -> Path:
        """Registro a coda limitata: conserva le ultime 500 operazioni concluse."""
        return self.giardino / "attivita_isola.jsonl"

    @_sincronizzato
    def registra_attivita_isola(
        self, *, operazione: str, materiale: str, identificativo: str = "",
        titolo: str = "", esito: str = "", dettagli: str = "",
        episode_id: str = "",
    ) -> dict[str, str]:
        """Registra un'operazione solo dopo il suo effettivo completamento."""
        azione = str(operazione or "").strip().upper()
        ammessi = {
            "LETTURA_RACCONTO", "LETTURA_SUGGESTIONE", "LETTURA_SENSAZIONE",
            "CONSULTAZIONE_IMMAGINE", "OSSERVAZIONE_IMMAGINE",
            "ANNOTAZIONE_IMMAGINE", "PAUSA", "RIPRESA",
            "VALUTAZIONE_SUGGESTIONE", "APPLICAZIONE_DECISIONE",
            "CREAZIONE_SUGGESTIONE", "RIELABORAZIONE_SUGGESTIONE",
            "CREAZIONE_SENSAZIONE", "AGGIORNAMENTO_SENSAZIONE",
            "SCRITTURA_RACCONTO",
            "RILETTURA_RACCONTO", "RILETTURA_COMPARATIVA_RACCONTO",
            "REVISIONE_RACCONTO", "AVVIO_RACCONTO", "IDEAZIONE_RACCONTO",
            "RIFLESSIONE_RACCONTO", "RICHIESTA_VALIDAZIONE_FINALE", "VALUTAZIONE_NOTA_EMI",
            "VALIDAZIONE_FINALE", "COMPLETAMENTO_RACCONTO",
        }
        if azione not in ammessi:
            raise ValueError("Operazione del Giardino non riconosciuta.")
        tipo = str(materiale or "").strip().upper()
        if tipo not in {"RACCONTO", "SUGGESTIONE", "SENSAZIONE", "IMMAGINE", "ATTIVITA"}:
            raise ValueError("Tipo di materiale non riconosciuto.")
        record = {
            "timestamp": _ora_iso(), "operazione": azione, "materiale": tipo,
            "id_materiale": str(identificativo or "").strip()[:80],
            "titolo": str(titolo or "").strip()[:240],
            "esito": str(esito or "").strip()[:1200],
            "dettagli": str(dettagli or "").strip()[:1600],
            "episode_id": str(episode_id or "").strip()[:80],
        }
        linea = json.dumps(record, ensure_ascii=False, sort_keys=True)
        with self._lock_attivita:
            precedenti = _ultime_righe_file(
                self.registro_attivita_isola, 499
            )
            _scrivi_atomico(
                self.registro_attivita_isola,
                "\n".join(precedenti + [linea]) + "\n",
            )
        return {"timestamp": record["timestamp"], "operazione": azione}

    @_sincronizzato
    def consulta_materiale_testuale(
        self, *, episode_id: str = "", racconto_id: str = "",
        cancel_check=None, stato_callback=None, write_guard=None,
    ) -> Optional[dict[str, Any]]:
        """Legge un materiale reale del Giardino e registra la consultazione.

        La scelta avviene fra racconti, suggestioni e sensazioni presenti
        nell'archivio. Il registro viene aggiornato solo dopo una lettura
        riuscita e dopo l'eventuale controllo di annullamento.
        """
        if callable(cancel_check) and cancel_check():
            return None

        candidati: list[tuple[str, dict[str, Any]]] = []
        suggestioni_attive = {"NUOVA", "IN_MATURAZIONE", "RIELABORATA", "COLLEGATA"}
        for voce in self.elenca_suggestioni(includi_archivio=False):
            stato = str(voce.get("stato") or "NUOVA").upper()
            # Le suggestioni già sviluppate hanno un racconto collegato:
            # da questo momento si consulta il progetto, non l'idea d'origine.
            if (
                voce.get("id")
                and stato in suggestioni_attive
                and not str(voce.get("racconto_collegato") or "").strip()
            ):
                candidati.append(("SUGGESTIONE", voce))

        fasi_racconto_attive = {"INNESCO", "IDEAZIONE", "BOZZETTO", "SCRITTURA", "VALIDAZIONE"}
        for voce in self.elenca_racconti(includi_archivio=False):
            if not voce.get("id"):
                continue
            fase = str(voce.get("fase") or voce.get("stato") or "").upper()
            revisione_pendente = (
                fase == "REVISIONE"
                and (
                    voce.get("revisione_richiesta") is True
                    or voce.get("revisione_da_valutare") is True
                )
            )
            if fase in fasi_racconto_attive or revisione_pendente:
                candidati.append(("RACCONTO", voce))

        # Un ID esplicito restringe la lettura al solo racconto scelto da Isola.
        # Se il progetto non è più attivo o non è leggibile, non si ripiega
        # sulla consultazione casuale di un altro materiale.
        racconto_id = str(racconto_id or "").strip().lower()
        if racconto_id:
            candidati = [
                (tipo, voce) for tipo, voce in candidati
                if tipo == "RACCONTO"
                and str(voce.get("id") or "").strip().lower() == racconto_id
            ]
            if not candidati:
                return None

        # Le sensazioni restano consultabili, ma solo quando non ci sono
        # suggestioni o racconti che possono ricevere un intervento narrativo.
        if not candidati and not racconto_id:
            for voce in self.elenca_sensazioni(includi_archivio=False):
                if voce.get("id"):
                    candidati.append(("SENSAZIONE", voce))

        if not candidati:
            return None

        # La consultazione libera conserva la selezione casuale; una scelta
        # esplicita tramite ID non viene mai rimescolata.
        if not racconto_id:
            random.shuffle(candidati)
        for tipo, scelta in candidati:
            identificativo = str(scelta.get("id") or "")
            titolo = str(scelta.get("titolo") or tipo.title())
            if callable(stato_callback):
                stato_callback("SCELTO", tipo, titolo)
            if callable(cancel_check) and cancel_check():
                return None
            if callable(stato_callback):
                stato_callback("IN_LETTURA", tipo, titolo)
            try:
                if tipo == "SUGGESTIONE":
                    lettura = self.leggi_suggestione(identificativo)
                    sezioni = [
                        str(lettura.get("contenuto") or "").strip(),
                        str(lettura.get("evoluzione") or "").strip(),
                    ]
                    operazione = "LETTURA_SUGGESTIONE"
                elif tipo == "SENSAZIONE":
                    lettura = self.leggi_sensazione(identificativo)
                    sezioni = [str(lettura.get("contenuto") or "").strip()]
                    operazione = "LETTURA_SENSAZIONE"
                else:
                    lettura = self.leggi_racconto(identificativo)
                    sezioni = [
                        "DOSSIER DI INNESCO:\n" + str(lettura.get("innesco") or "").strip(),
                        "DOSSIER DI IDEAZIONE:\n" + str(lettura.get("ideazione") or "").strip(),
                        "MANOSCRITTO:\n" + str(lettura.get("manoscritto") or "").strip(),
                        "DIARIO DI LAVORO:\n" + str(lettura.get("diario") or "").strip(),
                        "NOTE DI EMI:\n" + str(lettura.get("note_emi") or "").strip(),
                    ]
                    operazione = "LETTURA_RACCONTO"
            except (OSError, ValueError, KeyError, ErroreGiardino):
                continue

            contenuto = "\n\n".join(x for x in sezioni if x.strip()).strip()
            if not contenuto:
                continue
            if callable(cancel_check) and cancel_check():
                return None

            dettagli = contenuto[:1600]
            registra_lettura = lambda: self.registra_attivita_isola(
                operazione=operazione,
                materiale=tipo,
                identificativo=identificativo,
                titolo=titolo,
                esito="Lettura completata",
                dettagli=dettagli,
                episode_id=episode_id,
            )
            if callable(write_guard):
                write_guard(registra_lettura)
            else:
                registra_lettura()
            return {
                "completata": True,
                "materiale": tipo,
                "id": identificativo,
                "titolo": titolo,
                "contenuto": contenuto,
                "dettagli": dettagli,
                "operazione": operazione,
            }
        return None

    @_sincronizzato
    def elenca_attivita_isola(self, limite: int = 100) -> list[dict[str, Any]]:
        """Legge fino a N record validi, ampliando la coda se necessario."""
        try:
            massimo = max(1, min(int(limite), 500))
        except (TypeError, ValueError):
            massimo = 100
        percorso = self.registro_attivita_isola
        try:
            stat = percorso.stat()
        except FileNotFoundError:
            self._cache_attivita_isola_firma = None
            self._cache_attivita_isola_limite = massimo
            self._cache_attivita_isola_record = []
            return []
        firma = (stat.st_mtime_ns, stat.st_size)
        if (
            firma == self._cache_attivita_isola_firma
            and massimo == self._cache_attivita_isola_limite
        ):
            return [dict(voce) for voce in self._cache_attivita_isola_record[::-1]]
        risultati = []
        righe_da_leggere = massimo
        while True:
            righe = _ultime_righe_file(percorso, righe_da_leggere)
            risultati = []
            for linea in righe:
                if not linea.strip():
                    continue
                try:
                    voce = json.loads(linea)
                except json.JSONDecodeError:
                    continue
                if (
                    isinstance(voce, dict)
                    and voce.get("timestamp")
                    and voce.get("operazione")
                ):
                    risultati.append(voce)
            # Se il blocco contiene già abbastanza record validi, non
            # allarghiamo la lettura. Altrimenti continuiamo all'indietro
            # finché troviamo il limite richiesto o raggiungiamo l'inizio.
            if len(risultati) >= massimo or len(righe) < righe_da_leggere:
                break
            righe_da_leggere *= 2
        try:
            stat_dopo = percorso.stat()
        except FileNotFoundError:
            self._cache_attivita_isola_firma = None
            self._cache_attivita_isola_record = []
            return []
        if (stat_dopo.st_mtime_ns, stat_dopo.st_size) != firma:
            return [dict(voce) for voce in risultati[-massimo:][::-1]]
        risultati = risultati[-massimo:]
        self._cache_attivita_isola_firma = firma
        self._cache_attivita_isola_limite = massimo
        self._cache_attivita_isola_record = risultati
        return [dict(voce) for voce in risultati[::-1]]

    @property
    @_sincronizzato
    def in_lavorazione(self) -> Path:
        return self.radice / "In lavorazione"

    @property
    @_sincronizzato
    def archivio_racconti(self) -> Path:
        return self.radice / "Archivio"

    @property
    @_sincronizzato
    def giardino(self) -> Path:
        return self.radice / "Giardino"

    @property
    @_sincronizzato
    def suggestioni(self) -> Path:
        return self.giardino / "suggestioni"

    @property
    @_sincronizzato
    def collegamenti(self) -> Path:
        return self.giardino / "collegamenti"

    @property
    @_sincronizzato
    def sensazioni(self) -> Path:
        return self.giardino / "sensazioni"

    @property
    @_sincronizzato
    def archivio_sensazioni(self) -> Path:
        return self.giardino / "sensazioni_archivio"

    @property
    @_sincronizzato
    def archivio_suggestioni(self) -> Path:
        return self.giardino / "archivio"

    @property
    @_sincronizzato
    def immagini(self) -> Path:
        return self.giardino / "immagini"

    @property
    @_sincronizzato
    def archivio_immagini(self) -> Path:
        return self.giardino / "immagini_archivio"

    @_sincronizzato
    def inizializza(self) -> dict[str, str]:
        """Crea soltanto la struttura di cartelle, senza sovrascrivere file."""
        cartelle = (
            self.radice,
            self.in_lavorazione,
            self.archivio_racconti,
            self.suggestioni,
            self.collegamenti,
            self.sensazioni,
            self.archivio_sensazioni,
            self.archivio_suggestioni,
            self.immagini,
            self.archivio_immagini,
        )
        for cartella in cartelle:
            cartella.mkdir(parents=True, exist_ok=True)
        return {nome: str(path) for nome, path in (
            ("radice", self.radice),
            ("in_lavorazione", self.in_lavorazione),
            ("archivio_racconti", self.archivio_racconti),
            ("suggestioni", self.suggestioni),
            ("collegamenti", self.collegamenti),
            ("sensazioni", self.sensazioni),
            ("archivio_sensazioni", self.archivio_sensazioni),
            ("archivio_suggestioni", self.archivio_suggestioni),
            ("immagini", self.immagini),
            ("archivio_immagini", self.archivio_immagini),
        )}

    @_sincronizzato
    def _cartella_racconto(self, identificativo: str) -> Path:
        chiave = str(identificativo or "").strip()
        if not re.fullmatch(r"[a-f0-9]{12}", chiave):
            raise ErroreGiardino("Identificativo racconto non valido.")
        for base in (self.in_lavorazione, self.archivio_racconti):
            if not base.exists():
                continue
            try:
                for cartella in base.iterdir():
                    if not cartella.is_dir():
                        continue
                    metadati = cartella / "metadati.json"
                    if not metadati.exists():
                        continue
                    try:
                        if _leggi_json(metadati).get("id") == chiave:
                            return cartella
                    except (ErroreGiardino, OSError) as exc:
                        _LOGGER.warning(
                            "Metadati di un racconto ignorati durante la ricerca (%s): %s",
                            metadati, exc,
                        )
            except OSError as exc:
                _LOGGER.warning(
                    "Cartella racconti non consultabile durante la ricerca (%s): %s",
                    base, exc,
                )
        raise FileNotFoundError(f"Racconto non trovato: {chiave}")

    @_sincronizzato
    def elenca_racconti(self, includi_archivio: bool = True) -> list[dict[str, Any]]:
        """Restituisce i metadati dei racconti, dal più aggiornato."""
        basi = [(self.in_lavorazione, False)]
        if includi_archivio:
            basi.append((self.archivio_racconti, True))
        risultati: list[dict[str, Any]] = []
        for base, archiviato in basi:
            if not base.is_dir():
                continue
            for cartella in sorted(base.iterdir(), key=lambda p: p.name.lower()):
                file_meta = cartella / "metadati.json"
                if not cartella.is_dir() or not file_meta.is_file():
                    continue
                try:
                    metadati = _leggi_json(file_meta)
                except (OSError, ErroreGiardino):
                    continue
                identificativo = str(metadati.get("id") or "")
                if not re.fullmatch(r"[a-f0-9]{12}", identificativo):
                    continue
                record = dict(metadati)
                record["archiviato"] = archiviato
                risultati.append(record)
        risultati.sort(
            key=lambda x: str(x.get("aggiornato_il") or x.get("creato_il") or ""),
            reverse=True,
        )
        return risultati

    @_sincronizzato
    def contesto_iniziativa_afk(self, limite: int = 8000) -> str:
        """Riepilogo compatto dei materiali creativi e visivi attivi."""
        stati_suggestione = {"NUOVA", "IN_MATURAZIONE", "RIELABORATA", "COLLEGATA"}
        suggestioni = [
            voce for voce in self.elenca_suggestioni(includi_archivio=False)
            if str(voce.get("stato") or "NUOVA").upper() in stati_suggestione
            and not str(voce.get("racconto_collegato") or "").strip()
        ]
        fasi_attive = {"INNESCO", "IDEAZIONE", "BOZZETTO", "SCRITTURA", "VALIDAZIONE"}
        racconti = []
        for voce in self.elenca_racconti(includi_archivio=False):
            fase = str(voce.get("fase") or voce.get("stato") or "").upper()
            revisione_pendente = (
                fase == "REVISIONE"
                and (
                    voce.get("revisione_richiesta") is True
                    or voce.get("revisione_da_valutare") is True
                )
            )
            if fase in fasi_attive or revisione_pendente:
                racconti.append(voce)

        ordine_fasi = {
            "REVISIONE": 0, "SCRITTURA": 1, "VALIDAZIONE": 2,
            "BOZZETTO": 3, "IDEAZIONE": 4, "INNESCO": 5,
        }
        racconti.sort(key=lambda voce: ordine_fasi.get(
            str(voce.get("fase") or voce.get("stato") or "").upper(), 6
        ))

        immagini = self.elenca_immagini(includi_archivio=False)
        righe = [
            "MATERIALE DISPONIBILE NEL GIARDINO (solo elementi attivi, non archiviati):",
            f"- Suggestioni sviluppabili: {len(suggestioni)}"
        ]
        for voce in suggestioni[:3]:
            titolo = str(voce.get("titolo") or "Suggestione senza titolo").strip()
            stato = str(voce.get("stato") or "NUOVA").upper()
            righe.append(f"  • {titolo[:90]} [{stato}]")
        righe.append(f"- Racconti da proseguire: {len(racconti)}")
        for voce in racconti:
            identificativo = str(voce.get("id") or "").strip()
            titolo = str(voce.get("titolo") or "Racconto senza titolo").strip()
            fase = str(voce.get("fase") or voce.get("stato") or "").upper()
            revisione_pendente = fase == "REVISIONE" and (
                voce.get("revisione_richiesta") is True
                or voce.get("revisione_da_valutare") is True
            )
            punto = str(
                voce.get("punto_ripresa") or voce.get("ultima_sezione_sviluppata") or ""
            ).strip()
            stato = " · REVISIONE PENDENTE" if revisione_pendente else ""
            ripresa = punto[:110] if punto else "non specificato"
            righe.append(
                f"  • ID {identificativo} | {titolo[:72]} [{fase}{stato}] | Ripresa: {ripresa}"
            )
        righe.append(f"- Immagini disponibili da osservare o rileggere: {len(immagini)}")
        for voce in immagini[:3]:
            titolo = str(voce.get("titolo") or "Immagine senza titolo").strip()
            stato = "osservata e annotata" if (
                str(voce.get("osservazione") or "").strip()
                and str(voce.get("impressione") or "").strip()
            ) else "ancora da osservare"
            righe.append(f"  • {titolo[:90]} [{stato}]")
        completati = [
            voce for voce in self.elenca_racconti(includi_archivio=True)
            if str(voce.get("fase") or voce.get("stato") or "").upper() == "COMPLETATO"
        ][:3]
        if not suggestioni and not racconti and not immagini:
            righe.append("- Nessuna suggestione, progetto narrativo o immagine attiva.")
        if completati:
            righe.append("- Racconti già completati di recente (solo riferimento, non riprendere):")
            for voce in completati:
                titolo = str(voce.get("titolo") or "Racconto senza titolo").strip()
                righe.append(f"  • {titolo[:90]} [COMPLETATO]")
        return "\n".join(righe)[:max(120, int(limite))]

    @_sincronizzato
    def elimina_racconto(self, identificativo: str) -> dict[str, str]:
        """Elimina definitivamente un solo progetto, identificato dal suo ID."""
        cartella = self._cartella_racconto(identificativo)
        radici_ammesse = {
            self.in_lavorazione.resolve(),
            self.archivio_racconti.resolve(),
        }
        if cartella.is_symlink() or cartella.parent.resolve() not in radici_ammesse:
            raise ErroreGiardino(
                "La cartella del racconto non si trova in una posizione eliminabile."
            )
        metadati = _leggi_json(cartella / "metadati.json")
        if str(metadati.get("id") or "") != str(identificativo).strip():
            raise ErroreGiardino("L'identificativo non corrisponde al progetto.")
        titolo = str(metadati.get("titolo") or "Racconto senza titolo")
        shutil.rmtree(cartella)
        return {"id": str(identificativo), "titolo": titolo}

    @_sincronizzato
    def firma_racconto(self, identificativo: str) -> tuple[tuple[str, int, int] | tuple[str, None, None], ...]:
        """Restituisce una firma rapida dei file che alimentano note e scaletta."""
        cartella = self._cartella_racconto(identificativo)
        firma = []
        for nome in ("metadati.json", "racconto.md", "appunti_Emi.md"):
            percorso = cartella / nome
            try:
                stat = percorso.stat()
                firma.append((nome, stat.st_mtime_ns, stat.st_size))
            except FileNotFoundError:
                firma.append((nome, None, None))
        return tuple(firma)

    @_sincronizzato
    def leggi_racconto(self, identificativo: str) -> dict[str, Any]:
        """Legge metadati, dossier di innesco e ideazione, manoscritto, diario e appunti di Emi."""
        cartella = self._cartella_racconto(identificativo)

        def leggi_opzionale(nome: str) -> str:
            percorso = cartella / nome
            return percorso.read_text(encoding="utf-8") if percorso.is_file() else ""

        manoscritto = leggi_opzionale("racconto.md")
        return {
            "metadati": _leggi_json(cartella / "metadati.json"),
            "innesco": leggi_opzionale("innesco.md"),
            "ideazione": leggi_opzionale("ideazione.md"),
            "manoscritto": manoscritto,
            "impronta_manoscritto": hashlib.sha256(
                manoscritto.encode("utf-8")
            ).hexdigest(),
            "diario": leggi_opzionale("diario_lavoro.md"),
            "note_emi": leggi_opzionale("appunti_Emi.md"),
        }

    @_sincronizzato
    def prepara_contesto_ripresa_racconto(
        self, identificativo: str
    ) -> dict[str, Any]:
        """Prepara la rilettura completa di un racconto in pausa, senza mutarlo.

        Restituisce manoscritto, diario, appunti di Emi, fase sospesa e punto
        di ripresa. Non cambia la fase, non scrive nel diario e non avvia
        alcuna generazione: il chiamante decide quando effettuare la ripresa.
        """
        dati = self.leggi_racconto(identificativo)
        metadati = dati["metadati"]
        fase_corrente = str(metadati.get("fase") or "").strip().upper()
        if fase_corrente != "PAUSA":
            raise ErroreGiardino(
                "La preparazione della ripresa richiede un racconto in pausa."
            )

        fase_precedente = str(
            metadati.get("fase_precedente") or "IDEAZIONE"
        ).strip().upper()
        if fase_precedente not in FASI_RACCONTO or fase_precedente in {
            "PAUSA", "COMPLETATO"
        }:
            fase_precedente = "IDEAZIONE"

        return {
            "id": str(metadati.get("id") or identificativo),
            "titolo": str(metadati.get("titolo") or "Senza titolo"),
            "stato": "PAUSA",
            "fase_da_riprendere": fase_precedente,
            "punto_ripresa": str(metadati.get("punto_ripresa") or "").strip(),
            "innesco": dati["innesco"],
            "ideazione": dati["ideazione"],
            "manoscritto": dati["manoscritto"],
            "diario": dati["diario"],
            "note_emi": dati["note_emi"],
            "ordine_rilettura": (
                "innesco", "ideazione", "manoscritto", "diario", "note_emi"
            ),
            "sola_lettura": True,
        }

    @_sincronizzato
    def aggiungi_nota_emi(self, identificativo: str, testo: str) -> dict[str, str]:
        """Registra un contributo immutabile e lo lascia in attesa di Isola."""
        nota = str(testo or "").strip()
        if not nota:
            raise ValueError("La nota non può essere vuota.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            percorso = cartella / "appunti_Emi.md"
            precedente = percorso.read_text(encoding="utf-8") if percorso.is_file() else ""
            timestamp = _ora_iso()
            nota_id = uuid.uuid4().hex
            impronta = hashlib.sha256(nota.encode("utf-8")).hexdigest()
            blocco = (
                f"## Nota di Emi · {timestamp}\n\n"
                f"<!-- nota_emi_id:{nota_id} -->\n\n{nota}\n"
            )
            registro = metadati.get("note_emi")
            if not isinstance(registro, list):
                registro = []
            registro.append({
                "id": nota_id, "timestamp": timestamp, "testo": nota,
                "impronta": impronta, "stato": "DA_ESAMINARE",
            })
            # Una nota ricevuta soddisfa l'eventuale richiesta precedente
            # di un contributo di Emi: il lavoro può proseguire mentre Isola
            # valuta autonomamente il contenuto.
            if metadati.get("prossimo_intervento_autoriale") == "chiedi_contributo_emi":
                metadati["prossimo_intervento_autoriale"] = "approfondisci"
            try:
                _scrivi_atomico(percorso, precedente.rstrip() + "\n\n" + blocco)
                metadati["note_emi"] = registro
                metadati["aggiornato_il"] = timestamp
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                _scrivi_atomico(percorso, precedente)
                raise
            return {"id": str(identificativo), "nota_id": nota_id, "timestamp": timestamp}

    @_sincronizzato
    def elenca_note_emi(self, identificativo: str, *, solo_pendenti: bool = False) -> list[dict[str, Any]]:
        """Restituisce le note di Emi con stato e decisione autoriale."""
        metadati = _leggi_json(self._cartella_racconto(identificativo) / "metadati.json")
        registro = metadati.get("note_emi")
        if not isinstance(registro, list):
            return []
        note = [dict(x) for x in registro if isinstance(x, dict) and x.get("id")]
        if solo_pendenti:
            note = [x for x in note if x.get("stato") == "DA_ESAMINARE"]
        return note

    @_sincronizzato
    def normalizza_attesa_contributo_dopo_note(self, identificativo: str) -> bool:
        """Rimuove una vecchia attesa di Emi quando il contributo è già arrivato."""
        with self._lock_suggestioni:
            percorso = self._cartella_racconto(identificativo) / "metadati.json"
            metadati = _leggi_json(percorso)
            registro = metadati.get("note_emi")
            if (
                metadati.get("prossimo_intervento_autoriale") != "chiedi_contributo_emi"
                or not isinstance(registro, list)
                or not any(isinstance(x, dict) and x.get("id") for x in registro)
            ):
                return False
            metadati["prossimo_intervento_autoriale"] = "approfondisci"
            metadati["aggiornato_il"] = _ora_iso()
            _scrivi_json(percorso, metadati)
            return True

    @_sincronizzato
    def aggiorna_stato_valutazione_nota_emi(
        self, identificativo: str, nota_id: str, *,
        stato: str, dettaglio: str = "",
    ) -> dict[str, Any]:
        """Registra lettura e stato operativo senza decidere l'esito autoriale."""
        stato = str(stato or "").strip().upper()
        ammessi = {"IN_CORSO", "NON_DISPONIBILE", "INTERROTTA"}
        if stato not in ammessi:
            raise ValueError("Stato della valutazione non valido.")
        with self._lock_suggestioni:
            percorso = self._cartella_racconto(identificativo) / "metadati.json"
            metadati = _leggi_json(percorso)
            registro = metadati.get("note_emi")
            if not isinstance(registro, list):
                raise ErroreGiardino("Registro delle note di Emi non disponibile.")
            voce = next(
                (x for x in registro if isinstance(x, dict) and x.get("id") == nota_id),
                None,
            )
            if not voce or voce.get("stato") != "DA_ESAMINARE":
                raise ErroreGiardino("La nota non è più in attesa di valutazione.")
            timestamp = _ora_iso()
            voce["letta_il"] = voce.get("letta_il") or timestamp
            voce["valutazione_stato"] = stato
            voce["valutazione_aggiornata_il"] = timestamp
            if stato == "IN_CORSO":
                voce.pop("dettaglio_valutazione", None)
            else:
                voce["dettaglio_valutazione"] = str(dettaglio or "").strip()[:1000]
            metadati["note_emi"] = registro
            metadati["aggiornato_il"] = timestamp
            _scrivi_json(percorso, metadati)
            return {
                "nota_id": nota_id, "stato": stato,
                "letta_il": voce["letta_il"], "timestamp": timestamp,
            }

    @_sincronizzato
    def applica_valutazione_nota_emi(
        self, identificativo: str, proposta: dict[str, Any],
    ) -> dict[str, Any]:
        """Conserva la decisione di Isola senza modificare la nota o il manoscritto."""
        if not isinstance(proposta, dict) or proposta.get("stato") != "VALUTAZIONE_NOTA_EMI_NON_SALVATA":
            raise ValueError("La valutazione della nota non è valida.")
        nota_id = str(proposta.get("nota_id") or "").strip()
        decisione = str(proposta.get("decisione") or "").strip().casefold()
        motivazione = str(proposta.get("motivazione") or "").strip()[:1400]
        ammesse = {"accogli", "discuti_con_emi", "mantieni_in_sospeso"}
        if not nota_id or decisione not in ammesse or not motivazione:
            raise ValueError("Decisione autoriale incompleta.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            registro = metadati.get("note_emi")
            if not isinstance(registro, list):
                raise ErroreGiardino("Registro delle note di Emi non disponibile.")
            voce = next((x for x in registro if isinstance(x, dict) and x.get("id") == nota_id), None)
            if not voce or voce.get("stato") != "DA_ESAMINARE":
                raise ErroreGiardino("La nota non è più in attesa o è già stata valutata.")
            if str(proposta.get("impronta") or "") != str(voce.get("impronta") or ""):
                raise ErroreGiardino("La valutazione non corrisponde al testo originale della nota.")
            timestamp = _ora_iso()
            voce.update({
                "stato": decisione.upper(), "decisione": decisione,
                "motivazione": motivazione, "valutata_il": timestamp,
                "valutazione_stato": "COMPLETATA",
                "valutazione_aggiornata_il": timestamp,
            })
            voce.pop("dettaglio_valutazione", None)
            intervento_corrente = metadati.get("prossimo_intervento_autoriale")
            if decisione == "accogli" and intervento_corrente == "chiedi_contributo_emi":
                metadati["prossimo_intervento_autoriale"] = "approfondisci"
            elif decisione == "discuti_con_emi" and intervento_corrente in {
                "chiedi_contributo_emi", "approfondisci"
            }:
                # Il confronto è una possibilità relazionale, non un gate di scrittura.
                metadati["prossimo_intervento_autoriale"] = "approfondisci"
            elif decisione == "mantieni_in_sospeso" and intervento_corrente in {
                "chiedi_contributo_emi", "approfondisci"
            }:
                metadati["prossimo_intervento_autoriale"] = "continua_scrittura"
            diario = cartella / "diario_lavoro.md"
            diario_corrente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
            blocco = (
                f"## {timestamp} · Valutazione della nota di Emi\n\n"
                f"ID nota: {nota_id}\nDecisione: {decisione}\n\n{motivazione}\n"
            )
            _scrivi_atomico(diario, diario_corrente.rstrip() + "\n\n" + blocco)
            try:
                metadati["note_emi"] = registro
                metadati["ultima_nota_emi_valutata"] = nota_id
                metadati["aggiornato_il"] = timestamp
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                _scrivi_atomico(diario, diario_corrente)
                raise
            return {"id": identificativo, "nota_id": nota_id, "decisione": decisione, "timestamp": timestamp}

    @_sincronizzato
    def concludi_confronto_note_emi(self, identificativo: str) -> dict[str, Any]:
        """Registra che Emi e Isola hanno affrontato le note in attesa di confronto."""
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso = cartella / "metadati.json"
            metadati = _leggi_json(percorso)
            registro = metadati.get("note_emi")
            if not isinstance(registro, list):
                raise ErroreGiardino("Registro delle note di Emi non disponibile.")
            pendenti = [
                x for x in registro
                if isinstance(x, dict) and x.get("decisione") == "discuti_con_emi"
                and x.get("stato") == "DISCUTI_CON_EMI"
            ]
            if not pendenti:
                raise ErroreGiardino("Non ci sono note in attesa di confronto.")
            timestamp = _ora_iso()
            for voce in pendenti:
                voce["stato"] = "CONFRONTO_COMPLETATO"
                voce["confronto_completato_il"] = timestamp
            if metadati.get("prossimo_intervento_autoriale") == "chiedi_contributo_emi":
                metadati["prossimo_intervento_autoriale"] = "approfondisci"
            metadati["note_emi"] = registro
            metadati["aggiornato_il"] = timestamp
            diario = cartella / "diario_lavoro.md"
            precedente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
            ids = ", ".join(str(x.get("id")) for x in pendenti)
            blocco = (
                f"## {timestamp} · Confronto con Emi concluso\n\n"
                f"Note affrontate: {ids}\n"
                "Il confronto è stato dichiarato concluso da Emi; la decisione autoriale originale resta conservata.\n"
            )
            _scrivi_atomico(diario, precedente.rstrip() + "\n\n" + blocco)
            try:
                _scrivi_json(percorso, metadati)
            except Exception:
                _scrivi_atomico(diario, precedente)
                raise
            return {"id": identificativo, "note": len(pendenti), "timestamp": timestamp}

    def _punteggio_conservazione_racconto(self, voce: dict[str, Any]) -> Optional[tuple[int, str]]:
        """Stima il valore già presente senza chiamate al modello."""
        identificativo = str(voce.get("id") or "").strip()
        fase = str(voce.get("fase") or voce.get("stato") or "").strip().upper()
        stato = str(voce.get("stato") or "").strip().upper()
        if (
            fase in {"INNESCO", "IDEAZIONE", "BOZZETTO", "BOZZA", "SCRITTURA", "REVISIONE", "VALIDAZIONE", "PAUSA"}
            or stato in {"IN_CORSO", "IN_PAUSA", "DA_RIPRENDERE", "BOZZA", "REVISIONE"}
            or not (voce.get("archiviato") or fase in {"COMPLETATO", "COMPLETO"})
        ):
            return None
        try:
            cartella = self._cartella_racconto(identificativo)
            testi = {}
            for nome in ("racconto.md", "ideazione.md", "innesco.md", "diario_lavoro.md"):
                percorso = cartella / nome
                testi[nome] = percorso.read_text(encoding="utf-8") if percorso.is_file() else ""
            versioni = cartella / "versioni"
            numero_versioni = sum(1 for p in versioni.glob("versione_*.md") if p.is_file()) if versioni.is_dir() else 0
        except (OSError, ErroreGiardino, ValueError):
            return None
        fonti = voce.get("fonti_utilizzate")
        numero_fonti = len(fonti) if isinstance(fonti, list) else 0
        note = voce.get("note_emi")
        numero_note = len(note) if isinstance(note, list) else 0
        punteggio = (
            len(testi["racconto.md"]) * 4
            + len(testi["ideazione.md"]) * 2
            + len(testi["innesco.md"])
            + len(testi["diario_lavoro.md"]) // 2
            + numero_versioni * 1200
            + numero_fonti * 2500
            + numero_note * 300
            + (1000 if fase in {"COMPLETATO", "COMPLETO"} else 0)
        )
        aggiornato = str(voce.get("aggiornato_il") or voce.get("creato_il") or "")
        return punteggio, aggiornato

    @_sincronizzato
    def _assicura_spazio_racconto(self) -> None:
        """Mantiene il tetto prima della creazione, senza sacrificare lavori attivi."""
        racconti = self.elenca_racconti(includi_archivio=True)
        while len(racconti) >= LIMITE_RACCONTI:
            candidati = []
            for voce in racconti:
                valutazione = self._punteggio_conservazione_racconto(voce)
                if valutazione is not None:
                    punteggio, aggiornato = valutazione
                    candidati.append((punteggio, aggiornato, voce))
            if not candidati:
                raise ErroreGiardino(
                    f"Limite di {LIMITE_RACCONTI} racconti raggiunto: nessun progetto completato o archiviato è eliminabile in sicurezza."
                )
            _, _, meno_rilevante = min(candidati, key=lambda x: (x[0], x[1]))
            eliminato = self.elimina_racconto(str(meno_rilevante.get("id") or ""))
            _LOGGER.info(
                "Limite racconti: eliminato definitivamente il progetto meno sviluppato %s (%s).",
                eliminato.get("id"), eliminato.get("titolo"),
            )
            racconti = self.elenca_racconti(includi_archivio=True)

    @_sincronizzato
    def crea_racconto(self, titolo: str) -> dict[str, str]:
        """Crea un progetto narrativo vuoto, pronto per l'ideazione."""
        self.inizializza()
        nome = str(titolo or "").strip()
        if not nome:
            raise ValueError("Il titolo del racconto non può essere vuoto.")
        self._assicura_spazio_racconto()
        identificativo = uuid.uuid4().hex[:12]
        cartella = self.in_lavorazione / f"{_slug(nome)}--{identificativo}"
        cartella.mkdir(parents=False, exist_ok=False)
        (cartella / "versioni").mkdir()
        ora = _ora_iso()
        _scrivi_json(cartella / "metadati.json", {
            "id": identificativo,
            "titolo": nome,
            "stato": "INNESCO",
            "fase": "INNESCO",
            "creato_il": ora,
            "aggiornato_il": ora,
        })
        _scrivi_atomico(
            cartella / "racconto.md",
            f"# {nome}\n\n",
        )
        _scrivi_atomico(
            cartella / "innesco.md",
            (
                f"# Innesco: {nome}\n\n"
                "## Nucleo iniziale\n\n"
                "Da esplorare durante l'ideazione autoriale di Isola.\n\n"
                "## Domande e possibilità aperte\n\n"
                "Da definire da Isola durante la prima fase di ideazione.\n"
            ),
        )
        _scrivi_atomico(
            cartella / "diario_lavoro.md",
            f"# Diario di bordo: {nome}\n\n",
        )
        _scrivi_atomico(
            cartella / "appunti_Emi.md",
            f"# Appunti di Emi: {nome}\n\n",
        )
        return {
            "id": identificativo,
            "titolo": nome,
            "cartella": str(cartella),
        }

    @_sincronizzato
    def aggiorna_metadati_racconto(
        self, identificativo: str, *, titolo: Optional[str] = None,
        descrizione: Optional[str] = None,
    ) -> dict[str, str]:
        """Aggiorna titolo e descrizione scelti da Isola senza spostare i file.

        L'ID del racconto resta stabile anche quando cambia il titolo: la
        cartella fisica non viene rinominata e i riferimenti già salvati
        continuano a funzionare.
        """
        cartella = self._cartella_racconto(identificativo)
        percorso_meta = cartella / "metadati.json"
        metadati = _leggi_json(percorso_meta)
        if titolo is not None:
            nome = str(titolo or "").strip()
            if not nome:
                raise ValueError("Il titolo del racconto non può essere vuoto.")
            nome = nome[:240]
            titolo_precedente = str(metadati.get("titolo") or "").strip()
            metadati["titolo"] = nome
            manoscritto = cartella / "racconto.md"
            if manoscritto.is_file():
                testo = manoscritto.read_text(encoding="utf-8")
                intestazione_precedente = f"# {titolo_precedente}"
                if testo.startswith(intestazione_precedente + "\n"):
                    testo = f"# {nome}" + testo[len(intestazione_precedente):]
                    _scrivi_atomico(manoscritto, testo)
        if descrizione is not None:
            metadati["descrizione"] = str(descrizione or "").strip()[:2000]
        timestamp = _ora_iso()
        metadati["aggiornato_il"] = timestamp
        _scrivi_json(percorso_meta, metadati)
        return {
            "id": str(identificativo),
            "titolo": str(metadati.get("titolo") or ""),
            "descrizione": str(metadati.get("descrizione") or ""),
            "aggiornato_il": timestamp,
        }

    @_sincronizzato
    def annota_diario_racconto(
        self, identificativo: str, testo: str, *, categoria: str = "riflessione",
    ) -> dict[str, str]:
        """Aggiunge una nota autoriale al diario senza alterare il manoscritto."""
        nota = str(testo or "").strip()
        if not nota:
            raise ValueError("L'annotazione del diario non può essere vuota.")
        tipo = str(categoria or "riflessione").strip().casefold()
        ammessi = {"ideazione", "decisione", "scrittura", "rilettura", "revisione", "validazione", "riflessione"}
        if tipo not in ammessi:
            raise ValueError(f"Categoria del diario non valida: {categoria}")
        cartella = self._cartella_racconto(identificativo)
        percorso = cartella / "diario_lavoro.md"
        precedente = percorso.read_text(encoding="utf-8") if percorso.is_file() else ""
        timestamp = _ora_iso()
        blocco = f"## {timestamp} · {tipo.title()}\n\n{nota}\n"
        _scrivi_atomico(percorso, precedente.rstrip() + "\n\n" + blocco)
        metadati = _leggi_json(cartella / "metadati.json")
        metadati["aggiornato_il"] = timestamp
        _scrivi_json(cartella / "metadati.json", metadati)
        return {"id": str(identificativo), "categoria": tipo, "timestamp": timestamp}

    @_sincronizzato
    def salva_racconto(
        self, identificativo: str, contenuto: str, *,
        impronta_attesa: Optional[str] = None,
    ) -> str:
        """Salva il manoscritto senza versioni automatiche e con rollback.

        Se il chiamante ha conservato l'hash del testo letto, può passarlo
        come impronta_attesa: un manoscritto cambiato nel frattempo non viene
        sovrascritto. Il parametro opzionale mantiene compatibili i chiamanti
        precedenti, che sono comunque protetti dal lock e dal rollback.
        """
        cartella = self._cartella_racconto(identificativo)
        percorso = cartella / "racconto.md"
        percorso_meta = cartella / "metadati.json"
        metadati = _leggi_json(percorso_meta)
        esisteva = percorso.is_file()
        precedente = percorso.read_text(encoding="utf-8") if esisteva else ""
        impronta_corrente = hashlib.sha256(precedente.encode("utf-8")).hexdigest()
        if impronta_attesa is not None:
            attesa = str(impronta_attesa).strip().lower()
            if not re.fullmatch(r"[a-f0-9]{64}", attesa):
                raise ValueError("Impronta manoscritto attesa non valida.")
            if attesa != impronta_corrente:
                raise ErroreGiardino(
                    "Salvataggio rifiutato: il manoscritto è cambiato dopo la lettura."
                )
        nuovo_contenuto = str(contenuto or "").replace("\r\n", "\n").replace("\r", "\n")
        _scrivi_atomico(percorso, nuovo_contenuto)
        if nuovo_contenuto != precedente:
            metadati["blocchi_sezione_manoscritto"] = []
            metadati["blocchi_sezione_impronta_manoscritto"] = hashlib.sha256(
                nuovo_contenuto.encode("utf-8")
            ).hexdigest()
            metadati["blocchi_sezione_invalidati"] = True
        metadati["aggiornato_il"] = _ora_iso()
        try:
            _scrivi_json(percorso_meta, metadati)
        except Exception as errore:
            try:
                if esisteva:
                    _scrivi_atomico(percorso, precedente)
                elif percorso.exists():
                    percorso.unlink()
            except Exception as rollback:
                raise ErroreGiardino(
                    "Aggiornamento metadati fallito e rollback del manoscritto non riuscito."
                ) from rollback
            raise errore
        return str(percorso)

    @_sincronizzato
    def applica_ideazione_racconto(
        self, contesto: dict[str, Any], proposta: dict[str, Any],
    ) -> dict[str, Any]:
        """Conserva il dossier ideativo e porta il progetto a BOZZETTO."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il progetto letto in sola lettura.")
        if not isinstance(proposta, dict) or proposta.get("stato") != "IDEAZIONE_NON_SALVATA":
            raise ValueError("La proposta di ideazione non è valida o è già stata applicata.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del progetto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        innesco = str(contesto.get("innesco") or "")
        contenuto = str(proposta.get("contenuto") or "").strip()
        motivazione = str(proposta.get("motivazione") or "").strip()[:1200]
        if (
            not identificativo or not titolo or not innesco.strip()
            or str(proposta.get("id") or "").strip() != identificativo
            or str(proposta.get("titolo") or "").strip() != titolo
            or not contenuto or len(contenuto) > 14000 or not motivazione
        ):
            raise ValueError("Dossier incompleto o riferito a un altro progetto.")
        impronta_innesco = hashlib.sha256(innesco.encode("utf-8")).hexdigest()
        impronta = hashlib.sha256(contenuto.encode("utf-8")).hexdigest()
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            fase = str(metadati.get("fase") or "").upper()
            corrente = (cartella / "innesco.md").read_text(encoding="utf-8")
            applicata = metadati.get("ideazione_applicata")
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or hashlib.sha256(corrente.encode("utf-8")).hexdigest() != impronta_innesco
            ):
                raise ErroreGiardino("Il progetto o il dossier di innesco è cambiato dopo la lettura.")
            if isinstance(applicata, dict) and applicata.get("impronta") == impronta:
                return {"id": identificativo, "titolo": titolo,
                        "fase": str(metadati.get("fase") or fase), "gia_applicata": True}
            if fase not in {"INNESCO", "IDEAZIONE"}:
                raise ErroreGiardino("Il progetto non è più nella fase di ideazione.")
            percorso = cartella / "ideazione.md"
            if percorso.exists():
                raise ErroreGiardino("Esiste già un dossier di ideazione: non verrà sovrascritto.")
            timestamp = _ora_iso()
            diario = cartella / "diario_lavoro.md"
            diario_corrente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
            annotazione = (
                f"## {timestamp} · Ideazione narrativa completata\n\n"
                f"{motivazione}\n\n"
                "Il dossier è conservato in ideazione.md. Il manoscritto non è stato modificato; "
                "il progetto passa a BOZZETTO.\n"
            )
            metadati["fase"] = "BOZZETTO"
            metadati["stato"] = "BOZZETTO"
            metadati["ideazione_applicata"] = {
                "impronta": impronta, "impronta_innesco": impronta_innesco,
                "applicata_il": timestamp,
            }
            metadati["aggiornato_il"] = timestamp
            try:
                _scrivi_atomico(percorso, contenuto.rstrip() + "\n")
                _scrivi_atomico(diario, diario_corrente.rstrip() + "\n\n" + annotazione)
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                _scrivi_atomico(diario, diario_corrente)
                try:
                    percorso.unlink()
                except OSError:
                    pass
                raise
            return {"id": identificativo, "titolo": titolo, "fase": "BOZZETTO",
                    "gia_applicata": False, "impronta": impronta, "caratteri": len(contenuto)}

    @_sincronizzato
    def applica_passaggio_racconto(
        self, contesto: dict[str, Any], proposta: dict[str, Any],
    ) -> dict[str, Any]:
        """Aggiunge un passaggio e aggiorna la scaletta solo sul contesto letto."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il manoscritto letto in sola lettura.")
        if not isinstance(proposta, dict) or proposta.get("stato") != "PASSAGGIO_NON_SALVATO":
            raise ValueError("La proposta narrativa non è valida o è già stata applicata.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        fase = str(meta_ctx.get("fase") or "").strip().upper()
        originale = str(contesto.get("manoscritto") or "")
        passaggio = str(proposta.get("testo") or "").replace("\r\n", "\n").replace("\r", "\n").strip()
        motivazione = str(proposta.get("motivazione") or "").strip()[:1200]
        punto = str(proposta.get("punto_ripresa") or "").strip()[:500]
        sezione = str(proposta.get("sezione_in_sviluppo") or "").strip()[:500]
        sezione_id = str(proposta.get("sezione_id") or "").strip()
        scaletta_raw = proposta.get("scaletta_narrativa")
        if (
            not identificativo or not titolo or fase not in {"BOZZETTO", "SCRITTURA"}
            or str(proposta.get("id") or "").strip() != identificativo
            or str(proposta.get("titolo") or "").strip() != titolo
            or not originale.strip() or not passaggio or len(passaggio) > 6000
            or not motivazione or not punto or not sezione or not sezione_id
            or not isinstance(scaletta_raw, list)
            or not 1 <= len(scaletta_raw) <= 16
        ):
            raise ValueError("Passaggio o scaletta narrativa incompleti.")
        scaletta: list[dict[str, str]] = []
        ids_scaletta: set[str] = set()
        for voce in scaletta_raw:
            if not isinstance(voce, dict):
                raise ValueError("Una voce della scaletta narrativa non è valida.")
            voce_id = str(voce.get("id") or "").strip()
            voce_titolo = str(voce.get("titolo") or "").strip()[:140]
            stato = str(voce.get("stato") or "").strip().upper()
            sintesi = str(voce.get("sintesi") or "").strip()[:700]
            if (
                not voce_id or len(voce_id) > 40
                or not all(c.isalnum() or c in "_-" for c in voce_id)
                or voce_id in ids_scaletta or not voce_titolo
                or stato not in STATI_SCALLETTA_RACCONTO
                or (stato != "DA_SCRIVERE" and len(sintesi) < 40)
            ):
                raise ValueError("La scaletta contiene una parte incompleta o non valida.")
            ids_scaletta.add(voce_id)
            scaletta.append({
                "id": voce_id, "titolo": voce_titolo,
                "stato": stato, "sintesi": sintesi,
            })
        parte_corrente = next((x for x in scaletta if x["id"] == sezione_id), None)
        if parte_corrente is None or parte_corrente["stato"] == "DA_SCRIVERE":
            raise ValueError("La parte sviluppata non è identificata nella scaletta aggiornata.")
        scaletta_precedente = meta_ctx.get("scaletta_narrativa")
        if isinstance(scaletta_precedente, list):
            sviluppate_precedenti = {
                str(x.get("id") or "") for x in scaletta_precedente
                if isinstance(x, dict)
                and str(x.get("stato") or "").upper() != "DA_SCRIVERE"
                and str(x.get("id") or "").strip()
            }
            if not sviluppate_precedenti.issubset(ids_scaletta):
                raise ValueError("La nuova scaletta non conserva la memoria delle parti già sviluppate.")
        if passaggio in originale:
            raise ErroreGiardino("Il passaggio proposto è già presente nel manoscritto.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            percorso_testo = cartella / "racconto.md"
            diario = cartella / "diario_lavoro.md"
            metadati = _leggi_json(percorso_meta)
            corrente = percorso_testo.read_text(encoding="utf-8")
            fase_corrente = str(metadati.get("fase") or "").upper()
            scaletta_corrente = metadati.get("scaletta_narrativa")
            if not isinstance(scaletta_corrente, list):
                scaletta_corrente = []
            scaletta_contesto = meta_ctx.get("scaletta_narrativa")
            if not isinstance(scaletta_contesto, list):
                scaletta_contesto = []
            impronta_scaletta_corrente = hashlib.sha256(json.dumps(
                scaletta_corrente, ensure_ascii=False, sort_keys=True
            ).encode("utf-8")).hexdigest()
            impronta_scaletta_contesto = hashlib.sha256(json.dumps(
                scaletta_contesto, ensure_ascii=False, sort_keys=True
            ).encode("utf-8")).hexdigest()
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or fase_corrente not in {"BOZZETTO", "SCRITTURA"}
                or corrente != originale
                or impronta_scaletta_corrente != impronta_scaletta_contesto
            ):
                raise ErroreGiardino(
                    "Il racconto o la scaletta sono cambiati dopo la lettura; il passaggio non è stato applicato."
                )
            versione = self.crea_versione_racconto(
                identificativo, nota="Manoscritto precedente alla nuova stesura di Isola."
            )
            percorso_snapshot = Path(versione["percorso"])
            percorso_nota_snapshot = percorso_snapshot.with_name(
                percorso_snapshot.stem + ".nota.md"
            )
            base_testo = corrente.rstrip()
            inizio_passaggio = len(base_testo) + 2
            fine_passaggio = inizio_passaggio + len(passaggio)
            nuovo = base_testo + "\n\n" + passaggio + "\n"
            impronta_corrente = hashlib.sha256(corrente.encode("utf-8")).hexdigest()
            blocchi_precedenti = metadati.get("blocchi_sezione_manoscritto")
            if (
                not isinstance(blocchi_precedenti, list)
                or metadati.get("blocchi_sezione_impronta_manoscritto") != impronta_corrente
            ):
                blocchi_precedenti = []
            blocchi_sezione = []
            identita_blocchi = set()
            intervalli_accettati = []
            for blocco in blocchi_precedenti:
                if not isinstance(blocco, dict):
                    continue
                inizio = blocco.get("inizio")
                fine = blocco.get("fine")
                identificativo_blocco = str(blocco.get("id") or "").strip()
                progressivo_blocco = blocco.get("progressivo")
                if (
                    type(progressivo_blocco) is not int or progressivo_blocco <= 0
                    or type(inizio) is not int
                    or type(fine) is not int
                    or not 0 <= inizio < fine <= len(base_testo)
                    or not identificativo_blocco
                    or hashlib.sha256(
                        corrente[inizio:fine].encode("utf-8")
                    ).hexdigest() != str(blocco.get("impronta") or "")
                ):
                    continue
                chiave_blocco = (identificativo_blocco, progressivo_blocco)
                # Mantiene il primo riferimento valido in ordine storico;
                # duplicati e intervalli parzialmente sovrapposti non passano.
                if chiave_blocco in identita_blocchi or any(
                    inizio < fine_accettata and fine > inizio_accettato
                    for inizio_accettato, fine_accettata in intervalli_accettati
                ):
                    continue
                identita_blocchi.add(chiave_blocco)
                blocchi_sezione.append(dict(blocco))
                intervalli_accettati.append((inizio, fine))
            nuovo_progressivo = max(
                (
                    blocco["progressivo"] for blocco in blocchi_sezione
                    if str(blocco.get("id") or "").strip() == sezione_id
                    and type(blocco.get("progressivo")) is int
                    and blocco["progressivo"] > 0
                ),
                default=0,
            ) + 1
            blocchi_sezione.append({
                "id": sezione_id,
                "titolo": sezione,
                "inizio": inizio_passaggio,
                "fine": fine_passaggio,
                "impronta": hashlib.sha256(passaggio.encode("utf-8")).hexdigest(),
                "progressivo": nuovo_progressivo,
            })
            diario_esisteva = diario.is_file()
            diario_corrente = diario.read_text(encoding="utf-8") if diario_esisteva else ""
            metadati_precedenti = percorso_meta.read_text(encoding="utf-8")
            timestamp = _ora_iso()
            annotazione = (
                f"## {timestamp} · Scrittura\n\n"
                f"Isola ha aggiunto un nuovo passaggio al manoscritto. Versione precedente conservata: {versione['numero']}.\n\n"
                f"Parte sviluppata: {sezione} (ID: {sezione_id})\n\n"
                f"Motivazione autoriale: {motivazione}\n\nPunto di ripresa: {punto}\n\n"
                f"Scaletta narrativa aggiornata: {len(scaletta)} parti.\n"
            )
            metadati["fase"] = "SCRITTURA"
            metadati["stato"] = "SCRITTURA"
            metadati["punto_ripresa"] = punto
            metadati["ultima_sezione_sviluppata"] = sezione
            metadati["ultima_sezione_id_sviluppata"] = sezione_id
            metadati["scaletta_narrativa"] = scaletta
            metadati["scaletta_versione"] = 1
            metadati["scaletta_aggiornata_il"] = timestamp
            metadati["blocchi_sezione_manoscritto"] = blocchi_sezione
            metadati["blocchi_sezione_impronta_manoscritto"] = hashlib.sha256(
                nuovo.encode("utf-8")
            ).hexdigest()
            metadati["blocchi_sezione_invalidati"] = False
            metadati["ultima_versione"] = versione["numero"]
            metadati["aggiornato_il"] = timestamp
            try:
                _scrivi_atomico(percorso_testo, nuovo)
                _scrivi_atomico(
                    diario, diario_corrente.rstrip() + "\n\n" + annotazione
                )
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                try:
                    _scrivi_atomico(percorso_testo, corrente)
                    if diario_esisteva:
                        _scrivi_atomico(diario, diario_corrente)
                    elif diario.exists():
                        diario.unlink()
                    _scrivi_atomico(percorso_meta, metadati_precedenti)
                    percorso_snapshot.unlink(missing_ok=True)
                    percorso_nota_snapshot.unlink(missing_ok=True)
                except Exception as rollback:
                    raise ErroreGiardino(
                        "Aggiornamento della scaletta fallito e rollback incompleto."
                    ) from rollback
                raise
            return {
                "id": identificativo, "titolo": titolo,
                "versione_precedente": versione["numero"],
                "fase": "SCRITTURA", "punto_ripresa": punto,
                "sezione_id": sezione_id,
                "parti_scaletta": len(scaletta),
                "caratteri_aggiunti": str(len(passaggio)),
            }


    @_sincronizzato
    def applica_riflessione_autoriale_racconto(
        self, contesto: dict[str, Any], proposta: dict[str, Any], *,
        episode_id: str = "",
    ) -> dict[str, Any]:
        """Conserva la riflessione e, se richiesta, registra atomicamente la validazione."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il manoscritto letto in sola lettura.")
        if not isinstance(proposta, dict) or proposta.get("stato") != "RIFLESSIONE_AUTORIALE_NON_SALVATA":
            raise ValueError("La riflessione non è valida o è già stata applicata.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        manoscritto = str(contesto.get("manoscritto") or "")
        riflessione = str(proposta.get("riflessione") or "").strip()
        punto = str(proposta.get("punto_ripresa") or "").strip()[:500]
        motivazione = str(proposta.get("motivazione") or "").strip()[:1200]
        decisione = str(proposta.get("prossima_azione") or "").strip().casefold()
        ammesse = {"continua_scrittura", "approfondisci", "mantieni_in_pausa", "chiedi_contributo_emi", "revisione", "richiedi_validazione_finale"}
        if (
            not identificativo or not titolo or not manoscritto.strip()
            or str(proposta.get("id") or "").strip() != identificativo
            or str(proposta.get("titolo") or "").strip() != titolo
            or not riflessione or len(riflessione) > 1800 or not motivazione
            or not punto or decisione not in ammesse
            or str(proposta.get("impronta_manoscritto") or "") != hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
            or not isinstance(meta_ctx.get("ultima_autovalutazione"), dict)
            or str(meta_ctx.get("ultima_autovalutazione", {}).get("impronta_manoscritto") or "") != hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
            or (decisione == "richiedi_validazione_finale" and (
                str(proposta.get("impronta_manoscritto") or "") != hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
                or str((meta_ctx.get("ultima_autovalutazione") or {}).get("decisione") or "") != "valida"
                or str((meta_ctx.get("ultima_autovalutazione") or {}).get("impronta_manoscritto") or "") != hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
            ))
        ):
            raise ValueError("Riflessione incompleta o riferita a un altro racconto.")
        impronta = hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            corrente = (cartella / "racconto.md").read_text(encoding="utf-8")
            fase = str(metadati.get("fase") or "").upper()
            valutazione_corrente = metadati.get("ultima_autovalutazione")
            valutazione_contesto = meta_ctx.get("ultima_autovalutazione")
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or fase not in {"SCRITTURA", "REVISIONE"}
                or hashlib.sha256(corrente.encode("utf-8")).hexdigest() != impronta
                or not isinstance(valutazione_corrente, dict)
                or not isinstance(valutazione_contesto, dict)
                or str(valutazione_corrente.get("impronta_manoscritto") or "") != impronta
                or hashlib.sha256(json.dumps(
                    valutazione_corrente, ensure_ascii=False, sort_keys=True
                ).encode("utf-8")).hexdigest() != hashlib.sha256(json.dumps(
                    valutazione_contesto, ensure_ascii=False, sort_keys=True
                ).encode("utf-8")).hexdigest()
            ):
                raise ErroreGiardino("Il manoscritto è cambiato dopo la riflessione; annotazione non applicata.")
            timestamp = _ora_iso()
            diario = cartella / "diario_lavoro.md"
            diario_corrente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
            metadati_precedenti = percorso_meta.read_text(encoding="utf-8")
            blocco = (
                f"## {timestamp} · Riflessione autoriale\n\n{riflessione}\n\n"
                f"Motivazione: {motivazione}\n\nProssima azione: {decisione}.\n"
                f"Punto di ripresa: {punto}\n"
            )
            metadati["ultima_riflessione_autoriale"] = {
                "timestamp": timestamp, "impronta_manoscritto": impronta,
                "riflessione": riflessione, "motivazione": motivazione,
                "prossima_azione": decisione, "punto_ripresa": punto,
            }
            metadati["prossimo_intervento_autoriale"] = decisione
            metadati["punto_ripresa"] = punto
            if decisione == "richiedi_validazione_finale":
                metadati["fase"] = "VALIDAZIONE"
                metadati["stato"] = "VALIDAZIONE"
                metadati["richiesta_validazione_finale"] = {
                    "timestamp": timestamp, "impronta_manoscritto": impronta,
                    "motivazione": motivazione, "riflessione": riflessione,
                }
            metadati["aggiornato_il"] = timestamp
            try:
                _scrivi_atomico(diario, diario_corrente.rstrip() + "\n\n" + blocco)
                _scrivi_json(percorso_meta, metadati)
                if decisione == "richiedi_validazione_finale":
                    self.registra_attivita_isola(
                        operazione="RICHIESTA_VALIDAZIONE_FINALE",
                        materiale="RACCONTO", identificativo=identificativo,
                        titolo=titolo,
                        esito="Isola ha richiesto la validazione finale; fase aggiornata a VALIDAZIONE.",
                        dettagli=motivazione + "\n" + riflessione,
                        episode_id=episode_id,
                    )
            except Exception:
                _scrivi_atomico(diario, diario_corrente)
                _scrivi_atomico(percorso_meta, metadati_precedenti)
                raise
            return {
                "id": identificativo, "titolo": titolo, "prossima_azione": decisione,
                "punto_ripresa": punto, "timestamp": timestamp,
                "fase": "VALIDAZIONE" if decisione == "richiedi_validazione_finale" else fase,
            }

    @_sincronizzato
    def registra_validazione_finale_racconto(
        self, contesto: dict[str, Any], valutazione: dict[str, Any], *,
        episode_id: str = "",
    ) -> dict[str, Any]:
        """Registra l'esito finale solo in VALIDAZIONE e sul testo corrente."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve un contesto del manoscritto in sola lettura.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        manoscritto = str(contesto.get("manoscritto") or "")
        if not identificativo or not titolo or not manoscritto.strip():
            raise ValueError("Contesto di validazione incompleto.")
        if not isinstance(valutazione, dict):
            raise ValueError("Esito della validazione non valido.")
        decisione = str(valutazione.get("decisione") or "").strip().casefold()
        motivazione = str(valutazione.get("motivazione") or "").strip()
        controlli = valutazione.get("controlli")
        criticita = valutazione.get("criticita")
        if decisione not in {"valida", "richiede_revisione"} or not motivazione:
            raise ValueError("La validazione deve contenere un esito e una motivazione.")
        impronta = hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
        if str(valutazione.get("impronta_manoscritto") or "") != impronta:
            raise ValueError("La validazione non è riferita al manoscritto effettivamente letto.")
        if not isinstance(controlli, list) or any(
            not str(voce).strip() for voce in controlli
        ):
            raise ValueError("La validazione finale deve riportare i controlli eseguiti.")
        controlli_testo = " ".join(str(voce) for voce in controlli).casefold()
        categorie_obbligatorie = (
            "struttura", "continuità", "coerenza", "personaggi", "voce", "conclusione"
        )
        if len(controlli) < 6 or any(
            categoria not in controlli_testo for categoria in categorie_obbligatorie
        ):
            raise ValueError("La validazione finale non copre tutti i controlli editoriali obbligatori.")
        if not isinstance(criticita, list) or any(
            not str(voce).strip() for voce in criticita
        ):
            raise ValueError("L'elenco delle criticità non è valido.")
        if decisione == "richiede_revisione" and not criticita:
            raise ValueError("Una validazione negativa deve indicare le criticità.")
        if decisione == "valida" and criticita:
            raise ValueError("Una validazione positiva non può conservare criticità aperte.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            percorso_testo = cartella / "racconto.md"
            corrente = percorso_testo.read_text(encoding="utf-8") if percorso_testo.is_file() else ""
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or str(metadati.get("fase") or "").upper() != "VALIDAZIONE"
                or hashlib.sha256(corrente.encode("utf-8")).hexdigest() != impronta
            ):
                raise ErroreGiardino(
                    "Il racconto è cambiato o non è in VALIDAZIONE; esito non registrato."
                )
            timestamp = _ora_iso()
            record = {
                "decisione": decisione,
                "motivazione": motivazione[:1600],
                "controlli": [str(x).strip()[:300] for x in controlli[:12]],
                "criticita": [str(x).strip()[:350] for x in criticita[:8]],
                "impronta_manoscritto": impronta,
                "validata_il": timestamp,
            }
            metadati["validazione_finale"] = record
            if decisione == "richiede_revisione":
                # La validazione finale negativa diventa una richiesta di
                # revisione consumabile dal worker e dal revisore già esistenti.
                # La critica ordinaria precedente non viene riutilizzata:
                # viene sostituita con un record riferito all'hash corrente.
                metadati["ultima_autovalutazione"] = {
                    "decisione": "richiede_revisione",
                    "motivazione": motivazione[:1400],
                    "punti_riusciti": [],
                    "criticita": [str(x).strip()[:350] for x in criticita[:5]],
                    "intervento_proposto": "; ".join(
                        str(x).strip() for x in criticita[:5]
                    )[:1200],
                    "impronta_manoscritto": impronta,
                    "valutato_il": timestamp,
                    "origine": "VALIDAZIONE_FINALE",
                }
                metadati["revisione_richiesta"] = True
                metadati["revisione_da_valutare"] = False
                metadati["prossimo_intervento_autoriale"] = "revisione"
                metadati["fase"] = "REVISIONE"
                metadati["stato"] = "REVISIONE"
            else:
                metadati["revisione_richiesta"] = False
                metadati["revisione_da_valutare"] = False
            metadati["aggiornato_il"] = timestamp
            percorso_attivita = self.registro_attivita_isola
            record_attivita = {
                "timestamp": timestamp,
                "operazione": "VALIDAZIONE_FINALE",
                "materiale": "RACCONTO",
                "id_materiale": identificativo[:80],
                "titolo": titolo[:240],
                "esito": decisione,
                "dettagli": (
                    motivazione + "\nControlli: "
                    + "; ".join(str(x).strip() for x in controlli[:12])
                    + "\nCriticità: "
                    + "; ".join(str(x).strip() for x in criticita[:8])
                )[:1600],
                "episode_id": str(episode_id or "").strip()[:80],
            }
            linea_attivita = json.dumps(
                record_attivita, ensure_ascii=False, sort_keys=True
            ) + "\n"
            metadati_precedenti = percorso_meta.read_text(encoding="utf-8")
            with self._lock_attivita:
                attivita_precedenti = (
                    percorso_attivita.read_text(encoding="utf-8")
                    if percorso_attivita.is_file() else ""
                )
                try:
                    _scrivi_json(percorso_meta, metadati)
                    _scrivi_atomico(percorso_attivita, attivita_precedenti + linea_attivita)
                except Exception:
                    _scrivi_atomico(percorso_meta, metadati_precedenti)
                    _scrivi_atomico(percorso_attivita, attivita_precedenti)
                    raise
            return {"id": identificativo, "decisione": decisione,
                    "impronta_manoscritto": impronta, "timestamp": timestamp}

    @_sincronizzato
    def applica_valutazione_manoscritto(
        self, contesto: dict[str, Any], valutazione: dict[str, Any],
    ) -> dict[str, Any]:
        """Registra l'autovalutazione solo se il manoscritto è ancora identico."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il manoscritto letto in sola lettura.")
        if not isinstance(valutazione, dict) or (
            valutazione.get("stato") != "VALUTAZIONE_MANOSCRITTO_NON_APPLICATA"
            or valutazione.get("richiede_applicazione_esplicita") is not True
        ):
            raise ValueError("La valutazione del manoscritto non è valida.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        manoscritto = str(contesto.get("manoscritto") or "")
        decisione = str(valutazione.get("decisione") or "").strip().casefold()
        if (
            not identificativo or not titolo or not manoscritto.strip()
            or str(valutazione.get("id") or "").strip() != identificativo
            or str(valutazione.get("titolo") or "").strip() != titolo
            or decisione not in {"valida", "richiede_revisione"}
            or not str(valutazione.get("motivazione") or "").strip()
        ):
            raise ValueError("Valutazione incompleta o riferita a un altro racconto.")
        impronta = hashlib.sha256(manoscritto.encode("utf-8")).hexdigest()
        if str(valutazione.get("impronta_manoscritto") or "") != impronta:
            raise ValueError("La valutazione non è riferita al manoscritto effettivamente letto.")
        ambito_intervento = str(valutazione.get("ambito_intervento") or "").strip().casefold()
        sezione_id = str(valutazione.get("sezione_id") or "").strip()
        blocco_progressivo = valutazione.get("blocco_progressivo")
        if decisione == "richiede_revisione":
            if ambito_intervento not in {"mirata", "integrale"}:
                raise ValueError("La revisione richiesta non specifica un ambito autoriale valido.")
            if ambito_intervento == "mirata":
                blocchi = meta_ctx.get("blocchi_sezione_manoscritto")
                bersagli = [
                    b for b in (blocchi if isinstance(blocchi, list) else [])
                    if isinstance(b, dict)
                    and str(b.get("id") or "").strip() == sezione_id
                    and type(b.get("progressivo")) is int and b.get("progressivo") > 0
                    and b.get("progressivo") == blocco_progressivo
                    and type(b.get("inizio")) is int and type(b.get("fine")) is int
                    and 0 <= b["inizio"] < b["fine"] <= len(manoscritto)
                    and hashlib.sha256(manoscritto[b["inizio"]:b["fine"]].encode("utf-8")).hexdigest()
                    == str(b.get("impronta") or "")
                ]
                if (
                    not sezione_id or type(blocco_progressivo) is not int
                    or blocco_progressivo <= 0
                    or meta_ctx.get("blocchi_sezione_invalidati") is True
                    or len(bersagli) != 1
                ):
                    raise ValueError("Il blocco scelto da Isola non è univocamente verificabile.")
            else:
                sezione_id = ""
                blocco_progressivo = None
        else:
            ambito_intervento = ""
            sezione_id = ""
            blocco_progressivo = None
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            corrente = (cartella / "racconto.md").read_text(encoding="utf-8")
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or str(metadati.get("fase") or "").upper() not in {"BOZZETTO", "SCRITTURA"}
                or hashlib.sha256(corrente.encode("utf-8")).hexdigest() != impronta
            ):
                raise ErroreGiardino(
                    "Il manoscritto è cambiato dopo la rilettura; la valutazione non è stata applicata."
                )
            timestamp = _ora_iso()
            punti = [str(x).strip()[:350] for x in valutazione.get("punti_riusciti", []) if str(x).strip()][:5]
            criticita = [str(x).strip()[:350] for x in valutazione.get("criticita", []) if str(x).strip()][:5]
            intervento = str(valutazione.get("intervento_proposto") or "").strip()[:1200]
            record = {
                "decisione": decisione,
                "motivazione": str(valutazione.get("motivazione") or "").strip()[:1400],
                "punti_riusciti": punti,
                "criticita": criticita,
                "intervento_proposto": intervento,
                "impronta_manoscritto": impronta,
                "valutato_il": timestamp,
            }
            record["ambito_intervento"] = ambito_intervento
            record["sezione_id"] = sezione_id
            record["blocco_progressivo"] = blocco_progressivo
            metadati["ultima_autovalutazione"] = record
            metadati["revisione_richiesta"] = decisione == "richiede_revisione"
            if decisione == "richiede_revisione":
                metadati["fase"] = "REVISIONE"
                metadati["stato"] = "REVISIONE"
            metadati["aggiornato_il"] = timestamp
            diario = cartella / "diario_lavoro.md"
            diario_esisteva = diario.is_file()
            diario_precedente = diario.read_text(encoding="utf-8") if diario_esisteva else ""
            meta_precedenti = percorso_meta.read_text(encoding="utf-8")
            elenco_riusciti = "\n".join(f"- {x}" for x in punti) or "- Nessun elemento specifico annotato."
            elenco_criticita = "\n".join(f"- {x}" for x in criticita) or "- Nessuna criticità sostanziale rilevata."
            annotazione = (
                f"## {timestamp} · Rilettura critica\n\n"
                f"Esito: {decisione}.\n\n"
                f"Motivazione: {record['motivazione']}\n\n"
                f"Punti riusciti:\n{elenco_riusciti}\n\n"
                f"Criticità:\n{elenco_criticita}\n\n"
                f"Intervento proposto: {intervento or 'Nessuno.'}\n"
                f"Ambito scelto da Isola: {record['ambito_intervento']}."
                + (f" Parte: {record['sezione_id']}." if record["sezione_id"] else "")
            )
            try:
                _scrivi_atomico(diario, diario_precedente.rstrip() + "\n\n" + annotazione)
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                try:
                    _scrivi_atomico(percorso_meta, meta_precedenti)
                    if diario_esisteva:
                        _scrivi_atomico(diario, diario_precedente)
                    elif diario.exists():
                        diario.unlink()
                except Exception as rollback:
                    raise ErroreGiardino(
                        "Registrazione della rilettura fallita e rollback incompleto."
                    ) from rollback
                raise
            return {
                "id": identificativo, "titolo": titolo, "decisione": decisione,
                "punti_riusciti": punti, "criticita": criticita,
                "intervento_proposto": intervento, "impronta_manoscritto": impronta,
                "timestamp": timestamp,
            }


    @_sincronizzato
    def applica_revisione_manoscritto(
        self, contesto: dict[str, Any], proposta: dict[str, Any],
    ) -> dict[str, Any]:
        """Applica una revisione solo sulla critica pendente e sul testo invariato."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il manoscritto letto in sola lettura.")
        if not isinstance(proposta, dict) or (
            proposta.get("stato") != "REVISIONE_MANOSCRITTO_NON_SALVATA"
            or proposta.get("richiede_salvataggio_esplicito") is not True
        ):
            raise ValueError("La proposta di revisione non è valida o è già stata applicata.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        originale = str(contesto.get("manoscritto") or "")
        nuovo = str(proposta.get("contenuto_revisionato") or "").replace("\r\n", "\n").replace("\r", "\n").strip()
        prima_riga = nuovo.splitlines()[0].strip() if nuovo.splitlines() else ""
        motivazione = str(proposta.get("motivazione_revisione") or "").strip()[:1400]
        preservati = proposta.get("elementi_preservati")
        valutazione = meta_ctx.get("ultima_autovalutazione")
        if not isinstance(valutazione, dict):
            raise ValueError("Non esiste una valutazione critica da affrontare.")
        impronta = hashlib.sha256(originale.encode("utf-8")).hexdigest()
        if str(valutazione.get("impronta_manoscritto") or "") != impronta:
            raise ValueError("La critica non è riferita al manoscritto da revisionare.")
        impronta_valutazione = hashlib.sha256(json.dumps(
            valutazione, ensure_ascii=False, sort_keys=True
        ).encode("utf-8")).hexdigest()
        if (
            not identificativo or not titolo or not originale.strip() or not nuovo
            or str(proposta.get("id") or "").strip() != identificativo
            or str(proposta.get("titolo") or "").strip() != titolo
            or str(proposta.get("impronta_manoscritto") or "") != impronta
            or str(proposta.get("impronta_valutazione") or "") != impronta_valutazione
        ):
            raise ValueError("La proposta non corrisponde al manoscritto o alla valutazione letti.")
        if (
            valutazione.get("decisione") != "richiede_revisione"
            or meta_ctx.get("revisione_richiesta") is not True
            or str(meta_ctx.get("fase") or "").upper() != "REVISIONE"
            or not motivazione or not isinstance(preservati, list) or not preservati
            or nuovo == originale.strip() or len(nuovo) < 120 or len(nuovo) > 20000
            or prima_riga != f"# {titolo}"
        ):
            raise ValueError("La revisione non supera i controlli di completezza.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            percorso_testo = cartella / "racconto.md"
            corrente = percorso_testo.read_text(encoding="utf-8")
            valutazione_corrente = metadati.get("ultima_autovalutazione")
            impronta_valutazione_corrente = hashlib.sha256(json.dumps(
                valutazione_corrente, ensure_ascii=False, sort_keys=True
            ).encode("utf-8")).hexdigest() if isinstance(valutazione_corrente, dict) else ""
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or str(metadati.get("fase") or "").upper() != "REVISIONE"
                or metadati.get("revisione_richiesta") is not True
                or hashlib.sha256(corrente.encode("utf-8")).hexdigest() != impronta
                or impronta_valutazione_corrente != impronta_valutazione
                or not isinstance(valutazione_corrente, dict)
                or valutazione_corrente.get("decisione") != "richiede_revisione"
                or str(valutazione_corrente.get("impronta_manoscritto") or "") != impronta
            ):
                raise ErroreGiardino("Manoscritto o valutazione cambiati; revisione non applicata.")
            versione = self.crea_versione_racconto(
                identificativo, nota="Versione precedente alla revisione autoriale del Passaggio 71."
            )
            percorso_snapshot = Path(versione["percorso"])
            percorso_nota_snapshot = percorso_snapshot.with_name(
                percorso_snapshot.stem + ".nota.md"
            )
            snapshot_coerente = False
            try:
                snapshot_coerente = (
                    percorso_snapshot.is_file()
                    and percorso_snapshot.read_text(encoding="utf-8") == corrente
                )
            except (OSError, UnicodeError):
                # Anche uno snapshot illeggibile è un residuo non verificabile:
                # va rimosso insieme alla nota, senza avviare la revisione.
                snapshot_coerente = False
            if not snapshot_coerente:
                errori_pulizia_snapshot = []
                for residuo in (percorso_snapshot, percorso_nota_snapshot):
                    try:
                        residuo.unlink(missing_ok=True)
                    except OSError as exc:
                        errori_pulizia_snapshot.append((residuo.name, exc))
                if errori_pulizia_snapshot:
                    dettagli_errori = "; ".join(
                        f"{nome}: {errore}"
                        for nome, errore in errori_pulizia_snapshot
                    )
                    raise ErroreGiardino(
                        "Snapshot non coerente; pulizia dei residui incompleta. "
                        f"Errori: {dettagli_errori}"
                    ) from errori_pulizia_snapshot[0][1]
                raise ErroreGiardino(
                    "Lo snapshot non coincide con il manoscritto verificato; revisione annullata."
                )
            timestamp = _ora_iso()
            diario = cartella / "diario_lavoro.md"
            diario_esisteva = diario.is_file()
            diario_corrente = diario.read_text(encoding="utf-8") if diario_esisteva else ""
            elenco = "\n".join(f"- {str(x)[:350]}" for x in preservati[:8])
            annotazione = (
                f"## {timestamp} · Revisione autoriale\n\n"
                f"Isola ha revisionato integralmente il manoscritto. Versione precedente conservata: {versione['numero']}.\n\n"
                f"Motivazione: {motivazione}\n\nElementi preservati:\n{elenco}\n\n"
                "La revisione è in attesa di rilettura comparativa e non costituisce validazione.\n"
            )
            metadati["revisione_richiesta"] = False
            metadati["revisione_da_valutare"] = True
            metadati["ultima_revisione"] = {
                "versione_precedente": versione["numero"],
                "impronta_originale": impronta,
                "impronta_nuova": hashlib.sha256((nuovo.rstrip() + "\n").encode("utf-8")).hexdigest(),
                "impronta_valutazione": impronta_valutazione,
                "motivazione": motivazione,
                "elementi_preservati": [str(x)[:350] for x in preservati[:8]],
                "revisionato_il": timestamp,
                "stato": "IN_ATTESA_DI_RILETTURA_COMPARATIVA",
            }
            metadati["ultima_versione"] = versione["numero"]
            metadati["blocchi_sezione_manoscritto"] = []
            metadati["blocchi_sezione_impronta_manoscritto"] = hashlib.sha256(
                (nuovo.rstrip() + "\n").encode("utf-8")
            ).hexdigest()
            metadati["blocchi_sezione_invalidati"] = True
            metadati["aggiornato_il"] = timestamp
            try:
                _scrivi_atomico(percorso_testo, nuovo.rstrip() + "\n")
                _scrivi_atomico(diario, diario_corrente.rstrip() + "\n\n" + annotazione)
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                try:
                    _scrivi_atomico(percorso_testo, corrente)
                    if diario_esisteva:
                        _scrivi_atomico(diario, diario_corrente)
                    elif diario.exists():
                        diario.unlink()
                    percorso_snapshot.unlink(missing_ok=True)
                    percorso_nota_snapshot.unlink(missing_ok=True)
                except Exception as rollback:
                    raise ErroreGiardino(
                        "Revisione fallita e rollback incompleto."
                    ) from rollback
                raise
            return {
                "id": identificativo, "titolo": titolo,
                "versione_precedente": versione["numero"],
                "fase": "REVISIONE", "stato": "IN_ATTESA_DI_RILETTURA_COMPARATIVA",
                "motivazione": motivazione,
                "elementi_preservati": [str(x)[:350] for x in preservati[:8]],
            }

    @_sincronizzato
    def applica_revisione_mirata_manoscritto(
        self, contesto: dict[str, Any], proposta: dict[str, Any],
    ) -> dict[str, Any]:
        """Sostituisce un solo blocco narrativo verificato, senza riscrivere il resto."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il manoscritto letto in sola lettura.")
        if not isinstance(proposta, dict) or proposta.get("stato") != "REVISIONE_MIRATA_NON_SALVATA":
            raise ValueError("La proposta di revisione mirata non è valida o è già stata applicata.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        originale = str(contesto.get("manoscritto") or "")
        valutazione = meta_ctx.get("ultima_autovalutazione")
        sezione_id = str(proposta.get("sezione_id") or "").strip()
        blocco_progressivo = proposta.get("blocco_progressivo")
        if type(blocco_progressivo) is not int or blocco_progressivo <= 0:
            raise ValueError("Il blocco da revisionare non è identificato.")
        if not isinstance(valutazione, dict) or valutazione.get("decisione") != "richiede_revisione":
            raise ValueError("Non esiste una critica pendente da affrontare.")
        impronta = hashlib.sha256(originale.encode("utf-8")).hexdigest()
        impronta_valutazione = hashlib.sha256(json.dumps(
            valutazione, ensure_ascii=False, sort_keys=True
        ).encode("utf-8")).hexdigest()
        if (
            not identificativo or not titolo or not originale
            or proposta.get("id") != identificativo or proposta.get("titolo") != titolo
            or proposta.get("impronta_manoscritto") != impronta
            or proposta.get("impronta_valutazione") != impronta_valutazione
            or valutazione.get("ambito_intervento") != "mirata"
            or valutazione.get("sezione_id") != sezione_id
            or valutazione.get("blocco_progressivo") != blocco_progressivo or not sezione_id
        ):
            raise ValueError("La proposta non corrisponde al manoscritto o alla decisione autoriale.")
        sostitutivo = (
            str(proposta.get("testo_sostitutivo") or "")
            .replace("\r\n", "\n").replace("\r", "\n").rstrip(" \t\n")
        )
        motivazione = str(proposta.get("motivazione_revisione") or "").strip()[:1400]
        preservati = proposta.get("elementi_preservati")
        if not sostitutivo.strip() or len(sostitutivo) > 6000 or not motivazione or not isinstance(preservati, list) or not preservati:
            raise ValueError("La proposta di revisione mirata è incompleta.")
        blocchi = meta_ctx.get("blocchi_sezione_manoscritto")
        if not isinstance(blocchi, list) or meta_ctx.get("blocchi_sezione_invalidati") is True:
            raise ErroreGiardino("I collegamenti alla scaletta non sono verificabili; revisione mirata non applicata.")
        bersagli = [
            b for b in blocchi if isinstance(b, dict)
            and str(b.get("id") or "").strip() == sezione_id
            and type(b.get("progressivo")) is int
            and b.get("progressivo") == blocco_progressivo
        ]
        if len(bersagli) != 1:
            raise ErroreGiardino("Il blocco scelto non è univoco; nessuna sostituzione applicata.")
        bersaglio = bersagli[0]
        inizio, fine = bersaglio.get("inizio"), bersaglio.get("fine")
        impronta_segmento = str(bersaglio.get("impronta") or "")
        if (
            type(inizio) is not int or type(fine) is not int or not 0 <= inizio < fine <= len(originale)
            or hashlib.sha256(originale[inizio:fine].encode("utf-8")).hexdigest() != impronta_segmento
            or proposta.get("impronta_segmento") != impronta_segmento
        ):
            raise ErroreGiardino("Il blocco narrativo è cambiato o non è verificabile; revisione non applicata.")
        nuovo = originale[:inizio] + sostitutivo + originale[fine:]
        if len(nuovo) > 20000:
            raise ValueError(
                "La revisione mirata supererebbe il limite di 20.000 caratteri; "
                "nessuna modifica è stata applicata."
            )
        if nuovo == originale:
            raise ValueError("La revisione proposta non modifica il blocco selezionato.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            percorso_testo = cartella / "racconto.md"
            diario = cartella / "diario_lavoro.md"
            metadati = _leggi_json(percorso_meta)
            corrente = percorso_testo.read_text(encoding="utf-8")
            valutazione_corrente = metadati.get("ultima_autovalutazione")
            impronta_valutazione_corrente = hashlib.sha256(json.dumps(
                valutazione_corrente, ensure_ascii=False, sort_keys=True
            ).encode("utf-8")).hexdigest() if isinstance(valutazione_corrente, dict) else ""
            if (
                corrente != originale or metadati.get("revisione_richiesta") is not True
                or str(metadati.get("fase") or "").upper() != "REVISIONE"
                or impronta_valutazione_corrente != impronta_valutazione
            ):
                raise ErroreGiardino("Manoscritto o valutazione cambiati; revisione mirata non applicata.")
            blocchi_correnti = metadati.get("blocchi_sezione_manoscritto")
            if (
                not isinstance(blocchi_correnti, list)
                or metadati.get("blocchi_sezione_invalidati") is True
            ):
                raise ErroreGiardino("I collegamenti alla scaletta sono cambiati; revisione mirata non applicata.")
            bersagli_correnti = [
                b for b in blocchi_correnti if isinstance(b, dict)
                and str(b.get("id") or "").strip() == sezione_id
                and type(b.get("progressivo")) is int
                and b.get("progressivo") == blocco_progressivo
            ]
            if len(bersagli_correnti) != 1:
                raise ErroreGiardino("Il blocco non è più univoco; revisione mirata non applicata.")
            bersaglio_corrente = bersagli_correnti[0]
            if any(
                bersaglio_corrente.get(k) != bersaglio.get(k)
                for k in ("inizio", "fine", "impronta")
            ):
                raise ErroreGiardino("Il riferimento del blocco è cambiato; revisione mirata non applicata.")
            blocchi = blocchi_correnti
            versione = self.crea_versione_racconto(
                identificativo, nota="Versione precedente alla revisione mirata autoriale."
            )
            snapshot = Path(versione["percorso"])
            nota_snapshot = snapshot.with_name(snapshot.stem + ".nota.md")
            snapshot_coerente = False
            try:
                snapshot_coerente = snapshot.is_file() and snapshot.read_text(encoding="utf-8") == corrente
            except (OSError, UnicodeError):
                snapshot_coerente = False
            if not snapshot_coerente:
                errori_pulizia = []
                for residuo in (snapshot, nota_snapshot):
                    try:
                        residuo.unlink(missing_ok=True)
                    except OSError as exc:
                        errori_pulizia.append(f"{residuo.name}: {exc}")
                dettaglio = "; ".join(errori_pulizia)
                raise ErroreGiardino(
                    "Lo snapshot non coincide con il manoscritto; revisione mirata annullata."
                    + (f" Pulizia incompleta: {dettaglio}" if dettaglio else "")
                )
            timestamp = _ora_iso()
            delta = len(sostitutivo) - (fine - inizio)
            candidati_blocchi = []
            for blocco in blocchi:
                if not isinstance(blocco, dict):
                    continue
                a, b = blocco.get("inizio"), blocco.get("fine")
                identificativo_blocco = str(blocco.get("id") or "").strip()
                progressivo_blocco = blocco.get("progressivo")
                if (
                    not identificativo_blocco or type(progressivo_blocco) is not int
                    or progressivo_blocco <= 0
                    or type(a) is not int or type(b) is not int or not 0 <= a < b <= len(originale)
                    or hashlib.sha256(originale[a:b].encode("utf-8")).hexdigest() != str(blocco.get("impronta") or "")
                ):
                    continue
                if identificativo_blocco == sezione_id and progressivo_blocco == blocco_progressivo:
                    copia = dict(blocco)
                    copia.update({
                        "inizio": inizio, "fine": inizio + len(sostitutivo),
                        "impronta": hashlib.sha256(sostitutivo.encode("utf-8")).hexdigest(),
                    })
                elif b <= inizio:
                    copia = dict(blocco)
                elif a >= fine:
                    copia = dict(blocco)
                    copia["inizio"], copia["fine"] = a + delta, b + delta
                else:
                    continue
                candidati_blocchi.append(copia)

            # Il blocco appena revisionato ha precedenza: riferimenti storici
            # duplicati o sovrapposti non devono farlo sparire dalla scaletta.
            candidati_blocchi.sort(key=lambda voce: (
                0 if (
                    str(voce.get("id") or "").strip() == sezione_id
                    and voce.get("progressivo") == blocco_progressivo
                ) else 1,
                voce["inizio"],
            ))
            blocchi_aggiornati = []
            identita_blocchi = set()
            intervalli_blocchi = []
            for blocco in candidati_blocchi:
                chiave = (str(blocco.get("id") or "").strip(), blocco.get("progressivo"))
                a, b = blocco["inizio"], blocco["fine"]
                if chiave in identita_blocchi or any(
                    a < fine_accettata and b > inizio_accettato
                    for inizio_accettato, fine_accettata in intervalli_blocchi
                ):
                    continue
                identita_blocchi.add(chiave)
                intervalli_blocchi.append((a, b))
                blocchi_aggiornati.append(blocco)
            blocchi_aggiornati.sort(key=lambda voce: voce["inizio"])
            if sum(
                1 for b in blocchi_aggiornati
                if str(b.get("id") or "").strip() == sezione_id
                and type(b.get("progressivo")) is int
                and b.get("progressivo") == blocco_progressivo
            ) != 1:
                errori_pulizia = []
                for residuo in (snapshot, nota_snapshot):
                    try:
                        residuo.unlink(missing_ok=True)
                    except OSError as exc:
                        errori_pulizia.append(f"{residuo.name}: {exc}")
                dettaglio = "; ".join(errori_pulizia)
                raise ErroreGiardino(
                    "Non è stato possibile aggiornare univocamente il riferimento della scaletta."
                    + (f" Pulizia snapshot incompleta: {dettaglio}" if dettaglio else "")
                )
            diario_esisteva = diario.is_file()
            diario_precedente = diario.read_text(encoding="utf-8") if diario_esisteva else ""
            meta_precedenti = percorso_meta.read_text(encoding="utf-8")
            preservati = [str(x).strip()[:350] for x in preservati if str(x).strip()][:8]
            annotazione = (
                f"## {timestamp} · Revisione autoriale mirata\n\n"
                f"Parte revisionata: {sezione_id}. Versione precedente conservata: {versione['numero']}.\n\n"
                f"Motivazione: {motivazione}\n\n"
                + "Elementi preservati:\n" + "\n".join(f"- {x}" for x in preservati)
                + "\n\nLa revisione attende la rilettura comparativa dell'intero manoscritto.\n"
            )
            metadati["revisione_richiesta"] = False
            metadati["revisione_da_valutare"] = True
            metadati["ultima_revisione"] = {
                "tipo": "MIRATA", "sezione_id": sezione_id,
                "versione_precedente": versione["numero"],
                "impronta_originale": impronta,
                "impronta_nuova": hashlib.sha256(nuovo.encode("utf-8")).hexdigest(),
                "impronta_valutazione": impronta_valutazione,
                "motivazione": motivazione, "elementi_preservati": preservati,
                "revisionato_il": timestamp, "stato": "IN_ATTESA_DI_RILETTURA_COMPARATIVA",
            }
            metadati["ultima_versione"] = versione["numero"]
            metadati["blocchi_sezione_manoscritto"] = blocchi_aggiornati
            metadati["blocchi_sezione_impronta_manoscritto"] = hashlib.sha256(nuovo.encode("utf-8")).hexdigest()
            metadati["blocchi_sezione_invalidati"] = False
            metadati["aggiornato_il"] = timestamp
            try:
                _scrivi_atomico(percorso_testo, nuovo)
                _scrivi_atomico(diario, diario_precedente.rstrip() + "\n\n" + annotazione)
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                try:
                    _scrivi_atomico(percorso_testo, corrente)
                    if diario_esisteva:
                        _scrivi_atomico(diario, diario_precedente)
                    elif diario.exists():
                        diario.unlink()
                    _scrivi_atomico(percorso_meta, meta_precedenti)
                    snapshot.unlink(missing_ok=True)
                    nota_snapshot.unlink(missing_ok=True)
                except Exception as rollback:
                    raise ErroreGiardino("Revisione mirata fallita e rollback incompleto.") from rollback
                raise
            return {
                "id": identificativo, "titolo": titolo, "sezione_id": sezione_id,
                "blocco_progressivo": blocco_progressivo,
                "versione_precedente": versione["numero"], "fase": "REVISIONE",
                "stato": "IN_ATTESA_DI_RILETTURA_COMPARATIVA", "motivazione": motivazione,
                "elementi_preservati": preservati,
            }

    @_sincronizzato
    def aggiorna_fase_racconto(
        self, identificativo: str, fase: str, nota: str = ""
    ) -> dict[str, str]:
        """Aggiorna la fase editoriale senza imporre un avanzamento lineare.

        La fase PAUSA è gestita da metti_racconto_in_pausa(), che richiede
        anche un punto di ripresa. COMPLETATO è uno stato esplicito, non
        viene dedotto dal contenuto o dal numero di revisioni.
        """
        nuova_fase = str(fase or "").strip().upper()
        if nuova_fase not in FASI_RACCONTO:
            raise ValueError(f"Fase del racconto non valida: {fase}")
        motivazione = str(nota or "").strip()
        cartella = self._cartella_racconto(identificativo)
        percorso_meta = cartella / "metadati.json"
        metadati = _leggi_json(percorso_meta)
        precedente = str(metadati.get("fase") or "IDEAZIONE").upper()
        if nuova_fase == "COMPLETATO":
            manoscritto_path = cartella / "racconto.md"
            if not manoscritto_path.is_file():
                raise ErroreGiardino("Impossibile completare: manoscritto assente.")
            manoscritto_corrente = manoscritto_path.read_text(encoding="utf-8")
            impronta_corrente = hashlib.sha256(manoscritto_corrente.encode("utf-8")).hexdigest()
            certificazione = metadati.get("validazione_finale")
            if (
                precedente != "VALIDAZIONE"
                or not isinstance(certificazione, dict)
                or certificazione.get("decisione") != "valida"
                or certificazione.get("impronta_manoscritto") != impronta_corrente
                or not str(certificazione.get("motivazione") or "").strip()
                or not str(certificazione.get("validata_il") or "").strip()
            ):
                raise ErroreGiardino(
                    "Completamento negato: serve una validazione finale positiva "
                    "riferita esattamente al manoscritto corrente."
                )
        if precedente == "PAUSA":
            raise ErroreGiardino(
                "Il racconto è in pausa: usa riprendi_racconto() prima di cambiare fase."
            )
        if precedente == "COMPLETATO" and nuova_fase != "COMPLETATO" and not motivazione:
            raise ValueError("Per riaprire un racconto completato indica una motivazione.")
        if precedente == nuova_fase and not motivazione:
            return {"id": str(identificativo), "fase": nuova_fase, "invariata": "true"}

        timestamp = _ora_iso()
        diario = cartella / "diario_lavoro.md"
        testo_diario = diario.read_text(encoding="utf-8") if diario.is_file() else ""
        riga = [f"## {timestamp} · Fase: {nuova_fase}", ""]
        if precedente != nuova_fase:
            riga.append(f"Fase precedente: {precedente}.")
        if motivazione:
            riga.extend(["", motivazione])
        _scrivi_atomico(diario, testo_diario.rstrip() + "\n\n" + "\n".join(riga) + "\n")

        metadati["fase"] = nuova_fase
        metadati["stato"] = nuova_fase
        metadati["aggiornato_il"] = timestamp
        _scrivi_json(percorso_meta, metadati)
        return {"id": str(identificativo), "fase": nuova_fase, "precedente": precedente}

    @_sincronizzato
    def metti_racconto_in_pausa(
        self, identificativo: str, punto_ripresa: str, motivo: str = ""
    ) -> dict[str, str]:
        """Sospende il lavoro conservando fase e punto esatto da cui ripartire."""
        punto = " ".join(str(punto_ripresa or "").split()).strip()
        if not punto:
            raise ValueError("Indica il punto da cui riprendere il lavoro.")
        cartella = self._cartella_racconto(identificativo)
        percorso_meta = cartella / "metadati.json"
        metadati = _leggi_json(percorso_meta)
        fase = str(metadati.get("fase") or "IDEAZIONE").upper()
        if fase == "PAUSA":
            raise ErroreGiardino("Il racconto è già in pausa.")
        if fase == "COMPLETATO":
            raise ErroreGiardino("Un racconto completato non può essere messo in pausa.")
        timestamp = _ora_iso()
        diario = cartella / "diario_lavoro.md"
        testo_diario = diario.read_text(encoding="utf-8") if diario.is_file() else ""
        dettagli = [f"## {timestamp} · Lavoro in pausa", "", f"Fase sospesa: {fase}.",
                    "", f"Punto di ripresa: {punto}"]
        if str(motivo or "").strip():
            dettagli.extend(["", str(motivo).strip()])
        _scrivi_atomico(diario, testo_diario.rstrip() + "\n\n" + "\n".join(dettagli) + "\n")
        metadati["fase_precedente"] = fase
        metadati["punto_ripresa"] = punto
        metadati["fase"] = "PAUSA"
        metadati["stato"] = "PAUSA"
        metadati["aggiornato_il"] = timestamp
        _scrivi_json(percorso_meta, metadati)
        return {"id": str(identificativo), "fase": "PAUSA", "fase_precedente": fase,
                "punto_ripresa": punto}

    @_sincronizzato
    def riprendi_racconto(
        self, identificativo: str, nota: str = ""
    ) -> dict[str, str]:
        """Riprende dalla fase sospesa e restituisce il punto di ripresa."""
        cartella = self._cartella_racconto(identificativo)
        percorso_meta = cartella / "metadati.json"
        metadati = _leggi_json(percorso_meta)
        if str(metadati.get("fase") or "").upper() != "PAUSA":
            raise ErroreGiardino("Il racconto non è in pausa.")
        fase = str(metadati.get("fase_precedente") or "IDEAZIONE").upper()
        if fase not in FASI_RACCONTO or fase in {"PAUSA", "COMPLETATO"}:
            fase = "IDEAZIONE"
        punto = str(metadati.get("punto_ripresa") or "").strip()
        timestamp = _ora_iso()
        diario = cartella / "diario_lavoro.md"
        testo_diario = diario.read_text(encoding="utf-8") if diario.is_file() else ""
        dettagli = [f"## {timestamp} · Lavoro ripreso", "", f"Fase ripristinata: {fase}."]
        if punto:
            dettagli.extend(["", f"Punto da cui riprendere: {punto}"])
        if str(nota or "").strip():
            dettagli.extend(["", str(nota).strip()])
        _scrivi_atomico(diario, testo_diario.rstrip() + "\n\n" + "\n".join(dettagli) + "\n")
        metadati["fase"] = fase
        metadati["stato"] = fase
        metadati["ultima_ripresa"] = punto
        if metadati.get("prossimo_intervento_autoriale") == "mantieni_in_pausa":
            metadati["prossimo_intervento_autoriale"] = "continua_scrittura"
        metadati.pop("fase_precedente", None)
        metadati.pop("punto_ripresa", None)
        metadati["aggiornato_il"] = timestamp
        _scrivi_json(percorso_meta, metadati)
        return {"id": str(identificativo), "fase": fase, "punto_ripresa": punto}


    @_sincronizzato
    def leggi_versione_racconto(
        self, identificativo: str, numero: str
    ) -> dict[str, str]:
        """Legge in sola lettura una versione storica dello stesso racconto."""
        chiave = str(numero or "").strip()
        if not re.fullmatch(r"\d{3,}", chiave):
            raise ValueError("Numero di versione non valido.")
        cartella = self._cartella_racconto(identificativo)
        percorso = cartella / "versioni" / f"versione_{chiave}.md"
        contenuto = percorso.read_text(encoding="utf-8")
        if not contenuto.strip():
            raise ErroreGiardino("La versione storica del manoscritto è vuota.")
        return {
            "id": str(identificativo),
            "numero": chiave,
            "contenuto": contenuto,
            "sola_lettura": True,
        }

    @_sincronizzato
    def applica_valutazione_comparativa_manoscritto(
        self,
        contesto: dict[str, Any],
        versione_precedente: dict[str, Any],
        valutazione: dict[str, Any],
    ) -> dict[str, Any]:
        """Registra il confronto una sola volta, senza riscrivere il manoscritto."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il manoscritto revisionato letto in sola lettura.")
        if not isinstance(versione_precedente, dict) or versione_precedente.get("sola_lettura") is not True:
            raise ValueError("Serve la versione precedente letta in sola lettura.")
        if not isinstance(valutazione, dict) or (
            valutazione.get("stato") != "CONFRONTO_REVISIONE_NON_APPLICATO"
            or valutazione.get("richiede_applicazione_esplicita") is not True
        ):
            raise ValueError("La valutazione comparativa non è valida.")
        meta_ctx = contesto.get("metadati")
        if not isinstance(meta_ctx, dict):
            raise ValueError("Metadati del racconto non disponibili.")
        identificativo = str(meta_ctx.get("id") or "").strip()
        titolo = str(meta_ctx.get("titolo") or "").strip()
        corrente = str(contesto.get("manoscritto") or "")
        precedente = str(versione_precedente.get("contenuto") or "")
        numero = str(versione_precedente.get("numero") or "").strip()
        revisione = meta_ctx.get("ultima_revisione")
        critica = meta_ctx.get("ultima_autovalutazione")
        decisione = str(valutazione.get("decisione") or "").strip().casefold()
        if (
            not identificativo or not titolo or not corrente.strip() or not precedente.strip()
            or str(versione_precedente.get("id") or "") != identificativo
            or str(valutazione.get("id") or "") != identificativo
            or str(valutazione.get("titolo") or "") != titolo
            or str(valutazione.get("versione_precedente") or "") != numero
            or decisione not in {"valida", "richiede_ulteriore_revisione"}
            or not str(valutazione.get("motivazione") or "").strip()
            or not str(valutazione.get("miglioramenti") or "").strip()
            or (decisione == "richiede_ulteriore_revisione"
                and not str(valutazione.get("criticita_residue") or "").strip())
            or not isinstance(revisione, dict) or not isinstance(critica, dict)
            or revisione.get("stato") != "IN_ATTESA_DI_RILETTURA_COMPARATIVA"
            or meta_ctx.get("revisione_da_valutare") is not True
            or str(revisione.get("versione_precedente") or "") != numero
        ):
            raise ValueError("Il confronto è incompleto o non corrisponde al racconto.")
        impronta_corrente = hashlib.sha256(corrente.encode("utf-8")).hexdigest()
        impronta_precedente = hashlib.sha256(precedente.encode("utf-8")).hexdigest()
        impronta_critica = hashlib.sha256(json.dumps(
            critica, ensure_ascii=False, sort_keys=True
        ).encode("utf-8")).hexdigest()
        if (
            str(valutazione.get("impronta_manoscritto") or "") != impronta_corrente
            or str(valutazione.get("impronta_versione_precedente") or "") != impronta_precedente
            or str(valutazione.get("impronta_critica") or "") != impronta_critica
        ):
            raise ValueError("Il manoscritto, la versione storica o la critica sono cambiati.")
        with self._lock_suggestioni:
            cartella = self._cartella_racconto(identificativo)
            percorso_meta = cartella / "metadati.json"
            percorso_testo = cartella / "racconto.md"
            metadati = _leggi_json(percorso_meta)
            testo_corrente = percorso_testo.read_text(encoding="utf-8")
            versione_corrente = self.leggi_versione_racconto(identificativo, numero)
            critica_corrente = metadati.get("ultima_autovalutazione")
            revisione_corrente = metadati.get("ultima_revisione")
            if (
                str(metadati.get("titolo") or "").strip() != titolo
                or str(metadati.get("fase") or "").upper() != "REVISIONE"
                or metadati.get("revisione_da_valutare") is not True
                or not isinstance(revisione_corrente, dict)
                or revisione_corrente.get("stato") != "IN_ATTESA_DI_RILETTURA_COMPARATIVA"
                or str(revisione_corrente.get("versione_precedente") or "") != numero
                or hashlib.sha256(testo_corrente.encode("utf-8")).hexdigest() != impronta_corrente
                or hashlib.sha256(versione_corrente["contenuto"].encode("utf-8")).hexdigest() != impronta_precedente
                or not isinstance(critica_corrente, dict)
                or hashlib.sha256(json.dumps(
                    critica_corrente, ensure_ascii=False, sort_keys=True
                ).encode("utf-8")).hexdigest() != impronta_critica
            ):
                raise ErroreGiardino("Il racconto è cambiato durante il confronto; l'esito non è stato applicato.")
            timestamp = _ora_iso()
            record = {
                "decisione": decisione,
                "motivazione": str(valutazione.get("motivazione") or "").strip()[:1400],
                "miglioramenti": str(valutazione.get("miglioramenti") or "").strip()[:1000],
                "criticita_residue": str(valutazione.get("criticita_residue") or "").strip()[:1000],
                "versione_precedente": numero,
                "impronta_manoscritto": impronta_corrente,
                "impronta_versione_precedente": impronta_precedente,
                "impronta_critica": impronta_critica,
                "valutato_il": timestamp,
            }
            metadati_precedenti = json.loads(json.dumps(metadati, ensure_ascii=False))
            diario = cartella / "diario_lavoro.md"
            diario_precedente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
            revisione_corrente["stato"] = "CONFRONTO_COMPLETATO"
            revisione_corrente["decisione_comparativa"] = decisione
            revisione_corrente["confronto"] = record
            metadati["ultima_revisione"] = revisione_corrente
            metadati["revisione_da_valutare"] = False
            metadati["ultima_valutazione_comparativa"] = record
            if decisione == "valida":
                # La revisione è riuscita: riapre il normale ciclo autoriale.
                # La prossima iniziativa potrà scrivere e poi produrre una
                # nuova autovalutazione sul manoscritto aggiornato.
                metadati["fase"] = "SCRITTURA"
                metadati["stato"] = "SCRITTURA"
                metadati["revisione_richiesta"] = False
                metadati["prossimo_intervento_autoriale"] = "continua_scrittura"
                metadati.pop("ultima_autovalutazione", None)
            metadati["aggiornato_il"] = timestamp
            annotazione = (
                f"## {timestamp} · Rilettura comparativa della revisione\n\n"
                f"Esito: {decisione}.\n\n"
                f"Versione precedente confrontata: {numero}.\n\n"
                f"Motivazione: {record['motivazione']}\n\n"
                f"Miglioramenti rilevati: {record['miglioramenti']}\n\n"
                f"Criticità residue: {record['criticita_residue'] or 'Nessuna criticità sostanziale rilevata.'}\n\n"
                "Il confronto non avvia una nuova riscrittura e non costituisce la validazione finale.\n"
            )
            try:
                _scrivi_atomico(diario, diario_precedente.rstrip() + "\n\n" + annotazione)
                _scrivi_json(percorso_meta, metadati)
            except Exception:
                _scrivi_atomico(diario, diario_precedente)
                _scrivi_json(percorso_meta, metadati_precedenti)
                raise
            return {
                "id": identificativo, "titolo": titolo, "decisione": decisione,
                "versione_precedente": numero, "timestamp": timestamp,
                "motivazione": record["motivazione"],
                "miglioramenti": record["miglioramenti"],
                "criticita_residue": record["criticita_residue"],
                "stato": "CONFRONTO_COMPLETATO",
            }

    @_sincronizzato
    def crea_versione_racconto(
        self, identificativo: str, nota: str = ""
    ) -> dict[str, str]:
        """Conserva uno snapshot esplicito del manoscritto corrente."""
        cartella = self._cartella_racconto(identificativo)
        manoscritto = cartella / "racconto.md"
        testo = manoscritto.read_text(encoding="utf-8") if manoscritto.exists() else ""
        versioni = cartella / "versioni"
        versioni.mkdir(parents=True, exist_ok=True)
        numeri = []
        for file in versioni.glob("versione_*.md"):
            match = re.fullmatch(r"versione_(\d{3,})\.md", file.name)
            if match:
                numeri.append(int(match.group(1)))
        numero = max(numeri, default=0) + 1
        destinazione = versioni / f"versione_{numero:03d}.md"
        _scrivi_atomico(destinazione, testo)
        if nota:
            percorso_nota = versioni / f"versione_{numero:03d}.nota.md"
            try:
                _scrivi_atomico(
                    percorso_nota,
                    str(nota).strip() + "\n",
                )
            except Exception:
                # La versione e la nota costituiscono un'unica coppia:
                # se la nota non viene salvata, non lasciare uno snapshot orfano.
                for residuo in (percorso_nota, destinazione):
                    try:
                        residuo.unlink(missing_ok=True)
                    except OSError:
                        _LOGGER.exception(
                            "Impossibile rimuovere l'artefatto incompleto %s",
                            residuo,
                        )
                raise
        return {"numero": f"{numero:03d}", "percorso": str(destinazione)}

    @_sincronizzato
    def _cartella_suggestione(self, identificativo: str) -> Path:
        chiave = str(identificativo or "").strip()
        if not re.fullmatch(r"[a-f0-9]{12}", chiave):
            raise ErroreGiardino("Identificativo suggestione non valido.")
        for base in (self.suggestioni, self.archivio_suggestioni):
            cartella = base / chiave
            if cartella.is_dir():
                return cartella
        raise FileNotFoundError(f"Suggestione non trovata: {chiave}")

    @_sincronizzato
    def leggi_suggestione(self, identificativo: str) -> dict[str, Any]:
        """Legge una suggestione completa e le idee collegate, senza modificarle."""
        cartella = self._cartella_suggestione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        contenuto = (cartella / "suggestione.md").read_text(encoding="utf-8")
        file_evoluzione = cartella / "evoluzione.md"
        evoluzione = (
            file_evoluzione.read_text(encoding="utf-8")
            if file_evoluzione.is_file() else ""
        )
        collegamenti = self.elenca_collegamenti(identificativo)
        collegate = []
        for record in collegamenti:
            altri_id = [
                str(x) for x in record.get("suggestioni", [])
                if str(x) != str(identificativo)
            ]
            for altro_id in altri_id:
                try:
                    altra_cartella = self._cartella_suggestione(altro_id)
                    altra_meta = _leggi_json(altra_cartella / "metadati.json")
                except (OSError, ValueError, ErroreGiardino):
                    continue
                collegate.append({
                    "id": altro_id,
                    "titolo": str(altra_meta.get("titolo") or "Suggestione"),
                    "stato": str(altra_meta.get("stato") or ""),
                    "nota_collegamento": str(record.get("nota") or ""),
                })
        return {
            "metadati": metadati,
            "contenuto": contenuto,
            "evoluzione": evoluzione,
            "collegamenti": collegamenti,
            "suggestioni_collegate": collegate,
            "sola_lettura": True,
        }

    @_sincronizzato
    def applica_valutazione_suggestione(
        self,
        contesto: dict[str, Any],
        valutazione: dict[str, Any],
    ) -> dict[str, Any]:
        """Applica una decisione cognitiva senza riscrivere l'idea originale.

        Il contesto deve provenire dalla lettura in sola lettura della stessa
        suggestione. Il confronto del contenuto evita valutazioni obsolete;
        un'impronta persistente impedisce di annotare due volte la stessa scelta.
        """
        if not isinstance(contesto, dict) or not contesto.get("sola_lettura"):
            raise ValueError("Serve il contesto in sola lettura della suggestione.")
        if not isinstance(valutazione, dict):
            raise ValueError("La valutazione deve essere strutturata.")
        if (
            valutazione.get("stato") != "VALUTAZIONE_NON_APPLICATA"
            or valutazione.get("richiede_applicazione_esplicita") is not True
        ):
            raise ValueError("La valutazione non è valida o risulta già applicata.")

        metadati_contesto = contesto.get("metadati")
        if not isinstance(metadati_contesto, dict):
            raise ValueError("I metadati originali non sono disponibili.")
        identificativo = str(metadati_contesto.get("id") or "").strip()
        titolo = str(metadati_contesto.get("titolo") or "").strip()
        if (
            not identificativo
            or str(valutazione.get("id") or "").strip() != identificativo
            or str(valutazione.get("titolo") or "").strip() != titolo
        ):
            raise ValueError("La valutazione non corrisponde alla suggestione letta.")

        decisione = str(valutazione.get("decisione") or "").strip().casefold()
        motivazione = str(valutazione.get("motivazione") or "").strip()[:1400]
        aspetto = str(valutazione.get("aspetto_da_ripensare") or "").strip()[:800]
        prossimo = str(valutazione.get("prossimo_passaggio") or "").strip()[:800]
        if decisione not in {"mantieni", "rielabora", "metti_in_disparte", "sviluppa"}:
            raise ValueError("Decisione sulla suggestione non riconosciuta.")
        if not motivazione or not prossimo:
            raise ValueError("La valutazione non contiene motivazione e prossimo passaggio.")
        if decisione == "rielabora" and not aspetto:
            raise ValueError("La rielaborazione richiede un aspetto da ripensare.")
        if decisione != "rielabora":
            aspetto = ""

        contenuto_atteso = str(contesto.get("contenuto") or "")
        if not contenuto_atteso.strip():
            raise ValueError("Il contesto non contiene l'idea originale.")
        payload_impronta = json.dumps(
            {
                "id": identificativo, "titolo": titolo,
                "contenuto": contenuto_atteso, "decisione": decisione,
                "motivazione": motivazione, "aspetto": aspetto,
                "prossimo": prossimo,
            },
            ensure_ascii=False, sort_keys=True,
        )
        impronta = hashlib.sha256(payload_impronta.encode("utf-8")).hexdigest()

        with self._lock_suggestioni:
            cartella = self._cartella_suggestione(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            if str(metadati.get("titolo") or "").strip() != titolo:
                raise ErroreGiardino("Il titolo della suggestione è cambiato dopo la valutazione.")
            percorso_contenuto = cartella / "suggestione.md"
            contenuto_corrente = percorso_contenuto.read_text(encoding="utf-8")
            if contenuto_corrente != contenuto_atteso:
                raise ErroreGiardino("La suggestione è cambiata dopo la valutazione: occorre rileggerla.")
            applicata = metadati.get("ultima_valutazione_applicata")
            if isinstance(applicata, dict) and applicata.get("impronta") == impronta:
                return {
                    "id": identificativo, "decisione": decisione,
                    "stato": str(metadati.get("stato") or "NUOVA"),
                    "applicata": True, "gia_applicata": True,
                    "contenuto_modificato": False,
                }

            nota = [f"Decisione di Isola: {decisione}.", f"Motivazione: {motivazione}"]
            if aspetto:
                nota.append(f"Aspetto da ripensare: {aspetto}")
            nota.append(f"Prossimo passaggio: {prossimo}")
            annotazione = "\n\n".join(nota)
            if decisione == "metti_in_disparte":
                risultato = self.metti_suggestione_in_disparte(identificativo, motivo=annotazione)
                stato_finale = risultato["stato"]
            else:
                self.annota_evoluzione_suggestione(identificativo, annotazione, categoria="decisione")
                stato_finale = str(metadati.get("stato") or "NUOVA")

            metadati_finali = _leggi_json(percorso_meta)
            metadati_finali["ultima_valutazione_applicata"] = {
                "impronta": impronta, "decisione": decisione,
                "applicata_il": _ora_iso(),
            }
            _scrivi_json(percorso_meta, metadati_finali)
            return {
                "id": identificativo, "decisione": decisione, "stato": stato_finale,
                "applicata": True, "gia_applicata": False,
                "contenuto_modificato": False, "aspetto_da_ripensare": aspetto,
            }
    @_sincronizzato
    def crea_racconto_da_suggestione(
        self, contesto: dict[str, Any], valutazione: dict[str, Any],
    ) -> dict[str, Any]:
        """Avvia un progetto INNESCO da una suggestione scelta da Isola.

        Richiede una valutazione già applicata con decisione 'sviluppa'.
        Conserva la suggestione originale, crea un progetto distinto e collega
        i due archivi in modo idempotente. Non scrive il racconto.
        """
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve la suggestione letta in sola lettura.")
        if not isinstance(valutazione, dict):
            raise ValueError("Serve la decisione strutturata di Isola.")
        metadati_contesto = contesto.get("metadati")
        if not isinstance(metadati_contesto, dict):
            raise ValueError("Metadati della suggestione non disponibili.")
        identificativo = str(metadati_contesto.get("id") or "").strip()
        titolo = str(metadati_contesto.get("titolo") or "").strip()
        contenuto_atteso = str(contesto.get("contenuto") or "")
        if (
            not identificativo or not titolo or not contenuto_atteso.strip()
            or str(valutazione.get("id") or "").strip() != identificativo
            or str(valutazione.get("titolo") or "").strip() != titolo
            or str(valutazione.get("decisione") or "").strip().casefold() != "sviluppa"
        ):
            raise ValueError("La decisione di sviluppo non corrisponde alla suggestione letta.")

        with self._lock_suggestioni:
            cartella_suggestione = self._cartella_suggestione(identificativo)
            percorso_meta_suggestione = cartella_suggestione / "metadati.json"
            meta_suggestione = _leggi_json(percorso_meta_suggestione)
            contenuto_corrente = (cartella_suggestione / "suggestione.md").read_text(encoding="utf-8")
            applicata = meta_suggestione.get("ultima_valutazione_applicata")
            if (
                str(meta_suggestione.get("titolo") or "").strip() != titolo
                or contenuto_corrente != contenuto_atteso
                or not isinstance(applicata, dict)
                or str(applicata.get("decisione") or "").casefold() != "sviluppa"
            ):
                raise ErroreGiardino(
                    "La suggestione non conserva più la versione e la decisione approvate da Isola."
                )

            collegato = str(meta_suggestione.get("racconto_collegato") or "").strip()
            if collegato:
                dati_racconto = self.leggi_racconto(collegato)
                return {
                    "id": collegato,
                    "titolo": str(dati_racconto["metadati"].get("titolo") or titolo),
                    "fase": str(dati_racconto["metadati"].get("fase") or "INNESCO"),
                    "suggestione_id": identificativo,
                    "gia_creato": True,
                }
            if str(meta_suggestione.get("stato") or "").upper() in {"IN_DISPARTE", "CONCLUSA", "SVILUPPATA"}:
                raise ErroreGiardino("La suggestione non è disponibile per un nuovo avvio narrativo.")

            creato = self.crea_racconto(titolo)
            cartella_racconto = Path(creato["cartella"])
            try:
                percorso_meta_racconto = cartella_racconto / "metadati.json"
                meta_racconto = _leggi_json(percorso_meta_racconto)
                motivazione = str(valutazione.get("motivazione") or "").strip()[:1400]
                direzione = str(meta_suggestione.get("direzione_possibile") or "").strip()[:1200]
                prossimo = str(valutazione.get("prossimo_passaggio") or "").strip()[:800]
                descrizione = "\n\n".join(x for x in (motivazione, direzione, prossimo) if x)
                meta_racconto.update({
                    "fase": "INNESCO",
                    "stato": "INNESCO",
                    "descrizione": descrizione[:2000],
                    "origine": "suggestione_giardino",
                    "suggestione_origine_id": identificativo,
                    "suggestione_origine_titolo": titolo,
                })
                _scrivi_json(percorso_meta_racconto, meta_racconto)

                innesco = (
                    f"# Innesco narrativo: {titolo}\n\n"
                    f"Suggestione di origine: {identificativo}\n\n"
                    "## Idea originale di Isola\n\n"
                    f"{contenuto_atteso.strip()}\n\n"
                    "## Motivazione della scelta\n\n"
                    f"{motivazione or 'Non specificata.'}\n\n"
                    "## Direzione possibile\n\n"
                    f"{direzione or 'Ancora da esplorare.'}\n\n"
                    "## Prossimo passaggio immaginato\n\n"
                    f"{prossimo or 'Da decidere durante l’ideazione.'}\n"
                )
                _scrivi_atomico(cartella_racconto / "innesco.md", innesco)
                diario = cartella_racconto / "diario_lavoro.md"
                diario_corrente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
                nota = (
                    f"## {_ora_iso()} · Avvio del progetto narrativo\n\n"
                    f"Isola ha scelto di sviluppare la suggestione «{titolo}» "
                    f"(origine {identificativo}). Il progetto è stato creato "
                    "nella fase INNESCO. Il manoscritto è ancora vuoto: "
                    "la prossima attività sarà l'ideazione.\n"
                )
                _scrivi_atomico(diario, diario_corrente.rstrip() + "\n\n" + nota)

                meta_suggestione["stato"] = "SVILUPPATA"
                meta_suggestione["racconto_collegato"] = creato["id"]
                meta_suggestione["sviluppata_il"] = _ora_iso()
                meta_suggestione["aggiornato_il"] = meta_suggestione["sviluppata_il"]
                _scrivi_json(percorso_meta_suggestione, meta_suggestione)
            except Exception:
                shutil.rmtree(cartella_racconto, ignore_errors=True)
                raise

            return {
                "id": creato["id"],
                "titolo": titolo,
                "fase": "INNESCO",
                "suggestione_id": identificativo,
                "gia_creato": False,
            }

    @_sincronizzato
    def crea_racconto_da_proposta(
        self, proposta: dict[str, Any], *, episode_id: str = "",
    ) -> dict[str, Any]:
        """Crea un progetto INNESCO da una proposta autonoma di Isola.

        Non richiede né crea una suggestione. Le fonti dichiarate sono
        ricontrollate rispetto al dossier e l'episode_id rende idempotente
        un eventuale nuovo tentativo dello stesso episodio AFK.
        """
        if not isinstance(proposta, dict):
            raise ValueError("Serve una proposta narrativa strutturata.")
        if str(proposta.get("stato") or "") != "PROPOSTA_RACCONTO_NON_SALVATA":
            raise ValueError("La proposta non è nello stato previsto per un nuovo racconto.")

        titolo = str(proposta.get("titolo") or "").strip()[:120]
        idea = str(proposta.get("idea") or "").strip()[:1800]
        motivazione = str(proposta.get("motivazione") or "").strip()[:1200]
        direzione = str(proposta.get("direzione") or "").strip()[:1200]
        tema = str(proposta.get("tema") or "").strip()[:240]
        fonti_disponibili = proposta.get("fonti_disponibili")
        dichiarate = proposta.get("fonti_utilizzate")
        if (
            not all((titolo, idea, motivazione, direzione, tema))
            or not isinstance(fonti_disponibili, list)
            or not isinstance(dichiarate, list)
        ):
            raise ValueError("La proposta del racconto è incompleta o priva del dossier delle fonti.")

        riferimenti_validi = set()
        fonti_verificate = []
        for fonte in fonti_disponibili[:40]:
            if not isinstance(fonte, dict):
                continue
            tipo = str(fonte.get("tipo") or "").strip()
            identificativo_fonte = str(
                fonte.get("id") or fonte.get("nome") or ""
            ).strip()
            if tipo and identificativo_fonte:
                riferimento = f"{tipo}:{identificativo_fonte}"
                riferimenti_validi.add(riferimento)
                fonti_verificate.append(dict(fonte))
        fonti_utilizzate = list(dict.fromkeys(
            str(voce).strip() for voce in dichiarate
            if str(voce).strip() in riferimenti_validi
        ))[:20]
        if not fonti_utilizzate:
            raise ValueError("La proposta non cita alcuna fonte realmente presente nel dossier.")

        episodio = str(episode_id or "").strip()[:128]
        if episodio:
            for voce in self.elenca_racconti(includi_archivio=True):
                if str(voce.get("episode_id_origine") or "").strip() == episodio:
                    return {
                        "id": str(voce.get("id") or ""),
                        "titolo": str(voce.get("titolo") or titolo),
                        "fase": str(voce.get("fase") or "INNESCO"),
                        "origine": "iniziativa_autonoma_giardino",
                        "gia_creato": True,
                    }

        creato = self.crea_racconto(titolo)
        cartella_racconto = Path(creato["cartella"])
        try:
            percorso_meta = cartella_racconto / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            descrizione = "\n\n".join((idea, motivazione, direzione))
            metadati.update({
                "fase": "INNESCO",
                "stato": "INNESCO",
                "descrizione": descrizione[:3000],
                "origine": "iniziativa_autonoma_giardino",
                "tema_di_partenza": tema,
                "fonti_disponibili": fonti_verificate,
                "fonti_utilizzate": fonti_utilizzate,
                "episode_id_origine": episodio,
            })
            _scrivi_json(percorso_meta, metadati)

            innesco = (
                f"# Innesco narrativo: {titolo}\n\n"
                "## Nucleo narrativo scelto da Isola\n\n"
                f"{idea}\n\n"
                "## Perché nasce da questi materiali\n\n"
                f"{motivazione}\n\n"
                "## Direzione possibile\n\n"
                f"{direzione}\n\n"
                "## Tema di partenza\n\n"
                f"{tema}\n\n"
                "## Fonti effettivamente utilizzate\n\n"
                + "\n".join(f"- {voce}" for voce in fonti_utilizzate)
                + "\n"
            )
            _scrivi_atomico(cartella_racconto / "innesco.md", innesco)
            diario = cartella_racconto / "diario_lavoro.md"
            diario_corrente = diario.read_text(encoding="utf-8") if diario.is_file() else ""
            nota = (
                f"## {_ora_iso()} · Avvio autonomo del progetto narrativo\n\n"
                "Isola ha scelto di iniziare questo racconto direttamente dai "
                "propri materiali interiori e documentali, senza passare da "
                "una suggestione preesistente. Il progetto è nella fase INNESCO; "
                "il manoscritto non è ancora stato scritto.\n"
            )
            _scrivi_atomico(diario, diario_corrente.rstrip() + "\n\n" + nota)
        except Exception:
            shutil.rmtree(cartella_racconto, ignore_errors=True)
            raise

        return {
            "id": creato["id"],
            "titolo": titolo,
            "fase": "INNESCO",
            "origine": "iniziativa_autonoma_giardino",
            "gia_creato": False,
        }

    @_sincronizzato
    def crea_versione_suggestione(
        self, identificativo: str, nota: str = ""
    ) -> dict[str, str]:
        """Conserva una copia immutabile della suggestione prima della revisione."""
        cartella = self._cartella_suggestione(identificativo)
        contenuto = (cartella / "suggestione.md").read_text(encoding="utf-8")
        versioni = cartella / "versioni"
        versioni.mkdir(parents=True, exist_ok=True)
        numeri = []
        for file in versioni.glob("versione_*.md"):
            match = re.fullmatch(r"versione_(\d{3,})\.md", file.name)
            if match:
                numeri.append(int(match.group(1)))
        numero = max(numeri, default=0) + 1
        destinazione = versioni / f"versione_{numero:03d}.md"
        _scrivi_atomico(destinazione, contenuto)
        if nota:
            _scrivi_atomico(
                versioni / f"versione_{numero:03d}.nota.md",
                str(nota).strip() + "\n",
            )
        return {"numero": f"{numero:03d}", "percorso": str(destinazione)}

    @_sincronizzato
    def applica_autovalutazione_rielaborazione(
        self, contesto: dict[str, Any], valutazione: dict[str, Any]
    ) -> dict[str, Any]:
        """Convalida la revisione o ripristina la versione precedente, senza ambiguità."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il dossier della versione riletta in sola lettura.")
        if not isinstance(valutazione, dict) or valutazione.get("stato") != "AUTOVALUTAZIONE_NON_APPLICATA":
            raise ValueError("L'autovalutazione non è valida o risulta già applicata.")
        metadati_contesto = contesto.get("metadati")
        if not isinstance(metadati_contesto, dict):
            raise ValueError("I metadati della suggestione non sono disponibili.")
        identificativo = str(metadati_contesto.get("id") or "").strip()
        titolo = str(metadati_contesto.get("titolo") or "").strip()
        decisione = str(valutazione.get("decisione") or "").strip()
        motivazione = str(valutazione.get("motivazione") or "").strip()[:1400]
        versione_precedente = str(valutazione.get("versione_precedente") or "").strip()
        if (
            not identificativo or not titolo
            or str(valutazione.get("id") or "").strip() != identificativo
            or str(valutazione.get("titolo") or "").strip() != titolo
            or decisione not in {"valida", "ripristina_precedente"}
            or not motivazione
            or not re.fullmatch(r"\d{3,}", versione_precedente)
        ):
            raise ValueError("Decisione editoriale incompleta o riferita a un'altra suggestione.")

        contenuto_letto = str(contesto.get("contenuto") or "")
        if not contenuto_letto.strip():
            raise ValueError("La versione riletta è vuota.")
        impronta = hashlib.sha256(
            (identificativo + "\0" + decisione + "\0" + versione_precedente + "\0" + contenuto_letto).encode("utf-8")
        ).hexdigest()
        with self._lock_suggestioni:
            cartella = self._cartella_suggestione(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            ultima_rielaborazione = metadati.get("ultima_rielaborazione")
            if (
                not isinstance(ultima_rielaborazione, dict)
                or str(ultima_rielaborazione.get("versione_precedente") or "") != versione_precedente
            ):
                raise ErroreGiardino("La versione precedente non corrisponde all'ultima rielaborazione.")
            ultima_applicazione = metadati.get("ultima_autovalutazione_rielaborazione")
            if isinstance(ultima_applicazione, dict) and ultima_applicazione.get("impronta") == impronta:
                return {
                    "id": identificativo, "decisione": decisione,
                    "gia_applicata": True, "contenuto_modificato": decisione == "ripristina_precedente",
                    "versione_precedente": versione_precedente,
                    "versione_sostituita": str(ultima_applicazione.get("versione_sostituita") or ""),
                }
            percorso_contenuto = cartella / "suggestione.md"
            corrente = percorso_contenuto.read_text(encoding="utf-8")
            if corrente != contenuto_letto:
                raise ErroreGiardino("La suggestione è cambiata dopo la rilettura; autovalutazione non applicata.")

            versione_corrente = ""
            if decisione == "ripristina_precedente":
                precedente = self.leggi_versione_suggestione(identificativo, versione_precedente)
                snapshot = self.crea_versione_suggestione(
                    identificativo,
                    nota="Versione sostituita durante il ripristino deciso da Isola. " + motivazione,
                )
                versione_corrente = snapshot["numero"]
                _scrivi_atomico(percorso_contenuto, precedente["contenuto"])
                self.annota_evoluzione_suggestione(
                    identificativo,
                    "Isola ha ripristinato la versione precedente dopo rilettura comparativa.\n\n"
                    f"Motivazione: {motivazione}\nVersione ripristinata: {versione_precedente}\n"
                    f"Versione sostituita conservata: {versione_corrente}",
                    categoria="decisione",
                )
            else:
                self.annota_evoluzione_suggestione(
                    identificativo,
                    "Isola ha convalidato la rielaborazione dopo il confronto con la versione precedente.\n\n"
                    f"Motivazione: {motivazione}\nVersione confrontata: {versione_precedente}",
                    categoria="decisione",
                )

            metadati_finali = _leggi_json(percorso_meta)
            metadati_finali["ultima_autovalutazione_rielaborazione"] = {
                "impronta": impronta,
                "decisione": decisione,
                "motivazione": motivazione,
                "versione_precedente": versione_precedente,
                "versione_sostituita": versione_corrente,
                "applicata_il": _ora_iso(),
            }
            metadati_finali["aggiornato_il"] = _ora_iso()
            _scrivi_json(percorso_meta, metadati_finali)
            return {
                "id": identificativo, "decisione": decisione,
                "gia_applicata": False,
                "contenuto_modificato": decisione == "ripristina_precedente",
                "versione_precedente": versione_precedente,
                "versione_sostituita": versione_corrente,
            }

    @_sincronizzato
    def leggi_versione_suggestione(
        self, identificativo: str, numero: str
    ) -> dict[str, str]:
        """Legge una versione storica della suggestione senza modificarla."""
        chiave = str(numero or "").strip()
        if not re.fullmatch(r"\d{3,}", chiave):
            raise ValueError("Numero di versione non valido.")
        cartella = self._cartella_suggestione(identificativo)
        percorso = cartella / "versioni" / f"versione_{chiave}.md"
        contenuto = percorso.read_text(encoding="utf-8")
        if not contenuto.strip():
            raise ErroreGiardino("La versione storica è vuota.")
        return {"id": str(identificativo), "numero": chiave, "contenuto": contenuto}

    @_sincronizzato
    def applica_rielaborazione_suggestione(
        self,
        contesto: dict[str, Any],
        valutazione: dict[str, Any],
        proposta: dict[str, Any],
    ) -> dict[str, Any]:
        """Salva una revisione solo dopo backup e verifica della versione letta."""
        if not isinstance(contesto, dict) or contesto.get("sola_lettura") is not True:
            raise ValueError("Serve il dossier originale in sola lettura.")
        if not isinstance(valutazione, dict) or valutazione.get("decisione") != "rielabora":
            raise ValueError("La revisione richiede una decisione cognitiva di rielaborazione.")
        if not isinstance(proposta, dict) or proposta.get("stato") != "PROPOSTA_RIELABORAZIONE_NON_SALVATA":
            raise ValueError("La proposta di revisione non è valida o è già stata salvata.")

        metadati_contesto = contesto.get("metadati")
        if not isinstance(metadati_contesto, dict):
            raise ValueError("I metadati della suggestione originale non sono disponibili.")
        identificativo = str(metadati_contesto.get("id") or "").strip()
        titolo = str(metadati_contesto.get("titolo") or "").strip()
        if (
            not identificativo
            or str(valutazione.get("id") or "").strip() != identificativo
            or str(valutazione.get("titolo") or "").strip() != titolo
            or str(proposta.get("id") or "").strip() != identificativo
            or str(proposta.get("titolo") or "").strip() != titolo
            or proposta.get("richiede_salvataggio_esplicito") is not True
        ):
            raise ValueError("Valutazione o revisione riferita a una suggestione diversa.")

        originale = str(contesto.get("contenuto") or "")
        nuovo = str(proposta.get("contenuto_rielaborato") or "").strip()
        motivazione = str(proposta.get("motivazione_rielaborazione") or "").strip()[:1200]
        aspetto = str(valutazione.get("aspetto_da_ripensare") or "").strip()[:800]
        mantenuto = str(proposta.get("nucleo_mantenuto") or "").strip()[:800]
        if not originale.strip() or not nuovo or nuovo == originale.strip() or len(nuovo) < 40:
            raise ValueError("La revisione è vuota, troppo breve o identica all'originale.")
        if not motivazione or not aspetto:
            raise ValueError("La revisione deve spiegare l'intervento sull'aspetto individuato.")
        intestazione = f"# {titolo}"
        if not nuovo.startswith(intestazione):
            nuovo = intestazione + "\n\n" + nuovo.lstrip("# \n")
        if len(nuovo) > 5000:
            raise ValueError("La revisione supera il limite consentito.")

        impronta = hashlib.sha256(
            (identificativo + "\0" + originale + "\0" + nuovo).encode("utf-8")
        ).hexdigest()
        with self._lock_suggestioni:
            cartella = self._cartella_suggestione(identificativo)
            percorso_meta = cartella / "metadati.json"
            metadati = _leggi_json(percorso_meta)
            ultima = metadati.get("ultima_rielaborazione")
            if isinstance(ultima, dict) and ultima.get("impronta") == impronta:
                return {
                    "id": identificativo, "titolo": titolo,
                    "stato": str(metadati.get("stato") or "RIELABORATA"),
                    "versione_precedente": str(ultima.get("versione_precedente") or ""),
                    "gia_applicata": True, "contenuto_modificato": True,
                }
            valutazione_applicata = metadati.get("ultima_valutazione_applicata")
            if not isinstance(valutazione_applicata, dict) or valutazione_applicata.get("decisione") != "rielabora":
                raise ErroreGiardino("La decisione di rielaborazione non risulta applicata.")
            if str(metadati.get("titolo") or "").strip() != titolo:
                raise ErroreGiardino("Il titolo è cambiato dopo la valutazione.")
            percorso_contenuto = cartella / "suggestione.md"
            corrente = percorso_contenuto.read_text(encoding="utf-8")
            if corrente != originale:
                raise ErroreGiardino("La suggestione è cambiata dopo la lettura: occorre ripartire dal dossier aggiornato.")

            nota_versione = (
                "Versione precedente alla rielaborazione di Isola.\n"
                f"Aspetto ripensato: {aspetto}\n"
                f"Motivazione: {motivazione}"
            )
            versione = self.crea_versione_suggestione(identificativo, nota=nota_versione)
            annotazione = (
                "Rielaborazione autoriale di Isola.\n\n"
                f"Aspetto ripensato: {aspetto}\n\n"
                f"Motivazione: {motivazione}"
            )
            if mantenuto:
                annotazione += f"\n\nNucleo mantenuto: {mantenuto}"
            self.rielabora_suggestione(
                identificativo, annotazione,
                contenuto=nuovo, stato="RIELABORATA", categoria="decisione",
            )
            metadati_finali = _leggi_json(percorso_meta)
            metadati_finali["ultima_rielaborazione"] = {
                "impronta": impronta,
                "versione_precedente": versione["numero"],
                "applicata_il": _ora_iso(),
                "aspetto_ripensato": aspetto,
            }
            _scrivi_json(percorso_meta, metadati_finali)
            return {
                "id": identificativo, "titolo": titolo, "stato": "RIELABORATA",
                "versione_precedente": versione["numero"],
                "percorso_versione": versione["percorso"],
                "gia_applicata": False, "contenuto_modificato": True,
            }

    @_sincronizzato
    def crea_suggestione(
        self,
        titolo: str,
        contenuto: str,
        fonti: Optional[Iterable[str]] = None,
    ) -> dict[str, str]:
        """Conserva una suggestione senza trasformarla in un racconto."""
        self.inizializza()
        nome = str(titolo or "").strip() or "Suggestione senza titolo"
        identificativo = uuid.uuid4().hex[:12]
        cartella = self.suggestioni / identificativo
        cartella.mkdir(parents=False, exist_ok=False)
        ora = _ora_iso()
        _scrivi_json(cartella / "metadati.json", {
            "id": identificativo,
            "titolo": nome,
            "stato": "NUOVA",
            "creato_il": ora,
            "aggiornato_il": ora,
            "fonti": [str(x) for x in (fonti or []) if str(x).strip()],
            "racconto_collegato": None,
        })
        _scrivi_atomico(
            cartella / "suggestione.md",
            f"# {nome}\n\n{str(contenuto or '').strip()}\n",
        )
        _scrivi_atomico(cartella / "evoluzione.md", f"# Evoluzione: {nome}\n\n")
        return {
            "id": identificativo,
            "titolo": nome,
            "cartella": str(cartella),
        }

    @_sincronizzato
    def salva_proposta_narrativa(
        self, proposta: dict[str, Any]
    ) -> dict[str, str]:
        """Conserva una proposta del Motore Cognitivo come suggestione autonoma.

        Non crea un racconto e non avvia attività. Idea, motivazione,
        direzione e fonti restano consultabili; il diario registra l'origine
        della proposta e il suo carattere ancora provvisorio.
        """
        if not isinstance(proposta, dict):
            raise ValueError("La proposta narrativa deve essere strutturata.")
        if proposta.get("stato") != "PROPOSTA_NON_SALVATA":
            raise ValueError("È possibile salvare soltanto una proposta non salvata.")
        titolo = str(proposta.get("titolo") or "").strip()[:240]
        idea = str(proposta.get("idea") or "").strip()[:1800]
        motivazione = str(proposta.get("motivazione") or "").strip()[:1200]
        direzione = str(proposta.get("direzione") or "").strip()[:1200]
        tema = str(proposta.get("tema") or "").strip()[:240]
        if not all((titolo, idea, motivazione, direzione)):
            raise ValueError("La proposta è incompleta: servono titolo, idea, motivazione e direzione.")

        disponibili = proposta.get("fonti_disponibili")
        disponibili = disponibili if isinstance(disponibili, list) else []
        riferimenti_validi = set()
        for fonte in disponibili:
            if not isinstance(fonte, dict):
                continue
            tipo = str(fonte.get("tipo") or "").strip()
            identificativo = str(fonte.get("id") or fonte.get("nome") or "").strip()
            if tipo and identificativo:
                riferimenti_validi.add(f"{tipo}:{identificativo}")
        dichiarate = proposta.get("fonti_utilizzate")
        fonti = list(dict.fromkeys(
            str(voce).strip() for voce in (dichiarate or [])
            if str(voce).strip() and str(voce).strip() in riferimenti_validi
        )) if isinstance(dichiarate, list) else []

        creata = self.crea_suggestione(
            titolo,
            idea,
            fonti=fonti,
        )
        identificativo = creata["id"]
        cartella = self._cartella_suggestione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        metadati.update({
            "origine": "proposta_narrativa_motore_cognitivo",
            "tema_di_partenza": tema,
            "motivazione": motivazione,
            "direzione_possibile": direzione,
            "fonti_disponibili": sorted(riferimenti_validi),
            "fonti_utilizzate": fonti,
        })
        _scrivi_json(cartella / "metadati.json", metadati)
        nota = (
            "Proposta narrativa iniziale elaborata da Isola a partire dai "
            "materiali del dossier. È una suggestione provvisoria, non un "
            "racconto già iniziato.\n\n"
            f"Motivazione: {motivazione}\n\n"
            f"Direzione possibile: {direzione}"
        )
        self.annota_evoluzione_suggestione(
            identificativo,
            nota,
            categoria="riflessione",
            fonti=fonti,
        )
        return {
            "id": identificativo,
            "titolo": titolo,
            "stato": "NUOVA",
            "cartella": str(cartella),
        }

    @_sincronizzato
    def annota_evoluzione_suggestione(
        self,
        identificativo: str,
        annotazione: str,
        *,
        categoria: str = "riflessione",
        fonti: Optional[Iterable[str]] = None,
    ) -> str:
        """Aggiunge una tappa al diario della suggestione senza riscrivere le precedenti."""
        testo = str(annotazione or "").strip()
        if not testo:
            raise ValueError("L'annotazione non può essere vuota.")
        tipo = str(categoria or "riflessione").strip().casefold()
        categorie = {"riflessione", "associazione", "decisione", "osservazione"}
        if tipo not in categorie:
            raise ValueError(f"Categoria di evoluzione non valida: {categoria}")
        cartella = self._cartella_suggestione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        percorso = cartella / "evoluzione.md"
        precedente = percorso.read_text(encoding="utf-8") if percorso.is_file() else ""
        timestamp = _ora_iso()
        blocco = [f"## {timestamp} · {tipo.title()}", "", testo]
        riferimenti = [str(x).strip() for x in (fonti or []) if str(x).strip()]
        if riferimenti:
            blocco.extend(["", "Fonti: " + "; ".join(riferimenti)])
        nuovo_testo = precedente.rstrip() + "\n\n" + "\n".join(blocco) + "\n"
        _scrivi_atomico(percorso, nuovo_testo)
        metadati["aggiornato_il"] = timestamp
        _scrivi_json(cartella / "metadati.json", metadati)
        return str(percorso)
    @_sincronizzato
    def rielabora_suggestione(
        self,
        identificativo: str,
        annotazione: str,
        *,
        contenuto: Optional[str] = None,
        stato: Optional[str] = None,
        fonti: Optional[Iterable[str]] = None,
        categoria: str = "riflessione",
    ) -> dict[str, str]:
        """Registra una rielaborazione e, se richiesto, aggiorna idea e stato.

        L'annotazione è obbligatoria: ogni modifica significativa lascia
        una traccia leggibile nel diario evolutivo.
        """
        testo = str(annotazione or "").strip()
        if not testo:
            raise ValueError("La rielaborazione deve includere una motivazione.")
        if contenuto is None and stato is None and fonti is None:
            raise ValueError("Indicare almeno un contenuto, uno stato o una fonte da aggiornare.")
        if stato is not None and str(stato).strip().upper() not in STATI_SUGGESTIONE:
            raise ValueError(f"Stato suggestione non valido: {stato}")
        tipo = str(categoria or "riflessione").strip().casefold()
        if tipo not in {"riflessione", "associazione", "decisione", "osservazione"}:
            raise ValueError(f"Categoria di evoluzione non valida: {categoria}")
        self._cartella_suggestione(identificativo)
        fonti_normalizzate = (
            [str(x) for x in fonti if str(x).strip()]
            if fonti is not None else None
        )
        percorso = self.aggiorna_suggestione(
            identificativo, contenuto=contenuto, stato=stato,
            fonti=fonti_normalizzate,
        )
        diario = self.annota_evoluzione_suggestione(
            identificativo, testo, categoria=tipo, fonti=fonti_normalizzate
        )
        return {"cartella": percorso, "diario": diario}
    @_sincronizzato
    def aggiorna_suggestione(
        self,
        identificativo: str,
        *,
        contenuto: Optional[str] = None,
        stato: Optional[str] = None,
        fonti: Optional[Iterable[str]] = None,
    ) -> str:
        cartella = self._cartella_suggestione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        if stato is not None:
            nuovo_stato = str(stato).strip().upper()
            if nuovo_stato not in STATI_SUGGESTIONE:
                raise ValueError(f"Stato suggestione non valido: {stato}")
            metadati["stato"] = nuovo_stato
        if fonti is not None:
            metadati["fonti"] = [
                str(x) for x in fonti if str(x).strip()
            ]
        if contenuto is not None:
            _scrivi_atomico(cartella / "suggestione.md", str(contenuto))
        metadati["aggiornato_il"] = _ora_iso()
        _scrivi_json(cartella / "metadati.json", metadati)
        return str(cartella)

    @_sincronizzato
    def metti_suggestione_in_disparte(
        self, identificativo: str, motivo: str = "Pausa di maturazione."
    ) -> dict[str, str]:
        """Sospende una suggestione ricordando lo stato da cui proviene."""
        nota = str(motivo or "").strip()
        if not nota:
            raise ValueError("Indicare il motivo della pausa.")
        cartella = self._cartella_suggestione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        stato = str(metadati.get("stato") or "NUOVA").upper()
        if stato == "IN_DISPARTE":
            raise ValueError("La suggestione è già in disparte.")
        if stato == "CONCLUSA":
            raise ValueError("Una suggestione conclusa non può essere sospesa.")
        self.annota_evoluzione_suggestione(identificativo, nota, categoria="decisione")
        metadati["stato_precedente_in_disparte"] = stato
        metadati["stato"] = "IN_DISPARTE"
        metadati["aggiornato_il"] = _ora_iso()
        _scrivi_json(cartella / "metadati.json", metadati)
        return {"id": str(identificativo), "stato": "IN_DISPARTE", "stato_precedente": stato}

    @_sincronizzato
    def riprendi_suggestione(
        self, identificativo: str, motivo: str = "Suggestione ripresa."
    ) -> dict[str, str]:
        """Riporta in attività una suggestione sospesa, ripristinandone lo stato."""
        nota = str(motivo or "").strip()
        if not nota:
            raise ValueError("Indicare il motivo della ripresa.")
        cartella = self._cartella_suggestione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        if str(metadati.get("stato") or "").upper() != "IN_DISPARTE":
            raise ValueError("La suggestione non è in disparte.")
        precedente = str(metadati.get("stato_precedente_in_disparte") or "IN_MATURAZIONE").upper()
        if precedente not in STATI_SUGGESTIONE or precedente in {"IN_DISPARTE", "CONCLUSA"}:
            precedente = "IN_MATURAZIONE"
        self.annota_evoluzione_suggestione(identificativo, nota, categoria="decisione")
        metadati["stato"] = precedente
        metadati.pop("stato_precedente_in_disparte", None)
        metadati["aggiornato_il"] = _ora_iso()
        _scrivi_json(cartella / "metadati.json", metadati)
        return {"id": str(identificativo), "stato": precedente}
    @_sincronizzato
    def archivia_suggestione(self, identificativo: str) -> str:
        """Sposta una suggestione conclusa nell'archivio, senza eliminarla."""
        sorgente = self._cartella_suggestione(identificativo)
        if sorgente.parent == self.archivio_suggestioni:
            return str(sorgente)
        metadati = _leggi_json(sorgente / "metadati.json")
        metadati["stato"] = "CONCLUSA"
        metadati["aggiornato_il"] = _ora_iso()
        _scrivi_json(sorgente / "metadati.json", metadati)
        destinazione = self.archivio_suggestioni / sorgente.name
        self.archivio_suggestioni.mkdir(parents=True, exist_ok=True)
        shutil.move(str(sorgente), str(destinazione))
        return str(destinazione)

    @_sincronizzato
    def elenca_suggestioni(self, includi_archivio: bool = False) -> list[dict[str, Any]]:
        """Restituisce metadati, senza caricare i manoscritti."""
        basi = [self.suggestioni]
        if includi_archivio:
            basi.append(self.archivio_suggestioni)
        risultati = []
        for base in basi:
            if not base.exists():
                continue
            for cartella in sorted(base.iterdir(), key=lambda p: p.name):
                file_meta = cartella / "metadati.json"
                if cartella.is_dir() and file_meta.is_file():
                    risultati.append(_leggi_json(file_meta))
        risultati.sort(
            key=lambda x: str(x.get("aggiornato_il", "")),
            reverse=True,
        )
        return risultati

    @_sincronizzato
    def _cartella_immagine(self, identificativo: str) -> Path:
        chiave = str(identificativo or "").strip()
        if not re.fullmatch(r"[a-f0-9]{12}", chiave):
            raise ErroreGiardino("Identificativo immagine non valido.")
        for base in (self.immagini, self.archivio_immagini):
            cartella = base / chiave
            if cartella.is_dir():
                return cartella
        raise FileNotFoundError(f"Immagine non trovata: {chiave}")

    @_sincronizzato
    def importa_immagine(
        self, percorso: str | Path, titolo: str = "", descrizione: str = "",
        *, fonti: Optional[Iterable[str]] = None,
        collegamenti: Optional[Iterable[str]] = None,
    ) -> dict[str, str]:
        """Copia nel Giardino un'immagine originale, senza modificarla."""
        sorgente = Path(percorso).expanduser()
        if not sorgente.is_file():
            raise FileNotFoundError(f"File immagine non trovato: {sorgente}")
        estensione = sorgente.suffix.lower()
        if estensione not in {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff"}:
            raise ValueError(f"Formato immagine non supportato: {estensione or 'senza estensione'}")
        self.inizializza()
        identificativo = uuid.uuid4().hex[:12]
        cartella = self.immagini / identificativo
        cartella.mkdir(parents=False, exist_ok=False)
        destinazione = cartella / f"originale{estensione}"
        try:
            shutil.copy2(sorgente, destinazione)
            ora = _ora_iso()
            nome = str(titolo or "").strip() or sorgente.stem
            _scrivi_json(cartella / "metadati.json", {
                "id": identificativo,
                "titolo": nome,
                "descrizione": str(descrizione or "").strip(),
                "osservazione": "",
                "impressione": "",
                "file": destinazione.name,
                "nome_originale": sorgente.name,
                "stato": "DISPONIBILE",
                "creato_il": ora,
                "aggiornato_il": ora,
                "fonti": [str(x).strip() for x in (fonti or []) if str(x).strip()],
                "collegamenti": [str(x).strip() for x in (collegamenti or []) if str(x).strip()],
            })
        except Exception:
            shutil.rmtree(cartella, ignore_errors=True)
            raise
        return {"id": identificativo, "titolo": nome, "percorso": str(destinazione)}

    @_sincronizzato
    def elenca_immagini(self, includi_archivio: bool = False) -> list[dict[str, Any]]:
        """Restituisce metadati delle immagini, senza caricarne i contenuti."""
        basi = [(self.immagini, False)]
        if includi_archivio:
            basi.append((self.archivio_immagini, True))
        risultati: list[dict[str, Any]] = []
        for base, archiviata in basi:
            if not base.is_dir():
                continue
            for cartella in base.iterdir():
                file_meta = cartella / "metadati.json"
                if not cartella.is_dir() or not file_meta.is_file():
                    continue
                try:
                    meta = _leggi_json(file_meta)
                except (OSError, ErroreGiardino):
                    continue
                identificativo = str(meta.get("id") or "")
                nome_file = str(meta.get("file") or "")
                if not re.fullmatch(r"[a-f0-9]{12}", identificativo):
                    continue
                if Path(nome_file).name != nome_file:
                    continue
                if not (cartella / nome_file).is_file():
                    continue
                record = dict(meta)
                record["archiviata"] = archiviata
                risultati.append(record)
        risultati.sort(key=lambda x: str(x.get("aggiornato_il") or ""), reverse=True)
        return risultati

    @_sincronizzato
    def leggi_immagine(self, identificativo: str) -> dict[str, Any]:
        """Restituisce metadati e percorso del file originale conservato."""
        with self._lock_immagini:
            cartella = self._cartella_immagine(identificativo)
            meta = _leggi_json(cartella / "metadati.json")
            nome_file = str(meta.get("file") or "")
            if Path(nome_file).name != nome_file:
                raise ErroreGiardino("Nome del file immagine non valido.")
            percorso = cartella / nome_file
            if not percorso.is_file():
                raise FileNotFoundError(f"File immagine mancante: {nome_file}")
            return {"metadati": meta, "percorso": str(percorso)}

    @_sincronizzato
    def aggiorna_immagine(
        self, identificativo: str, *, titolo: Optional[str] = None,
        descrizione: Optional[str] = None,
        osservazione: Optional[str] = None,
        impressione: Optional[str] = None,
        fonti: Optional[Iterable[str]] = None,
        collegamenti: Optional[Iterable[str]] = None,
    ) -> dict[str, str]:
        """Aggiorna la scheda senza toccare l'immagine originale."""
        with self._lock_immagini:
            cartella = self._cartella_immagine(identificativo)
            percorso_meta = cartella / "metadati.json"
            meta = _leggi_json(percorso_meta)
            if titolo is not None:
                nome = str(titolo).strip()
                if not nome:
                    raise ValueError("Il titolo dell'immagine non può essere vuoto.")
                meta["titolo"] = nome
            if descrizione is not None:
                meta["descrizione"] = str(descrizione).strip()
            if osservazione is not None:
                meta["osservazione"] = str(osservazione).strip()
            if impressione is not None:
                meta["impressione"] = str(impressione).strip()
            if fonti is not None:
                meta["fonti"] = list(dict.fromkeys(
                    str(x).strip() for x in fonti if str(x).strip()
                ))
            if collegamenti is not None:
                meta["collegamenti"] = list(dict.fromkeys(
                    str(x).strip() for x in collegamenti if str(x).strip()
                ))
            meta["aggiornato_il"] = _ora_iso()
            _scrivi_json(percorso_meta, meta)
            return {"id": str(identificativo), "titolo": str(meta.get("titolo") or "")}

    @_sincronizzato
    def annota_immagine(
        self, identificativo: str, *, osservazione: str,
        impressione: str, episode_id: str = "",
    ) -> dict[str, str]:
        """Salva insieme osservazione, impressione e attività, con rollback."""
        osservazione = str(osservazione or "").strip()
        impressione = str(impressione or "").strip()
        if not osservazione or not impressione:
            raise ValueError("Osservazione visiva e impressione personale sono entrambe obbligatorie.")
        with self._lock_immagini:
            cartella = self._cartella_immagine(identificativo)
            if cartella.parent != self.immagini:
                raise ErroreGiardino("Isola può annotare soltanto immagini attive del Giardino.")
            percorso_meta = cartella / "metadati.json"
            originale = _leggi_json(percorso_meta)
            titolo = str(originale.get("titolo") or "Immagine")
            dettagli = (
                "OSSERVAZIONE VISIVA (Gemma):\n" + osservazione
                + "\n\nIMPRESSIONE PERSONALE (Isola):\n" + impressione
            )[:1600]
            try:
                self.aggiorna_immagine(
                    identificativo,
                    osservazione=osservazione,
                    impressione=impressione,
                )
                self.registra_attivita_isola(
                    operazione="ANNOTAZIONE_IMMAGINE",
                    materiale="IMMAGINE",
                    identificativo=identificativo,
                    titolo=titolo,
                    esito="Osservazione visiva e impressione personale conservate",
                    dettagli=dettagli,
                    episode_id=episode_id,
                )
            except Exception:
                _scrivi_json(percorso_meta, originale)
                raise
        return {"id": str(identificativo), "titolo": titolo}

    @_sincronizzato
    def archivia_immagine(self, identificativo: str) -> str:
        """Sposta un'immagine nell'archivio senza modificarne l'originale."""
        with self._lock_immagini:
            sorgente = self._cartella_immagine(identificativo)
            if sorgente.parent == self.archivio_immagini:
                return str(sorgente)
            meta = _leggi_json(sorgente / "metadati.json")
            meta["stato"] = "ARCHIVIATA"
            meta["aggiornato_il"] = _ora_iso()
            _scrivi_json(sorgente / "metadati.json", meta)
            self.archivio_immagini.mkdir(parents=True, exist_ok=True)
            destinazione = self.archivio_immagini / sorgente.name
            shutil.move(str(sorgente), str(destinazione))
            return str(destinazione)

    @_sincronizzato
    def _cartella_sensazione(self, identificativo: str) -> Path:
        chiave = str(identificativo or "").strip()
        if not re.fullmatch(r"[a-f0-9]{12}", chiave):
            raise ErroreGiardino("Identificativo sensazione non valido.")
        for base in (self.sensazioni, self.archivio_sensazioni):
            cartella = base / chiave
            if cartella.is_dir():
                return cartella
        raise FileNotFoundError(f"Sensazione non trovata: {chiave}")

    @staticmethod
    def normalizza_testo_sensazione(testo: str) -> str:
        """Normalizza il corpo di una sensazione ignorando intestazione e spaziatura."""
        righe = str(testo or "").strip().splitlines()
        if righe and righe[0].lstrip().startswith("# "):
            righe = righe[1:]
        normalizzato = unicodedata.normalize("NFKC", " ".join(righe)).casefold()
        return re.sub(r"\s+", " ", normalizzato).strip()

    @_sincronizzato
    def crea_sensazione(
        self, titolo: str, contenuto: str, *, categoria: str = "",
        fonti: Optional[Iterable[str]] = None,
        collegamenti: Optional[Iterable[str]] = None,
    ) -> dict[str, Any]:
        """Conserva un materiale sensoriale/interiore scelto da Isola."""
        self.inizializza()
        nome = str(titolo or "").strip()
        testo = str(contenuto or "").strip()
        if not nome or not testo:
            raise ValueError("Titolo e contenuto della sensazione sono obbligatori.")
        contenuto_normalizzato = self.normalizza_testo_sensazione(testo)
        for esistente in self.elenca_sensazioni(includi_archivio=True):
            sid_esistente = str(esistente.get("id") or "").strip()
            if not sid_esistente:
                continue
            try:
                voce_esistente = self.leggi_sensazione(sid_esistente)
            except (OSError, ValueError, ErroreGiardino, KeyError):
                continue
            contenuto_esistente = str(voce_esistente.get("contenuto") or "")
            paragrafi_esistenti = {
                self.normalizza_testo_sensazione(paragrafo)
                for paragrafo in contenuto_esistente.split("\n\n")
                if self.normalizza_testo_sensazione(paragrafo)
            }
            if contenuto_normalizzato and (
                contenuto_normalizzato
                == self.normalizza_testo_sensazione(contenuto_esistente)
                or contenuto_normalizzato in paragrafi_esistenti
            ):
                cartella_esistente = self._cartella_sensazione(sid_esistente)
                return {
                    "id": sid_esistente,
                    "titolo": str(esistente.get("titolo") or nome),
                    "cartella": str(cartella_esistente),
                    "gia_esistente": True,
                }
        identificativo = uuid.uuid4().hex[:12]
        cartella = self.sensazioni / identificativo
        cartella.mkdir(parents=False, exist_ok=False)
        ora = _ora_iso()
        _scrivi_json(cartella / "metadati.json", {
            "id": identificativo, "titolo": nome,
            "categoria": str(categoria or "").strip(),
            "stato": "DISPONIBILE", "creato_il": ora, "aggiornato_il": ora,
            "fonti": [str(x).strip() for x in (fonti or []) if str(x).strip()],
            "collegamenti": [str(x).strip() for x in (collegamenti or []) if str(x).strip()],
        })
        _scrivi_atomico(cartella / "sensazione.md", f"# {nome}\n\n{testo}\n")
        return {"id": identificativo, "titolo": nome, "cartella": str(cartella)}

    @_sincronizzato
    def aggiorna_sensazione(
        self, identificativo: str, *, contenuto: Optional[str] = None,
        categoria: Optional[str] = None, fonti: Optional[Iterable[str]] = None,
        collegamenti: Optional[Iterable[str]] = None,
    ) -> str:
        """Aggiorna il materiale senza cancellarne la provenienza."""
        cartella = self._cartella_sensazione(identificativo)
        metadati = _leggi_json(cartella / "metadati.json")
        if categoria is not None:
            metadati["categoria"] = str(categoria).strip()
        if fonti is not None:
            metadati["fonti"] = [str(x).strip() for x in fonti if str(x).strip()]
        if collegamenti is not None:
            metadati["collegamenti"] = [str(x).strip() for x in collegamenti if str(x).strip()]
        if contenuto is not None:
            testo = str(contenuto).strip()
            if not testo:
                raise ValueError("Il contenuto della sensazione non può essere vuoto.")
            titolo = str(metadati.get("titolo") or "Sensazione")
            _scrivi_atomico(cartella / "sensazione.md", f"# {titolo}\n\n{testo}\n")
        metadati["aggiornato_il"] = _ora_iso()
        _scrivi_json(cartella / "metadati.json", metadati)
        return str(cartella)

    @_sincronizzato
    def archivia_sensazione(self, identificativo: str) -> str:
        """Sposta una sensazione in archivio, conservandone testo e metadati."""
        sorgente = self._cartella_sensazione(identificativo)
        if sorgente.parent == self.archivio_sensazioni:
            return str(sorgente)
        metadati = _leggi_json(sorgente / "metadati.json")
        metadati["stato"] = "ARCHIVIATA"
        metadati["aggiornato_il"] = _ora_iso()
        _scrivi_json(sorgente / "metadati.json", metadati)
        self.archivio_sensazioni.mkdir(parents=True, exist_ok=True)
        destinazione = self.archivio_sensazioni / sorgente.name
        shutil.move(str(sorgente), str(destinazione))
        return str(destinazione)

    @_sincronizzato
    def elenca_sensazioni(self, includi_archivio: bool = False) -> list[dict[str, Any]]:
        """Restituisce i metadati delle sensazioni, dalla più recente."""
        basi = [self.sensazioni]
        if includi_archivio:
            basi.append(self.archivio_sensazioni)
        risultati = []
        for base in basi:
            if not base.exists():
                continue
            for cartella in base.iterdir():
                file_meta = cartella / "metadati.json"
                if cartella.is_dir() and file_meta.is_file():
                    risultati.append(_leggi_json(file_meta))
        risultati.sort(key=lambda x: str(x.get("aggiornato_il", "")), reverse=True)
        return risultati

    @staticmethod
    def _termini_ricerca(testo: str) -> set[str]:
        normalizzato = unicodedata.normalize("NFKD", str(testo or "").casefold())
        normalizzato = "".join(c for c in normalizzato if not unicodedata.combining(c))
        return {parola for parola in re.findall(r"[a-z0-9]{3,}", normalizzato)}

    @_sincronizzato
    def cerca_sensazioni(
        self, tema: str, *, limite: int = 8, includi_archivio: bool = False
    ) -> list[dict[str, Any]]:
        """Cerca materiali pertinenti senza modificarli né crearne di nuovi.

        Il punteggio è lessicale e deterministico: non pretende di capire
        sinonimi o significati impliciti. Il chiamante valuta la pertinenza.
        """
        termini = self._termini_ricerca(tema)
        if not termini:
            return []
        limite = max(1, min(int(limite), 50))
        risultati = []
        for meta in self.elenca_sensazioni(includi_archivio=includi_archivio):
            sid = str(meta.get("id") or "")
            if not sid:
                continue
            try:
                voce = self.leggi_sensazione(sid)
            except (OSError, ValueError, ErroreGiardino, KeyError):
                continue
            testo = str(voce.get("contenuto") or "")
            campi = {
                "titolo": str(meta.get("titolo") or ""),
                "categoria": str(meta.get("categoria") or ""),
                "contenuto": testo,
                "fonti": " ".join(str(x) for x in (meta.get("fonti") or [])),
            }
            token = {nome: self._termini_ricerca(valore) for nome, valore in campi.items()}
            corrispondenze = termini.intersection(set().union(*token.values()))
            if not corrispondenze:
                continue
            punteggio = (
                4 * len(termini.intersection(token["titolo"]))
                + 3 * len(termini.intersection(token["categoria"]))
                + 2 * len(termini.intersection(token["contenuto"]))
                + len(termini.intersection(token["fonti"]))
            )
            risultati.append({
                "id": sid,
                "titolo": str(meta.get("titolo") or "Sensazione"),
                "categoria": str(meta.get("categoria") or ""),
                "stato": str(meta.get("stato") or "DISPONIBILE"),
                "punteggio": punteggio,
                "corrispondenze": sorted(corrispondenze),
                "contenuto": testo,
                "fonti": list(meta.get("fonti") or []),
                "collegamenti": list(meta.get("collegamenti") or []),
                "creato_il": str(meta.get("creato_il") or ""),
            })
        risultati.sort(
            key=lambda x: (int(x["punteggio"]), str(x["creato_il"])),
            reverse=True,
        )
        return risultati[:limite]

    @_sincronizzato
    def prepara_contesto_creativo(
        self, tema: str, *, limite_voci: int = 6, limite_caratteri: int = 5000
    ) -> dict[str, Any]:
        """Prepara materiali richiamabili da un futuro lavoro creativo.

        Restituisce testo e riferimenti alle voci originali. Non scrive
        manoscritti, non salva nuove sensazioni e non chiama alcun modello.
        """
        limite_caratteri = max(500, min(int(limite_caratteri), 20000))
        voci = self.cerca_sensazioni(tema, limite=limite_voci)
        sezioni = []
        riferimenti = []
        usati = 0
        for voce in voci:
            fonte = ", ".join(voce["fonti"]) if voce["fonti"] else "non specificata"
            intestazione = (
                f"[Sensazione {voce['id']}] {voce['titolo']} "
                f"({voce['categoria'] or 'senza categoria'}; fonte: {fonte})"
            )
            corpo = str(voce["contenuto"]).strip()
            blocco = f"{intestazione}\n{corpo}"
            residuo = limite_caratteri - usati
            if residuo <= 0:
                break
            if len(blocco) > residuo:
                if residuo > len(intestazione) + 32:
                    blocco = blocco[:residuo - 1].rstrip() + "…"
                else:
                    break
            sezioni.append(blocco)
            usati += len(blocco) + 2
            riferimenti.append({
                "id": voce["id"], "titolo": voce["titolo"],
                "punteggio": voce["punteggio"],
                "corrispondenze": voce["corrispondenze"],
                "fonti": voce["fonti"],
            })
        return {
            "tema": str(tema or "").strip(),
            "contesto": "\n\n".join(sezioni),
            "riferimenti": riferimenti,
            "numero_materiali": len(riferimenti),
        }

    @_sincronizzato
    def leggi_sensazione(self, identificativo: str) -> dict[str, Any]:
        """Restituisce metadati e testo di una singola sensazione."""
        cartella = self._cartella_sensazione(identificativo)
        return {
            "metadati": _leggi_json(cartella / "metadati.json"),
            "contenuto": (cartella / "sensazione.md").read_text(encoding="utf-8"),
        }

    @_sincronizzato
    def unisci_suggestioni(
        self,
        primo_id: str,
        secondo_id: str,
        titolo: str,
        contenuto: str,
        interpretazione: str,
    ) -> dict[str, Any]:
        """Crea una nuova idea dalla rielaborazione di due suggestioni.

        Le suggestioni originarie restano intatte; la nuova voce conserva
        gli identificativi di provenienza e collegamenti bidirezionali.
        """
        primo = str(primo_id or "").strip()
        secondo = str(secondo_id or "").strip()
        if not primo or not secondo or primo == secondo:
            raise ValueError("Servono due suggestioni distinte.")
        nome = str(titolo or "").strip()
        testo = str(contenuto or "").strip()
        motivazione = str(interpretazione or "").strip()
        if not nome or not testo or not motivazione:
            raise ValueError("Titolo, contenuto e interpretazione sono obbligatori.")
        cartella_primo = self._cartella_suggestione(primo)
        cartella_secondo = self._cartella_suggestione(secondo)
        meta_primo = _leggi_json(cartella_primo / "metadati.json")
        meta_secondo = _leggi_json(cartella_secondo / "metadati.json")
        fonti = list(dict.fromkeys(
            [str(x) for x in meta_primo.get("fonti", []) if str(x).strip()]
            + [str(x) for x in meta_secondo.get("fonti", []) if str(x).strip()]
            + [f"suggestione:{primo}", f"suggestione:{secondo}"]
        ))
        nuova = self.crea_suggestione(nome, testo, fonti=fonti)
        cartella_nuova = self._cartella_suggestione(nuova["id"])
        metadati = _leggi_json(cartella_nuova / "metadati.json")
        metadati["origine_suggestioni"] = [primo, secondo]
        _scrivi_json(cartella_nuova / "metadati.json", metadati)
        nota = f"Origine della nuova idea: {motivazione}"
        self.collega_suggestioni(nuova["id"], primo, nota)
        self.collega_suggestioni(nuova["id"], secondo, nota)
        self.annota_evoluzione_suggestione(
            nuova["id"], motivazione, categoria="associazione", fonti=fonti
        )
        return {
            **nuova,
            "origine_suggestioni": [primo, secondo],
            "titoli_origine": [
                str(meta_primo.get("titolo") or "Suggestione"),
                str(meta_secondo.get("titolo") or "Suggestione"),
            ],
        }
    @_sincronizzato
    def collega_suggestioni(
        self, primo_id: str, secondo_id: str, nota: str = ""
    ) -> str:
        """Registra un collegamento esplicito e bidirezionale tra due idee."""
        if primo_id == secondo_id:
            raise ValueError("Una suggestione non può essere collegata a sé stessa.")
        self._cartella_suggestione(primo_id)
        self._cartella_suggestione(secondo_id)
        self.collegamenti.mkdir(parents=True, exist_ok=True)
        coppia = sorted((str(primo_id), str(secondo_id)))
        nome = f"{coppia[0]}_{coppia[1]}.json"
        percorso = self.collegamenti / nome
        if percorso.exists():
            return str(percorso)
        _scrivi_json(percorso, {
            "id": uuid.uuid4().hex[:12],
            "suggestioni": coppia,
            "nota": str(nota or "").strip(),
            "creato_il": _ora_iso(),
        })
        return str(percorso)

    @_sincronizzato
    def elenca_collegamenti(self, identificativo: str) -> list[dict[str, Any]]:
        self._cartella_suggestione(identificativo)
        risultati = []
        if not self.collegamenti.exists():
            return risultati
        for file in self.collegamenti.glob("*.json"):
            record = _leggi_json(file)
            if identificativo in record.get("suggestioni", []):
                risultati.append(record)
        return risultati
