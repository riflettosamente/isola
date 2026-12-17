# VERIFICA — Attività condivise: falsi positivi di `dichiara_conclusione()`

**Data:** 16-12-2026 · **1 solo file sorgente modificato (`isola_controllore.py 0.8.3`) · `test_condivisa` 110/110 verdi · 436 verifiche nelle suite eseguite, 0 FAIL (più i 13 FAIL preesistenti di `test_pannelli`).**

> **Archivio.** In `docs/VERIFICA_archivio.md`: proposta iniziale, prima
> implementazione (con la chiusura per nuova azione, revocata), implementazione a
> tre casi e report sulla prosecuzione/conclusione. Il resto è invariato.

---

## 1. File modificati e versioni

| file | da | a | cosa |
|---|---|---|---|
| `isola_controllore.py` | `0.8.2` | **`0.8.3`** | `FRASI_CONCLUSIONE` è diventata una tupla `(pattern, tipo)` con **tre guardie** per i falsi positivi; + `_OGGETTI_ESTRANEI`, `_SOGGETTI_OK`, `_PAROLE_PICCOLE`, `_ARTICOLI`, `_soggetto_dopo()`; `dichiara_conclusione()` dispatcha sul tipo. **Nessuna altra funzione toccata.** |
| `tools/test_condivisa.py` | 91 verifiche | **110 verifiche** | nuova sezione **E** (frasi ambigue) · asserzione versione `0.8.3` |
| `tools/test_h24.py`, `tools/test_p5.py` | asserzioni `0.8.2` | **`0.8.3`** | allineamento versioni |

**Non toccato:** `isola_pianificatore.py`, `isola_azioni.py`, `isola_customtkinter.pyw`, `isola_conversazione.py`, `isola_memoria.py`, `isola_cognitive_engine.py`, `isola_cognizione.py`, `impulsi_isola.py`, tutta la UI, `archivi/`, `src/`. **Nessun altro modulo o funzionalità modificato.**

---

## 2. Espressioni verificate, una per una

Tutte e 18 le voci di `FRASI_CONCLUSIONE` sono state riesaminate contro frasi
reali. Esito: **4 famiglie ambigue corrette (5 pattern su 18), 13 pattern invarie perché già sicure.**

| espressione | rischio trovato | esito |
|---|---|---|
| `r"ci siamo"` | **falso positivo confermato**: «ci siamo capiti», «ci siamo intesi», «ci siamo dentro» chiudevano l'attività | **CORRETTA** — ora vale **solo come frase intera** (`tipo: "intera"`): «Ci siamo.» chiude, «ci siamo capiti» no |
| `r"abbiamo chiuso"` | **falso positivo**: «abbiamo chiuso la finestra / la porta / il gas» | **CORRETTA** — `tipo: "con_oggetto"`: con un oggetto estraneo non chiude |
| `r"abbiamo finit[oa]"`, `r"l'abbiamo finit[oa]"` | **falso positivo**: «abbiamo finito il gelato», «abbiamo finito la cena» | **CORRETTA** — stessa guardia `con_oggetto` |
| `r"\be finita\b"` | **falso positivo**: «la batteria è finita», «la pellicola è finita», «è finita la batteria» | **CORRETTA** — `tipo: "con_soggetto"`: serve un soggetto d'attività (prima o, inverso, dopo) |
| `basta cosi` · `chiusa cosi` | nessuno: sono dichiarative e non hanno oggetto/soggetto ambigui | invariata |
| `possiamo chiuderla` · `puoi chiuderla` · `chiudila` | nessuno: direttive esplicite di chiusura | invariate |
| `lascia perdere` · `puoi lasciar perdere` | nessuno: abbandono esplicito | invariate |
| `giochiamo dopo` · `ci torniamo dopo` | nessuno: rinvio dichiarato | invariate |
| `fine dell'attivita` · `attivita conclusa` | nessuno: nomina l'attività | invariate |
| `non serve piu` · `non serve continuare` | nessuno: la negazione interna È il senso della frase | invariate |

### Le tre guardie (nessuna regola in più, nessuna più severa altrove)

```python
FRASI_CONCLUSIONE = ((pattern, tipo), …)   # tipo: semplice | intera | con_oggetto | con_soggetto
```

- **`intera`** — la frase deve essere l'espressione e nient'altro.
- **`con_oggetto`** — se nelle 3 parole dopo il match c'è un oggetto in
  `_OGGETTI_ESTRANEI` (finestra, porta, gas, luce, frigo, gelato, cena, pranzo,
  caffè, birra, acqua, doccia, piatti, macchina, …), la frase **non** vale.
- **`con_soggetto`** — il soggetto prima del verbo deve essere in `_SOGGETTI_OK`
  (partita, attività, storia, episodio, capitolo, lettura, giornata, serata,
  sessione, puntata, scena, canzone, discussione, conversazione, chat, pagina, …)
  o essere una parola piccola (`ci`, `siamo`, `tutto`, `qui`, `ormai`, …), oppure
  il soggetto deve stare **dopo** («è finita la serata») ed essere d'attività.
  Nessun soggetto → frase nuda («È finita.») → chiude.

**In caso di dubbio l'attività resta aperta**: ogni guardia che non passa
scarta la frase e passa alla successiva; se nessuna vale, `False`.

### Esempi

| non chiude (nuovo) | chiude (invariato) |
|---|---|
| «ci siamo capiti» · «ci siamo intesi» · «ci siamo organizzati per domani» · «ci siamo dentro» | «Ci siamo.» |
| «abbiamo chiuso la finestra» · «abbiamo chiuso la porta» · «abbiamo chiuso il gas» | «Abbiamo chiuso il libro.» · «abbiamo chiuso tutto» |
| «abbiamo finito il gelato» · «abbiamo finito la cena» | «Abbiamo finito, possiamo chiuderla» · «L'abbiamo finita.» |
| «la batteria è finita» · «la pellicola è finita» · «è finita la batteria» | «la partita è finita» · «è finita la lettura» · «Tutto qui, è finita la serata.» · «È finita.» |

Restano **False** (invariati): «Non abbiamo finito» · «Hai finito?» · «Non credo
che abbiamo finito» · «Possiamo continuare?» · «non è ancora finita» · «Abbiamo
finito? no, aspetta» · «Ci siamo quasi» · «Abbiamo finito, poi continuiamo».

---

## 3. Test effettivamente eseguiti e risultati

Eseguiti con `python3`, **stub, nessun LM Studio, nessuna finestra reale**:

| suite | esito |
|---|---|
| `tools/test_condivisa.py` | **110 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** (in questa esecuzione) |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| **totale suite** | **436 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — gli stessi 13 del repository di partenza** |
| `python3 -m py_compile` sui file toccati | **OK** |

**Test nuovi (sezione E di `test_condivisa.py`), tutti eseguiti e verdi:**

- **E1 — frasi ambigue che NON devono chiudere (13):** «ci siamo capiti» · «ci
  siamo intesi» · «ci siamo organizzati per domani» · «ci siamo dentro» ·
  «abbiamo chiuso la finestra» · «abbiamo chiuso la porta» · «abbiamo chiuso il
  gas» · «abbiamo finito il gelato» · «abbiamo finito la cena» · «la batteria è
  finita» · «la pellicola è finita» · «la benzina è finita» · «è finita la
  batteria» → **tutte `False`**.
- **E2 — le stesse famiglie ma conclusioni vere (6):** «Ci siamo.» · «Abbiamo
  chiuso il libro.» · «la partita è finita» · «è finita la lettura» · «Tutto qui,
  è finita la serata.» · «abbiamo chiuso tutto» → **tutte `True`**.

**Tutti i test già superati sono conservati e rieseguiti verdi:** i 7 scenari
(1 lettura/assenza/prosecuzione · 2 iniziativa estranea + cambio di attività ·
3 nessuna mossa di Emi · 4 nessuna sostituzione · 5 conclusione esplicita → H24
libera · 6 conversazione normale invariata · 7 richiesta individuale non
condivisa), le sezioni **P** (prosecuzione senza «insieme», rete di sicurezza,
ampliamento), **C** (cambio effettivo senza chiusura + H24 ancora bloccata),
**D** (10 negazioni/domande + 8 conclusioni vere) e tutte le invarianze
(versioni, `py_compile`, archivi `.jsonl` intatti, nessun file nuovo, nessuna
tabella/worker, chiusura solo per rimozione della chiave).

**Nota di onestà su `test_p6` 9b** («desiderio aperto riconosciuto come tale»):
asserzione **aleatoria** (scelta fonti con `random.Random()` indipendente),
fallita **anche sul repository di partenza**. In questa esecuzione è passata;
**non la dichiaro stabile**.

---

## 4. Limiti ancora presenti

1. **«abbiamo finito di cenare»** (complemento con `di` + verbo) **non è coperto**:
   distinguerlo da «abbiamo finito di leggere» richiede semantica. Resta un
   possibile falso positivo, dichiarato.
2. **`_OGGETTI_ESTRANEI` è una lista aperta**, non chiusa: un oggetto non elencato
   («abbiamo chiuso il discorso») passa e chiude. Aggiungerne di nuovi è una
   pulizia da fare sui testi reali di Emi.
3. **`_SOGGETTI_OK` è una lista aperta**: un soggetto d'attività nuovo («la fase
   è finita») **non** chiude → falso negativo **voluto** (conservativo: resta
   aperta).
4. **La chiusura resta testuale** e, se Emi non la dichiara mai, **H24 resta
   bloccata** (scelta della proposta, G5).
5. **Tutto eseguito è con stub**: nessuna prova con LM Studio reale, nessuna
   finestra. Restano aperte tutte le prove di `ANALISI` sez. 4 e i 7 scenari dal
   vivo.
6. **`ANALISI_riutilizzo_cervello.txt` non aggiornato** (tabella versioni arretrata).

---

## 5. Vincoli rispettati

- ✅ corretti **solo i falsi positivi effettivi**: nessuna espressione è stata
  rimossa, nessuna regola aggiunta altrove, il comportamento sulle frasi di
  chiusura reali è invariato (tutti i test precedenti verdi)
- ✅ **conservativo**: ogni guardia non superata → l'attività **resta aperta**
- ✅ nessun altro modulo o funzionalità modificato (solo `isola_controllore.py` +
  3 file di test)
- ✅ nessun file nuovo, nessuna tabella, nessun worker, nessun archivio toccato
- ✅ UI, memoria, Pensieri, Desideri, Intuizioni **intatti**

---

## 6. Stato

**Correzione completata: `isola_controllore.py 0.8.3`, `FRASI_CONCLUSIONE` tipizzata
con 3 guardie, 13 falsi positivi coperti + 6 conclusioni vere preservate,
`test_condivisa` 110/110, regressione 436/436 + `test_pannelli` invariato.**

**Non eseguito e quindi non dichiarato superato:** i 7 scenari **con LM Studio
acceso**, il comportamento reale di Gemma, la finestra reale, e tutte le prove
pratiche di `ANALISI` sez. 4.
