"""
isola_strumento_visione_web.py — visione e web di ISOLA
version: 0.3.11

0.3.11 — ESITO ESPLICITO DEI DOWNLOAD PARZIALI
  Un errore durante lo streaming di una pagina non viene più trattato come
  lettura riuscita: restituisce un esito di download interrotto.

0.3.10 — DIAGNOSTICA DEI SERVIZI DI RICERCA INVERSA
  Registra i fallimenti dei servizi alternativi di upload e ricerca immagini; i fallback e i risultati restituiti restano invariati.

0.3.9 — MIGRAZIONE AL PACCHETTO DDGS
  Dichiara ddgs come dipendenza principale, mantenendo il fallback
  duckduckgo_search per compatibilità temporanea con installazioni esistenti.
  Le API text() e images() e i relativi parametri restano invariati.

0.3.8 — IMMAGINI INDIVIDUATE NELLE PAGINE WEB
  La lettura delle pagine restituisce anche i riferimenti alle immagini
  presenti nell'area principale, senza scaricarle né analizzarle. Ogni
  riferimento è esplicitamente distinto da un'osservazione dei pixel.

0.3.7 — CACHE E SESSIONE HTTP
  La cache web è limitata (LRU + TTL) e distingue la profondità dei risultati.
  Le richieste HTTP riutilizzano una Session e chiudono ogni risposta; la
  sessione viene chiusa dal coordinatore durante lo spegnimento.
  
0.3.6 — FIX ERRORI RICERCA IMMAGINI
  Importa json per serializzare gli esiti di errore di search_and_save_image.

0.3.5 — ESTRAZIONE RISPOSTE WORKER CENTRALIZZATA
  Delega a isola_llm l'estrazione del contenuto multimodale, mantenendo
  il metodo statico locale per compatibilità.

0.3.4 — RICERCA E ARCHIVIAZIONE VISIVA AFFIDABILI
  Accetta formati immagine decodificabili da Pillow, rifiuta valutazioni
  Gemma senza punteggio valido, registra la diagnostica dei candidati
  e rimuove i file parziali se il salvataggio della coppia fallisce.

0.3.3 — CONTEGGIO DELLA MEMORIA VISIVA
  Aggiunge count_memory_images(): conta immagini totali e file con/senza
  nota .txt associata, senza aprire o analizzare i pixel.

0.3.2 — RISPOSTE VISIVE VERIFICABILI
  Rifiuta analisi multimodali troncate, supporta GIF locali e distingue
  esplicitamente l'eventuale fallimento della visione dai risultati inversi web.

0.3.1 — NORMALIZZAZIONE COMPLETA DEI PIXEL
  Applica EXIF ai byte inviati, serializza i formati immagine normalizzati
  e converte le GIF usando il primo fotogramma. identify_image rilancia
  gli errori visivi per una gestione affidabile nel ciclo conversazionale.


0.3.0 — IDENTIFY_IMAGE COME OSSERVATORE VISIVO PURO
  Il prompt descrive i pixel senza imporre identificazioni o query web.
  La ricerca web non parte automaticamente e resta uno strumento separato.
  max_tokens (700), modello, worker e preparazione immagini invariati.

0.2.2 — WORKER UNICO E GESTIONE DELLE ANALISI FALLITE
  Le richieste multimodali usano IsolaLLM.interprete() quando il worker
  e' iniettato dallo shell; il fallback HTTP resta per uso standalone.
  Le risposte vuote o fallite non producono punteggi fittizi: i candidati
  non analizzati vengono ignorati e i percorsi diretti segnalano l'errore.

0.2.1 — NORMALIZZAZIONE JPEG PER GEMMA 4
  Le immagini JPEG/JFIF vengono decodificate e riscritte come JPEG RGB
  standard prima dell'invio multimodale; Pillow e' una dipendenza esplicita.

0.2.0 — SUPPORTO JFIF IN MEMORYVISION
  Il loader locale riconosce .jfif come JPEG, con MIME image/jpeg;
  list_memory_images() include la stessa estensione.

FASE 4-C: migrato da owui_tool_visione_web.py (v2.10.0).
Funzioni e schemi INVARIATI (7 strumenti). Nessuna dipendenza OWUI:
memoryvision e il modello visivo vengono riallineati dallo shell.

title: Isola — Visione e Web
author: Isola CustomTkinter
description: Ricerca web e visiva, lettura diretta delle immagini locali
in memoryvision, identificazione semantica e ricerca visiva inversa,
memoria visiva permanente.
requirements: requests, beautifulsoup4, pydantic, ddgs, pillow
"""

from pydantic import BaseModel, Field
from collections import OrderedDict
from contextlib import contextmanager
import requests
import json
import threading
import time
from pathlib import Path
from urllib.parse import urlparse, urljoin, unquote, quote_plus
import ipaddress
import socket
import re
import base64
from datetime import datetime
import logging

LOGGER = logging.getLogger("isola.visione_web")


class Tools:

    class Valves(BaseModel):
        MAX_RESULTS: int = Field(
            default=10,
            description="Numero massimo di risultati di ricerca testuale da restituire",
        )

        VISUAL_DIR: str = Field(
            default=r"F:\OPEN WebUI\data\uploads\memoryvision",
            description="Cartella locale dove si trovano e vengono salvate le immagini",
        )

        LMSTUDIO_API_URL: str = Field(
            default="http://localhost:1234/v1/chat/completions",
            description="Endpoint locale di LM Studio per l'analisi visiva",
        )

        VISION_MODEL: str = Field(
            default="gemma4-12b-qat-uncensored-hauhaucs-balanced",
            description="Nome del modello visivo attivo in LM Studio",
        )

        MAX_IMAGE_BYTES: int = Field(
            default=25 * 1024 * 1024,
            description="Dimensione massima consentita per ogni immagine (byte)",
        )

        VISUAL_CANDIDATES: int = Field(
            default=4,
            description="Numero predefinito di immagini da valutare per ogni ricerca visiva web",
        )

        REVERSE_SEARCH_PROVIDER: str = Field(
            default="yandex",
            description="Motore per ricerca inversa ('yandex' gratuito oppure 'serpapi')",
        )

        SERPAPI_KEY: str = Field(
            default="",
            description="Opzionale: API key di SerpApi per usare Google Lens in identify_reverse_image",
        )

    _QUERY_CACHE_MAX = 128
    _QUERY_CACHE_TTL_S = 120.0

    def __init__(self):
        self.valves = self.Valves()
        self._query_cache = OrderedDict()
        self._query_cache_lock = threading.RLock()
        self._http_lock = threading.RLock()
        self._http_session = requests.Session()
        self._http_chiuso = False
        self.llm = None

    @contextmanager
    def _risposta_http(self, metodo: str, url: str, **kwargs):
        """Esegue una richiesta sulla sessione condivisa e chiude sempre la risposta."""
        with self._http_lock:
            if self._http_chiuso:
                raise RuntimeError("La sessione HTTP della Visione Web è chiusa.")
            risposta = self._http_session.request(metodo, url, **kwargs)
            try:
                yield risposta
            finally:
                risposta.close()

    def chiudi(self) -> None:
        """Chiude la sessione HTTP dopo l'arresto dei worker che usano lo strumento."""
        with self._http_lock:
            if not self._http_chiuso:
                self._http_session.close()
                self._http_chiuso = True

    def _query_cache_get(self, chiave):
        adesso = time.monotonic()
        with self._query_cache_lock:
            voce = self._query_cache.get(chiave)
            if voce is None:
                return None
            scadenza, risultato = voce
            if scadenza <= adesso:
                self._query_cache.pop(chiave, None)
                return None
            self._query_cache.move_to_end(chiave)
            return risultato

    def _query_cache_set(self, chiave, risultato: str) -> None:
        adesso = time.monotonic()
        with self._query_cache_lock:
            scadute = [
                key for key, (scadenza, _valore) in self._query_cache.items()
                if scadenza <= adesso
            ]
            for key in scadute:
                self._query_cache.pop(key, None)
            self._query_cache[chiave] = (
                adesso + self._QUERY_CACHE_TTL_S, risultato
            )
            self._query_cache.move_to_end(chiave)
            while len(self._query_cache) > self._QUERY_CACHE_MAX:
                self._query_cache.popitem(last=False)

    @staticmethod
    def _contenuto_da_worker(esito) -> str:
        """Wrapper di compatibilità per l'estrattore condiviso."""
        from isola_llm import estrai_contenuto_worker
        return estrai_contenuto_worker(esito)

    def _chiama_llm(self, payload: dict) -> str:
        """Usa il worker condiviso; HTTP resta disponibile standalone."""
        if self.llm is not None:
            contenuto = self._contenuto_da_worker(self.llm.interprete(payload))
            if contenuto:
                return contenuto
            raise RuntimeError("Il worker LM Studio non ha restituito contenuto visivo.")
        with self._risposta_http(
            "POST", self.valves.LMSTUDIO_API_URL, json=payload, timeout=90
        ) as response:
            if response.status_code != 200:
                raise RuntimeError(
                    f"Errore API LM Studio ({response.status_code}): {response.text}"
                )
            contenuto = self._contenuto_da_worker(response.json())
            if not contenuto:
                raise RuntimeError("LM Studio ha restituito una risposta multimodale vuota.")
            return contenuto
    # ------------------------------------------------------------------
    # MOTORE DI RICERCA
    # ------------------------------------------------------------------

    def _get_ddgs_engine(self):
        try:
            from ddgs import DDGS

            return DDGS
        except ImportError:
            try:
                # Compatibilità temporanea con ambienti non ancora migrati a ddgs.
                from duckduckgo_search import DDGS

                return DDGS
            except ImportError:
                return None

    # ------------------------------------------------------------------
    # RICONOSCIMENTO DEL SITO INDICATO NELLA RICHIESTA
    # ------------------------------------------------------------------

    def _normalize_site_domain(self, site: str) -> str:
        candidate = (site or "").strip().lower()
        if not candidate:
            return ""
        candidate = re.sub(r"^site:", "", candidate)
        if "://" not in candidate:
            candidate = "//" + candidate
        try:
            host = urlparse(candidate).hostname or ""
        except Exception:
            return ""
        host = host.lower().rstrip(".")
        if host.startswith("www."):
            host = host[4:]
        if not re.fullmatch(
            r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}",
            host,
        ):
            return ""
        if host in {"localhost", "local"}:
            return ""
        return host

    def _source_matches_site(self, source_url: str, site_domain: str) -> bool:
        if not site_domain:
            return True
        try:
            host = (urlparse(source_url).hostname or "").lower().rstrip(".")
            if host.startswith("www."):
                host = host[4:]
            return host == site_domain or host.endswith("." + site_domain)
        except Exception:
            return False

    def _resolve_search_target(self, query: str, site_filter: str = ""):
        original = (query or "").strip()
        cleaned = original
        domain = self._normalize_site_domain(site_filter)

        url_pattern = re.compile(
            r"(?i)\b(?:https?://)?(?:www\.)?(?:[a-z0-9-]+\.)+[a-z]{2,63}(?:/[^\s]*)?"
        )
        match = url_pattern.search(cleaned)
        if match:
            candidate = match.group(0).rstrip(".,;:!?)]")
            if not domain:
                domain = self._normalize_site_domain(candidate)
            cleaned = cleaned.replace(match.group(0), " ", 1)

        site_match = re.search(r"(?i)\bsite:([^\s]+)", cleaned)
        if site_match:
            if not domain:
                domain = self._normalize_site_domain(site_match.group(1))
            cleaned = cleaned.replace(site_match.group(0), " ", 1)

        command_patterns = (
            r"(?i)\b(?:e\s+)?(?:vai|and[aie]|accedi|naviga)\s+(?:su|in|a)\b",
            r"(?i)\b(?:e\s+)?(?:cerca|ricerca|guarda|osserva)\s+(?:su|in|nel|nella|sul|sulla)\b",
            r"(?i)\b(?:e\s+)?(?:apri|visita)\b",
        )
        for pattern in command_patterns:
            cleaned = re.sub(pattern, " ", cleaned)

        if domain:
            cleaned = re.sub(r"(?i)\bsite:\s*", " ", cleaned)
            cleaned = re.sub(
                r"(?i)^\s*(?:e\s+)?(?:cerca|ricerca|guarda|osserva|trova)\b",
                " ",
                cleaned,
            )
            cleaned = cleaned.strip()
            cleaned = re.sub(r"(?i)\s+(?:su|in|presso)$", "", cleaned)

        if not cleaned and domain:
            # L'intera query era un URL: il tema si ricava dall'ultimo
            # segmento del percorso. Senza questo, un link puro veniva
            # rifiutato con "non ho individuato il tema" pur avendo un
            # dominio valido (es. .../wiki/Influenza_(malattia)).
            path = urlparse(original).path
            segment = unquote(path.rstrip("/").split("/")[-1]) if path else ""
            segment = re.sub(r"[_\-+]+", " ", segment).strip()
            cleaned = re.sub(r"\s+", " ", segment)
        cleaned = re.sub(r"\s+", " ", cleaned).strip(" \t,;:-")
        return cleaned, domain

    # ------------------------------------------------------------------
    # RICERCA WEB TESTUALE
    # ------------------------------------------------------------------

    def search_web(
        self,
        query: str,
        site_filter: str = "",
        depth: int = 3,
        save_to_memory: bool = False,
    ) -> str:
        """Esegue ricerche web tramite ddgs.text()."""
        try:
            cleaned_query, site_domain = self._resolve_search_target(query, site_filter)
            cleaned_query = re.sub(r"""["'()\[\]{}]""", "", cleaned_query).strip()

            if not cleaned_query:
                if site_domain:
                    return (
                        f"Ho riconosciuto il dominio {site_domain} ma non ho un "
                        "tema da cercare: dammi il tema (es. 'influenza sintomi')."
                    )
                return "Non ho individuato il tema da cercare."

            final_query = (
                f"site:{site_domain} {cleaned_query}" if site_domain else cleaned_query
            )
            depth_effettiva = max(1, int(depth))
            cache_key = (
                final_query.casefold(), depth_effettiva, self.valves.MAX_RESULTS
            )
            risultato_cache = self._query_cache_get(cache_key)
            if risultato_cache is not None:
                return risultato_cache

            formatted_results = []
            DDGS_Class = self._get_ddgs_engine()

            if DDGS_Class:
                with DDGS_Class() as ddgs:
                    raw_results = list(
                        ddgs.text(
                            final_query,
                            region="it-it",
                            safesearch="off",
                            max_results=self.valves.MAX_RESULTS,
                        )
                    )

                accepted = 0
                for result in raw_results:
                    source_url = result.get("href", "")
                    if site_domain and not self._source_matches_site(
                        source_url, site_domain
                    ):
                        continue

                    formatted_results.append(
                        f"Titolo: {result.get('title')}\n"
                        f"Link: {source_url}\n"
                        f"Snippet: {result.get('body')}\n"
                    )
                    accepted += 1
                    if accepted >= depth_effettiva:
                        break

            output_text = (
                "\n".join(formatted_results)
                if formatted_results
                else (
                    f"Nessun risultato trovato sul dominio {site_domain}."
                    if site_domain
                    else "Nessun risultato."
                )
            )

            self._query_cache_set(cache_key, output_text)
            return output_text

        except Exception as e:
            return f"Errore ricerca web: {str(e)}"

    # ------------------------------------------------------------------
    # LETTURA DIRETTA DELLE IMMAGINI LOCALI IN MEMORYVISION (SOLO IMMAGINI)
    # ------------------------------------------------------------------

    def _load_local_memory_image(self, target: str):
        """
        Cerca e carica esclusivamente un file immagine dentro VISUAL_DIR.
        Ignora qualsiasi file .txt o esterno alla cartella configurata.
        Restituisce (bytes, mime, extension, resolved_path) oppure None.
        """
        raw = (target or "").strip().strip('"').strip("'")
        if not raw:
            return None

        allowed_ext = {
            ".jpg": "jpeg",
            ".jpeg": "jpeg",
            ".jfif": "jpeg",
            ".png": "png",
            ".webp": "webp",
            ".gif": "gif",
        }

        base_dir = Path(self.valves.VISUAL_DIR).resolve()
        if not base_dir.exists() or not base_dir.is_dir():
            return None

        candidate_name = Path(raw).name
        if not candidate_name:
            return None

        if Path(candidate_name).suffix.lower() == ".txt":
            return None

        matched_path = None
        direct_path = (base_dir / candidate_name).resolve()

        if direct_path.parent == base_dir and direct_path.is_file():
            if direct_path.suffix.lower() in allowed_ext:
                matched_path = direct_path

        if matched_path is None and Path(candidate_name).suffix == "":
            for ext in allowed_ext:
                probe = (base_dir / f"{candidate_name}{ext}").resolve()
                if probe.parent == base_dir and probe.is_file():
                    matched_path = probe
                    break

        if matched_path is None:
            return None

        max_bytes = max(1024, int(self.valves.MAX_IMAGE_BYTES))
        if matched_path.stat().st_size > max_bytes:
            return None

        ext = matched_path.suffix.lower()
        mime = allowed_ext[ext]
        return matched_path.read_bytes(), mime, ext, matched_path

    def list_memory_images(self) -> str:
        """
        Elenca esclusivamente i nomi dei file immagine presenti nella cartella
        memoryvision, senza leggere alcun file .txt.
        """
        base_dir = Path(self.valves.VISUAL_DIR)
        if not base_dir.exists() or not base_dir.is_dir():
            return "La cartella memoryvision non esiste o non è accessibile."

        allowed_ext = {".jpg", ".jpeg", ".jfif", ".png", ".webp", ".gif"}
        images = sorted(
            f.name
            for f in base_dir.iterdir()
            if f.is_file() and f.suffix.lower() in allowed_ext
        )

        if not images:
            return "Nessuna immagine trovata nella cartella memoryvision."

        elenco = "\n".join(f"- {name}" for name in images)
        return f"IMMAGINI PRESENTI IN MEMORYVISION ({len(images)}):\n{elenco}"

    def count_memory_images(self) -> str:
        """
        Conta le immagini in memoryvision e distingue quelle con una nota
        testuale .txt associata da quelle senza nota. Non legge i pixel.
        """
        base_dir = Path(self.valves.VISUAL_DIR)
        if not base_dir.exists() or not base_dir.is_dir():
            return "La cartella memoryvision non esiste o non è accessibile."

        allowed_ext = {".jpg", ".jpeg", ".jfif", ".png", ".webp", ".gif"}
        try:
            images = [
                f for f in base_dir.iterdir()
                if f.is_file() and f.suffix.lower() in allowed_ext
            ]
            con_nota = sum(
                1 for image_path in images
                if image_path.with_suffix(".txt").is_file()
            )
        except OSError as exc:
            return (
                "Non riesco a contare le immagini in memoryvision: "
                f"{type(exc).__name__}."
            )

        totale = len(images)
        senza_nota = totale - con_nota
        return (
            f"MEMORYVISION: {totale} immagini totali. "
            f"{con_nota} con nota testuale .txt associata; "
            f"{senza_nota} senza nota. "
            "Il conteggio riguarda i file presenti, non la verifica del loro contenuto."
        )

    # ------------------------------------------------------------------
    # VALUTAZIONE VISIVA E IDENTIFICAZIONE CON GEMMA 4
    # ------------------------------------------------------------------

    def _prepare_for_vision(self, img_bytes: bytes, mime: str, max_side: int = 1600, max_bytes: int = 1_500_000):
        """Ridimensiona l'immagine PRIMA dell'invio, se Pillow e' disponibile.
        Il loader di llama.cpp ridimensiona comunque: anticipare la riduzione
        conserva meglio i dettagli (testi, numeri, piccoli oggetti) e
        alleggerisce la richiesta. Senza Pillow invia il file com'e', senza
        errori. Restituisce (bytes, mime)."""
        try:
            from io import BytesIO
            from PIL import Image, ImageOps
        except Exception as exc:
            raise RuntimeError(
                "Pillow non e' disponibile: impossibile normalizzare l'immagine "
                "prima dell'invio a Gemma 4."
            ) from exc
        try:
            im = Image.open(BytesIO(img_bytes))
            im.load()
            # Conserva il formato originale prima di EXIF transpose:
            # Pillow puo' restituire un oggetto senza attributo format.
            source_format = (getattr(im, "format", None) or mime).lower()
            # Le GIF vengono analizzate sul primo fotogramma.
            animated = bool(getattr(im, "is_animated", False))
            if animated:
                im.seek(0)
                im.load()
            im = ImageOps.exif_transpose(im)
            necessita_riduzione = (
                max(im.size) > max_side or len(img_bytes) > max_bytes
            )
            if (
                source_format not in {"png", "webp"}
                or necessita_riduzione
                or animated
            ):
                im = im.convert("RGB")
                if max(im.size) > max_side:
                    im.thumbnail((max_side, max_side))
                buf = BytesIO()
                im.save(buf, format="JPEG", quality=92, optimize=True)
                return buf.getvalue(), "jpeg"
            formato = "PNG" if source_format == "png" else "WEBP"
            buf = BytesIO()
            if formato == "PNG":
                im.save(buf, format=formato, optimize=True)
            else:
                im.save(buf, format=formato, quality=92, method=4)
            return buf.getvalue(), str(mime).lower()
        except Exception as exc:
            raise ValueError(
                "Immagine non decodificabile o non convertibile in JPEG "
                "standard per Gemma 4."
            ) from exc

    def _evaluate_image_candidate(
        self,
        img_bytes: bytes,
        mime: str,
        query: str,
        mode: str = "memoria",
        domanda: str = "",
    ) -> tuple:
        """
        Valuta un'immagine secondo l'intenzione visiva di Isola.
        Restituisce (punteggio, analisi).
        """
        instructions = {
            "mirata": (
                "Isola vuole osservare e comprendere con precisione ogni dettaglio "
                "di questa immagine. Esamina con cura: 1) tutti i numeri, le cifre, "
                "le lettere o le scritte visibili (trascrivili esattamente); "
                "2) se l'immagine è divisa in riquadri, passaggi o scene in sequenza, "
                "descrivi ogni riquadro separatamente nell'ordine corretto; "
                "3) gli oggetti, i personaggi e le azioni visibili. "
                "Non saltare dettagli piccoli e non inventare nulla che non sia visibile."
            ),
            "temporanea": (
                "Isola desidera osservare questa immagine senza conservarla. "
                "Descrivi gli elementi visibili, eventuali numeri o scritte, "
                "le caratteristiche, i particolari e l'atmosfera. "
                "Non inventare dettagli."
            ),
            "esplorativa": (
                "Isola sta esplorando questa immagine per cogliere dettagli, "
                "relazioni e connessioni inattese. Osserva forme, strutture, "
                "eventuali simboli, numeri o passaggi e distingui con chiarezza "
                "ciò che vedi da ciò che ipotizzi."
            ),
            "memoria": (
                "Valuta questa immagine come possibile ricordo visivo per "
                "Isola. Considera ciò che mostra nel dettaglio, la forza visiva, "
                "l'atmosfera, i colori e il possibile significato evocativo."
            ),
        }

        instruction = instructions.get(mode, instructions["mirata"])
        extra = f"DOMANDA SPECIFICA: {domanda.strip()}\n" if domanda and domanda.strip() else ""
        risposta = (
            "RISPOSTA ALLA DOMANDA: [risposta puntuale e dettagliata, basata solo su cio\u00e8 che e' "
            "visibile; se non e' visibile, dillo esplicitamente]\n"
            if domanda and domanda.strip() else ""
        )

        try:
            img_bytes, mime = self._prepare_for_vision(img_bytes, mime)
            b64_img = base64.b64encode(img_bytes).decode("utf-8")

            payload = {
                "model": self.valves.VISION_MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/{mime};base64,{b64_img}"
                                },
                            },
                            {
                                "type": "text",
                                "text": (
                                    f"INTENZIONE DI ISOLA: {mode.upper()}\n"
                                    f"RICHIESTA: {query}\n{extra}\n"
                                    f"{instruction}\n\n"
                                    "Rispondi in italiano con questo formato:\n"
                                    f"{risposta}"
                                    "PUNTEGGIO: [numero da 1 a 10]\n"
                                    "NUMERI E TESTI VISIBILI: [trascrivi numeri, cifre o parole visibili, oppure 'Nessuno']\n"
                                    "OSSERVAZIONE: [descrizione precisa e ordinata di ciò che si vede]\n"
                                    "ANALISI: [significato o sequenza logica di ciò che è rappresentato]\n"
                                    "POSSIBILE APPROFONDIMENTO: [eventuale dettaglio da osservare meglio; oppure 'Nessuno']\n\n"
                                    "Non inventare informazioni e non presentare ipotesi come fatti."
                                ),
                            },
                        ],
                    }
                ],
                "max_tokens": 700,
                "temperature": 0.1,
                "stream": False,
            }

            content = self._chiama_llm(payload)
            match = re.search(r"punteggio[:\s]*(\d+)", content, re.IGNORECASE)
            if not match:
                raise ValueError(
                    "Gemma non ha restituito un punteggio esplicito: "
                    "il candidato non può essere valutato."
                )
            score = int(match.group(1))
            if not 1 <= score <= 10:
                raise ValueError(
                    f"Punteggio Gemma fuori intervallo (1-10): {score}."
                )
            if not content.strip():
                raise ValueError("Gemma ha restituito un'analisi vuota.")
            return score, content

        except Exception as exc:
            raise RuntimeError(f"Analisi visiva non riuscita: {exc}") from exc

    def _clean_extracted_query(self, raw_q: str) -> str:
        """Ripulisce una query estratta dall'analisi visiva prima di passarla a search_web."""
        cleaned = (raw_q or "").strip().strip("[]\"'`.,;:-")
        cleaned = re.sub(r"(?i)^query\s*web\s*\d*\s*:\s*", "", cleaned)
        cleaned = re.sub(r"""["'()\[\]{}]""", "", cleaned)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        if not cleaned or cleaned.lower() in {
            "nessuna",
            "nessuno",
            "incerto",
            "incerta",
            "n/a",
            "non disponibile",
        }:
            return ""
        return cleaned

    def identify_image(self, target: str, domanda: str = "") -> str:
        """
        Osserva direttamente i pixel di un'immagine (memoryvision oppure URL).
        Restituisce una descrizione visiva neutrale, senza ricerca web automatica.
        'domanda' (opzionale): domanda puntuale su un dettaglio visibile.
        """
        raw_target = (target or "").strip()
        if not raw_target:
            return "Specifica il nome di un'immagine in memoryvision oppure un URL."

        local_loaded = self._load_local_memory_image(raw_target)
        if local_loaded is not None:
            image_bytes, mime, _, resolved_path = local_loaded
            source_label = resolved_path.name
        elif raw_target.lower().startswith(("http://", "https://")):
            downloaded = self._download_image(raw_target)
            if not downloaded:
                return "Impossibile scaricare l'immagine dall'URL fornito."
            image_bytes, mime, _ = downloaded
            source_label = raw_target
        else:
            return f"Immagine '{raw_target}' non trovata in memoryvision."

        extra = (
            f"DOMANDA SPECIFICA: {domanda.strip()}\n"
            if domanda and domanda.strip()
            else ""
        )
        risposta = (
            "RISPOSTA ALLA DOMANDA: [risposta puntuale, basata esclusivamente "
            "sui pixel; se il dettaglio non e' visibile, dichiaralo].\n"
            if domanda and domanda.strip()
            else ""
        )

        try:
            image_bytes, mime = self._prepare_for_vision(image_bytes, mime)
            b64_img = base64.b64encode(image_bytes).decode("utf-8")
            payload = {
                "model": self.valves.VISION_MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/{mime};base64,{b64_img}"
                                },
                            },
                            {
                                "type": "text",
                                "text": (
                                    "Descrivi questa immagine in italiano basandoti "
                                    "esclusivamente sui pixel che puoi osservare. "
                                    "Non cercare di indovinare identita', nomi, luoghi, "
                                    "epoche o contesti non dimostrabili dall'immagine. "
                                    "Non aggiungere elementi plausibili ma non visibili. "
                                    "Se un dettaglio e' piccolo, sfocato, coperto o "
                                    "ambiguo, dichiaralo esplicitamente. Distingui "
                                    "sempre osservazioni certe e incertezze.\n"
                                    f"{extra}\n"
                                    "Organizza la risposta in questo formato:\n"
                                    f"{risposta}"
                                    "DESCRIZIONE: [soggetti, oggetti, numero e posizione "
                                    "degli elementi, posture, abiti, colori, sfondo, "
                                    "composizione e dettagli effettivamente visibili]\n"
                                    "TESTI VISIBILI: [trascrizione fedele di scritte e "
                                    "numeri leggibili, oppure 'Nessuno' o 'Non leggibili']\n"
                                    "DETTAGLI INCERTI: [elementi non distinguibili con "
                                    "sicurezza, oppure 'Nessuno']"
                                ),
                            },
                        ],
                    }
                ],
                "max_tokens": 700,
                "temperature": 0.1,
                "stream": False,
            }

            vision_text = self._chiama_llm(payload)
            if not vision_text:
                raise RuntimeError("LM Studio ha restituito un'analisi vuota.")

        except Exception as e:
            raise RuntimeError(f"Analisi visiva non riuscita: {type(e).__name__}: {e}") from e

        return (
            f"OSSERVAZIONE DIRETTA DEI PIXEL ({source_label})\n\n"
            f"{vision_text}"
        )

    # ------------------------------------------------------------------
    # RICERCA VISIVA INVERSA (CORRISPONDENZA PIXEL / IMMAGINE SUL WEB)
    # ------------------------------------------------------------------

    def _upload_temp_public_image(
        self, img_bytes: bytes, filename: str, mime: str
    ) -> str:
        """
        Carica temporaneamente un'immagine locale su un host effimero
        per ottenere un URL pubblico necessario ai motori di ricerca inversa.
        """
        content_type = f"image/{mime}"

        try:
            with self._risposta_http(
                "POST", "https://tmpfiles.org/api/v1/upload",
                files={"file": (filename, img_bytes, content_type)},
                timeout=25,
            ) as resp:
                if resp.status_code == 200:
                    data = resp.json()
                    raw_url = data.get("data", {}).get("url", "")
                    if raw_url:
                        return raw_url.replace("tmpfiles.org/", "tmpfiles.org/dl/", 1)
        except Exception:
            LOGGER.debug("Upload temporaneo su tmpfiles.org non riuscito", exc_info=True)

        try:
            with self._risposta_http(
                "POST", "https://0x0.st",
                files={"file": (filename, img_bytes, content_type)},
                headers={"User-Agent": "IsolaVisionTool/1.0"},
                timeout=25,
            ) as resp:
                if resp.status_code == 200:
                    link = resp.text.strip()
                    if link.startswith(("http://", "https://")):
                        return link
        except Exception:
            LOGGER.debug("Upload temporaneo su 0x0.st non riuscito", exc_info=True)

        LOGGER.warning("Nessun servizio di upload temporaneo ha accettato l'immagine")
        return ""

    def _query_reverse_engine(self, public_image_url: str) -> list:
        """
        Interroga il motore di ricerca inversa e restituisce una lista di
        corrispondenze (entità/tag visivi, pagine, link) trovate per l'immagine.
        """
        from bs4 import BeautifulSoup

        matches = []
        provider = (self.valves.REVERSE_SEARCH_PROVIDER or "yandex").strip().lower()

        if provider == "serpapi" and self.valves.SERPAPI_KEY.strip():
            try:
                with self._risposta_http(
                    "GET", "https://serpapi.com/search.json",
                    params={
                        "engine": "google_lens",
                        "url": public_image_url,
                        "api_key": self.valves.SERPAPI_KEY.strip(),
                    },
                    timeout=30,
                ) as resp:
                    if resp.status_code == 200:
                        data = resp.json()
                        for item in data.get("visual_matches", [])[:6]:
                            title = (item.get("title") or "").strip()
                            link = (item.get("link") or "").strip()
                            source = (item.get("source") or "").strip()
                            if title or link:
                                matches.append(f"Titolo: {title} ({source})\nLink: {link}")
                        return matches
            except Exception:
                LOGGER.debug("Ricerca inversa SerpAPI non riuscita", exc_info=True)

        try:
            search_url = f"https://yandex.com/images/search?rpt=imageview&url={quote_plus(public_image_url)}"
            headers = {
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/128.0.0.0 Safari/537.36"
                ),
                "Accept-Language": "it-IT,it;q=0.9,en-US;q=0.8,en;q=0.7",
            }
            with self._risposta_http(
                "GET", search_url, headers=headers, timeout=25
            ) as resp:
                if resp.status_code == 200:
                    soup = BeautifulSoup(resp.text, "html.parser")

                    for tag in soup.select(".CbirTags-Item, .Tags-Item")[:6]:
                        txt = tag.get_text(" ", strip=True)
                        if txt:
                            matches.append(f"Entità / Tag visivo rilevato: {txt}")

                    for card in soup.select(".CbirSites-Item")[:5]:
                        title_el = card.select_one(".CbirSites-ItemTitle a, a")
                        desc_el = card.select_one(".CbirSites-ItemDescription")
                        title = title_el.get_text(" ", strip=True) if title_el else ""
                        href = title_el.get("href", "") if title_el else ""
                        desc = desc_el.get_text(" ", strip=True) if desc_el else ""
                        if title or href:
                            matches.append(
                                f"Pagina corrispondente: {title}\nLink: {href}\nDettaglio: {desc[:180]}"
                            )
        except Exception:
            LOGGER.warning("Ricerca inversa Yandex non riuscita", exc_info=True)

        return matches

    def identify_reverse_image(self, target: str) -> str:
        """
        Esegue una vera ricerca visiva inversa partendo dall'immagine stessa
        (nome file locale in memoryvision oppure URL http/https) per trovare
        corrispondenze visive esatte sul web (volti, attori, statue, opere o scene).
        """
        raw_target = (target or "").strip()
        if not raw_target:
            return "Specifica il nome di un'immagine in memoryvision oppure un URL."

        local_loaded = self._load_local_memory_image(raw_target)
        is_local = False

        if local_loaded is not None:
            image_bytes, mime, _, resolved_path = local_loaded
            source_label = resolved_path.name
            is_local = True
        elif raw_target.lower().startswith(("http://", "https://")):
            downloaded = self._download_image(raw_target)
            if not downloaded:
                return "Impossibile scaricare l'immagine dall'URL fornito."
            image_bytes, mime, _ = downloaded
            source_label = raw_target
            public_url = raw_target
        else:
            return f"Immagine '{raw_target}' non trovata in memoryvision."

        try:
            _, quick_vision = self._evaluate_image_candidate(
                image_bytes,
                mime,
                f"Descrizione oggettiva rapida di {source_label}",
                mode="temporanea",
            )
        except Exception as exc:
            # La ricerca inversa puo' proseguire, senza fingere un'osservazione.
            quick_vision = f"Non disponibile: {exc}"

        if is_local:
            public_url = self._upload_temp_public_image(image_bytes, source_label, mime)
            if not public_url:
                etichetta = (
                    "ANALISI GEMMA NON DISPONIBILE"
                    if quick_vision.startswith("Non disponibile:")
                    else "OSSERVAZIONE DI GEMMA 4"
                )
                return (
                    f"Caricamento temporaneo non riuscito per '{source_label}'. "
                    "Puoi usare identify_image per la verifica testuale.\n\n"
                    f"--- {etichetta} ---\n{quick_vision}"
                )

        reverse_matches = self._query_reverse_engine(public_url)

        etichetta = (
            "ANALISI GEMMA NON DISPONIBILE"
            if quick_vision.startswith("Non disponibile:")
            else "OSSERVAZIONE DI GEMMA 4"
        )
        if not reverse_matches:
            return (
                f"RICERCA VISIVA INVERSA ({source_label})\n"
                "Il motore inverso non ha restituito corrispondenze leggibili "
                "(possibile blocco anti-bot o immagine inedita).\n\n"
                f"--- {etichetta} ---\n{quick_vision}"
            )

        matches_text = "\n\n".join(reverse_matches)
        return (
            f"RICERCA VISIVA INVERSA COMPLETATA ({source_label})\n\n"
            f"--- CORRISPONDENZE VISIVE TROVATE SUL WEB ---\n"
            f"{matches_text}\n\n"
            f"--- {etichetta} ---\n"
            f"{quick_vision}"
        )

    # ------------------------------------------------------------------
    # SICUREZZA E ACQUISIZIONE DELLE IMMAGINI DAL WEB
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # LETTURA DEL TESTO DI UNA PAGINA WEB
    # ------------------------------------------------------------------
    def _html_to_text(self, html: str):
        """Titolo + testo leggibile: toglie script, stili, menu, piè di
        pagina e moduli. Ritorna (testo, titolo)."""
        titolo = ""
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(html, "html.parser")
            for tag in soup(["script", "style", "noscript", "svg", "nav",
                             "footer", "header", "aside", "form", "button"]):
                tag.decompose()
            titolo = soup.title.get_text(" ", strip=True) if soup.title else ""
            main = soup.find("article") or soup.find("main") or soup.body or soup
            pezzi = []
            for el in main.find_all(
                ["h1", "h2", "h3", "h4", "p", "li", "blockquote", "pre", "td"]
            ):
                testo = " ".join(el.get_text(" ", strip=True).split())
                if testo:
                    pezzi.append(testo)
            if not pezzi:
                unico = " ".join(main.get_text(" ", strip=True).split())
                pezzi = [unico] if unico else []
            out, ultimo = [], None
            for pezzo in pezzi:            # elenchi ripetuti vengono compattati
                if pezzo != ultimo:
                    out.append(pezzo)
                ultimo = pezzo
            return "\n".join(out), titolo
        except Exception:
            # Senza bs4 o con HTML corrotto: rimozione grezza dei tag.
            m = re.search(r"(?is)<title[^>]*>(.*?)</title>", html)
            titolo = " ".join(m.group(1).split()) if m else ""
            txt = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", html)
            txt = re.sub(r"(?s)<[^>]+>", " ", txt)
            for ent, sim in (("&nbsp;", " "), ("&amp;", "&"), ("&lt;", "<"),
                             ("&gt;", ">"), ("&quot;", '"')):
                txt = txt.replace(ent, sim)
            txt = re.sub(r"[ \t]+", " ", txt)
            txt = re.sub(r"\s*\n\s*", "\n", txt)
            txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
            return txt, titolo

    def _html_extract_images(self, html: str, page_url: str, limit: int = 20) -> list:
        """Individua immagini nell'area principale senza scaricarle o osservarle.

        I riferimenti sono candidati: la sicurezza dell'host e il download
        vengono verificati soltanto quando Isola sceglie identify_image().
        """
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(html, "html.parser")
            for tag in soup(["script", "style", "noscript", "nav", "footer",
                             "header", "aside", "form"]):
                tag.decompose()
            main = soup.find("article") or soup.find("main") or soup.body or soup
            trovate = []
            viste = set()

            def aggiungi(raw_url, alt="", didascalia=""):
                valore = str(raw_url or "").strip()
                if not valore or valore.startswith(("data:", "javascript:", "blob:")):
                    return
                assoluto = urljoin(page_url, valore).split("#", 1)[0]
                parsed = urlparse(assoluto)
                if (parsed.scheme not in ("http", "https") or not parsed.hostname
                        or parsed.username or parsed.password):
                    return
                chiave = assoluto.casefold()
                if chiave in viste:
                    return
                viste.add(chiave)
                trovate.append({
                    "url": assoluto,
                    "alt": " ".join(str(alt or "").split())[:300],
                    "caption": " ".join(str(didascalia or "").split())[:300],
                })

            for img in main.find_all("img"):
                figure = img.find_parent("figure")
                didascalia = ""
                if figure:
                    cap = figure.find("figcaption")
                    if cap:
                        didascalia = cap.get_text(" ", strip=True)
                aggiungi(
                    img.get("src") or img.get("data-src") or img.get("data-original"),
                    img.get("alt", ""),
                    didascalia,
                )
                srcset = img.get("srcset") or img.get("data-srcset") or ""
                for voce in str(srcset).split(","):
                    candidato = voce.strip().split()
                    if candidato:
                        aggiungi(candidato[0], img.get("alt", ""), didascalia)
                if len(trovate) >= limit:
                    break
            return trovate[:max(1, int(limit))]
        except Exception:
            return []

    def read_web_page(self, url: str, max_chars: int = 8000) -> str:
        """
        Scarica una pagina web e ne restituisce il TESTO (titolo + paragrafi).
        Non inventa nulla: se il download fallisce o la pagina non contiene
        testo, restituisce un errore esplicito. max_chars: 500..20000.
        """
        raw = (url or "").strip().strip("<>\"' ")
        if not raw:
            return "Dammi l'URL della pagina da leggere."
        if not raw.lower().startswith(("http://", "https://")):
            raw = "https://" + raw
        if not self._is_public_http_url(raw):
            return (
                "Indirizzo non consentito: solo pagine web pubbliche "
                "(http/https con host pubblico), niente reti locali o file."
            )
        try:
            max_chars = int(max_chars)
        except (TypeError, ValueError):
            max_chars = 8000
        max_chars = max(500, min(max_chars, 20000))
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        destinazione = raw
        pezzi, tot = [], 0
        try:
            for _ in range(5):
                with self._risposta_http(
                    "GET", destinazione, headers=headers,
                    timeout=(10, 25), stream=True, allow_redirects=False,
                ) as risposta:
                    if risposta.status_code in (301, 302, 303, 307, 308):
                        loc = risposta.headers.get("Location")
                        if not loc:
                            return "Redirect senza destinazione."
                        prossima = urljoin(destinazione, loc)
                    else:
                        if risposta.status_code != 200:
                            return f"La pagina ha risposto HTTP {risposta.status_code}."
                        ctype = (
                            risposta.headers.get("Content-Type") or ""
                        ).split(";")[0].strip().lower()
                        if ctype not in (
                            "text/html", "text/plain", "application/xhtml+xml"
                        ):
                            return (
                                "Formato non leggibile come testo: "
                                f"{ctype or 'sconosciuto'}."
                            )
                        try:
                            for pezzo in risposta.iter_content(chunk_size=65536):
                                if not pezzo:
                                    continue
                                tot += len(pezzo)
                                if tot > 2_000_000:
                                    break
                                pezzi.append(pezzo)
                        except requests.RequestException as errore:
                            return (
                                "Download interrotto durante la lettura della pagina: "
                                f"{type(errore).__name__}: {errore}"
                            )
                        break
                if not self._is_public_http_url(prossima):
                    return "Redirect verso un indirizzo non consentito."
                destinazione = prossima
            else:
                return "Troppi redirect."
        except requests.RequestException as e:
            return f"Download non riuscito: {e}"
        if not pezzi:
            return "Pagina vuota."
        corpo = b"".join(pezzi).decode("utf-8", errors="replace")
        testo, titolo = self._html_to_text(corpo)
        immagini = self._html_extract_images(corpo, destinazione)
        if not testo and not immagini:
            return (
                "La pagina non contiene testo leggibile né immagini individuabili "
                "(forse contiene solo JavaScript o è un file non testuale)."
            )
        totale = len(testo)
        troncato = totale > max_chars
        if troncato:
            testo = testo[:max_chars]
            if "\n" in testo[-300:]:
                testo = testo.rsplit("\n", 1)[0]
        testa = f"PAGINA: {titolo or '(senza titolo)'}\nURL: {destinazione}\n"
        if troncato:
            testa += (
                f"[TESTO TRONCATO: primi {len(testo)} di {totale} caratteri. "
                "Se serve il seguito, chiedilo esplicitamente.]\n"
            )
        risultato = testa + "\n" + testo
        if immagini:
            righe = [
                "",
                "IMMAGINI INDIVIDUATE NELLA PAGINA (non ancora osservate):",
                "Questi sono soltanto riferimenti HTML. Non descrivere il contenuto "
                "delle immagini finché identify_image non ha analizzato i pixel.",
            ]
            for indice, immagine in enumerate(immagini, 1):
                riga = f"{indice}. URL: {immagine['url']}"
                if immagine["alt"]:
                    riga += f" | ALT: {immagine['alt']}"
                if immagine["caption"]:
                    riga += f" | DIDASCALIA: {immagine['caption']}"
                righe.append(riga)
            risultato += "\n" + "\n".join(righe)
        return risultato

    def _is_public_http_url(self, url: str) -> bool:
        try:
            parsed = urlparse(url)
            if parsed.scheme not in ("http", "https") or not parsed.hostname:
                return False
            if parsed.username or parsed.password:
                return False
            host = parsed.hostname.lower()
            if host in ("localhost",):
                return False
            try:
                ip = ipaddress.ip_address(host)
                return ip.is_global
            except ValueError:
                pass
            addresses = socket.getaddrinfo(
                host,
                parsed.port or (443 if parsed.scheme == "https" else 80),
                type=socket.SOCK_STREAM,
            )
            if not addresses:
                return False
            for address in addresses:
                ip = ipaddress.ip_address(address[4][0])
                if not ip.is_global:
                    return False
            return True
        except Exception:
            return False

    def _download_image(self, image_url: str):
        headers = {"User-Agent": "Mozilla/5.0"}
        max_bytes = max(1024, int(self.valves.MAX_IMAGE_BYTES))
        known_types = {
            "image/jpeg": ("jpeg", ".jpg"),
            "image/png": ("png", ".png"),
            "image/webp": ("webp", ".webp"),
        }
        current_url = image_url

        for _ in range(4):
            if not self._is_public_http_url(current_url):
                return None
            try:
                with self._risposta_http(
                    "GET", current_url,
                    headers=headers,
                    timeout=(5, 15),
                    stream=True,
                    allow_redirects=False,
                ) as response:
                    if response.status_code in (301, 302, 303, 307, 308):
                        location = response.headers.get("Location")
                        if not location:
                            return None
                        prossima = urljoin(current_url, location)
                    else:
                        if response.status_code != 200:
                            return None

                        content_type = (
                            response.headers.get("Content-Type", "").split(";")[0].strip().lower()
                        )
                        content_length = response.headers.get("Content-Length")
                        if not (
                            content_type.startswith("image/")
                            or content_type == "application/octet-stream"
                        ):
                            return None
                        if content_length:
                            try:
                                if int(content_length) > max_bytes:
                                    return None
                            except ValueError:
                                pass

                        chunks = []
                        total_size = 0
                        try:
                            for chunk in response.iter_content(chunk_size=65536):
                                if not chunk:
                                    continue
                                total_size += len(chunk)
                                if total_size > max_bytes:
                                    chunks = []
                                    break
                                chunks.append(chunk)
                        except requests.RequestException:
                            chunks = []

                        if not chunks:
                            return None
                        mime, extension = known_types.get(
                            content_type, ("unknown", ".img")
                        )
                        return b"".join(chunks), mime, extension
            except requests.RequestException:
                return None
            if not self._is_public_http_url(prossima):
                return None
            current_url = prossima

        return None

    # ------------------------------------------------------------------
    # MOTORE VISIVO WEB
    # ------------------------------------------------------------------

    def _search_visual_candidates(
        self,
        query: str,
        mode: str,
        site_filter: str = "",
        max_candidates: int = 4,
        domanda: str = "",
    ) -> dict:
        cleaned_query, site_domain = self._resolve_search_target(query, site_filter)
        cleaned_query = re.sub(r"""["'()\[\]{}]""", "", cleaned_query).strip()

        if not cleaned_query:
            return {
                "error": "La ricerca è vuota: non ho individuato il soggetto da cercare."
            }

        final_query = (
            f"site:{site_domain} {cleaned_query}" if site_domain else cleaned_query
        )

        DDGS_Class = self._get_ddgs_engine()
        if not DDGS_Class:
            return {"error": "Motore di ricerca non disponibile."}

        try:
            max_candidates = max(1, min(int(max_candidates), 8))
        except (TypeError, ValueError):
            max_candidates = self.valves.VISUAL_CANDIDATES

        try:
            with DDGS_Class() as ddgs:
                results = list(
                    ddgs.images(
                        final_query,
                        safesearch="off",
                        max_results=max_candidates,
                    )
                )
        except Exception as e:
            return {"error": f"Errore nella ricerca immagini: {str(e)}"}

        if not results:
            return {"error": f"Nessuna immagine trovata per: '{final_query}'."}

        best_candidate = None
        best_score = -1
        best_analysis = ""
        best_image_url = ""
        best_source_url = ""
        best_title = ""
        best_extension = ".jpg"
        diagnostica = {
            "risultati": len(results),
            "url_mancanti": 0,
            "filtrati_per_sito": 0,
            "download_falliti": 0,
            "immagini_non_decodificabili": 0,
            "analisi_fallite": 0,
        }
        errori_analisi = []

        for item in results:
            image_url = item.get("image")
            source_url = item.get("url", "")
            if not image_url:
                diagnostica["url_mancanti"] += 1
                continue
            if site_domain and not self._source_matches_site(source_url, site_domain):
                diagnostica["filtrati_per_sito"] += 1
                continue
            downloaded = self._download_image(image_url)
            if not downloaded:
                diagnostica["download_falliti"] += 1
                continue

            img_bytes, mime, extension = downloaded
            try:
                img_bytes, mime = self._prepare_for_vision(img_bytes, mime)
                extension = {"jpeg": ".jpg", "png": ".png", "webp": ".webp"}.get(
                    mime, ".jpg"
                )
            except Exception as exc:
                diagnostica["immagini_non_decodificabili"] += 1
                errori_analisi.append(
                    f"decodifica {type(exc).__name__}: {exc}"
                )
                continue
            try:
                score, analysis = self._evaluate_image_candidate(
                    img_bytes, mime, query, mode, domanda=domanda
                )
            except Exception as exc:
                diagnostica["analisi_fallite"] += 1
                errori_analisi.append(
                    f"Gemma {type(exc).__name__}: {exc}"
                )
                continue

            if score > best_score:
                best_score = score
                best_candidate = img_bytes
                best_analysis = analysis
                best_image_url = image_url
                best_source_url = source_url
                best_title = item.get("title", "")
                best_extension = extension

            del img_bytes
            del downloaded

        if best_candidate is None:
            return {
                "error": (
                    "Nessuna immagine candidata è arrivata a un'analisi valida. "
                    f"Diagnostica: {diagnostica}. "
                    + (
                        "Ultimi errori: " + " | ".join(errori_analisi[-3:])
                        if errori_analisi else
                        "Nessuna eccezione di analisi disponibile."
                    )
                )
            }

        return {
            "query": final_query,
            "site_filter": site_domain,
            "mode": mode,
            "score": best_score,
            "analysis": best_analysis,
            "image": best_candidate,
            "extension": best_extension,
            "image_url": best_image_url,
            "source_url": best_source_url,
            "title": best_title,
            "is_local": False,
        }

    # ------------------------------------------------------------------
    # MEMORIA VISIVA PERMANENTE
    # ------------------------------------------------------------------

    def _save_visual_memory(
        self,
        result: dict,
        filename_prefix: str = "web_image",
    ) -> str:
        folder_path = Path(self.valves.VISUAL_DIR)
        folder_path.mkdir(parents=True, exist_ok=True)

        base_source = (
            result["query"] if filename_prefix == "web_image" else filename_prefix
        )
        safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", base_source.lower())[:40].strip("_")
        if not safe_name:
            safe_name = "web_image"

        extension = result["extension"]
        file_path = folder_path / f"{safe_name}{extension}"
        counter = 1
        while file_path.exists() or file_path.with_suffix(".txt").exists():
            file_path = folder_path / f"{safe_name}_{counter}{extension}"
            counter += 1

        note_path = file_path.with_suffix(".txt")
        timestamp_str = datetime.now().strftime("%d-%m-%Y %H:%M")

        metadata_content = (
            f"--- MEMORIA VISIVA AUTONOMA (Isola) ---\n"
            f"Data acquisizione: {timestamp_str}\n"
            f"Modalità di ricerca: Memoria visiva permanente\n"
            f"Query di ricerca: {result['query']}\n"
            f"Titolo della fonte: {result['title']}\n"
            f"URL origine: {result['source_url']}\n"
            f"URL immagine: {result['image_url']}\n"
            f"Punteggio: {result['score']}/10\n\n"
            f"--- ANALISI VISIVA ---\n"
            f"{result['analysis']}\n"
        )

        try:
            file_path.write_bytes(result["image"])
            note_path.write_text(metadata_content, encoding="utf-8")
        except Exception:
            # La coppia immagine/nota è un'unica unità logica: se una delle
            # due scritture fallisce, non lasciare un'immagine orfana.
            for path in (note_path, file_path):
                try:
                    path.unlink(missing_ok=True)
                except OSError:
                    pass
            raise
        return file_path.name

    # ------------------------------------------------------------------
    # INTERFACCIA: VISIONE LOCALE (MEMORYVISION) E WEB
    # ------------------------------------------------------------------

    def visual_search(
        self,
        query: str,
        mode: str = "mirata",
        site_filter: str = "",
        max_candidates: int = 4,
        domanda: str = "",
    ) -> str:
        """
        Motore visivo di Isola.
        - Se 'query' è il nome di un'immagine presente nella cartella memoryvision
          (es. 'ghiacciolo.png' o 'ghiacciolo'), la apre e la osserva direttamente
          con Gemma 4 senza leggere alcun file .txt.
        - Se 'query' è un URL http(s), scarica e osserva quell'immagine.
        - Altrimenti esegue una ricerca visiva sul web.
        - 'domanda' (opzionale): domanda puntuale su un dettaglio, es.
          "dove sono le mani e cosa toccano?".
        """
        mode = (mode or "mirata").strip().lower()
        valid_modes = ("mirata", "temporanea", "esplorativa", "memoria")

        if mode not in valid_modes:
            return (
                "Modalità non riconosciuta. Usa: mirata, temporanea, "
                "esplorativa oppure memoria."
            )

        raw_query = (query or "").strip()

        # 1. PERCORSO LOCALE IN MEMORYVISION (prioritario se il file esiste)
        local_loaded = self._load_local_memory_image(raw_query)
        if local_loaded is not None:
            image_bytes, mime, extension, resolved_path = local_loaded
            try:
                score, analysis = self._evaluate_image_candidate(
                    image_bytes,
                    mime,
                    f"Osservazione diretta dell'immagine locale: {resolved_path.name}",
                    mode=mode,
                    domanda=domanda,
                )
            except Exception as exc:
                return f"Non sono riuscita ad analizzare l'immagine locale con Gemma 4: {exc}"
            return (
                f"OSSERVAZIONE IMMAGINE LOCALE (MEMORYVISION)\n"
                f"- File: {resolved_path.name}\n"
                f"- Modalità: {mode.upper()}\n"
                f"- Valutazione: {score}/10\n\n"
                f"--- OSSERVAZIONE DI GEMMA 4 ---\n"
                f"{analysis}"
            )

        # 2. PERCORSO DIRETTO: URL HTTP(S)
        if raw_query.lower().startswith(("http://", "https://")):
            downloaded = self._download_image(raw_query)
            if not downloaded:
                return "Non sono riuscita a scaricare l'immagine dall'URL fornito."

            image_bytes, mime, extension = downloaded
            try:
                score, analysis = self._evaluate_image_candidate(
                    image_bytes,
                    mime,
                    "Immagine fornita direttamente tramite URL",
                    mode=mode,
                    domanda=domanda,
                )
            except Exception as exc:
                return f"Non sono riuscita ad analizzare l'immagine dell'URL con Gemma 4: {exc}"

            result = {
                "query": "Immagine da URL diretto",
                "site_filter": site_filter,
                "mode": mode,
                "score": score,
                "analysis": analysis,
                "image": image_bytes,
                "extension": extension,
                "image_url": raw_query,
                "source_url": raw_query,
                "title": "Immagine da URL diretto",
                "is_local": False,
            }
        else:
            # 3. RICERCA VISIVA SUL WEB
            result = self._search_visual_candidates(
                query=raw_query,
                mode=mode,
                site_filter=site_filter,
                max_candidates=max_candidates,
                domanda=domanda,
            )

        if "error" in result:
            return result["error"]

        try:
            saved_message = ""
            if mode == "memoria":
                filename = self._save_visual_memory(result)
                saved_message = (
                    f"\n\nMEMORIA VISIVA PERMANENTE:\nImmagine salvata: {filename}"
                )

            output = (
                f"RICERCA VISIVA COMPLETATA\n"
                f"- Modalità: {mode.upper()}\n"
                f"- Tema: {result['query']}\n"
                f"- Sito richiesto: {result.get('site_filter') or 'Nessun vincolo'}\n"
                f"- Titolo della fonte: {result['title'] or 'Non disponibile'}\n"
                f"- Pagina originale: {result['source_url'] or 'Non disponibile'}\n"
                f"- Immagine: {result['image_url']}\n"
                f"- Valutazione: {result['score']}/10\n\n"
                f"--- OSSERVAZIONE DI GEMMA 4 ---\n"
                f"{result['analysis']}"
                f"{saved_message}"
            )

            if mode != "memoria":
                output += (
                    "\n\nSTATO DELLA MEMORIA:\n"
                    "Osservazione temporanea: nessuna immagine è stata salvata su disco."
                )

            return output

        except Exception as e:
            return f"Errore durante la ricerca visiva: {str(e)}"

        finally:
            result.pop("image", None)

    # ------------------------------------------------------------------
    # COMPATIBILITÀ CON IL COMANDO DELLA VERSIONE 2.6.4
    # ------------------------------------------------------------------

    def search_and_save_image(
        self,
        query: str,
        site_filter: str = "",
        filename_prefix: str = "web_image",
    ) -> str:
        result = self._search_visual_candidates(
            query=query,
            mode="memoria",
            site_filter=site_filter,
            max_candidates=self.valves.VISUAL_CANDIDATES,
        )

        if "error" in result:
            return json.dumps({
                "__isola_visual_error__": True,
                "fase": "ricerca_download_analisi",
                "dettaglio": result["error"],
            }, ensure_ascii=False)

        try:
            filename = self._save_visual_memory(
                result,
                filename_prefix=filename_prefix,
            )

            return (
                f"SELEZIONE AUTONOMA COMPLETATA.\n"
                f"- Immagine scelta e salvata: {filename}\n"
                f"- Punteggio: {result['score']}/10\n"
                f"Dettagli registrati nel file .txt speculare."
            )

        except Exception as e:
            return json.dumps({
                "__isola_visual_error__": True,
                "fase": "salvataggio",
                "dettaglio": f"{type(e).__name__}: {e}",
            }, ensure_ascii=False)

        finally:
            result.pop("image", None)
