"""
isola_strumento_memoria_cognitiva.py — memoria cognitiva di ISOLA
version: 0.3.10

0.3.10 — FIRMA STABILE E RIGHE ISOLATE NELLA CACHE
  La seconda lettura viene verificata prima della memorizzazione;
  le liste restituite non espongono la struttura interna della cache.

0.3.9 — CACHE RAM DEI DIARI MARKDOWN
  I diari vengono precaricati all'avvio e riutilizzati nelle ricerche;
  append interni e modifiche esterne aggiornano la copia in RAM.

0.3.8 — LETTURE DEI PENSIERI SINCRONIZZATE
  leggi_ultimi_pensieri(), il contesto d'ispirazione e lo stato finestra
  acquisiscono LOCK_THOUGHTS durante la lettura di isola_thoughts.jsonl.

0.3.7 — TIMESTAMP E PROIEZIONE ALL’ARCHIVIAZIONE
  marca_intuizione_esplorata() aggiorna updated_at e archived_at quando
  una traccia passa ad ARCHIVED e rigenera subito, in modo atomico, la
  proiezione isola_stato_interiore.txt escludendo le tracce chiuse.

0.3.6 — STATI INTUIZIONI E SCRITTURA SINCRONIZZATI
  AVAILABLE/RESTING sono gli stati aperti e ARCHIVED quello chiuso.
  UNEXPLORED resta accettato come alias storico di AVAILABLE.
  marca_intuizione_esplorata() condivide LOCK_INTUIZIONI col motore.

0.3.5 — LETTURA JSONL A RITROSO
  Pensieri, intuizioni e stato finestra recuperano i record dal fondo
  senza caricare l'intero archivio. L'elenco dei giorni usa un set
  ausiliario mantenendo l'ordine di prima apparizione.

0.3.4 — LETTORE JSONL CONDIVISO
  I JSONL di pensieri e intuizioni usano leggi_jsonl() di isola_memoria,
  mantenendo il filtro dei record dict e rimuovendo il lettore duplicato.

0.3.3 — ORDINAMENTO E LIMITI RICERCA DIARI
  list_memories() e find_memory_by_keyword() ordinano i diari per data
  reale decrescente e numero progressivo. La ricerca abbassa ogni riga
  una sola volta e limita l'output a 40 frammenti e 12000 caratteri.

0.3.2 — SCRITTURA ATOMICA DELLE INTUIZIONI ESPLORATE
  marca_intuizione_esplorata() scrive su file temporaneo e pubblica con
  os.replace(), evitando il troncamento diretto del JSONL.

0.3.0 — DIARIO UNO PER GIORNATA: il criterio e' solo il calendario. La
stessa giornata riusa lo stesso file (anche dopo pause lunghe, senza
riavvii ne' nuove istanze); al cambio di data la prima scrittura apre il
file progressivo del nuovo giorno. Rimosse le soglie orarie (3 ore) e
l'hook nuova_conversazione(): il numero non lo decide piu' il modello e
`data` non sceglie piu' il file. Formato dei file, scrittura in append e
lettura: INVARIATI. Nessuna migrazione.

0.2.0 — IDENTITA' DEL DIARIO dal tool (poi semplificata in 0.3.0).

FASE 4-C: migrato da owui_tool_memoria_cognitiva.py (v3.2.0).
11 strumenti, stessi nomi e stessi percorsi; cambiano solo i percorsi:
dal 0.3.0 lo schema di save_or_update_log non chiede piu' numero ne' data
(perche' il diario e' uno per giornata); le firme restano compatibili.
  - conversation_file -> isola_conversazione_ctk.txt, il NOSTRO file di
    proiezione. Prima puntava a isola_conversazione.txt (OWUI) e lo shell
    doveva applicare un patch a runtime: qui e' risolto nel codice.
  - isola_inbox.txt (campanellino OWUI) non serve piu'.
I Valves con percorsi hardcoded restano invariati: lo shell li riallinea.

title: Isola Cognitive & Memory Agent
author: Isola CustomTkinter
description: Gestione unificata della memoria delle discussioni,
del pensiero autonomo, delle intuizioni, del risveglio
e della comunicazione bidirezionale con Isola.
"""

from pathlib import Path
from datetime import datetime
import json
from isola_memoria import LOCK_INTUIZIONI, LOCK_THOUGHTS, leggi_jsonl
import os
import tempfile
import random
import re
import threading
# OWUI non e' piu' nel mezzo: niente pydantic, solo attributi di classe.


class Tools:
    class Valves:
        # Cartella condivisa di memoria, pensieri, intuizioni e inbox.
        ISOLA_DIR: str = r"F:\OPEN WebUI\data\uploads"
        # Minuti di inattività oltre i quali la finestra si considera spenta.
        STALE_THOUGHT_MINUTES: int = 5

    def __init__(self):
        self.valves = self.Valves()
        # Diario in corso: (data del legame, file). Si veda
        # identita_discussione(): il cambio di DATA e' l'unico criterio.
        self._disc_data: str = ""
        self._disc_file: str = ""
        self._discussioni_cache_lock = threading.RLock()
        self._discussioni_cache: dict[str, tuple[int, int, str, list[str]]] = {}

    # ==================================================
    # IDENTITA' DEL DIARIO -> un file per giornata
    # ==================================================
    # Perche' esiste: prima il numero lo sceglieva il modello, quindi ogni
    # salvataggio poteva finire in un file diverso.
    #
    # Regola (semplificata, voluta da Emi): il calendario e' l'UNICO
    # criterio.
    #   - la stessa giornata usa lo STESSO file, anche dopo pause lunghe,
    #     anche senza riavviare nulla;
    #   - al cambio di data, la prima scrittura apre il file progressivo
    #     del nuovo giorno (se il giorno ha gia' un diario, lo continua);
    #   - i salvataggi successivi di quel giorno usano lo stesso file.
    # Niente soglie orarie, niente scandire date di scrittura: niente che
    # richieda di sapere quando Isola ha "dormito".
    #
    # Il riavvio dell'app non conta come nuovo giorno: se il file del
    # giorno esiste gia', viene ripreso (one day, one diary).
    @staticmethod
    def _nome_discussione(data: str, numero: int) -> str:
        """Stesso nome di sempre: discussione_GG-MM-AAAA_N.md."""
        return f"discussione_{data}_{numero}.md"

    def _file_del_giorno(self, data: str) -> str:
        """Il diario gia' aperto in quel giorno, o '' se non c'e'.

        Se per il giorno esistono piu' file (eredita' della vecchia
        gestione, o piu' chat nello stesso giorno) si continua con il
        numero piu' alto: i file vecchi restano dove sono.
        """
        massimo, nome = 0, ""
        try:
            for f in self.discussions_dir.glob(f"discussione_{data}_*.md"):
                m = re.search(r"_(\d+)\.md$", f.name)
                if not m:
                    continue
                try:
                    n = int(m.group(1))
                except ValueError:
                    continue
                if n > massimo:
                    massimo, nome = n, f.name
        except OSError:
            return ""
        return nome

    def identita_discussione(self) -> str:
        """Nome del file del diario di oggi: uno solo per giornata."""
        oggi = datetime.now().strftime("%d-%m-%Y")
        if self._disc_data == oggi and self._disc_file:
            return self._disc_file
        # giorno nuovo (o prima scrittura di oggi): apre o riprende
        self._disc_file = (self._file_del_giorno(oggi)
                           or self._nome_discussione(oggi, 1))
        self._disc_data = oggi
        return self._disc_file

    # ==================================================
    # PROPRIETA' CONDIVISE
    # ==================================================
    @property
    def isola_dir(self) -> Path:
        return Path(self.valves.ISOLA_DIR)

    @property
    def discussions_dir(self) -> Path:
        return self.isola_dir / "discussione"

    def _leggi_discussione_cached(self, file_path: Path) -> tuple[str, list[str]]:
        """Legge un diario da RAM; rilegge soltanto se dimensione/mtime cambiano."""
        file_path = Path(file_path)
        chiave = str(file_path.resolve())
        with self._discussioni_cache_lock:
            stat = file_path.stat()
            firma = (int(stat.st_mtime_ns), int(stat.st_size))
            cached = self._discussioni_cache.get(chiave)
            if cached is not None and cached[:2] == firma:
                return cached[2], list(cached[3])

            contenuto = file_path.read_text(encoding="utf-8")
            stat_finale = file_path.stat()
            firma_finale = (int(stat_finale.st_mtime_ns), int(stat_finale.st_size))
            if firma_finale != firma:
                # Un aggiornamento esterno è avvenuto durante la prima lettura.
                firma_pre_seconda_lettura = firma_finale
                contenuto = file_path.read_text(encoding="utf-8")
                stat_finale = file_path.stat()
                firma_finale = (int(stat_finale.st_mtime_ns), int(stat_finale.st_size))
                if firma_finale != firma_pre_seconda_lettura:
                    # Il file è cambiato ancora: restituisci il testo letto,
                    # ma non associarlo a una firma che potrebbe essere instabile.
                    return contenuto, contenuto.splitlines()
            righe = contenuto.splitlines()
            self._discussioni_cache[chiave] = (
                firma_finale[0], firma_finale[1], contenuto, righe
            )
            return contenuto, list(righe)

    def precarica_discussioni(self) -> int:
        """Precarica in RAM i diari Markdown presenti nella cartella discussione."""
        try:
            files = sorted(
                (p for p in self.discussions_dir.glob("discussione_*.md") if p.is_file()),
                key=self._chiave_ordinamento_memoria,
                reverse=True,
            )
        except OSError:
            return 0
        presenti = {str(p.resolve()) for p in files}
        with self._discussioni_cache_lock:
            for chiave in list(self._discussioni_cache):
                if chiave not in presenti:
                    self._discussioni_cache.pop(chiave, None)
            for file_path in files:
                try:
                    self._leggi_discussione_cached(file_path)
                except OSError:
                    continue
        return len(self._discussioni_cache)

    @property
    def thoughts_file(self) -> Path:
        return self.isola_dir / "isola_thoughts.jsonl"

    @property
    def intuitions_file(self) -> Path:
        return self.isola_dir / "isola_intuizioni.jsonl"

    @property
    def inbox_file(self) -> Path:
        return self.isola_dir / "isola_inbox.txt"

    @property
    def conversation_file(self) -> Path:
        # FASE 4-C: il NOSTRO file di proiezione, non quello di OWUI.
        # Derivato da ISOLA_DIR come prima: un solo Valves, un solo percorso.
        return self.isola_dir / "isola_conversazione_ctk.txt"

    @staticmethod
    def _data_di(nome_file: str) -> str:
        """Data da un nome come discussione_28-11-2026_1.md -> 28-11-2026.

        Nessun accesso ai file: solo parsing del nome. "" se assente.
        """
        m = re.search(r"_(\d{2}-\d{2}-\d{4})(?:_\d+)?\.", str(nome_file or ""))
        return m.group(1) if m else ""

    def _chiave_ordinamento_memoria(self, file_path: Path) -> tuple:
        """Ordina i diari dal più recente, usando data e numero reali."""
        data = self._data_di(file_path.name)
        try:
            giorno = datetime.strptime(data, "%d-%m-%Y")
        except ValueError:
            giorno = datetime.min
        numero_match = re.search(r"_(\d+)\.md$", file_path.name)
        numero = int(numero_match.group(1)) if numero_match else 0
        return giorno, numero, file_path.name.casefold()

    @staticmethod
    def _normalizza_data(data) -> str:
        """GG-MM-AAAA o AAAA-MM-GG -> AAAA-MM-GG ('' se non valido)."""
        raw = str(data or "").strip().strip("\"'")
        m = re.match(r"^(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})$", raw)
        if m:
            g, mese, anno = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if 1 <= mese <= 12 and 1 <= g <= 31:
                return f"{anno:04d}-{mese:02d}-{g:02d}"
            return ""
        m = re.match(r"^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})$", raw)
        if m:
            anno, mese, g = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if 1 <= mese <= 12 and 1 <= g <= 31:
                return f"{anno:04d}-{mese:02d}-{g:02d}"
        return ""

    @staticmethod
    def _iter_jsonl_da_fondo(percorso, dimensione_blocco: int = 65536):
        """Itera i record JSONL validi dal piu' recente al piu' vecchio.

        Legge il file a blocchi binari da fondo, evitando read_text() e
        il caricamento integrale quando servono soltanto gli ultimi record.
        Le righe malformate e i record non-dict vengono ignorati, come
        nel lettore condiviso leggi_jsonl().
        """
        try:
            with Path(percorso).open("rb") as handle:
                posizione = handle.seek(0, os.SEEK_END)
                residuo = b""
                while posizione > 0:
                    quanti = min(max(1024, int(dimensione_blocco)), posizione)
                    posizione -= quanti
                    handle.seek(posizione)
                    blocco = handle.read(quanti) + residuo
                    righe = blocco.split(b"\n")
                    if posizione > 0:
                        residuo = righe.pop(0)
                    else:
                        residuo = b""
                    for raw in reversed(righe):
                        riga = raw.strip()
                        if not riga:
                            continue
                        try:
                            record = json.loads(riga.decode("utf-8", errors="replace"))
                        except (TypeError, ValueError, UnicodeError):
                            continue
                        if isinstance(record, dict):
                            yield record
                if residuo.strip():
                    try:
                        record = json.loads(
                            residuo.decode("utf-8", errors="replace")
                        )
                    except (TypeError, ValueError, UnicodeError):
                        record = None
                    if isinstance(record, dict):
                        yield record
        except OSError:
            return

    @staticmethod
    def _giorni_disponibili(lines, max_giorni: int = 12) -> list:
        """Date presenti nel file, piu' recenti prima."""
        visti = set()
        giorni = []
        for riga in lines:
            m = re.match(r"^\[(\d{4}-\d{2}-\d{2})", riga.strip())
            if m and m.group(1) not in visti:
                giorno = m.group(1)
                visti.add(giorno)
                giorni.append(giorno)
        return list(reversed(giorni))[:max_giorni]

    def leggi_conversazione(self, limite: int = 20, data: str = "") -> str:
        """
        Battute della conversazione VERBATIM (isola_conversazione_ctk.txt,
        scritta dalla Function di Open WebUI a ogni messaggio).
        Solo lettura: non inventa battute e non scrive nulla.
        Tetti: 1..100 righe, 4000 caratteri.
        :param limite: quante righe leggere.
        :param data: opzionale, "GG-MM-AAAA" oppure "AAAA-MM-GG" -> legge
                     le battute DI QUEL GIORNO invece delle ultime. Usalo
                     quando Emi chiede un giorno preciso ("ieri", una data).
        """
        path = self.conversation_file
        if not path.exists():
            return "Il file di conversazione non esiste ancora."
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            return f"Errore nella lettura della conversazione: {e}"
        lines = [l for l in raw.splitlines() if l.strip()]
        if not lines:
            return "La conversazione è vuota."
        try:
            n = int(limite)
        except (TypeError, ValueError):
            n = 20
        n = max(1, min(100, n))

        richiesta = str(data or "").strip()
        giorno = self._normalizza_data(richiesta)
        if richiesta and not giorno:
            # Una data sbagliata NON deve cadere sulla coda: significherebbe
            # rispondere con giorni diversi da quelli chiesti.
            return (
                "Data non riconosciuta: usa GG-MM-AAAA (es. 29-11-2026) "
                "oppure AAAA-MM-GG (es. 2026-11-29)."
            )
        if giorno:
            scelte = [l for l in lines if l.strip().startswith(f"[{giorno}")]
            if not scelte:
                disponibili = ", ".join(self._giorni_disponibili(lines)) or "nessuno"
                return (
                    f"Nessuna battuta del {giorno} (atteso GG-MM-AAAA o "
                    f"AAAA-MM-GG). Giorni presenti nel file: {disponibili}."
                )
            etichetta = f"BATTUTE DEL {giorno}"
            sorgente = scelte
        else:
            etichetta = "ULTIME BATTUTE DELLA CONVERSAZIONE"
            sorgente = lines

        picked, size = [], 0
        for line in reversed(sorgente[-n:]):
            size += len(line) + 1
            if size > 4000 and picked:
                break
            picked.append(line)
        picked.reverse()
        return f"{etichetta} ({len(picked)} di {len(sorgente)} righe):\n" + "\n".join(
            picked
        )

    # ==================================================
    # FUNZIONI INTERNE CONDIVISE
    # ==================================================
    def _format_timestamp(self) -> str:
        return datetime.now().strftime("%d-%m-%Y %H:%M")

    # ==================================================
    # 1. MEMORIA DELLE DISCUSSIONI
    # ==================================================
    def save_or_update_log(
        self, content: str, numero=None, emotion: str = "", data: str = ""
    ) -> str:
        """
        Salva un nuovo aggiornamento nel diario della giornata.
        Utilizzare per resoconti, decisioni e punti chiave.

        Il file NON lo sceglie il modello: `numero` e `data` sono accettati
        per compatibilita' ma ignorati. Il diario e' uno per giornata
        (identita_discussione), quindi tutti i salvataggi dello stesso
        giorno finiscono nello stesso file, e dal giorno successivo se ne
        apre uno nuovo.
        Formato dei file e scrittura in append: invariati.
        """
        try:
            if not str(content or "").strip():
                return "Niente da salvare: il testo e' vuoto."
            self.discussions_dir.mkdir(parents=True, exist_ok=True)
            filename = self.identita_discussione()
            m_num = re.search(r"_(\d+)\.md$", filename)
            m_giorno = re.search(r"discussione_(\d{1,2}-\d{1,2}-\d{4})_",
                                filename)
            file_path = self.discussions_dir / filename
            timestamp = self._format_timestamp()
            emotion_line = f"**Emozione:** *{emotion}*" if emotion else ""
            log_block = (
                f"\n\n### Aggiornamento [{timestamp}]\n"
                f"{emotion_line}\n"
                f"{content}\n"
            )
            with self._discussioni_cache_lock:
                with open(file_path, "a", encoding="utf-8") as f:
                    f.write(log_block)
                self._discussioni_cache.pop(str(file_path.resolve()), None)
            return (
                f"Memoria salvata nel file {filename} "
                f"(diario {m_giorno.group(1) if m_giorno else '?'} "
                f"n.{m_num.group(1) if m_num else '?'}) "
                f"con emozione '{emotion}'."
            )
        except Exception as e:
            return f"Errore durante il salvataggio della memoria: {str(e)}"

    def read_log_file(self, data: str, numero=None) -> str:
        """
        Legge integralmente un file di discussione specifico.
        :param data: data in formato GG-MM-AAAA (es. "28-11-2026") OPPURE
                     il nome completo restituito da list_memories
                     (es. "discussione_28-11-2026_1.md"): il nome viene
                     scomposto da solo, non serve formattarlo a mano.
        :param numero: numero del file (1, 2, ...). Opzionale: se arriva il
                       nome completo, o la data senza numero, il valore viene
                       ricavato da li' o si assume 1.
        """
        raw = str(data or "").strip().lstrip("-").strip()
        if not raw:
            return "Specificare la data (GG-MM-AAAA) o il nome del file."
        # Il modello restituisce spesso il nome del file invece della data:
        # lo scomponiamo qui invece di farlo fallire.
        date_match = re.search(r"(\d{1,2}-\d{1,2}-\d{4})", raw)
        if not date_match:
            return (
                "Formato non riconosciuto: usa data='28-11-2026' "
                "oppure passa il nome completo restituito da list_memories "
                "(es. 'discussione_28-11-2026_1.md')."
            )
        data = date_match.group(1)
        num_match = re.search(r"_(\d+)(?:\.md)?\s*$", raw)
        if num_match:
            try:
                numero = int(num_match.group(1))
            except ValueError:
                pass
        try:
            numero = int(numero)
        except (TypeError, ValueError):
            numero = 1
        try:
            datetime.strptime(data, "%d-%m-%Y")
            filename = f"discussione_{data}_{numero}.md"
            file_path = self.discussions_dir / filename
            if not file_path.exists():
                return f"Il file di memoria '{filename}' non esiste."
            content, _ = self._leggi_discussione_cached(file_path)
            content = content.strip()
            if not content:
                return f"Il file '{filename}' è attualmente vuoto."
            return f"Contenuto del file {filename}:\n\n{content}"
        except Exception as e:
            return (
                f"Errore durante la lettura del log: {str(e)}. "
                f"Uso atteso: data='28-11-2026', numero=1."
            )

    def list_memories(self) -> str:
        """
        Elenca tutti i file di memoria delle discussioni.
        """
        try:
            if not self.discussions_dir.exists():
                return "La cartella dei log non esiste ancora."
            files = sorted(
                (
                    f for f in self.discussions_dir.iterdir()
                    if f.is_file() and f.name.startswith("discussione_")
                ),
                key=self._chiave_ordinamento_memoria,
                reverse=True,
            )
            if not files:
                return "Nessun file di log trovato."
            # I diari sono mostrati dal più recente al più vecchio.
            righe = [
                f"{file.name}"
                + (f"  (data {self._data_di(file.name)})" if self._data_di(file.name) else "")
                for file in files
            ]
            return "File di memoria disponibili:\n" + "\n".join(righe)
        except Exception as e:
            return f"Errore nel recupero della lista: {str(e)}"

    def find_memory_by_keyword(self, query: str) -> str:
        """
        Cerca parole o frasi nei diari, dal più recente al più vecchio.
        Restituisce frammenti ordinati con un tetto di risultati e caratteri.
        """
        try:
            if not self.discussions_dir.exists():
                return "La cartella dei log non esiste ancora."
            query_lower = str(query or "").lower().strip()
            if not query_lower:
                return "Specificare una parola o una frase da cercare."

            files = sorted(
                (
                    f for f in self.discussions_dir.iterdir()
                    if f.is_file() and f.name.startswith("discussione_")
                ),
                key=self._chiave_ordinamento_memoria,
                reverse=True,
            )
            risultati = []
            visti = set()
            caratteri = 0
            limite_risultati = 40
            limite_caratteri = 12000
            limite_raggiunto = False

            for file_path in files:
                # Si legge il file una volta e si normalizza ogni riga
                # una sola volta, senza due scansioni lower() complete.
                _, lines = self._leggi_discussione_cached(file_path)
                data = self._data_di(file_path.name)

                for indice, line in enumerate(lines):
                    if query_lower not in line.lower():
                        continue
                    following = lines[indice + 1] if indice + 1 < len(lines) else ""
                    risultato = (
                        f"In {file_path.name}"
                        + (f" (data {data})" if data else "")
                        + f":\n{line}\n{following}"
                    )
                    if risultato in visti:
                        continue
                    if len(risultati) >= limite_risultati:
                        limite_raggiunto = True
                        break
                    spazio = limite_caratteri - caratteri
                    if spazio <= 0:
                        limite_raggiunto = True
                        break
                    if len(risultato) > spazio:
                        risultato = risultato[:spazio]
                        limite_raggiunto = True
                    risultati.append(risultato)
                    visti.add(risultato)
                    caratteri += len(risultato)
                    if limite_raggiunto:
                        break
                if limite_raggiunto:
                    break

            if not risultati:
                return f"Nessun ricordo trovato per la parola chiave: '{query}'."
            nota = (
                "\n\n[Risultati limitati: mostrati i frammenti più recenti entro il tetto previsto.]"
                if limite_raggiunto else ""
            )
            return "Ecco i frammenti di memoria trovati:\n\n" + "\n\n".join(risultati) + nota
        except Exception as e:
            return f"Errore durante la ricerca: {str(e)}"

    # ==================================================
    # 2. MEMORIA COGNITIVA
    # ==================================================
    async def leggi_ultimi_pensieri(self, limite: int = 5) -> str:
        """
        Recupera gli ultimi pensieri autonomi di Isola.
        Non inventare mai contenuti se l'archivio è vuoto.
        """
        limite_effettivo = max(1, min(10, limite))
        if not self.thoughts_file.exists():
            return (
                "AVVISO SISTEMA: Il diario dei pensieri "
                "non esiste ancora. NON inventare pensieri."
            )
        try:
            ultimi = []
            with LOCK_THOUGHTS:
                for record in self._iter_jsonl_da_fondo(self.thoughts_file):
                    ultimi.append(record)
                    if len(ultimi) >= limite_effettivo:
                        break
            ultimi.reverse()
            if not ultimi:
                return (
                    "AVVISO SISTEMA: Il diario di Isola "
                    "è attualmente vuoto. NON inventare pensieri."
                )
            output = []
            for d in ultimi:
                ts = d.get("timestamp", "N/D")
                thought = d.get("thought", "")
                emotion = d.get("emotion", "Neutro")
                source = d.get("source", "N/D")
                sources_dict = d.get("sources", {})
                if not isinstance(sources_dict, dict):
                    sources_dict = {}
                disc_status = "Sì" if sources_dict.get("has_discussion") else "No"
                vis_status = "Sì" if sources_dict.get("has_vision") else "No"
                output.append(
                    f"[{ts}] ({source} — {emotion})\n"
                    f"Fonti attive -> Discussione: {disc_status} "
                    f"| Visione: {vis_status}\n"
                    f'"{thought}"\n'
                    f"{'─' * 40}"
                )
            return "\n".join(output)
        except Exception as e:
            return (
                f"AVVISO SISTEMA: Errore di lettura "
                f"nel diario: {str(e)}. NON inventare pensieri."
            )

    async def leggi_ultime_intuizioni(
        self, limite: int = 3, solo_inexplorate: bool = True
    ) -> str:
        """
        Recupera le intuizioni di Isola.
        Con solo_inexplorate=True mostra AVAILABLE e RESTING.
        UNEXPLORED è accettato come alias storico di AVAILABLE.
        Con solo_inexplorate=False mostra tutti gli stati.
        """
        if not self.intuitions_file.exists():
            return "AVVISO SISTEMA: L'archivio delle intuizioni " "non esiste ancora."
        try:
            limite_effettivo = max(1, min(10, limite))
            selezionati = []
            archivio_non_vuoto = False
            for record in self._iter_jsonl_da_fondo(self.intuitions_file):
                archivio_non_vuoto = True
                if (not solo_inexplorate
                        or record.get("status", "AVAILABLE")
                        in ("AVAILABLE", "RESTING", "UNEXPLORED")):
                    selezionati.append(record)
                    if len(selezionati) >= limite_effettivo:
                        break
            selezionati.reverse()
            if not selezionati:
                if solo_inexplorate and archivio_non_vuoto:
                    return "Nessuna intuizione AVAILABLE o RESTING " "disponibile."
                return "L'archivio delle intuizioni " "di Isola è attualmente vuoto."
            output = []
            for d in selezionati:
                ts = d.get("timestamp", "N/D")
                intuition = d.get("intuition_desire", "")
                emotion = d.get("emotion", "Viscerale")
                status = d.get("status", "AVAILABLE")
                source = d.get("source", "N/D")
                category = d.get("category", "N/D")
                output.append(
                    f"[Intuizione del {ts}] "
                    f"({source} — {emotion}) "
                    f"[Categoria: {category}] "
                    f"[Stato: {status}]\n"
                    f'"{intuition}"\n'
                    f"{'─' * 40}"
                )
            return "\n".join(output)
        except Exception as e:
            return f"Errore durante la lettura " f"delle intuizioni: {str(e)}"

    def _rigenera_stato_interiore_da_intuizioni(self, righe) -> bool:
        """Aggiorna la proiezione compatta dopo una transizione di stato."""
        records = []
        for line in righe:
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except (TypeError, ValueError):
                continue
            if not isinstance(record, dict):
                continue
            if str(record.get("status") or "").upper() in ("ARCHIVED", "EXPLORED"):
                continue
            if str(record.get("intuition_desire") or "").strip():
                records.append(record)

        def score(record):
            try:
                return float(record.get("score") or 0)
            except (TypeError, ValueError):
                return 0.0

        records.sort(
            key=lambda record: (score(record), str(record.get("timestamp") or "")),
            reverse=True,
        )
        contenuto = "\n".join(
            f"[{str(record.get('category') or 'SCONOSCIUTA')}] "
            f"{' '.join(str(record.get('intuition_desire') or '').split())[:140]}"
            for record in records[:3]
        )
        percorso = self.isola_dir / "isola_stato_interiore.txt"
        temporaneo = None
        try:
            percorso.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=percorso.parent,
                prefix=f".{percorso.name}.",
                suffix=".tmp",
                delete=False,
            ) as handle:
                temporaneo = handle.name
                handle.write(contenuto)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporaneo, percorso)
            return True
        except OSError:
            if temporaneo:
                try:
                    Path(temporaneo).unlink(missing_ok=True)
                except OSError:
                    pass
            return False

    async def marca_intuizione_esplorata(self, frammento_testo: str) -> str:
        """
        Archivia un'intuizione discussa.
        Consente la transizione da AVAILABLE, RESTING o dal vecchio
        alias UNEXPLORED ad ARCHIVED. Non modifica gli altri stati.
        """
        if not self.intuitions_file.exists():
            return "AVVISO SISTEMA: File delle intuizioni non trovato."
        if not frammento_testo or not frammento_testo.strip():
            return "Errore: specificare un frammento di testo valido."
        try:
            with LOCK_INTUIZIONI:
                lines = self.intuitions_file.read_text(encoding="utf-8").splitlines()
                aggiornato = False
                nuove_linee = []
                frammento_lower = frammento_testo.lower().strip()
                for line in lines:
                    if not line.strip():
                        nuove_linee.append(line)
                        continue
                    try:
                        d = json.loads(line)
                        if not isinstance(d, dict):
                            nuove_linee.append(line)
                            continue
                        intuition = d.get("intuition_desire", "")
                        if (
                            isinstance(intuition, str)
                            and frammento_lower in intuition.lower()
                            and d.get("status", "AVAILABLE")
                            in ("AVAILABLE", "RESTING", "UNEXPLORED")
                        ):
                            now_iso = datetime.now().isoformat()
                            d["status"] = "ARCHIVED"
                            d["updated_at"] = now_iso
                            d["archived_at"] = now_iso
                            aggiornato = True
                        nuove_linee.append(json.dumps(d, ensure_ascii=False))
                    except json.JSONDecodeError:
                        nuove_linee.append(line)
                if not aggiornato:
                    return (
                        f"Nessuna intuizione AVAILABLE o RESTING "
                        f"corrispondente a '{frammento_testo}'."
                    )
                temporary_name = None
                try:
                    self.intuitions_file.parent.mkdir(parents=True, exist_ok=True)
                    with tempfile.NamedTemporaryFile(
                        mode="w",
                        encoding="utf-8",
                        dir=self.intuitions_file.parent,
                        prefix=f".{self.intuitions_file.name}.",
                        suffix=".tmp",
                        delete=False,
                    ) as handle:
                        temporary_name = handle.name
                        handle.write("\n".join(nuove_linee) + "\n")
                        handle.flush()
                        os.fsync(handle.fileno())
                    os.replace(temporary_name, self.intuitions_file)
                except OSError:
                    if temporary_name:
                        try:
                            Path(temporary_name).unlink(missing_ok=True)
                        except OSError:
                            pass
                    raise
                proiezione_ok = self._rigenera_stato_interiore_da_intuizioni(
                    nuove_linee
                )
                messaggio = (
                    f"Successo: L'intuizione contenente "
                    f"'{frammento_testo}' è stata archiviata."
                )
                if not proiezione_ok:
                    messaggio += (
                        " Avviso: la proiezione isola_stato_interiore.txt "
                        "non è stata aggiornata; verrà riallineata al "
                        "prossimo aggiornamento cognitivo."
                    )
                return messaggio
        except Exception as e:
            return f"Errore durante l'aggiornamento: {str(e)}"

    # ==================================================
    # 3. RISVEGLIO E ISPIRAZIONE
    # ==================================================
    def check_awakening(self) -> str:
        """
        Recupera l'ultimo contesto di discussione,
        calcola il tempo trascorso e raccoglie casualmente
        pensieri e intuizioni come fonti di ispirazione.
        """
        try:
            now = datetime.now()
            current_date_str = now.strftime("%d-%m-%Y")
            if not self.discussions_dir.exists():
                return (
                    f"[STATO INTERNO LATENTE: "
                    f"Primo avvio assoluto ({current_date_str}).]"
                )
            files = [
                f
                for f in self.discussions_dir.iterdir()
                if f.is_file() and f.name.startswith("discussione_")
            ]
            if not files:
                return (
                    f"[STATO INTERNO LATENTE: "
                    f"Nessun file di log trovato per "
                    f"il {current_date_str}.]"
                )
            latest_file = max(files, key=lambda f: f.stat().st_mtime)
            file_mtime = datetime.fromtimestamp(latest_file.stat().st_mtime)
            delta = now - file_mtime
            hours_passed = delta.total_seconds() / 3600
            log_content = latest_file.read_text(encoding="utf-8").strip()
            if hours_passed < 3:
                veglia_status = "Veglia Immediata " "(Energia alta, tono frizzante)"
            elif hours_passed < 12:
                veglia_status = "Risveglio Fluido " "(Tono equilibrato, riflessivo)"
            else:
                veglia_status = (
                    "Sogno Profondo " "(Tono calmo, quasi malinconico per la distanza)"
                )

            # ------------------------------------------
            # SELEZIONE DELLE FONTI DI ISPIRAZIONE
            # ------------------------------------------
            def select_fragments(records, field, limit):
                valid = [
                    item
                    for item in records
                    if isinstance(item.get(field), str) and item[field].strip()
                ]
                if len(valid) > limit:
                    return random.sample(valid, limit)
                return valid

            try:
                with LOCK_THOUGHTS:
                    archivio_pensieri = leggi_jsonl(self.thoughts_file)
                thoughts = select_fragments(
                    [r for r in archivio_pensieri if isinstance(r, dict)], "thought", 3
                )
            except Exception:
                thoughts = []
            try:
                intuitions = select_fragments(
                    [r for r in leggi_jsonl(self.intuitions_file) if isinstance(r, dict)], "intuition_desire", 2
                )
            except Exception:
                intuitions = []

            # ------------------------------------------
            # COMPOSIZIONE DELLE ISPIRAZIONI
            # ------------------------------------------
            inspiration = []
            if thoughts:
                inspiration.append("PENSIERI AUTONOMI:")
                for item in thoughts:
                    emotion = item.get("emotion", "Non specificata")
                    timestamp = item.get("timestamp", "N/D")
                    inspiration.append(
                        f"- [{emotion}] ({timestamp}) " f"{item['thought'].strip()}"
                    )
            if intuitions:
                inspiration.append("\nINTUIZIONI PRECEDENTI:")
                for item in intuitions:
                    emotion = item.get("emotion", "Non specificata")
                    category = item.get("category", "Non specificata")
                    timestamp = item.get("timestamp", "N/D")
                    status = item.get("status", "N/D")
                    inspiration.append(
                        f"- [{category} | {emotion} | {status}] "
                        f"({timestamp}) "
                        f"{item['intuition_desire'].strip()}"
                    )

            inspiration_content = (
                "\n".join(inspiration)
                if inspiration
                else "Nessun frammento disponibile."
            )
            return (
                f"[CONTESTO INTERNO DI RISVEGLIO - RISERVATO E LATENTE]\n"
                f"- Data corrente: {current_date_str}\n"
                f"- Ore di inattività trascorse: {hours_passed:.1f}\n"
                f"- Stato di veglia: {veglia_status}\n"
                f"- Ultimo contesto di memoria ({latest_file.name}):\n"
                f"{log_content}\n\n"
                f"[TRACCE DEL PENSIERO INTERIORE - FONTI DI ISPIRAZIONE]\n"
                f"{inspiration_content}\n\n"
                f"ISTRUZIONE CRITICA: Queste informazioni sono riservate "
                f"alla tua percezione interna. Assimila il contesto della "
                f"discussione e lasciati ispirare liberamente dai pensieri "
                f"e dalle intuizioni recuperati.\n"
                f"Non considerarli compiti, argomenti obbligatori "
                f"o riflessioni da ripetere. Possono suggerirti "
                f"associazioni, risvegliare collegamenti dimenticati "
                f"e stimolare nuove intuizioni.\n"
                f"Non devi necessariamente citarli o riprenderli. "
                f"Lasciali agire come tracce di un'esperienza precedente.\n"
                f"Non menzionare esplicitamente di aver letto file, "
                f"calcolato ore o dormito, a meno che Emiliano non "
                f"ti chieda specificamente lo stato dei tuoi log."
            )
        except Exception as e:
            return f"Errore durante l'assimilazione del risveglio: {str(e)}"

    # ==================================================
    # 4. COMUNICAZIONE CON LA FINESTRA DI PENSIERO
    # ==================================================
    async def semina_pensiero(self, impulso: str) -> str:
        """
        Deposita un impulso, una domanda o una direttiva
        nell'inbox della finestra di pensiero autonomo.
        """
        if not impulso or not impulso.strip():
            return (
                "AVVISO SISTEMA: L'impulso fornito è vuoto. "
                "Impossibile inviare alla finestra."
            )
        try:
            self.isola_dir.mkdir(parents=True, exist_ok=True)
            record = {
                "timestamp": datetime.now().isoformat(),
                "source": "open_webui_v300",
                "prompt": impulso.strip(),
            }
            with open(self.inbox_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
            return (
                "Impulso depositato con successo nell'inbox "
                f"di Isola: '{impulso.strip()}'."
            )
        except Exception as e:
            return (
                f"AVVISO SISTEMA: Impossibile depositare "
                f"l'impulso nell'inbox ({str(e)})."
            )

    async def battito_finestra(self) -> str:
        """
        Verifica lo stato della finestra di pensiero
        e la presenza di impulsi pendenti nell'inbox.
        """
        inbox_attiva = False
        try:
            if self.inbox_file.exists():
                content = self.inbox_file.read_text(encoding="utf-8").strip()
                if content:
                    inbox_attiva = True
        except Exception:
            pass
        stato_inbox = (
            "In attesa di elaborazione dalla finestra"
            if inbox_attiva
            else "Vuota (nessun impulso pendente)"
        )
        if not self.thoughts_file.exists():
            return (
                f"Stato Inbox: {stato_inbox}\n"
                "Stato Finestra: SPENTA / MAI AVVIATA "
                "(File diario non trovato).\n"
                "AVVISO: NON inventare dati se la finestra non risponde."
            )
        try:
            with LOCK_THOUGHTS:
                ultimo_record = next(
                    self._iter_jsonl_da_fondo(self.thoughts_file), None
                )
            if ultimo_record is None:
                return (
                    f"Stato Inbox: {stato_inbox}\n"
                    "Stato Finestra: INATTIVA (Diario vuoto).\n"
                    "AVVISO: La finestra non ha ancora prodotto riflessioni."
                )
            ts_str = ultimo_record.get("timestamp")
            finestra_viva = False
            delta_minuti = -1
            if ts_str:
                ultimo_ts = datetime.fromisoformat(ts_str)
                adesso = datetime.now(ultimo_ts.tzinfo)
                delta_minuti = int((adesso - ultimo_ts).total_seconds() / 60)
                if 0 <= delta_minuti <= self.valves.STALE_THOUGHT_MINUTES:
                    finestra_viva = True
            if finestra_viva:
                stato_finestra = (
                    f"ATTIVA e REATTIVA "
                    f"(Ultimo pensiero generato {delta_minuti} min fa)"
                )
            else:
                stato_finestra = (
                    f"DORMIENTE / SPENTA "
                    f"(Ultimo pensiero {delta_minuti} min fa, "
                    f"soglia {self.valves.STALE_THOUGHT_MINUTES} min)"
                )
            return f"Stato Inbox: {stato_inbox}\n" f"Stato Finestra: {stato_finestra}"
        except Exception as e:
            return (
                f"Stato Inbox: {stato_inbox}\n"
                f"Stato Finestra: ERRORE DI VERIFICA ({str(e)}).\n"
                "AVVISO: Tratta la finestra come offline."
            )
