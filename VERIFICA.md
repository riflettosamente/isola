# VERIFICA — Chat Qt: niente separazione artificiale fra blocchi

**Data:** 16-12-2026 · **1 file sorgente (`isola_finestra_qt_modificato.py 0.9.0 → 0.9.1`) · suite nuova `test_fumetti` 24/24 · totale 602 verifiche, 0 FAIL · 13 errori preesistenti invariati.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 1. Percorso effettivo (verificato prima di intervenire)

```
testo di Gemma
  └─ _blocchi_markup(testo)                     [finestra Qt, riga 254]
       └─ PREPARA_BLOCCHI → isola_ui._prepara_blocchi
            └─ split_blocchi → spezza_in_blocchi(testo, 300)   [motore cognitivo]
                 • re.split(r"\n\s*\n") + .strip()  → I PARAGRAFI VENGONO STRIPPATI
                 • frasi >300 caratteri: rifuse con uno SPAZIO (i \n singoli diventano spazio)
       └─ SEGMENTI(blocco)                      [markup *grassetto* / *corsivo*]
  └─ _scrivi_fumetto()                          [scrittura progressiva]
       • PRIMA: "if pos == 0 and indice > 0: +='\n\n'"   ← separazione artificiale
  └─ _aggiungi_fumetto()                        [percorso non animato]
       • PRIMA: "if idx > 0: += '\n\n'" e testo_pieno = "\n\n".join(...)
```

**Causa**: gli a capo originali venivano **persi a monte** (strippati dallo splitter
del motore) e **ricomposti a valle** con `\n\n` fra *ogni* blocco consecutivo —
anche fra i pezzi di un unico paragrafo spezzato a 300 caratteri, dove nel testo
di Gemma non c'era alcun ritorno a capo.

---

## 2. Modifiche (solo `isola_finestra_qt_modificato.py`, `0.9.1`)

| funzione | riga | modifica |
|---|---|---|
| **`_blocchi_markup()`** | 254 | non passa più da `PREPARA_BLOCCHI`: paragrafi splittati **con il separatore attaccato in coda** al blocco, e le frasi >300 caratteri tagliate **sull'originale** (l'unione dei pezzi = testo di partenza, carattere per carattere). `import re` locale (il modulo viene estratto a parte dai test statici) |
| **`_scrivi_fumetto()`** | 1354 | **rimosso** l'inserimento `if pos == 0 and indice > 0: += "\n\n"` |
| **`_aggiungi_fumetto()`** | 1215 | rimosso l'inserimento `if idx > 0: += "\n\n"` (percorso non animato) e `testo_pieno` ora è la concatenazione diretta dei blocchi (prima `"\n\n".join(...)`) |
| versione | 3 | `0.9.0` → **`0.9.1`** |

**Non modificato:** `_rivela_blocco()` / `_prossimo_pensiero()` e tutto il pannello
**Pensieri di Isola**; costanti di animazione (`ANIM_PASSO=4`, `ANIM_VEL_MS=16`,
`ANIM_PAUSA_MS=320`); `_fetta_segmenti()`, `_html_da_segmenti()`,
`_aggiorna_testo_fumetto()`, `_dimensiona_fumetto()`, `_scorri_in_fondo()`;
markup e rendering; prompt, motore cognitivo, conversazione, memoria; `isola_ui.py`
e il motore (`spezza_in_blocchi` intatto).

---

## 3. Verifiche richieste — eseguite (`tools/test_fumetti.py`, 24 OK / 0 FAIL)

| # | verifica | esito |
|---|---|---|
| **1** | risposta **senza a capo** → deve apparire continua | **OK** — testo invariato, nessun `\n` aggiunto |
| **2** | risposta con **un singolo `\n`** → l'a capo singolo è conservato | **OK** — `Prima riga\nseconda riga.` |
| **3** | risposta con **`\n\n`** → il paragrafo resta separato | **OK** — un solo `\n\n`, testo identico (anche `\n\n\n` non normalizzato) |
| **4** | risposta **lunga >300 caratteri** → nessuno spazio vuoto aggiunto | **OK** — 1.079 car., 4 blocchi, concatenazione **= originale**, nessun `\n\n` inserito |
| **5** | **animazione progressiva** continua a funzionare | **OK** — primo frame 4 car., 273 passi a continuazione singola, testo finale **esattamente** l'originale, nessun `\n\n` durante la scrittura |

Più: markup grassetto/corsivo/intrecciato reso correttamente con i `\n\n`
originali (`<br><br>`), nessun delimitatore markdown visibile, percorso non
animato invariato, costanti di animazione invariate, pannello Pensieri intatto,
`py_compile` OK.

---

## 4. Regressione

| suite | esito |
|---|---|
| `test_fumetti.py` (nuova) | **24 OK, 0 FAIL** |
| `test_pannelli.py` (statica + simulazione animazione della finestra) | **833 OK, 13 FAIL — gli stessi 13 del repository di partenza, contenuto identico** |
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
| **totale suite** | **602 OK, 0 FAIL** |

`test_pannelli` copre anche la simulazione dell'animazione della finestra e il
markup: **nessuna di quelle asserzioni è stata toccata e tutte restano verdi**.

---

## 5. Limiti

1. **Nessun test runtime con LM Studio** in questa fase: le verifiche sono su
   testi sintetici (paragrafi, frasi lunghe, markup), non su risposte reali di
   Gemma. **Non dichiaro verificato** il comportamento a finestra accesa.
2. La segmentazione a 300 caratteri è stata **conservata** (tagli sull'originale):
   l'animazione mantiene la stessa granularità e le stesse pause; cambia solo che
   i pezzi non vengono più riscritti.
3. `spezza_in_blocchi` (motore cognitivo) resta quello di prima: la correzione
   vive **a valle**, nel file della finestra, come richiesto.
4. Le ripetizioni multipli di `\n` (`\n\n\n`) vengono conservate come sono, non
   normalizzate: è una scelta (nessuna riscrittura del testo di Gemma).

---

## 6. Stato

**Intervento completato: `isola_finestra_qt_modificato.py 0.9.1` — i blocchi
contengono ora i separatori originali e `_scrivi_fumetto`/`_aggiungi_fumetto` non
inseriscono più `\n\n` artificiali. `test_fumetti` 24/24, regressione 602/602,
i 13 errori preesistenti di `test_pannelli` invariati, pannello Pensieri e
animazione costanti intatti.**

**Non eseguito e quindi non dichiarato verificato:** qualsiasi prova a finestra
accesa o con LM Studio.
