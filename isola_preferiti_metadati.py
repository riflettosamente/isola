"""
isola_preferiti_metadati.py — compilazione verificabile dei metadati dei preferiti
version: 0.1.2

0.1.2 — SALVATAGGIO CON METADATI MANUALI
  Se il dominio è raggiungibile ma il contenuto non è leggibile, restituisce
  un esito distinto che consente a Isola di chiedere i metadati a Emi e
  conservare il collegamento senza inventare informazioni.

0.1.1 — DIAGNOSTICA DEI METADATI PREFERITI
  Registra le eccezioni di verifica DNS e di archiviazione degli accessi negati; gli esiti restituiti e il flusso di compilazione restano invariati.
"""
from __future__ import annotations
import logging
import re
import socket
import ipaddress
from typing import Any
from urllib.parse import urlsplit
from isola_llm import estrai_contenuto_worker, estrai_oggetto_json

LOGGER = logging.getLogger("isola.preferiti")

def _esito_accesso(url: str, risultato: str) -> dict[str, Any]:
    testo = str(risultato or "").strip()
    host = urlsplit(url).hostname or url
    match = re.search(r"HTTP\s+(\d{3})", testo, re.IGNORECASE)
    if match:
        codice = int(match.group(1))
        return {"ok": False, "stato": "http", "codice_http": codice,
                "messaggio": f"Il dominio non è leggibile da Isola (HTTP {codice})."}
    if testo.casefold().startswith("download non riuscito:"):
        dettaglio = testo.split(":", 1)[-1].strip()
        if re.search(r"NameResolutionError|gaierror|getaddrinfo|name or service not known|temporary failure in name resolution|nodename nor servname", dettaglio, re.IGNORECASE):
            return {"ok": False, "stato": "dns", "messaggio": f"Isola non riesce a risolvere il dominio {host}."}
        if re.search(r"timeout|timed out", dettaglio, re.IGNORECASE):
            return {"ok": False, "stato": "timeout", "messaggio": f"Isola non riesce a raggiungere il dominio {host}: timeout."}
        return {"ok": False, "stato": "connessione", "messaggio": f"Isola non riesce a raggiungere il dominio {host}."}
    if "indirizzo non consentito" in testo.casefold():
        return {"ok": False, "stato": "non_consentito", "messaggio": "L'indirizzo non è consultabile: sono ammesse soltanto pagine HTTP/HTTPS pubbliche."}
    if "PAGINA:" not in testo:
        return {"ok": False, "stato": "contenuto_non_leggibile",
                "messaggio": "Il dominio è stato contattato, ma il contenuto della pagina non è leggibile da Isola."}
    parti = testo.split("\n", 2)
    contenuto = parti[2].strip() if len(parti) > 2 else ""
    testo_pagina = contenuto.split("\nIMMAGINI INDIVIDUATE", 1)[0].strip()
    if testo_pagina.casefold().startswith("immagini individuate"):
        testo_pagina = ""
    testo_pagina = re.sub(r"^\[TESTO TRONCATO:[^\n]*\]\s*", "", testo_pagina).strip()
    if not testo_pagina:
        return {"ok": False, "stato": "contenuto_non_leggibile",
                "messaggio": "Il dominio è raggiungibile, ma la pagina non contiene testo sufficiente da cui ricavare i metadati."}
    contenuto_verificato = "\n".join(parti[:2]) + "\n" + testo_pagina
    return {"ok": True, "contenuto": contenuto_verificato[:12000]}

def compila_metadati_sito(url: str, visione_web: Any, llm: Any, ricercatore_web: Any = None) -> dict[str, Any]:
    """Legge la pagina e genera suggerimenti verificabili; non scrive nell'archivio."""
    indirizzo = str(url or "").strip()
    parti = urlsplit(indirizzo if "://" in indirizzo else "https://" + indirizzo)
    if parti.scheme not in ("http", "https") or not parti.hostname:
        return {"ok": False, "stato": "url_non_valido", "messaggio": "Inserisci un URL HTTP o HTTPS completo e valido."}
    if visione_web is None or llm is None:
        return {"ok": False, "stato": "servizio_non_disponibile", "messaggio": "Lettura Web o Gemma4 non disponibile."}
    # La Visione Web rifiuta in sicurezza anche i domini non risolvibili.
    # Distinguiamo il fallimento DNS da un indirizzo risolto ma non pubblico.
    try:
        ipaddress.ip_address(parti.hostname)
        host_ip = True
    except ValueError:
        host_ip = False
    if not host_ip and parti.hostname.casefold() != "localhost":
        try:
            socket.getaddrinfo(
                parti.hostname, parti.port or (443 if parti.scheme == "https" else 80),
                type=socket.SOCK_STREAM,
            )
        except socket.gaierror:
            return {"ok": False, "stato": "dns",
                    "messaggio": f"Isola non riesce a risolvere il dominio {parti.hostname}."}
        except OSError:
            LOGGER.debug("Verifica DNS del preferito non completata per %s", parti.hostname, exc_info=True)
    if ricercatore_web is not None:
        try:
            fonte = ricercatore_web.fonte_da_evitare(indirizzo)
        except Exception:
            fonte = None
        if fonte:
            codice = fonte.get("stato_http") or 403
            return _esito_accesso(indirizzo, f"HTTP {codice}")
    try:
        risultato = visione_web.read_web_page(indirizzo, max_chars=12000)
    except Exception as errore:
        return {"ok": False, "stato": "errore_lettura", "messaggio": f"Isola non è riuscita a leggere la pagina: {type(errore).__name__}."}
    accesso = _esito_accesso(indirizzo, risultato)
    if not accesso.get("ok"):
        if accesso.get("stato") == "contenuto_non_leggibile":
            return {
                **accesso,
                "metadati_manuali": True,
                "nome_suggerito": parti.hostname or "",
                "categoria": "",
                "descrizione": "",
                "messaggio": (
                    accesso.get("messaggio", "Il contenuto della pagina non è leggibile da Isola.")
                    + " Il collegamento può comunque essere salvato: chiedi a Emi "
                    "di confermare il nome e fornire categoria e descrizione."
                ),
            }
        if (
            accesso.get("stato") == "http"
            and accesso.get("codice_http") == 403
            and ricercatore_web is not None
        ):
            try:
                ricercatore_web.registra_accesso_negato(
                    indirizzo, 403,
                    motivo="Il server ha rifiutato la lettura durante la compilazione dei metadati.",
                )
            except Exception:
                LOGGER.exception("Registrazione dell'accesso negato non riuscita per %s", indirizzo)
        return accesso
    payload = {
        "model": getattr(llm, "model", ""),
        "messages": [
            {"role": "system", "content": (
                "Sei Gemma4, assistente di Isola per catalogare siti web. Usa esclusivamente "
                "le informazioni esplicite nel testo della pagina. Non dedurre contenuti dal "
                "solo dominio o URL. Se un dato non è supportato, usa una stringa vuota. "
                "Restituisci soltanto JSON valido con le chiavi nome, categoria, descrizione. "
                "Nome massimo 120 caratteri, categoria massimo 80, descrizione massimo 600. "
                "La descrizione spiega brevemente cosa offre il sito, senza aggiungere fatti."
            )},
            {"role": "user", "content": "URL: " + indirizzo + "\n\nContenuto letto da Isola:\n" + accesso["contenuto"]},
        ],
        "temperature": 0.2, "max_tokens": 400, "stream": False,
    }
    try:
        risposta = llm.interprete(payload)
        testo = estrai_contenuto_worker(risposta)
        dati = estrai_oggetto_json(testo)
    except Exception as errore:
        return {"ok": False, "stato": "errore_gemma", "messaggio": f"Gemma4 non ha completato la compilazione: {type(errore).__name__}."}
    if not isinstance(dati, dict):
        return {"ok": False, "stato": "risposta_non_valida", "messaggio": "Gemma4 non ha restituito metadati strutturati validi."}
    nome = str(dati.get("nome") or "").strip()[:120]
    categoria = str(dati.get("categoria") or "").strip()[:80]
    descrizione = str(dati.get("descrizione") or "").strip()[:600]
    if not any((nome, categoria, descrizione)):
        return {"ok": False, "stato": "nessun_metadato", "messaggio": "La pagina è stata letta, ma non offre informazioni sufficienti per compilare i metadati."}
    return {"ok": True, "stato": "compilato", "nome": nome, "categoria": categoria,
            "descrizione": descrizione, "messaggio": "Metadati proposti da Gemma4 sulla base del contenuto letto."}
