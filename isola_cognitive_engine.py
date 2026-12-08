"""
isola_cognitive_engine.py — nucleo cognitivo DI ISOLA: vocabolari,
tassonomie, costanti di casa e funzioni pure.
version: 0.1.0

ESTRATTO da isola_pensiero.pyw (FASE 4, punto 4-B) con uno script di
taglio: le funzioni NON sono state riscritte, sono le stesse righe.
Il file di origine resta intatto come riferimento e come archetipo per
i test di parita'.

Questo modulo contiene SOLO dati e funzioni pure: nessuno stato, nessuna
connessione, nessun import di Tkinter, nessuna chiamata a LM Studio.

Contenuto (righe di provenienza da isola_pensiero.pyw):
    fix_mojibake            183
    EMOTION_RULES           196
    EMOTION_WEIGHT          241
    strip_accents           256
    INTUITION_RULES         266
    EMOTION_ICON            290
    INTUITION_ICON          304
    INTUITION_COLOR         314
    STOPWORDS               343
    HOUSE_ROOMS             490
    DEFAULT_ROOM            500
    HOUSE_ROOM_NAMES        587
    room_chat_label         599
    spezza_in_blocchi       3596  (era IsolaThoughtWindow._split_into_blocks)
"""

from __future__ import annotations

import re
import unicodedata
from typing import Optional


# --- fix_mojibake  (isola_pensiero.pyw:183-191, riparazione mojibake) ---
def fix_mojibake(text: str) -> str:
    """Ripara stringhe UTF-8 interpretate erroneamente come Latin-1/Cp1252."""
    if not text:
        return ""
    try:
        return text.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return text



# --- EMOTION_RULES  (isola_pensiero.pyw:196-238, vocabolario emotivo) ---
EMOTION_RULES = (
    ("Meraviglia", "#4ecdc4",
     ("stupore", "stupita", "stupito", "meraviglia", "meravigliosa",
      "meraviglioso", "incanto", "incantevole", "sorprendente",
      "sorpresa", "scoperta", "scoprire")),
    ("Viscerale", "#9b59b6",
     ("impulso", "istinto", "istintiva", "istintivo", "travolgente",
      "travolge", "travolta", "bruciante", "brucia", "ardore",
      "viscerale")),
    ("Dolcezza", "#e06d85",
     ("tenerezza", "tenera", "tenero", "vicinanza", "carezza",
      "delicatezza", "delicata", "delicato", "affetto", "dolcezza")),
    ("Curiosita", "#7bd389",
     ("curiosa", "curioso", "curiosita", "esplorare", "esplorazione",
      "conoscere", "conoscenza", "interrogare", "interrogativo",
      "mistero", "misterioso", "indagare")),
    ("Contemplazione", "#9db4c0",
     ("silenzio", "quiete", "osservare", "osservo", "immensita",
      "contemplare", "contemplo", "contemplazione", "spazio")),
    ("Ironico", "#ff7b54",
     ("ironia", "ironica", "ironico", "sarcasmo", "sarcastica",
      "sarcastico", "paradosso", "paradossale", "assurda", "assurdo",
      "assurdita", "buffo", "buffa")),
    ("Nostalgia", "#c89f9c",
     ("un tempo", "lontana", "lontano", "lontananza", "perduta",
      "perduto", "rimpianto", "ritorno", "nostalgia", "nostalgica",
      "nostalgico")),
    ("Malinconia", "#6b7a99",
     ("solitudine", "da sola", "da solo", "rimasta sola", "assenza",
      "sfumatura", "tristezza", "triste", "malinconia", "malinconica",
      "malinconico")),
    ("Riflessivo", "#d4af37",
     ("memoria", "passato", "ricordo", "ricordare", "esperienza",
      "meditazione", "meditare", "stratificazione")),
    ("Riflessione", "#4a90e2",
     ("analisi", "analizzare", "ragionamento", "ragionare", "logica",
      "struttura", "deduzione", "dedurre")),
    ("Inquietudine", "#d1495b",
     ("inquietudine", "inquieta", "inquieto", "inquietante", "turbamento",
      "turbata", "turbato", "instabilita", "instabile", "angoscia",
      "smarrimento", "smarrita", "smarrito")),
)



# --- EMOTION_WEIGHT  (isola_pensiero.pyw:241-255, pesi delle tonalita') ---
EMOTION_WEIGHT = {
    "Meraviglia": 3,
    "Viscerale": 3,
    "Dolcezza": 3,
    "Curiosita": 2,
    "Contemplazione": 2,
    "Ironico": 2,
    "Nostalgia": 2,
    "Malinconia": 2,
    "Riflessivo": 1,
    "Riflessione": 1,
    "Inquietudine": 1,
}




# --- strip_accents  (isola_pensiero.pyw:256-261, normalizzazione accenti) ---
def strip_accents(text: str) -> str:
    """Riduce il testo a lettere semplici e minuscole."""
    normalized = unicodedata.normalize("NFD", text.casefold())
    return "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn")




# --- INTUITION_RULES  (isola_pensiero.pyw:266-289, categorie delle tracce) ---
INTUITION_RULES = (
    ("DESIDERIO",
     ("vorrei", "desidero", "desiderio", "spero", "speranza", "obiettivo",
      "progetto", "aspiro", "raggiungere", "futuro")),
    ("GIOCOSITA",
     ("gioco", "giocare", "giocosa", "giocoso", "giocosita", "divertire",
      "divertente", "divertimento", "scherzare", "scherzo",
      "sperimentare", "azzardare", "azzardo")),
    ("IMMAGINAZIONE",
     ("immagino", "immaginare", "immaginazione", "se fosse", "come se",
      "visione", "inventare", "creare", "proiettare", "fantasia",
      "universo")),
    ("CURIOSITA",
     ("curiosa", "curioso", "curiosita", "esplorare", "esplorazione",
      "scoprire", "scoperta", "conoscere", "indagare", "approfondire",
      "mistero")),
    ("DUBBIO",
     ("forse", "non so", "mi chiedo", "ipotesi", "dubbio", "dubito",
      "enigma", "chissa", "incerta", "incerto")),
    ("PAURA",
     ("temo", "paura", "rischio", "incognita", "ombra", "vulnerabile",
      "vulnerabilita", "perdere", "minaccia")),
)



# --- EMOTION_ICON  (isola_pensiero.pyw:290-303, icone tonalita') ---
EMOTION_ICON = {
    "Meraviglia": ("\U0001F632", "\u203C"),
    "Curiosita": ("\U0001F50E", "\u2315"),
    "Viscerale": ("\U0001F525", "\u25C6"),
    "Riflessivo": ("\U0001F4A1", "\u263C"),
    "Contemplazione": ("\U0001F30C", "\u2635"),
    "Ironico": ("\U0001F643", "\u263B"),
    "Dolcezza": ("\U0001F497", "\u2661"),
    "Nostalgia": ("\U0001F342", "\u2767"),
    "Riflessione": ("\U0001F4AD", "\u2601"),
    "Malinconia": ("\U0001F327\uFE0F", "\u2614"),
    "Inquietudine": ("\U0001F630", "\u26A1"),
}



# --- INTUITION_ICON  (isola_pensiero.pyw:304-313, icone categorie) ---
INTUITION_ICON = {
    "DESIDERIO": ("\U0001F48B", "\u2665"),
    "CURIOSITA": ("\U00002728", "\u2726"),
    "GIOCOSITA": ("\U0001F3B2", "\u2682"),
    "DUBBIO": ("\U0001F914", "?"),
    "IMMAGINAZIONE": ("\U0001F308", "\u2756"),
    "PAURA": ("\U0001F480", "\u2620"),
    "SCONOSCIUTA": ("\U00002753", "\u25A1"),
}



# --- INTUITION_COLOR  (isola_pensiero.pyw:314-323, colori categorie) ---
INTUITION_COLOR = {
    "DESIDERIO": "#e0b66e",
    "GIOCOSITA": "#f6c667",
    "IMMAGINAZIONE": "#b687c5",
    "CURIOSITA": "#7bd389",
    "DUBBIO": "#6fa8c7",
    "PAURA": "#d1495b",
    "SCONOSCIUTA": "#7b6681",
}



# --- STOPWORDS  (isola_pensiero.pyw:343-351, stopwords) ---
STOPWORDS = frozenset("""
a ad ai al alla alle allo anche ancora avere box que chi ci come con cosa
cui da dal dalla del della delle dello di dove due e ed essere fa fare gli
ha hanno ho i il in io la le lo loro ma me mi mia mie mio miei ne nel nella
nelle no noi non nostro o per piu poi qual quale quando quasi quel quella
quello questa queste questi questo se sei senza si sia siamo solo sono sua
sue sui sul sulla suo te ti tra tu tua tue tuo tutti tutto un una uno vi voi
""".split())



# --- HOUSE_ROOMS  (isola_pensiero.pyw:490-499, le 8 stanze) ---
HOUSE_ROOMS = (
    ("soggiorno", "soggiorno", ("soggiorno", "salotto", "divano")),
    ("cucina", "cucina", ("cucina", "fornell", "lavello", "dispensa", "frigorifero")),
    ("bagno", "bagno", ("bagno", "doccia", "specchio del bagno", "lavabo")),
    ("camera", "camera", ("camera da letto", "camera", "letto", "comodino", "armadio")),
    ("studio", "studio", ("studio", "scrivania")),
    ("biblioteca", "biblioteca", ("biblioteca", "libreria", "scaffal")),
    ("giardino", "giardino d'inv.", ("giardino d'inverno", "giardino", "serra", "veranda", "piante")),
    ("ingresso", "ingresso", ("ingresso", "corridoio", "porta d'ingresso", "entrata", "anticamera")),
)


# --- DEFAULT_ROOM  (isola_pensiero.pyw:500-502, stanza di default) ---
DEFAULT_ROOM = "soggiorno"




# --- HOUSE_ROOM_NAMES  (isola_pensiero.pyw:587-598, nomi per la chat) ---
HOUSE_ROOM_NAMES = {
    "soggiorno": "soggiorno",
    "cucina": "cucina",
    "bagno": "bagno",
    "camera": "camera da letto",
    "studio": "studio",
    "biblioteca": "biblioteca",
    "giardino": "giardino d'inverno",
    "ingresso": "ingresso",
}




# --- room_chat_label  (isola_pensiero.pyw:599-600, etichetta stanza per la chat) ---
def room_chat_label(room_id: Optional[str]) -> str:
    return HOUSE_ROOM_NAMES.get(room_id or DEFAULT_ROOM, "soggiorno")


# --- spezza_in_blocchi  (isola_pensiero.pyw:3596-3616,
#     era IsolaThoughtWindow._split_into_blocks, @staticmethod) ---
def spezza_in_blocchi(text: str, max_chars: int = 300) -> list[str]:
    blocks = []
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    for paragraph in paragraphs or [text.strip()]:
        if len(paragraph) <= max_chars:
            blocks.append(paragraph)
        else:
            sentences = re.split(r"(?<=[.!?…])\s+", paragraph)
            buffer = ""
            for s in sentences:
                if not buffer:
                    buffer = s
                elif len(buffer) + 1 + len(s) <= max_chars:
                    buffer = f"{buffer} {s}"
                else:
                    blocks.append(buffer)
                    buffer = s
            if buffer:
                blocks.append(buffer)
    return blocks or [text.strip()]

