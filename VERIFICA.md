# VERIFICA — Lotto 4: rimozione della vecchia finestra Qt

**Data:** 16-12-2026 · **1 file eliminato (`isola/isola_finestra_qt.py`) · nessun altro file modificato · 578 verifiche, 0 FAIL · `test_pannelli` invariato (833 OK / 13 FAIL).**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. File eliminato e motivazione

| file | righe | versione | ruolo |
|---|---|---|---|
| `isola/isola_finestra_qt.py` | 893 | `0.2.2` | vecchio ingresso **autonomo** della finestra Qt (`main()` + `if __name__ == "__main__"`, `carica_shell`, `spegni_rieppilogo`) |

**Motivazione (dall'analisi, confermata prima della rimozione):**

- **0 import** in tutto il repository: nessun modulo, nessun test, nessuna shell lo richiamava;
- la shell avvia **già** la finestra attuale: `isola_customtkinter.pyw:1907` → `from isola_finestra_qt_modificato import avvia_applicazione` e `:1919` → `return avvia_applicazione(pezzi)`;
- duplicava `componi_stato()` (:95) e `scrivi_posizione()` (:126), **già presenti e verificati** in `isola_finestra_qt_modificato.py` (:525, :556);
- il solo «riferimento residuo» in codice era il suo stesso docstring;
- `tools/test_pannelli.py:4225` si aspetta che `public/files/isola_finestra_qt.py` **non esista** («rimosso (sostituito)»): coerente con l'intenzione del progetto.

**Nessun launcher, nessun modulo di compatibilità creato.**

---

## 2. Riferimenti residui (dopo l'eliminazione)

| dove | esito |
|---|---|
| codice (`isola/*.py`, `*.pyw`, `tools/*.py`, `src/`) | **0** — l'unica occorrenza è in `tools/test_pannelli.py:4225-4226`, che verifica il percorso **`public/files/isola_finestra_qt.py`** (già assente) e **non** il file di `isola/`: nessuna modifica al test |
| `docs/VERIFICA_archivio.md` | 15 occorrenze — **storiche** (report datati 11-12-2026, tabelle di versione, elenchi dei lotto precedenti): **conservate**, come da vincolo |
| `isola/ANALISI_riutilizzo_cervello.txt:145` | voce di checklist datata `[x] Finestra Qt (isola_finestra_qt.py)…` — **storica, conservata** |
| `public/files/ANALISI_riutilizzo_cervello.txt` | copia scaricabile: **non toccata** (vincolo) |
| `docs/VERIFICA.md` | riscritto con questo report |

**Verifica esplicita sul «presentato come ingresso attuale»:** ricerca di
`python isola_finestra_qt.py` e di formulazioni tipo «ingresso … isola_finestra_qt»
in `docs/VERIFICA.md`, `isola/*.py|pyw`, `tools/*.py` → **nessun risultato**.
Gli unici due riferimenti con istruzioni di lancio sono nell'**archivio storico**
(`docs/VERIFICA_archivio.md:2724, 2791`, report datati) → documentazione utile,
non toccata. **Nessuna documentazione attiva presentava il file come ingresso
corrente: non è stato quindi necessario correggere nulla.**

---

## 3. Verifiche obbligatorie

| verifica | esito |
|---|---|
| Ricerca riferimenti residui a `isola_finestra_qt.py` | **0 nel codice** (solo il test su `public/files/` e la documentazione storica) |
| La shell continua a importare `isola_finestra_qt_modificato.avvia_applicazione` | **SÌ** — `:1907` import + `:1919` `return avvia_applicazione(pezzi)` |
| Compilazione sintattica | `python3 -m py_compile isola/*.py isola/*.pyw` → **OK, 20 file** (prima 21) |
| **Test pertinenti alla UI** | `tools/test_pannelli.py` → **833 OK, 13 FAIL** (i 13 preesistenti, **identici**) |
| **Regressione completa** | vedi §4 |

---

## 4. Test eseguiti e risultati

| suite | esito |
|---|---|
| `test_pannelli.py` (statica + finestra Qt, da radice) | **833 OK, 13 FAIL — identici al repository di partenza** |
| `test_condivisa.py` | **111 OK, 0 FAIL** |
| `test_afk.py` | **62 OK, 0 FAIL** |
| `test_problemi.py` | **35 OK, 0 FAIL** |
| `test_ricordi.py` | **79 OK, 0 FAIL** |
| `test_memvisiva.py` | **44 OK, 0 FAIL** |
| `test_h24.py` | **64 OK, 0 FAIL** |
| `test_p5.py` | **69 OK, 0 FAIL** |
| `test_p6.py` | **47 OK, 0 FAIL** |
| `test_separazione.py` | **30 OK, 0 FAIL** |
| `test_diag.py` | **37 OK, 0 FAIL** |
| **totale suite** | **578 OK, 0 FAIL** |

**Nessun file sorgente modificato oltre all'eliminazione richiesta:** verificato
che `isola_finestra_qt_modificato.py`, `isola_customtkinter.pyw`, `isola_ui.py`,
i moduli del motore (`isola_azioni.py`, `isola_pianificatore.py`,
`isola_controllore.py`), della memoria (`isola_memoria.py`,
`isola_conversazione.py`) e degli strumenti sono **tutti presenti e non toccati**
(`isola/` ora contiene **20 file Python**, prima 21).

---

## 5. Effetto sulla preview (come nel Lotto 3)

`src/data/isola.ts:5` usa `import.meta.glob("../../isola/*.{py,pyw,txt}")`:
l'indice della scheda **sorgenti** legge `isola/` a ogni build → il file **sparisce
dall'indice** insieme ai contenuti incorporati. Nessun errore di build o runtime.
`public/preview.html` (artefatto di una build precedente) non è stato rigenerato.

---

## 6. Limiti

1. **Nessuna prova con LM Studio o finestra reale** in questo lotto (non
   necessaria: la rimozione riguarda un file non importato e non avviato).
2. Gli usi esterni al backup (script non presenti nel repo) non sono escludibili.
3. `public/files/` e `tools/test_pannelli.py` **non toccati**, come da vincolo:
   i 13 FAIL preesistenti restano identici e non dipendono da questo file.
4. Restano in lista i candidati **non toccati** in questo lotto: `stessa_stanza()`,
   `diagnostics()`, `verifica_webui_db_non_toccato()`, `_carica_stato()`,
   `resume_generated()` (vincolo §6.1), le funzioni della finestra CTk di
   `isola_ui`, e le copie OWUI in `public/files/`.

---

## 7. Stato

**Lotto 4 completato: eliminato esclusivamente `isola/isola_finestra_qt.py`
(893 righe, v0.2.2, vecchio ingresso autonomo). Zero riferimenti residui nel
codice, shell invariata (`isola_finestra_qt_modificato.avvia_applicazione`),
`py_compile` OK sui 20 file rimanenti, 578/578 verifiche verdi, i 13 errori di
`test_pannelli` invariati. Nessun altro file modificato.**
