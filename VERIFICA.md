# VERIFICA — Inventario comandi e funzioni legacy (Fase 1)

**Data:** 16-12-2026 · **sola analisi statica · nessun file modificato, nessuna cancellazione.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Metodo e perimetro

- **Corpus esaminato:** `isola/*.py`, `isola/*.pyw`, `tools/*.py` (39.807 righe di codice sorgente).
- **Esclusi dal conteggio delle chiamate:** `public/files/*` (copie **statiche** scaricabili dalla preview: non sono codice eseguito) e `isola_pensiero.pyw` (archetipo, **nessun modulo lo importa**) — letti ma segnalati a parte.
- **Per ogni candidato:** import, chiamate dirette (`nome(`), riferimenti indiretti (`getattr`, `importlib`, `connect`, argomenti di default, callback), registrazioni/schemi degli strumenti per Gemma, uso in `tools/test_*`, uso CLI (`__main__`, `sys.argv`), dipendenze.
- **Nessuna modifica al codice.** Non toccati `isola_pensiero.pyw`, `systemprompt_Isola.txt`, `tools/test_pannelli.py`, `isola_ui.py` e gli strumenti registrati.

---

## 1. Confronti richiesti

### 1.1 `isola_finestra_qt.py` vs `isola_finestra_qt_modificato.py`

| | `isola_finestra_qt.py` | `isola_finestra_qt_modificato.py` |
|---|---|---|
| import nel progetto | **0** (nessun file lo importa) | shell `isola_customtkinter.pyw:1907` → `avvia_applicazione()` |
| `def` | 33 | 74 |
| ingresso | `main()` + `if __name__ == "__main__"` → **eseguibile a mano** | solo come finestra lanciata dalla shell |
| funzioni duplicate | `componi_stato` (:95), `scrivi_posizione` (:126) — **presenti anche** in `_modificato` (:525, :556) | versioni correnti |
| docstring ANALISI | «v0.2.2, superata dalla `_modificato`» | «percorso principale, PySide6» |

**Nota sul falso positivo:** `_passo_animazione` sembra senza chiamate, ma è collegato con
`self._anim_timer.timeout.connect(self._passo_animazione)` → **callback Qt, indiretta**.

### 1.2 I tre `owui_tool_*.py` vs `isola_strumento_*.py`

| vecchio (OWUI) | nuovo (nostro) | import dei vecchi |
|---|---|---|
| `owui_tool_memoria_cognitiva.py` (660 righe) | `isola_strumento_memoria_cognitiva.py` (784) | **0** |
| `owui_tool_memoria_visiva.py` (210) | `isola_strumento_memoria_visiva.py` (396) | **0** |
| `owui_tool_visione_web.py` (1325) | `isola_strumento_visione_web.py` (1333) | **0** |

- La shell registra **solo** i moduli `isola_strumento_*` (`test_pannelli:1675` verifica che lo shell abbia **zero** import `owui_*`).
- I vecchi sono **copie di migrazione**: i commenti dei nuovi dicono «FASE 4-C: migrato da owui_tool_…».
- **Attenzione:** `tools/test_pannelli.py:1650-1663` importa 5 nomi e si aspetta `ModuleNotFoundError`. I 3 `owui_tool_*` esistono in `isola/` **e** in `public/files/` (più `owui_filter_systemprompt_txt.py` e `isola_owui_function.py`, presenti **solo** in `public/files/`) → da lì nascono **5 dei 13 FAIL preesistenti** di `test_pannelli`. Eliminare i file da `isola/` **da solo non basta**: va verificato anche il path di import del test e le copie in `public/files/` (area di download della preview) → **DA APPROFONDIRE**.

### 1.3 `ispeziona_webui.py` e `impulsi_isola.py`

| file | import | uso | note |
|---|---|---|---|
| `ispeziona_webui.py` (36 righe) | **0** | **CLI**: `sys.argv[1]` come percorso, modulo-level (nessun `__main__`) | nessuna funzione; legge `webui.db` in sola lettura; nessuna dipendenza interna |
| `impulsi_isola.py` (335) | `tools/test_pannelli.py` **4 volte** (`Impulsi`, `frase_desiderio`, `LIMITE_FRASE`, `frasi`, `ESPRESSIONI_DESIDERIO`, `_contieni`) | **CLI**: `python impulsi_isola.py --una-volta` | shell `:1743-1744`: «resta INTATTO ed e' usabile solo in manuale»; **non** registrato tra gli strumenti di Gemma (pubblicazione automatica rimossa in FASE 4c) |

---

## 2. Inventario dei candidati

| percorso | funzione/comando | riferimenti trovati | categoria | motivazione | rischio di rimozione |
|---|---|---|---|---|---|
| `isola/isola_finestra_qt.py` | **modulo intero** | 0 import; duplica `componi_stato`/`scrivi_posizione`; `main()` standalone | **LEGACY** | finestra precedente, superata da `_modificato` (shell:1907) | **medio**: è l'unico altro ingresso CLI della finestra; `componi_stato` è già replicato e verificato in `_modificato` |
| `isola/owui_tool_memoria_cognitiva.py` | modulo | 0 import; sostituito da `isola_strumento_memoria_cognitiva` | **LEGACY** | migrazione FASE 4-C completata | **basso**, ma vedi §1.2: 5 FAIL di `test_pannelli` e copie in `public/files/` |
| `isola/owui_tool_memoria_visiva.py` | modulo | idem | **LEGACY** | idem | idem |
| `isola/owui_tool_visione_web.py` | modulo | idem | **LEGACY** | idem | idem |
| `isola/ispeziona_webui.py` | modulo/CLI | 0 import; uso manuale | **DA PRESERVARE** | unico strumento di lettura di `webui.db` per ispezione | **alto**: si perderebbe la diagnostica manuale |
| `isola/impulsi_isola.py` | modulo/CLI | 4 import in `test_pannelli`; CLI `--una-volta`; citato nella shell | **DA PRESERVARE** (runtime: non nel flusso) | test + uso manuale | **alto**: rompe 6+ asserzioni di `test_pannelli` |
| `isola/isola_webui.py:202` | `statistiche_webui()` | **1 chiamata**: `tools/test_pannelli.py:955` | **DA PRESERVARE** | usata solo dai test | **alto** per i test, **basso** per il runtime |
| `isola/isola_memoria.py:770` | `verifica_webui_db_non_toccato()` | **0 chiamate** in tutto il repo | **NON REFERENZIATO** (DA PRESERVARE come diagnostica) | è la prova che `webui.db` non viene mai toccato; nessuno la esegue | **basso** (nessuna chiamata), ma si perde la garanzia dimostrabile |
| `isola/isola_azioni.py:807` | `resume_generated(note)` | 2 chiamate, **solo** in `isola_pensiero.pyw` (archetipo non caricato) | **LEGACY** | percorso pre-migrazione dell'episodio GENERATA con imprevisto (ANALISI §6.1) | **medio-alto**: è la sola via di ripresa di un episodio con imprevisto; se il ciclo viene completato serve di nuovo |
| `isola/isola_azioni.py:1082` | `run_until_blocked(max_steps)` | **0 chiamate** | **NON REFERENZIATO** | comodità sostituita da `advance()` | **basso** |
| `isola/isola_ui.py:175,214` | `diagnostica_emoji()`, `_mostra_prova_emoji()` | chiamate da `isola_ui` stesso (`finestra.after(900, …)`) e da `test_pannelli:3850,3857` | **DA PRESERVARE** | prova manuale con `ISOLA_PROVA_EMOJI=1` + test | **alto** (test) |
| `isola/isola_emoji_prototipo.py:…` | `disegna_fumetto()` | import in `isola_ui:224` (gated dall'env) + `test_pannelli:3906,3908` | **DA PRESERVARE** | prototipo PNG usato dalla prova emoji | **alto** (test + prova) |
| `isola/isola_ui.py` (finestra CTk interni) | `_chiudi`, `_programma_ridimensiona`, `_ridimensiona_fumetti`, `_giu` | 0 chiamate | **LEGACY** (funzioni) / **DA PRESERVARE** (modulo) | finestra CTk **retirata**; il modulo resta perché la shell ne importa `TICK_MS` (`:168`) e `test_pannelli` ne verifica 173 asserzioni | **alto** sul modulo; **basso** sulle 4 funzioni |
| `isola/isola_posizioni.py:76` | `Presenza.stessa_stanza()` | **0 chiamate** | **NON REFERENZIATO** | predicato mai usato (il gate usa `consentita`) | **basso** |
| `isola/isola_chat_ponte.py` | `diagnostics()` | 1 chiamata, **solo** in `isola_pensiero.pyw` | **LEGACY / DA APPROFONDIRE** | diagnostica del ponte usata solo dall'archetipo | **basso-medio** |

### 2.1 Funzioni interne «senza chiamate» — falsi positivi corretti

Lo scan (`def X(` presenti una sola volta) ha prodotto questi **falsi positivi**, tutti da tenere:

| funzione | perché è in realtà usata |
|---|---|
| `isola_finestra_qt._passo_animazione` | `timeout.connect(...)` (callback Qt) |
| `isola_finestra_qt_modificato._segmenti_locali` | **fallback**: `SEGMENTI = getattr(_ui, "_segmenti", _segmenti_locali)` + `test_pannelli:4629,4977,4985` |
| `isola_finestra_qt_modificato.addItem / itemAt / expandingDirections / hasHeightForWidth / heightForWidth` | **override di `QLayout`/`QWidget`**, chiamati da Qt |
| `isola_azioni.episode`, `isola_azioni.sim_seconds` | **`@property`**, accedute senza parentesi |
| `impulsi_isola._pubblica_secco` | passato come argomento di default: `pubblica=_pubblica_secco` |

---

## 3. Cosa resta ATTIVO (inventario sintetico)

- **Finestra:** `isola_finestra_qt_modificato.py` (shell `:1907`).
- **Strumenti registrati a Gemma:** i tre `isola_strumento_*` + `isola_webui` (`ricordi_webui`) + `impulsi`/`memoria_cognitiva`/`pensiero`/`posizioni` come da `_elenco` della shell (nessuna modifica in questa fase).
- **Flusso corrente:** `isola_customtkinter.pyw`, `isola_controllore.py`, `isola_pianificatore.py`, `isola_azioni.py`, `isola_conversazione.py`, `isola_memoria.py`, `isola_cognizione.py`, `isola_cognitive_engine.py`, `isola_llm.py`, `isola_posizioni.py`, `isola_chat_ponte.py`, `isola_finestra_qt_modificato.py`, `isola_strumento_*`.
- **Solo test/manuali:** `isola_ui.py`, `isola_emoji_prototipo.py`, `impulsi_isola.py`, `ispeziona_webui.py`, `isola_webui.statistiche_webui`, `owui_tool_*` (solo come copie).

---

## 4. Limiti dell'analisi

1. **Statica**: l'assenza di chiamate dirette **non** certifica l'inutilità (`getattr`, `importlib`, callback, plugin, uso esterno al repo non esclusi). Ogni voce è stata verificata su tutti i riferimenti indiretti individuabili, ma resta un giudizio di probabilità, non una prova.
2. **`public/files/*`** sono copie scaricabili: un eventuale rimozione da `isola/` **non** tocca quelle, e il test che le conta vive in `tools/test_pannelli.py` (**non toccato**, come da vincolo).
3. **`isola_pensiero.pyw`** non è caricato da nessuno, ma è la fonte dell'estrazione del motore: i suoi riferimenti (`resume_generated`, `diagnostics`) segnalano dipendenze di un percorso attualmente spento, non codice morto con certezza.
4. **Nessun file è stato modificato o cancellato in questa fase.**

---

## 5. CANDIDATI per una successiva rimozione controllata

(Ordinati per rischio crescente; nessuno è stato rimosso.)

1. `isola/owui_tool_memoria_cognitiva.py` · `owui_tool_memoria_visiva.py` · `owui_tool_visione_web.py` — **LEGACY**, 0 import, migrati. *Prerequisito:* verificare il path di `test_pannelli` e le copie in `public/files/` (5 FAIL preesistenti).
2. `isola/isola_azioni.py → run_until_blocked()` — **NON REFERENZIATO**, 0 chiamate. *Prerequisito:* nessuno (basso rischio).
3. `isola/isola_posizioni.py → Presenza.stessa_stanza()` — **NON REFERENZIATO**. *Prerequisito:* nessuno.
4. `isola/impulsi_isola.py → _carica_stato()` — **NON REFERENZIATO** (interno al modulo da preservare).
5. `isola/isola_chat_ponte.py → diagnostics()` — **LEGACY** (solo archetipo). *Prerequisito:* decidere il destino di `isola_pensiero.pyw`.
6. `isola/isola_memoria.py → verifica_webui_db_non_toccato()` — **NON REFERENZIATO** ma è la garanzia dimostrabile su `webui.db`: *valutare* di spostarla in `ispeziona_webui.py` **prima** di rimuoverla.
7. `isola/isola_finestra_qt.py` — **LEGACY** (modulo intero). *Prerequisito:* conferma che nessuno usi `python isola_finestra_qt.py` e che `componi_stato`/`scrivi_posizione` siano coperte dai test in `_modificato`.
8. `isola/isola_azioni.py → resume_generated()` — **LEGACY** con **rischio medio-alto**: unica via di ripresa di un episodio con imprevisto (ANALISI §6.1, ancora aperto). *Non valutare finché §6.1 non è chiuso.*
9. `isola/isola_ui.py` → `_chiudi`, `_programma_ridimensiona`, `_ridimensiona_fumetti`, `_giu` — **LEGACY** (finestra retirata), ma **il modulo `isola_ui.py` non è rimovibile** (vincolo + `TICK_MS` + 173 asserzioni di `test_pannelli`).

**Fuori dalla lista (non rimuovere):** `ispeziona_webui.py`, `impulsi_isola.py`, `statistiche_webui()`, `diagnostica_emoji()`, `_mostra_prova_emoji()`, `disegna_fumetto()`, `isola_emoji_prototipo.py`, `isola_ui.py`, tutti gli override Qt, `_segmenti_locali`, `_passo_animazione`, gli strumenti registrati.

---

## 6. Stato

**Inventario completato su richiesta, senza modifiche.** Classificati: 2 moduli **LEGACY** finestrina Qt + 3 moduli **LEGACY** OWUI, 1 funzione **LEGACY** chiamata solo dall'archetipo (`resume_generated`), 1 **LEGACY** interna a `isola_ui`, 4 **NON REFERENZIATE**, 6+ voci **DA PRESERVARE** (test, CLI, diagnostica, prova emoji), 2 **DA APPROFONDIRE** (path di import dei test OWUI; `diagnostics`).
**Nessun file modificato, nessuna cancellazione, nessun runtime con LM Studio eseguito.**
