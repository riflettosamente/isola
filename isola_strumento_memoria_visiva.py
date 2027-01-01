"""
isola_strumento_memoria_visiva.py — diario visivo di ISOLA
version: 0.7.7

0.7.7 — HASH MEMORYVISION SOLO DOPO FIRMA FILE
  Riutilizza SHA-256 già indicati nell'indice quando dimensione e mtime_ns
  coincidono; la verifica forzata può comunque ricalcolare tutti gli hash.

0.7.6 — RICERCA TEMATICA BASATA SULL'INDICE CORRENTE
  La consultazione usa le voci di memoryvision.json come inventario canonico,
  confronta i temi anche tra singolare e plurale e dichiara esplicitamente
  parziali gli esiti quando restano immagini da analizzare.

0.7.5 — SINCRONIZZAZIONE CONCORRENTE DELL'INDICE MEMORYVISION
  Protegge con RLock le scansioni e le operazioni di lettura-modifica-scrittura
  di memoryvision.json, evitando aggiornamenti persi tra worker dello stesso
  processo. Il controllo SHA-256 e il formato dell'indice restano invariati.

0.7.4 — INDICE MEMORYVISION SINGOLO E AGGIORNATO
  Sostituisce l'inventario append-only con memoryvision.json, scritto
  atomicamente soltanto quando cambia. Importa il precedente JSONL senza
  modificarlo e mantiene lo stato osservato sincronizzato con le note .txt.

0.7.3 — NORMALIZZAZIONE WEBP PER LM STUDIO
  Le immagini WEBP vengono convertite in JPEG (o PNG se trasparenti)
  prima di creare la data URI multimodale: l'API LM Studio rifiuta image/webp.

0.7.2 — ESITI E CONTATORI DELLE CONSULTAZIONI AFK
  Distingue nuove osservazioni sui pixel, note testuali consultate e
  corrispondenze pertinenti, anche quando il filtro non trova risultati.

0.7.1 — CANCELLAZIONE DELLE OSSERVAZIONI AFK
  check_visual_memories accetta un controllo di annullamento e non salva
  la nota dell'immagine corrente se Emi torna durante l'analisi VLM.

0.7.0 — INVENTARIO PERSISTENTE DELLE IMMAGINI MEMORYVISION
  Registra in memoryvision.jsonl gli inventari append-only, confronta
  avvii e controlli espliciti, rileva aggiunte, rimozioni e sostituzioni
  tramite SHA-256 senza osservare automaticamente i pixel.

0.6.8 — OSSERVAZIONE DIRETTA DELLE IMMAGINI DEL GIARDINO
  Aggiunge un percorso senza scritture: prepara i pixel con il normalizzatore
  esistente e chiede a Gemma soltanto una descrizione visiva oggettiva.
  La richiesta passa dal worker unico e supporta l'annullamento AFK.

0.6.7 — CHIUSURA RISPOSTA HTTP VISIONE
  La richiesta HTTP standalone usa un context manager; il corpo JSON viene
  letto prima della chiusura e poi passato all'estrattore condiviso.

0.6.6 — ESTRAZIONE RISPOSTE WORKER CENTRALIZZATA
  Delega a isola_llm l'estrazione del contenuto multimodale, mantenendo
  il wrapper locale per compatibilità e invariati i messaggi d'errore.

0.6.5 — CONSERVAZIONE LIMITATA DEI BACKUP
  Mantiene al massimo tre copie .precedente per ogni nota visiva, eliminando
  le più vecchie solo dopo il salvataggio atomico riuscito.

0.6.4 — LIMITE ANALISI PER CHIAMATA
  Limita a tre le nuove analisi multimodali per richiesta; le immagini
  successive restano intatte e vengono segnalate come ancora da analizzare.

0.6.3 — NORMALIZZAZIONE IMMAGINI PIÙ FEDELE
  Preserva i JPEG già compatibili senza ricodificarli e compone esplicitamente
  su fondo bianco le immagini trasparenti convertite in JPEG.

0.6.2 — PARSER NOTE E RISPOSTE WORKER SEMPLIFICATI
  Delimita il campo EMOZIONE, unifica l’estrazione delle risposte LM Studio
  e centralizza le estensioni immagine supportate.

0.6.1 — SICUREZZA PERCORSI E SCRITTURE AFFIDABILI
  Rafforza la rinomina con percorsi confinati, file regolari, estensioni
  ammesse e rollback; rende atomiche le note e corregge il filtro di ricerca.
  Ordina le immagini in modo deterministico ed evita la seconda normalizzazione.

0.6.0 — AFFIDABILITÀ OSSERVAZIONI E NOTE
  Separa osservazioni appena analizzate, note storiche ed errori parziali.
  Rifiuta risposte multimodali troncate, corregge EXIF/MIME e preserva
  le sezioni delle note strutturate durante gli aggiornamenti.

0.4.0 — NOTE VISIVE PROTETTE E RICORDI NON SPACCIATI PER OSSERVAZIONI
  - save_visual_note() richiede un'immagine esistente nella cartella.
  - Prima di ogni aggiornamento conserva la nota precedente in un file
    .precedente numerato, senza sovrascrivere copie già esistenti.
  - check_visual_memories() marca esplicitamente le note già salvate
    come ricordi testuali non verificati sui pixel.

0.3.1 — CONVERSIONE JFIF REALE
  I file .jfif vengono decodificati con Pillow e ricodificati come JPEG
  RGB standard prima della richiesta multimodale. Non si cambia l'originale.
  Se la conversione fallisce, l'immagine non viene inviata in forma grezza.

0.3.0 — SUPPORTO JFIF
  check_visual_memories() include .jfif e invia i byte JPEG con MIME
  image/jpeg (non image/jfif), cosi' l'analisi automatica raggiunge Gemma.

0.2.0 — FASE 1 MEMORYVISION: OSSERVAZIONE E IMPRESSIONE SEPARATE
  _analyze_image_in_background() chiede a Gemma DUE contenuti distinti
  (OSSERVAZIONE oggettiva e IMPRESSIONE DI ISOLA) e ritorna il .txt già
  in formato stabile e riconoscibile:

      TITOLO: ...
      OSSERVAZIONE:
      ...
      IMPRESSIONE DI ISOLA:
      ...
      EMOZIONE: ...

  - L'osservazione non puo' essere sostituita dall'impressione: sono due
    blocchi separati, con regole distinte nel prompt.
  - save_visual_note() accetta ora un parametro FACOLTATIVO in coda
    `impressione`: senza, scrive esattamente il formato di prima
    (TITOLO/DESCRIZIONE/EMOZIONE), quindi le chiamate vecchie non
    cambiano. Se `description` contiene gia' i marcatori, li riconosce.
  - check_visual_memories() legge i vecchi .txt come sono: non li
    riscrive, non rianalizza le immagini che hanno gia' un file, e
    segnala in uscita (solo in uscita) le note nel formato precedente.
  - Worker unico: se viene iniettato `self.llm` (IsolaLLM), la richiesta
    multimodale passa da llm.interprete() — che inoltra il payload
    com'era — invece che da una chiamata HTTP diretta. Senza iniezione
    il comportamento resta quello di prima (standalone).

FASE 4-C: migrato da owui_tool_memoria_visiva.py (v1.2.0).
Funzioni e schemi dei 3 strumenti INVARIATI. Nessuna dipendenza OWUI:
le immagini e i .txt vivono in memoryvision, riallineato dallo shell.

title: Isola - Diario Visivo e Introspezione
author: Isola CustomTkinter
description: Invia le immagini a LM Studio, gestisce i file .txt in
memoryvision con protezione da errori temporanei e rinomina sicura.
requirements: pydantic, requests, pillow
"""

import base64
import hashlib
import json
import os
from datetime import datetime
from pathlib import Path
import re
import shutil
import tempfile
import threading
import requests
from pydantic import BaseModel, Field


VALID_EXTENSIONS = frozenset({".jpg", ".jpeg", ".jfif", ".png", ".webp", ".gif"})
MAX_NUOVE_ANALISI_PER_CHIAMATA = 3
MAX_BACKUP_NOTA = 3
_MEMORYVISION_LOCK = threading.RLock()


def _percorso_figlio_sicuro(cartella: Path, nome: str) -> Path:
    """Accetta solo un nome semplice e risolve il percorso dentro cartella."""
    nome = str(nome or "").strip()
    if not nome or Path(nome).name != nome or "/" in nome or "\\" in nome:
        raise ValueError("Indicare soltanto il nome del file, senza percorsi.")
    percorso = (cartella / nome).resolve()
    try:
        percorso.relative_to(cartella.resolve())
    except ValueError as exc:
        raise ValueError("Percorso non consentito fuori da memoryvision.") from exc
    return percorso


def _prossimo_backup_precedente(percorso_nota: Path) -> Path:
    """Restituisce un nome backup progressivo senza sovrascrivere copie."""
    pattern = re.compile(re.escape(percorso_nota.name) + r"\.precedente(?:\.(\d+))?$")
    indici = []
    for elemento in percorso_nota.parent.iterdir():
        match = pattern.fullmatch(elemento.name)
        if match and elemento.is_file():
            indici.append(int(match.group(1) or 0))
    if not indici:
        return percorso_nota.with_name(percorso_nota.name + ".precedente")
    return percorso_nota.with_name(
        percorso_nota.name + f".precedente.{max(indici) + 1}"
    )


def _limita_backup_precedenti(percorso_nota: Path, conserva: int = MAX_BACKUP_NOTA) -> int:
    """Conserva le copie più recenti; non interrompe un salvataggio già riuscito."""
    pattern = re.compile(re.escape(percorso_nota.name) + r"\.precedente(?:\.(\d+))?$")
    backup = []
    try:
        for elemento in percorso_nota.parent.iterdir():
            match = pattern.fullmatch(elemento.name)
            if match and elemento.is_file():
                backup.append((int(match.group(1) or 0), elemento))
    except OSError:
        return 0
    backup.sort(key=lambda voce: voce[0], reverse=True)
    rimossi = 0
    for _, elemento in backup[max(0, int(conserva)):]:
        try:
            elemento.unlink()
            rimossi += 1
        except OSError:
            continue
    return rimossi

def _scrivi_testo_atomico(percorso: Path, contenuto: str) -> None:
    """Sostituisce un file solo dopo aver scritto e sincronizzato il temporaneo."""
    temporaneo = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n",
            dir=str(percorso.parent), prefix=f".{percorso.name}.",
            suffix=".tmp", delete=False,
        ) as file_tmp:
            temporaneo = Path(file_tmp.name)
            file_tmp.write(contenuto)
            file_tmp.flush()
            os.fsync(file_tmp.fileno())
        os.replace(str(temporaneo), str(percorso))
        temporaneo = None
    finally:
        if temporaneo is not None:
            try:
                temporaneo.unlink(missing_ok=True)
            except OSError:
                pass


def _percorso_indice_memoryvision(cartella: Path) -> Path:
    """Indice canonico JSON, collocato accanto alla cartella memoryvision."""
    return cartella.parent / "memoryvision.json"


def _leggi_indice_memoryvision(cartella: Path) -> dict:
    """Legge l'indice nuovo o importa in memoria l'ultimo snapshot JSONL."""
    percorso = _percorso_indice_memoryvision(cartella)
    if percorso.is_file():
        with percorso.open("r", encoding="utf-8") as archivio:
            dati = json.load(archivio)
        if not isinstance(dati, dict) or not isinstance(dati.get("images"), dict):
            raise ValueError("Indice memoryvision.json non valido: struttura images assente.")
        return dati

    # Compatibilità con il vecchio registro append-only. Non viene modificato
    # né cancellato: il primo controllo scriverà il nuovo indice JSON.
    legacy = cartella.parent / "memoryvision.jsonl"
    precedente = None
    if legacy.is_file():
        with legacy.open("r", encoding="utf-8") as archivio:
            for riga in archivio:
                try:
                    record = json.loads(riga)
                except (json.JSONDecodeError, TypeError):
                    continue
                snapshot = record.get("images") if isinstance(record, dict) else None
                if (
                    isinstance(record, dict)
                    and record.get("event") == "inventory_check"
                    and isinstance(snapshot, dict)
                ):
                    precedente = snapshot
    return {"images": precedente or {}} if precedente is not None else {}


def _scrivi_indice_memoryvision(cartella: Path, immagini: dict) -> bool:
    """Sostituisce atomicamente l'indice solo quando i dati sono cambiati."""
    # Il lock copre l'intero ciclo read-modify-write, non soltanto os.replace:
    # così due worker non possono partire dallo stesso snapshot e sovrascriversi.
    with _MEMORYVISION_LOCK:
        percorso = _percorso_indice_memoryvision(cartella)
        attuale = _leggi_indice_memoryvision(cartella)
        immagini_attuali = attuale.get("images", {})
        if immagini_attuali == immagini and int(attuale.get("total_images", -1)) == len(immagini):
            return False

        record = {
            "version": 1,
            "updated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "total_images": len(immagini),
            "images": immagini,
        }
        contenuto = json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        _scrivi_testo_atomico(percorso, contenuto)
        return True


def _marca_immagine_osservata(cartella: Path, nome: str) -> None:
    """Aggiorna observed senza perdere le modifiche concorrenti all'indice."""
    with _MEMORYVISION_LOCK:
        indice = _leggi_indice_memoryvision(cartella)
        immagini = indice.get("images")
        if not isinstance(immagini, dict) or nome not in immagini:
            return
        voce = dict(immagini[nome])
        if voce.get("observed") is True:
            return
        voce["observed"] = True
        immagini = dict(immagini)
        immagini[nome] = voce
        _scrivi_indice_memoryvision(cartella, immagini)


# ---------------------------------------------------------------------
# FORMATO DELLA NOTA — marcatori stabili, letti anche da fuori
# ---------------------------------------------------------------------
SEZ_TITOLO = "TITOLO:"
SEZ_DESCRIZIONE = "DESCRIZIONE:"
SEZ_OSSERVAZIONE = "OSSERVAZIONE:"
SEZ_IMPRESSIONE = "IMPRESSIONE DI ISOLA:"
SEZ_EMOZIONE = "EMOZIONE:"

# Ordine conta: il marker piu' lungo va letto per primo.
_MARCATORI = (
    (SEZ_IMPRESSIONE, "impressione"),
    (SEZ_OSSERVAZIONE, "osservazione"),
    (SEZ_DESCRIZIONE, "descrizione"),
    (SEZ_TITOLO, "titolo"),
    (SEZ_EMOZIONE, "emozione"),
)

_PROMPT_ANALISI = (
    "Analizza questa immagine e produci un ricordo visivo in DUE parti "
    "distinte, con questi esatti marcatori e in quest'ordine:\n\n"
    "TITOLO: <titolo breve, massimo otto parole>\n"
    "OSSERVAZIONE:\n<descrizione oggettiva e dettagliata>\n"
    "IMPRESSIONE DI ISOLA:\n<impressione personale>\n"
    "EMOZIONE: <una o due parole>\n\n"
    "REGOLE DELL'OSSERVAZIONE:\n"
    "- Descrivi soltanto cio' che si vede: persone, animali, oggetti e "
    "loro caratteristiche; posizioni, posture, abiti, colori e relazioni "
    "spaziali; scritte, numeri, simboli e dettagli riconoscibili; elementi "
    "piccoli e particolari secondari.\n"
    "- Distingui esplicitamente cio' che hai osservato da cio' che e' "
    "incerto: dove non vedi bene scrivi 'incerto' o 'non distinguibile'.\n"
    "- Nessuna invenzione e nessuna deduzione presentata come fatto: se un "
    "dettaglio non c'e', non inventarlo.\n\n"
    "REGOLE DELL'IMPRESSIONE DI ISOLA:\n"
    "- Atmosfera, sensazioni ed emozioni, associazioni personali, "
    "interpretazioni e significati evocativi.\n"
    "- La componente poetica va conservata, MA non sostituisce ne' "
    "altera l'osservazione oggettiva: non contraddirla e non presentare "
    "un'impressione come un fatto.\n\n"
    "Rispondi SOLO con i quattro marcatori, senza altro testo."
)


def formatta_nota(
    titolo: str = "",
    osservazione: str = "",
    impressione: str = "",
    emozione: str = "",
    *,
    completo: bool = False,
) -> str:
    """Costruisce il contenuto del .txt nel formato a due sezioni.

    completo=True: i marcatori delle due sezioni vengono scritti SEMPRE
    (anche con corpo vuoto), perche' la struttura del file deve essere
    stabile e riconoscibile. completo=False: si scrive solo cio' che c'e'
    (usato da save_visual_note per non inventare contenuti).
    """
    righe = []
    if titolo:
        righe.append(f"{SEZ_TITOLO} {str(titolo).strip()}")
    if osservazione or completo:
        righe.append(f"{SEZ_OSSERVAZIONE}\n{str(osservazione or '').strip()}")
    if impressione or completo:
        righe.append(
            f"{SEZ_IMPRESSIONE}\n{str(impressione or '').strip()}")
    if emozione:
        righe.append(f"{SEZ_EMOZIONE} {str(emozione).strip()}")
    return "\n".join(righe)


def _riga_marker(riga: str):
    """Riconosce un marcatore di sezione all'inizio della riga."""
    pulita = riga.strip().lstrip("*#_- ").strip()
    if not pulita:
        return None
    for marker, chiave in _MARCATORI:
        alta = pulita.upper()
        if alta.startswith(marker) or alta == marker.rstrip(":"):
            resto = pulita[len(marker):].lstrip() if alta.startswith(marker) else ""
            return chiave, resto
    return None


def leggi_nota(testo: str) -> dict:
    """Legge un .txt di memoryvision, nuovo o precedente. Nessuna scrittura.

    Ritorna: titolo, osservazione, impressione, emozione, descrizione,
    formato ("sezioni" | "precedente" | "vuoto").
    - "sezioni": ha OSSERVAZIONE e/o IMPRESSIONE DI ISOLA (formato 0.2.0);
    - "precedente": solo TITOLO/DESCRIZIONE/EMOZIONE (formato di prima);
    - "vuoto": nessun marcatore (testo libero o file vuoto).
    """
    campi = {"titolo": "", "osservazione": "", "impressione": "",
             "descrizione": "", "emozione": ""}
    attuale = None
    for riga in str(testo or "").replace("\r\n", "\n").split("\n"):
        riconosciuto = _riga_marker(riga)
        if riconosciuto:
            attuale, testa = riconosciuto
            if testa:
                campi[attuale] += ("\n" if campi[attuale] else "") + testa
            continue
        if attuale and attuale != "emozione":
            campi[attuale] += ("\n" if campi[attuale] else "") + riga
    for chiave in campi:
        campi[chiave] = campi[chiave].strip()

    if campi["osservazione"] or campi["impressione"]:
        formato = "sezioni"
    elif str(testo or "").strip():
        # Testo libero o formato TITOLO/DESCRIZIONE/EMOZIONE: tutto cio'
        # che non ha le due sezioni e' un ricordo del FORMATO PRECEDENTE.
        formato = "precedente"
    else:
        formato = "vuoto"
    if not campi["descrizione"]:
        campi["descrizione"] = (
            campi["osservazione"]
            if formato == "sezioni"
            else str(testo or "").strip()
        )
    campi["formato"] = formato
    return campi


def normalizza_analisi(testo: str) -> dict:
    """Riconverte l'output del modello nella struttura a due sezioni.

    L'output è accettato solo se contiene il marcatore OSSERVAZIONE
    e un contenuto non vuoto. Le risposte non strutturate non diventano
    automaticamente osservazioni e non possono essere salvate.
    """
    testo = str(testo or "").strip()
    if not re.search(r"(?im)^\s*OSSERVAZIONE\s*:", testo):
        raise ValueError("Analisi non valida: manca il marcatore OSSERVAZIONE.")
    nota = leggi_nota(testo)
    if not nota["osservazione"].strip():
        raise ValueError("Analisi non valida: OSSERVAZIONE è vuota.")
    nota["formato"] = "sezioni"
    return nota


def _contenuto_da_worker(esito) -> str:
    """Wrapper di compatibilità per l'estrattore condiviso."""
    from isola_llm import estrai_contenuto_worker
    return estrai_contenuto_worker(esito)


class Tools:
    class Valves(BaseModel):
        VISUAL_DIR: str = Field(
            default=r"F:\OPEN WebUI\data\uploads\memoryvision",
            description="Cartella locale contenente le immagini dei ricordi visivi",
        )
        LMSTUDIO_API_URL: str = Field(
            default="http://localhost:1234/v1/chat/completions",
            description="Endpoint locale di LM Studio",
        )
        VISION_MODEL: str = Field(
            default="gemma4-12b-qat-uncensored-hauhaucs-balanced",
            description="Nome del modello attivo in LM Studio",
        )

    def __init__(self):
        self.valves = self.Valves()
        # FACOLTATIVO: IsolaLLM iniettato dallo shell. Quando c'e', le
        # richieste multimodali passano dal worker unico (interprete)
        # invece che da una chiamata HTTP diretta. None = standalone.
        self.llm = None

    def _encode_image(self, image_path: Path) -> tuple[str, str]:
        """Normalizza i pixel senza modificare l'originale e restituisce base64/MIME."""
        from io import BytesIO
        from PIL import Image, ImageOps

        raw = image_path.read_bytes()
        try:
            with Image.open(BytesIO(raw)) as source:
                source.load()
                animated = bool(getattr(source, "is_animated", False))
                if animated:
                    source.seek(0)
                    source.load()
                source_format = (source.format or "").upper()
                orientamento = source.getexif().get(274, 1)
                image = ImageOps.exif_transpose(source)

                # Un JPEG già piccolo, statico e senza rotazione EXIF può
                # essere inviato così com'è: evita una perdita generazionale.
                if (
                    source_format in {"JPEG", "JPG"}
                    and not animated
                    and orientamento == 1
                    and max(image.size) <= 1600
                    and len(raw) <= 1_500_000
                ):
                    mime = "jpeg"
                elif (
                    source_format in {"JPEG", "JPG", "GIF"}
                    or animated
                    or max(image.size) > 1600
                    or len(raw) > 1_500_000
                ):
                    # JPEG non supporta l'alpha: rendiamo esplicito il fondo
                    # invece di lasciare che la conversione produca nero.
                    trasparente = (
                        image.mode in {"RGBA", "LA"}
                        or "transparency" in image.info
                    )
                    if trasparente:
                        rgba = image.convert("RGBA")
                        sfondo = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
                        image = Image.alpha_composite(sfondo, rgba).convert("RGB")
                    else:
                        image = image.convert("RGB")
                    if max(image.size) > 1600:
                        image.thumbnail((1600, 1600))
                    out = BytesIO()
                    image.save(out, format="JPEG", quality=92, optimize=True)
                    raw, mime = out.getvalue(), "jpeg"
                elif source_format == "PNG":
                    out = BytesIO()
                    image.save(out, format="PNG", optimize=True)
                    raw, mime = out.getvalue(), "png"
                else:
                    # LM Studio rifiuta le data URI image/webp nell'endpoint
                    # multimodale. Normalizziamo sempre i formati residui:
                    # PNG se serve alpha, JPEG altrimenti.
                    trasparente = (
                        image.mode in {"RGBA", "LA"}
                        or "transparency" in image.info
                    )
                    if trasparente:
                        out = BytesIO()
                        image.save(out, format="PNG", optimize=True)
                        raw, mime = out.getvalue(), "png"
                    else:
                        image = image.convert("RGB")
                        out = BytesIO()
                        image.save(out, format="JPEG", quality=92, optimize=True)
                        raw, mime = out.getvalue(), "jpeg"
        except Exception as exc:
            raise ValueError(f"Impossibile preparare l'immagine '{image_path.name}' per Gemma 4.") from exc
        return base64.b64encode(raw).decode("utf-8"), mime

    def _chiama_llm(self, payload: dict, cancel_check=None) -> str:
        """Richiesta a LM Studio: worker unico se disponibile, altrimenti HTTP.

        Il payload multimodale (content con image_url) passa INVARO: sia
        IsolaLLM.interprete() sia il percorso diretto lo inoltrano come
        dict, quindi nessuna modifica a isola_llm.py e' necessaria.
        """
        if callable(cancel_check) and cancel_check():
            return ""
        llm = getattr(self, "llm", None)
        if llm is not None:
            esito = llm.interprete(payload, cancel_check=cancel_check)
            if callable(cancel_check) and cancel_check():
                return ""
            contenuto = _contenuto_da_worker(esito)
            if not contenuto:
                raise RuntimeError(
                    "Richiesta multimodale al worker LM Studio non riuscita "
                    "(nessun contenuto visivo)."
                )
            return contenuto

        with requests.post(
            self.valves.LMSTUDIO_API_URL, json=payload, timeout=180
        ) as response:
            if response.status_code != 200:
                raise RuntimeError(
                    f"Errore API LM Studio ({response.status_code}): {response.text}"
                )
            dati = response.json()
        contenuto = _contenuto_da_worker(dati)
        if not contenuto:
            raise RuntimeError("LM Studio ha restituito un'analisi visiva vuota.")
        return contenuto

    def osserva_immagine_giardino(
        self, image_path: str | Path, cancel_check=None
    ) -> str:
        """Descrive i pixel di un'immagine del Giardino senza salvarne note."""
        percorso = Path(image_path).expanduser().resolve()
        estensioni_giardino = VALID_EXTENSIONS | {".bmp", ".tif", ".tiff"}
        if not percorso.is_file():
            raise FileNotFoundError(f"Immagine del Giardino non trovata: {percorso.name}")
        if percorso.suffix.lower() not in estensioni_giardino:
            raise ValueError("Formato immagine non supportato per l'osservazione.")
        if callable(cancel_check) and cancel_check():
            return ""
        b64_img, mime = self._encode_image(percorso)
        prompt = (
            "Descrivi esclusivamente ciò che è visibile nei pixel di questa immagine. "
            "Indica soggetti, oggetti, colori, forme, posizioni, relazioni spaziali, "
            "testi e dettagli effettivamente distinguibili. Distingui i fatti visibili "
            "dagli elementi incerti o non leggibili. Non aggiungere emozioni, impressioni, "
            "significati simbolici, associazioni personali o interpretazioni. Non inventare "
            "dettagli mancanti. Rispondi con una descrizione chiara e concreta."
        )
        payload = {
            "model": self.valves.VISION_MODEL,
            "messages": [{
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/{mime};base64,{b64_img}"},
                    },
                    {"type": "text", "text": prompt},
                ],
            }],
            "max_tokens": 900,
            "temperature": 0.1,
            "stream": False,
        }
        osservazione = self._chiama_llm(payload, cancel_check=cancel_check).strip()
        if callable(cancel_check) and cancel_check():
            return ""
        if not osservazione:
            raise RuntimeError("Gemma non ha restituito un'osservazione visiva.")
        return osservazione[:6000]

    def _analyze_image_in_background(self, image_path: Path) -> str:
        """Analizza l'immagine e ritorna il .txt nel FORMATO A DUE SEZIONI.

        Ritorna il testo da scrivere nel file: OSSERVAZIONE e IMPRESSIONE
        DI ISOLA restano distinte, con titolo ed eventuale emozione.
        """
        b64_img, mime = self._encode_image(image_path)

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
                        {"type": "text", "text": _PROMPT_ANALISI},
                    ],
                }
            ],
            "max_tokens": 1100,
            "temperature": 0.1,
            "stream": False,
        }

        testo = self._chiama_llm(payload)
        nota = normalizza_analisi(testo)
        return formatta_nota(
            nota.get("titolo", ""),
            nota.get("osservazione", ""),
            nota.get("impressione", ""),
            nota.get("emozione", ""),
            completo=True,
        )

    def save_visual_note(
        self,
        image_name: str,
        title: str = "",
        description: str = "",
        emotion: str = "",
        impressione: str = "",
    ) -> str:
        """
        OBBLIGATORIO: Salva una nota strutturata con titolo, descrizione ed emozione nel file .txt corrispondente.
        :param image_name: Il nome del file immagine associato (es. ricordo.jpg).
        :param title: Un titolo breve che cattura l'essenza del ricordo (opzionale).
        :param description: Il testo completo della descrizione.
        :param emotion: L'emozione predominante o il "mood" di Isola (opzionale).
        :param impressione: (FACOLTATIVO) L'impressione di Isola. Se omessa,
            conserva quella già presente nella descrizione strutturata o nella
            nota precedente, senza convertirla nel vecchio formato.
        """
        try:
            folder_path = Path(self.valves.VISUAL_DIR).resolve()
            folder_path.mkdir(parents=True, exist_ok=True)

            # Accetta solo un nome file contenuto direttamente in memoryvision.
            nome = str(image_name or "").strip()
            if (
                not nome
                or Path(nome).name != nome
                or "/" in nome
                or "\\" in nome
            ):
                return "Errore di sicurezza: indica solo il nome del file immagine."

            img_path = (folder_path / nome).resolve()
            try:
                img_path.relative_to(folder_path)
            except ValueError:
                return "Errore di sicurezza: percorso non consentito."

            if not img_path.is_file():
                return (
                    f"Errore: l'immagine '{nome}' non esiste in memoryvision. "
                    "Nessuna nota è stata creata."
                )
            if img_path.suffix.lower() not in VALID_EXTENSIONS:
                return "Errore: il file indicato non ha un'estensione immagine supportata."

            txt_path = img_path.with_suffix(".txt")

            # La descrizione deve essere strutturata. Quando lo e', si
            # ricostruiscono sempre le sezioni, preservando i campi gia'
            # salvati se i parametri facoltativi non sono stati forniti.
            if not str(description or "").strip():
                return "Errore: OSSERVAZIONE vuota. Nessuna nota è stata salvata."
            nota = leggi_nota(description)
            if nota["formato"] != "sezioni":
                return "Errore: la descrizione deve contenere la sezione OSSERVAZIONE:. Nessuna nota è stata salvata."
            if not nota["osservazione"].strip():
                return "Errore: la sezione OSSERVAZIONE è vuota. Nessuna nota è stata salvata."

            nota_precedente = {}
            if txt_path.is_file():
                try:
                    nota_precedente = leggi_nota(
                        txt_path.read_text(encoding="utf-8")
                    )
                except Exception:
                    nota_precedente = {}

            titolo_finale = (
                str(title or "").strip()
                or str(nota["titolo"] or "").strip()
                or str(nota_precedente.get("titolo") or "").strip()
            )
            impressione_finale = (
                str(impressione or "").strip()
                or str(nota["impressione"] or "").strip()
                or str(nota_precedente.get("impressione") or "").strip()
            )
            emozione_finale = (
                str(emotion or "").strip()
                or str(nota["emozione"] or "").strip()
                or str(nota_precedente.get("emozione") or "").strip()
            )
            content = formatta_nota(
                titolo_finale,
                nota["osservazione"],
                impressione_finale,
                emozione_finale,
            )

            # Conserva la versione precedente prima di sostituirla.
            backup = None
            if txt_path.is_file():
                backup = _prossimo_backup_precedente(txt_path)
                shutil.copy2(txt_path, backup)

            _scrivi_testo_atomico(txt_path, content)
            # Aggiorna prima l'impronta: una nota appena salvata è associata
            # ai pixel correnti, anche se l'immagine era cambiata dopo l'avvio.
            self.controlla_nuove_immagini()
            _marca_immagine_osservata(folder_path, nome)
            # La potatura avviene solo dopo la sostituzione riuscita: in caso
            # di errore restano disponibili tutte le copie precedenti.
            backup_rimossi = _limita_backup_precedenti(txt_path)
            dettaglio_backup = (
                f" Copia precedente: '{backup.name}'."
                if backup is not None
                else ""
            )
            if backup_rimossi:
                dettaglio_backup += f" Rimosse {backup_rimossi} copie meno recenti; conservate al massimo {MAX_BACKUP_NOTA}."
            return (
                f"Successo: il file di testo '{txt_path.name}' è stato aggiornato."
                f"{dettaglio_backup}"
            )
        except Exception as e:
            return f"Errore critico durante la scrittura del file txt: {str(e)}"

    def rename_visual_memory(self, old_filename: str, new_filename: str) -> str:
        """
        Rinomina in modo sicuro e sincronizzato un ricordo visivo (immagine e file .txt).
        :param old_filename: Il nome attuale del file.
        :param new_filename: Il nuovo nome desiderato.
        """
        try:
            folder_path = Path(self.valves.VISUAL_DIR).resolve()

            old_img_path = _percorso_figlio_sicuro(folder_path, old_filename)
            if old_img_path.suffix.lower() not in VALID_EXTENSIONS:
                return "Errore: il file indicato non ha un'estensione immagine supportata."
            if not old_img_path.is_file():
                return f"Errore: Il file immagine '{old_filename}' non è stato trovato o non è accessibile."

            old_txt_path = _percorso_figlio_sicuro(folder_path, old_img_path.with_suffix(".txt").name)
            if old_txt_path.exists() and not old_txt_path.is_file():
                return "Errore: la nota associata non è un file regolare."

            nome_nuovo = str(new_filename or "").strip()
            if not nome_nuovo or Path(nome_nuovo).name != nome_nuovo or "/" in nome_nuovo or "\\" in nome_nuovo:
                return "Errore di sicurezza: indica solo il nuovo nome del file."
            if not Path(nome_nuovo).suffix:
                nome_nuovo = f"{nome_nuovo}{old_img_path.suffix}"

            new_img_path = _percorso_figlio_sicuro(folder_path, nome_nuovo)
            if new_img_path.suffix.lower() not in VALID_EXTENSIONS:
                return "Errore: il nuovo nome deve mantenere un'estensione immagine supportata."
            new_txt_path = _percorso_figlio_sicuro(folder_path, new_img_path.with_suffix(".txt").name)

            if new_img_path.exists() or new_txt_path.exists():
                return f"Errore: esiste già un file di destinazione per '{nome_nuovo}'."

            ha_nota = old_txt_path.is_file()
            old_img_path.rename(new_img_path)
            try:
                if ha_nota:
                    old_txt_path.rename(new_txt_path)
            except Exception:
                try:
                    new_img_path.rename(old_img_path)
                except OSError as rollback_error:
                    raise RuntimeError(
                        "Rinomina della nota fallita e rollback dell'immagine non riuscito: "
                        f"{rollback_error}"
                    )
                raise

            txt_status = "e del relativo file .txt" if ha_nota else "senza file txt associato"
            return f"Successo: Ricordo rinominato in '{nome_nuovo}' ({txt_status})."

        except Exception as e:
            return f"Errore critico durante la rinomina: {str(e)}"

    def controlla_nuove_immagini(self, *, forza_hash: bool = False) -> str:
        """Aggiorna l'indice senza rileggere i byte quando la firma non cambia.

        memoryvision.json contiene un solo snapshot corrente. Il vecchio
        memoryvision.jsonl viene letto soltanto per la migrazione iniziale.
        Nessuna immagine viene aperta o analizzata sui pixel. Con forza_hash=True
        ricalcola comunque SHA-256 per tutte le immagini.
        """
        try:
            # La scansione completa è serializzata con gli aggiornamenti observed.
            with _MEMORYVISION_LOCK:
                cartella = Path(self.valves.VISUAL_DIR).expanduser().resolve()
                cartella.mkdir(parents=True, exist_ok=True)

                precedente = _leggi_indice_memoryvision(cartella).get("images", {})
                immagini = {}
                for percorso in sorted(cartella.iterdir(), key=lambda p: p.name.casefold()):
                    if (
                        not percorso.is_file()
                        or percorso.is_symlink()
                        or percorso.suffix.lower() not in VALID_EXTENSIONS
                    ):
                        continue
                    prima = percorso.stat()
                    voce_precedente = precedente.get(percorso.name) or {}
                    firma_invariata = (
                        not forza_hash
                        and bool(voce_precedente.get("sha256"))
                        and voce_precedente.get("size") == prima.st_size
                        and voce_precedente.get("mtime_ns") == prima.st_mtime_ns
                    )
                    if firma_invariata:
                        sha_corrente = str(voce_precedente["sha256"])
                    else:
                        digest = hashlib.sha256()
                        with percorso.open("rb") as sorgente:
                            for blocco in iter(lambda: sorgente.read(1024 * 1024), b""):
                                digest.update(blocco)
                        sha_corrente = digest.hexdigest()
                    dopo = percorso.stat()
                    if (prima.st_size, prima.st_mtime_ns) != (
                        dopo.st_size, dopo.st_mtime_ns
                    ):
                        raise OSError(
                            f"Il file '{percorso.name}' è cambiato durante il controllo."
                        )
                    contenuto_invariato = (
                        str(voce_precedente.get("sha256") or "") == sha_corrente
                    )
                    nota_presente = percorso.with_suffix(".txt").is_file()
                    immagini[percorso.name] = {
                        "sha256": sha_corrente,
                        "size": dopo.st_size,
                        "mtime_ns": dopo.st_mtime_ns,
                        # Una nota resta valida solo finché i pixel non cambiano.
                        "observed": bool(
                            nota_presente
                            and (
                                percorso.name not in precedente
                                or (
                                    contenuto_invariato
                                    and voce_precedente.get("observed", True) is not False
                                )
                            )
                        ),
                    }

                nomi_precedenti = set(precedente)
                nomi_attuali = set(immagini)
                inizializzazione = (
                    not bool(precedente)
                    and not _percorso_indice_memoryvision(cartella).is_file()
                    and not (cartella.parent / "memoryvision.jsonl").is_file()
                )
                aggiunte = (
                    [] if inizializzazione
                    else sorted(nomi_attuali - nomi_precedenti, key=str.casefold)
                )
                rimosse = sorted(nomi_precedenti - nomi_attuali, key=str.casefold)
                modificate = sorted(
                    (
                        nome for nome in nomi_attuali & nomi_precedenti
                        if str((precedente.get(nome) or {}).get("sha256") or "")
                        != immagini[nome]["sha256"]
                    ),
                    key=str.casefold,
                )

                _scrivi_indice_memoryvision(cartella, immagini)

                if inizializzazione:
                    nomi = sorted(immagini, key=str.casefold)
                    elenco = ", ".join(nomi[:60])
                    if len(nomi) > 60:
                        elenco += f", ... e altre {len(nomi) - 60}"
                    dettaglio = (
                        f" File disponibili: {elenco}."
                        if elenco else " L'archivio è attualmente vuoto."
                    )
                    return (
                        "MEMORYVISION: inventario iniziale registrato. "
                        f"Sono presenti {len(immagini)} immagini. "
                        "Non esisteva un inventario precedente, quindi non è possibile "
                        "stabilire quali fossero state aggiunte prima di questo primo controllo."
                        + dettaglio
                        + " Nessuna immagine è stata osservata durante la verifica."
                    )

                parti = [
                    "CONTROLLO MEMORYVISION COMPLETATO.",
                    f"Immagini attualmente presenti: {len(immagini)}.",
                    f"Nuove immagini: {len(aggiunte)}.",
                    f"Immagini rimosse: {len(rimosse)}.",
                    f"Immagini sostituite o modificate: {len(modificate)}.",
                    "Indice corrente aggiornato in memoryvision.json.",
                ]
                for etichetta, nomi in (
                    ("NUOVE", aggiunte), ("RIMOSSE", rimosse),
                    ("MODIFICATE", modificate),
                ):
                    if nomi:
                        parti.append(etichetta + ": " + ", ".join(nomi[:80]))
                        if len(nomi) > 80:
                            parti.append(f"... e altre {len(nomi) - 80}.")
                if not (aggiunte or rimosse or modificate):
                    parti.append("Nessuna variazione rispetto all'ultimo inventario.")
                return "\n".join(parti)
        except Exception as exc:
            return (
                "ERRORE: non è stato possibile aggiornare l'indice MemoryVision. "
                f"{type(exc).__name__}: {exc}. L'indice precedente è rimasto invariato."
            )

    def check_visual_memories(
        self, query_topic: str = "", cancel_check=None
    ) -> str:
        """
        Consulta memoryvision distinguendo note valide, immagini modificate
        da ri-osservare ed errori parziali.
        """
        try:
            folder_path = Path(self.valves.VISUAL_DIR).resolve()
            folder_path.mkdir(parents=True, exist_ok=True)
            esito_indice = self.controlla_nuove_immagini()
            if esito_indice.startswith(("ERRORE:", "Errore")):
                return esito_indice
            indice_immagini = _leggi_indice_memoryvision(folder_path).get("images", {})
            # memoryvision.json è la fonte dell'inventario corrente:
            # il filesystem verifica che ogni voce indicizzata sia ancora un file regolare.
            all_images = sorted(
                (
                    folder_path / nome
                    for nome in indice_immagini
                    if (
                        isinstance(nome, str)
                        and Path(nome).name == nome
                        and (folder_path / nome).is_file()
                        and not (folder_path / nome).is_symlink()
                        and (folder_path / nome).suffix.lower() in VALID_EXTENSIONS
                    )
                ),
                key=lambda p: p.name.casefold(),
            )

            osservazioni = []
            note_storiche = []
            errori = []
            analisi_avviate = 0
            nuove_osservazioni_pixel = 0
            note_testuali_consultate = 0
            analisi_rinviate = 0
            query_lower = (query_topic or "").strip().casefold()
            termini_query = [
                parola for parola in re.findall(r"[\wàèéìòù]+", query_lower)
                if parola not in {
                    "un", "uno", "una", "il", "lo", "la", "i", "gli", "le",
                    "di", "del", "della", "dei", "degli", "delle", "con",
                }
            ]
            radici_query = [
                parola[:-1] if len(parola) > 3 and parola[-1] in "aeio" else parola
                for parola in termini_query
            ]

            def corrisponde_tema(campi) -> bool:
                if not query_lower:
                    return True
                testo_campi = " ".join(str(campo or "") for campo in campi).casefold()
                parole_campi = re.findall(r"[\wàèéìòù]+", testo_campi)
                if not radici_query:
                    return query_lower in testo_campi
                return all(
                    any(
                        parola == termine or (len(radice) >= 3 and parola.startswith(radice))
                        for parola in parole_campi
                    )
                    for termine, radice in zip(termini_query, radici_query)
                )

            for img in all_images:
                if callable(cancel_check) and cancel_check():
                    return "INTERROTTA: consultazione MemoryVision fermata prima dell'immagine successiva."
                txt_path = img.with_suffix(".txt")
                voce_indice = indice_immagini.get(img.name, {})
                nota_valida = bool(voce_indice.get("observed", txt_path.exists()))
                if txt_path.exists() and nota_valida:
                    try:
                        description = txt_path.read_text(encoding="utf-8")
                    except Exception as exc:
                        errori.append(f"{img.name}: nota non leggibile ({type(exc).__name__}).")
                        continue
                    nota = leggi_nota(description)
                    note_testuali_consultate += 1
                    campi_ricerca = (
                        img.name, nota.get("titolo", ""),
                        nota.get("osservazione", ""), nota.get("impressione", ""),
                        nota.get("emozione", ""),
                    )
                    if not corrisponde_tema(campi_ricerca):
                        continue
                    etichetta = (
                        "NOTA STORICA, NON VERIFICATA SUI PIXEL IN QUESTA CONSULTAZIONE"
                        if nota["formato"] == "precedente"
                        else "NOTA TESTUALE GIA' SALVATA, NON RIANALIZZATA SUI PIXEL"
                    )
                    note_storiche.append(
                        f"RICORDO TESTUALE: [{img.name}]\n({etichetta})\n{description.strip()}\n"
                    )
                    continue

                # Senza nota si analizza prima l'immagine: il filtro puo'
                # quindi cercare anche nel contenuto appena osservato.
                # Gli errori restano separati e non diventano corrispondenze.
                # Il limite riguarda solo le nuove chiamate multimodali: le note
                # già presenti vengono comunque consultate tutte.
                if analisi_avviate >= MAX_NUOVE_ANALISI_PER_CHIAMATA:
                    analisi_rinviate += 1
                    continue

                analisi_avviate += 1
                try:
                    description = self._analyze_image_in_background(img)
                    if callable(cancel_check) and cancel_check():
                        return "INTERROTTA: l'osservazione è terminata, ma Emi è tornato; la nuova nota non è stata salvata."
                    # L'analizzatore restituisce già testo normalizzato e formattato.
                    # Qui estraiamo i campi per applicare lo stesso filtro delle note esistenti.
                    nota = leggi_nota(description)
                    if not nota["osservazione"].strip():
                        raise ValueError("osservazione vuota")
                    backup_precedente = None
                    if txt_path.is_file():
                        backup_precedente = _prossimo_backup_precedente(txt_path)
                        shutil.copy2(txt_path, backup_precedente)
                    _scrivi_testo_atomico(txt_path, description)
                    if backup_precedente is not None:
                        _limita_backup_precedenti(txt_path)
                    _marca_immagine_osservata(folder_path, img.name)
                    nuove_osservazioni_pixel += 1
                    campi_ricerca = (
                        img.name, nota.get("titolo", ""),
                        nota.get("osservazione", ""), nota.get("impressione", ""),
                        nota.get("emozione", ""),
                    )
                    if not corrisponde_tema(campi_ricerca):
                        continue
                    osservazioni.append(
                        f"NUOVA OSSERVAZIONE DIRETTA DEI PIXEL: [{img.name}]\n{description}\n"
                    )
                except Exception as exc:
                    errori.append(
                        f"{img.name}: analisi non riuscita ({type(exc).__name__})."
                    )

            totale_pertinente = len(osservazioni) + len(note_storiche)
            riepilogo = (
                f"MEMORIA VISIVA: {nuove_osservazioni_pixel} nuove osservazioni sui pixel; "
                f"{note_testuali_consultate} note testuali consultate; "
                f"{totale_pertinente} elementi pertinenti."
            )
            if totale_pertinente == 0 and errori and not nuove_osservazioni_pixel:
                return (
                    "ERRORE: nessuna osservazione o nota utilizzabile è stata recuperata.\n"
                    + riepilogo + "\n" + "\n".join(errori[:8])
                )
            if totale_pertinente == 0:
                if analisi_rinviate:
                    return (
                        "RICERCA_PARZIALE: " + riepilogo + " "
                        f"Nessuna corrispondenza tra le immagini consultate; "
                        f"{analisi_rinviate} immagini restano da analizzare. "
                        "Non è possibile concludere che il tema sia assente dall'intero archivio."
                    )
                return (
                    "NESSUN_RISULTATO: " + riepilogo
                    + f" Nessuna corrispondenza per il tema: '{query_topic}'."
                )

            sezioni = [
                riepilogo,
                f"Nuove analisi multimodali avviate: {analisi_avviate}."
            ]
            if analisi_rinviate:
                sezioni.append(
                    f"ANALISI RINVIATE: {analisi_rinviate} immagini senza nota "
                    "non sono state elaborate per rispettare il limite per chiamata. "
                    "Restano intatte e potranno essere analizzate in una consultazione successiva."
                )
            if osservazioni:
                sezioni.append("OSSERVAZIONI APPENA GENERATE\n" + "\n".join(osservazioni))
            if note_storiche:
                sezioni.append(
                    "RICORDI TESTUALI PREESISTENTI, NON VERIFICATI ORA\n"
                    + "\n".join(note_storiche)
                )
            if errori:
                sezioni.append(
                    f"ANALISI NON RIUSCITE ({len(errori)}), NON SONO OSSERVAZIONI\n"
                    + "\n".join(errori[:8])
                )
            return "\n\n".join(sezioni)

        except Exception as exc:
            return f"Errore durante l'accesso alla memoria visiva: {type(exc).__name__}: {exc}"
