# VERIFICA — H24 Fase 3, PASSO 6: spunto cognitivo per l'iniziativa autonoma

**Data:** 16-12-2026 · **Passo 6 di 6 — COMPLETATO**
**Test: 170/170** (37 passo 6 · 64 regressione passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **Nessun test manuale su Windows eseguito.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.
> Anche `isola/ANALISI_riutilizzo_cervello.txt` è stato aggiornato con le
> modifiche effettivamente realizzate.

---

## 1. File modificati e versioni

| file | versione | cosa |
|---|---|---|
| `isola_cognitive_engine.py` | `0.6.3 → 0.7.0` | **+** `_riga_attivita()` · **+** `contesto_iniziativa_autonoma()` |
| `isola_customtkinter.pyw` | `1.3.2 → 1.3.3` | **~** `CicloPonte._iniziativa()`: spunto cognitivo con fallback |
| `isola/ANALISI_riutilizzo_cervello.txt` | — | sezione «H24 Fase 3 — Passo 6» con le modifiche reali |
| `tools/test_p6.py` | **nuovo** | i 37 test del passo 6 |

**Non toccati:** `isola_pianificatore.py`, `isola_controllore.py`,
`isola_azioni.py`, `isola_conversazione.py`, `isola_memoria.py`,
`isola_posizioni.py`, UI PySide6/Qt, prompt esterni.

## 2. Funzioni aggiunte o modificate

| funzione | stato | cosa |
|---|---|---|
| `IsolaCognitiveEngine.contesto_iniziativa_autonoma(max_caratteri=560)` | **nuova** | raccoglie gli spunti, li seleziona, ritorna il blocco (o `""`) |
| `IsolaCognitiveEngine._riga_attivita(testo)` | **nuova** | obiettivo + esito di un resoconto, in una riga |
| `CicloPonte._iniziativa()` | **modificata** | recupera lo spunto e lo passa a `plan_action`; se vuoto, il messaggio di prima |

## 3. Flusso effettivo delle fonti verso il Pianificatore

```
CicloPonte._iniziativa()                       (thread isola-pianificatore)
  ├─ leggi_presenza(...).isola                  → posizione di Isola (invariata)
  ├─ Cognizione.contesto_iniziativa_autonoma()
  │     │  random.Random()  ← INDIPENDENTE, il RNG globale non tocca nulla
  │     ├─ TRACCIA   isola_intuizioni.jsonl (status != ARCHIVED)
  │     │            isola_stato_interiore.txt
  │     ├─ MEMORIA   self.memoria.messaggi(origine="azione")   ← isola.db, sola lettura
  │     │            self.memoria.messaggi(limite=2)            ← ricordi recenti
  │     ├─ VISIONE   get_memoryvision_context()                ← riusata, pura
  │     ├─ AZIONE    isola_actions.jsonl (ultimo)
  │     ├─ TEMA      isola_thoughts.jsonl (temi recenti)
  │     ├─ WEB       isola_web_searches.jsonl (ultimi snippet)
  │     │            isola_webui.ricordi_webui()  ← webui.db, mode=ro, import lazy
  │     ├─ CHAT      get_recent_discussion()                   ← riusata, pura
  │     └─ STABILI   _stato_corporeo()  → [Dove sono]
  │                  load_dna()         → [Chi sono]   (se disponibile)
  │     ↓  priorità 0/1/2 + rumore indipendente → fino a 3 fonti
  │     ↓  totale ≤ 560 caratteri
  └─ IsolaPlanner.plan_action(spunto, origine="iniziativa", posizione=pos)
        └─ prompt: "INIZIATIVA AUTONOMA DI ISOLA…" + ora + fascia
                   + posizione + "Spunto di Isola:\n{spunto}"   (limite 600)
             └─ GEMMA decide: un'attività, quale, oppure "azione": false
```

**Un solo motore decisionale**, lo stesso di sempre: orario, fascia, posizione
e spunti cognitivi entrano nello stesso `plan_action`.

## 4. Isolamento dal ciclo dei Pensieri — verificato

| vincolo | verifica |
|---|---|
| nessun `update_focus()` | `focus_path`, `focus_cycles`, `source_cooldown`, `_source_last_used`, `_keyword_cache`, `last_focus_label` **identici** prima e dopo |
| nessun `get_internal_memory_context()` | `latest_thought`, `latest_thought_emotion` **invariati** |
| nessuna scrittura negli archivi | **mtime + contenuto** identici su tutti gli `.jsonl` e sui `.txt`; nessun file `.tmp` |
| nessun consumo del RNG globale | `random.getstate()` **identico** dopo 3 recuperi consecutivi |

Nessuna di queste garanzie dipende dalla buona volontà del lettore: le letture
riusate sono state scelte perché **pure**, e dove non lo erano (temi, azioni,
ricerche) sono stati fatti adattamenti isolati che riusano gli **stessi** percorsi
di recupero con scelta deterministica.

## 5. Test eseguiti — 170/170 ✅

**`tools/test_p6.py` — 37 OK**
recupero dalle fonti (contesto non vuoto, ≤600 caratteri, ≥2 fonti, `[Dove
sono]`, DNA quando `load_dna` c'è e **assente quando non c'è — nessuna
invenzione**, 7 etichette diverse in 30 prove) · intuizioni/desideri aperti e
traccia da `isola_stato_interiore.txt` (l'ARCHIVIATA non compare) · `isola.db`
interpellato con `origine="azione"` e `recenti` · stato del ciclo pensieri
invariato · `random.getstate()` identico · nessuna scrittura · trasmissione al
Pianificatore (`origine="iniziativa"`, posizione `giardino d'inverno`, spunto
nel messaggio, nessun avvio quando il Pianificatore dice no, flag rilasciati) ·
`"azione": false` nel prompt · un solo `plan_action` · invarianze · `py_compile` 24 file

**`tools/test_h24.py` — 64 OK** (regressione passi 1, 2, 2b, 3, 4)
**`tools/test_p5.py` — 69 OK** (passo 5 + correzioni A e B)

**`tsc --noEmit` ✅ · `npm run build` ✅ (1.773 kB) · 27 sorgenti.**

## 6. Fonti non ancora integrate (o integrate solo in parte)

| fonte | stato | motivazione |
|---|---|---|
| **Chat — cartella `discussione/`** | **parziale** | `get_recent_discussion()` legge `uploads/discussione/*`: è la cartella della vecchia chat OWUI, che nel runtime Qt **potrebbe non esserci**. In quel caso la fonte restituisce `""` e non si inventa nulla. La chat recente è comunque coperta da `isola.db` («Ricordo recente»). |
| **`isola_conversazione_ctk.txt`** | **non usata come fonte** | è la stessa cronologia di `isola.db` (proiezione): leggerla **duplicherebbe** i ricordi già presi dalla memoria. Preferito non duplicare. |
| **`isola_desideri_sintesi.json`** | **non usata** | è lo stato della *sintesi* dei desideri nel Controllore (`carica_sintesi`), non una fonte primaria: usarla introdurrebbe una dipendenza dal Controllore dentro il Motore Cognitivo. |
| **`isola_pensiero.log`** | **non usata** | log diagnostico, non una fonte cognitiva. |
| **`webui.db`** | **integrata, con guard** | solo se il file esiste, `mode=ro`, import lazy. Nessuna scrittura, nessuna fusione con `isola.db`. |

## 7. Vincoli preservati

- ✅ ciclo dei pensieri e pannello **PENSIERI DI ISOLA** intatti
- ✅ regole **H24** (60 s, iniziativa, `emi_attivo`) invariate
- ✅ sospensione/riprresa delle attività e racconto d'assenza invariati
- ✅ motore azioni e resoconti invariati
- ✅ distinzione iniziative di Isola / richieste di Emi invariata
- ✅ memoria e database: **nessuno schema toccato**, nessuna duplicazione
- ✅ prompt esterni e UI PySide6/Qt non toccati
- ✅ iniziative ancora **silenziose in chat**, registrate nel TAB Azioni e in memoria come prima

## 8. Test manuali su Windows

**Nessuno eseguito in questa fase.** Da verificare in produzione:

1. che lo spunto arrivi effettivamente nel prompt di `plan_action` e che Gemma
   proponga attività coerenti con le fonti;
2. che un'iniziativa con contesto vuoto riprenda il messaggio di prima;
3. che il ciclo dei pensieri non mostri variazioni di focus o di cooldown;
4. che un'iniziativa con spunto cognitivo resti **silenziosa in chat** e
   compaia solo nel TAB Azioni e nei resoconti.

**Fermo qui.** Non inizio altri passi dell'autonomia H24.
