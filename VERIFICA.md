# VERIFICA — Attività condivise: continuità della prosecuzione e sicurezza della conclusione

**Data:** 16-12-2026 · **3 file sorgente toccati in questo giro · `test_condivisa` 91/91 verdi · 417 verifiche nelle suite eseguite, 0 FAIL (più 13 FAIL preesistenti in `test_pannelli`).**

> **Archivio.** In `docs/VERIFICA_archivio.md`: proposta iniziale, prima
> implementazione (con la chiusura per nuova azione, revocata) e implementazione
> col ciclo di vita a tre casi. Il resto dell'archivio è invariato.

---

## 1. File modificati e versioni

| file | da | a | cosa |
|---|---|---|---|
| `isola_controllore.py` | `0.8.1` | **`0.8.2`** | `dichiara_conclusione()` riscritta (più sottostringhe) · + `coerente_con_attivita_aperta()` · + `istruzione_proseguimento()` · promozione a `condivisa` in `_inoltra()` · changelog 0.8.0 corretto |
| `isola_azioni.py` | `0.10.1` | **`0.10.2`** | `ACTION_ENGINE_VERSION` allineato · changelog 0.10.0 corretto (citava la chiusura revocata) |
| `isola_pianificatore.py` | `0.12.0-condivisa` | **`0.12.0-condivisa`** (invariato) | `PLANNER_VERSION` `v0.11.1-progressivo` → **`v0.12.0-condivisa`** · nota nel changelog su dove vive l'istruzione di prosecuzione |
| `tools/test_condivisa.py` | 60 verifiche | **91 verifiche** | sezioni P (prosecuzione/ampliamento), C (cambio), D (conclusioni false/vere) |
| `tools/test_h24.py`, `tools/test_p5.py` | asserzioni `0.8.1` | **`0.8.2`** | allineamento versioni |

**Invariati in questo giro:** `isola_customtkinter.pyw` `1.4.0`, tutta la UI (`isola_finestra_qt_modificato.py`, `isola_ui.py`), `isola_memoria.py`, `isola_conversazione.py`, i Pensieri (`isola_cognitive_engine.py`, `isola_cognizione.py`), Desideri/Intuizioni (`impulsi_isola.py`), `archivi/`, `src/` (la preview). **Nessun componente non coinvolto è stato toccato.**

---

## 2. Comportamento introdotto

### 2.1 Prosecuzione riconosciuta senza ripetere «insieme»

Due meccanismi, in ordine:

1. **Istruzione al Pianificatore** — quando un'attività condivisa è già aperta,
   `_inoltra()` aggiunge al contesto di `plan_action` la nuova
   `istruzione_proseguimento(residuo)`: *interpreta il messaggio IN QUEL CONTESTO;
   se lo fa proseguire, riprendere o ampliare QUESTA attività — anche SENZA
   ripetere «insieme», per esempio «continuiamo a leggere il prossimo capitolo»,
   «andiamo avanti con la partita», «guardiamo il film fino alla fine» — rispondi
   `"condivisa": true`; cambio effettivo → `false`.* Vale per tutti e tre gli
   esempi indicati: la classificazione la fa il modello **sul contesto**, non la
   parola «insieme». L'istruzione entra **solo** in `conversation` (prompt del
   Pianificatore): non tocca `registro_azioni()` né `contesto_assenza()`, che sono
   prompt della chat.
2. **Rete di sicurezza** — se il modello omette `condivisa` ma il nuovo obiettivo
   è **semanticamente coerente** con quello aperto, `coerente_con_attivita_aperta()`
   promuove il piano a condiviso **prima** di `start_staged()`: nessun `passaggio`
   marcato, nessuna chiusura, la fase parte con `condivisa=True`. Il confronto è
   su **prefissi di 4 caratteri** di obiettivo + `intent` del residuo contro il
   nuovo obiettivo, con le parole comuni escluse (`insieme`, `attività`, articoli,
   pronomi…): tollera le desinenze (`leggere`/`leggiamo`, `guardare`/`guardiamo`).

Le **tre categorie restano distinte**:

| | riconoscimento | esito |
|---|---|---|
| **prosecuzione** | `condivisa: true` (o rete) e obiettivo equivalente | aperta, nessun `passaggio`, residuo riscritto al completamento |
| **ampliamento** | `condivisa: true` con obiettivo esteso / nuova fase | aperta, nessun `passaggio`, fase marcata condivisa |
| **cambio effettivo** | `condivisa: false` **e** nessuna corrispondenza | `passaggio {nuova, dal}` registrato, contesto conservato, **nessuna chiusura**, H24 resta bloccata |

### 2.2 Conclusione riconosciuta in sicurezza

`dichiara_conclusione()` **non è più una corrispondenza di sottostringa**. Un
match conta solo se, nella frase in cui cade:

- **(a)** è una frase **dichiarativa** — nessun `?` nel delimitatore della frase
  (le frasi si separano tenendo il delimitatore, così «basta così» senza punto
  resta una frase);
- **(b)** non è **negato** nelle 4 parole precedenti della stessa frase;
- **(c)** non è seguito da un **incerto** (`quasi`, `manca`, `poco`, `potevamo`,
  `stiamo per`);
- **(d)** in tutto il messaggio **non c'è intenzione di continuare**
  (`continuiamo`, `continua`, `proseguiamo`, `andiamo avanti`, `ancora`,
  `un altro`, `di nuovo`, …).

Testo normalizzato (minuscole, accenti tolti, apostrofi uniti) e frasi in regex con
bordo di parola. **In caso di dubbio l'attività resta aperta.**

| non chiude | chiude |
|---|---|
| «Non abbiamo finito» · «Hai finito?» · «Non credo che abbiamo finito» · «Possiamo continuare?» · «non è ancora finita» · «Abbiamo finito? no, aspetta» · «Ci siamo quasi» · «Abbiamo finito, poi continuiamo» | «Abbiamo finito, possiamo chiuderla» · «ci siamo: è finita» · «basta così» · «lascia perdere» · «fine dell'attività» · «non serve più» · «Abbiamo chiuso il libro.» |

La chiusura resta **una sola via** (nessuna nuova): la chiave la toglie solo
`chiudi_attivita_condivisa()`, chiamata solo da `dichiara_conclusione()` in
`_inoltra()`.

### 2.3 Pulizia delle versioni e dei commenti

- `PLANNER_VERSION` `v0.11.1-progressivo` → `v0.12.0-condivisa` (allineato alla
  testata; la costante non è usata da nessuna parte).
- `ACTION_ENGINE_VERSION` `v0.9.6` → `v0.10.2`.
- Commenti che citavano la **vecchia regola di chiusura automatica** corretti:
  changelog `0.8.0` di `isola_controllore.py` (citava «o su una nuova azione
  esplicita di Emi») e changelog `0.10.0` di `isola_azioni.py` (stessa citazione);
  il commento sopra `FRASI_CONCLUSIONE` citava «la regola deterministica è "nuova
  azione esplicita di Emi"» → ora dice che è **revocata**. Aggiunta la nota in
  `isola_pianificatore.py` su dove vive l'istruzione di prosecuzione.

---

## 3. Test effettivamente eseguiti e risultati

Eseguiti in questa sessione con `python3`, **stub, nessun LM Studio, nessuna
finestra reale**:

| suite | esito |
|---|---|
| `tools/test_condivisa.py` | **91 OK, 0 FAIL** |
| `tools/test_h24.py` | **64 OK, 0 FAIL** |
| `tools/test_p5.py` | **69 OK, 0 FAIL** |
| `tools/test_p6.py` | **47 OK, 0 FAIL** su 3 esecuzioni su 4 · **1 esecuzione 46 OK, 1 FAIL** |
| `tools/test_separazione.py` | **30 OK, 0 FAIL** |
| `tools/test_diag.py` | **37 OK, 0 FAIL** |
| `tools/test_ricordi.py` | **79 OK, 0 FAIL** |
| **totale suite (esecuzioni verdi)** | **417 OK, 0 FAIL** |
| `tools/test_pannelli.py` (statica, da radice) | **833 OK, 13 FAIL — gli stessi 13 del repository di partenza** |
| `python3 -m py_compile` sui file toccati | **OK** |

**I test richiesti, tutti eseguiti e verdi:**

| richiesto | verifica | esito |
|---|---|---|
| **prosecuzione senza «insieme»** | P1 — residuo «Leggere il capitolo», messaggio «continuiamo a leggere il prossimo capitolo»: resta aperta, **nessun `passaggio`**, l'istruzione «SENZA ripetere la parola «insieme»» arriva in `conversation`, la fase parte con `condivisa=True`, nessun avvertimento in chat | **OK (4)** |
| **rete di sicurezza** | P2 — modello che **omette** `condivisa` su obiettivo coerente: promosso, nessun `passaggio`, fase `condivisa=True`; la rete **non** promuove «Sistemare la cucina» né un obiettivo estraneo; promuove «Rivediamo le mosse della partita a scacchi» su «Giocare a scacchi» | **OK (3)** |
| **ampliamento** | P3 — obiettivo esteso con `condivisa: true`: aperta, nessun `passaggio`, nuova fase condivisa | **OK (2)** |
| **cambio effettivo senza chiusura automatica** | C1 — «Riordinare la soffitta» su «Guardare il film insieme»: contesto conservato per intero, `passaggio` registrato, **chiave ancora presente**, **H24 bloccata** (`richiedi_iniziativa()` → `False`, 0 chiamate al Pianificatore), chat avvertita | **OK (4)** |
| **conclusione esplicita** | D2 — 8 frasi di chiusura → tutte `True`; più la chiusura in flusso (chiave rimossa, H24 libera) | **OK (8 + flusso)** |
| **negazioni e domande** | D1 — «Non abbiamo finito» · «Hai finito?» · «Non credo che abbiamo finito» · «Possiamo continuare?» + «non è ancora finita» · «Abbiamo finito? no, aspetta» · «Ci siamo quasi» · «Abbiamo finito, poi continuiamo» · «come stai oggi?» · «siamo insieme a leggere» → tutte `False` | **OK (10)** |
| **mantenimento del blocco H24** | C1 (con `passaggio`) + sezione 2 (con residuo aperto) + sezione 4 (`_iniziativa()` non chiama nemmeno il Pianificatore) | **OK (3)** |

Più i 7 scenari precedenti e le invarianze: versioni · `py_compile` · **archivi
`.jsonl` intatti** (mtime + dimensione) · nessun file nuovo in `uploads` · nessuna
tabella, worker o archivio · chiusura **solo** per rimozione della chiave.

**Nota di onestà su `test_p6` 9b** («desiderio aperto riconosciuto come tale»):
asserzione **aleatoria** — `contesto_iniziativa_autonoma()` sceglie le fonti con un
`random.Random()` indipendente. In questa sessione: **3 esecuzioni su 4 a 47/0**,
1 a 46/1 con **solo** 9b in fallimento; la stessa asserzione è fallita **anche sul
repository di partenza**. Non è una regressione di questa correzione e **non la
dichiaro stabile**.

---

## 4. Limiti ancora presenti

1. **Il riconoscimento della prosecuzione dipende da Gemma.** Il primo meccanismo
   è un'istruzione nel prompt: non è provato con il modello vivo. Esempio limite:
   «Andiamo avanti con la partita» su un'attività «Giocare a scacchi» **non** è
   coerente lessicalmente (nessuna parola in comune): se il modello omette
   `condivisa` lì, viene marcato come **passaggio** — che **non chiude nulla** e
   conserva il contesto, ma è una classificazione sbagliata. Da verificare in
   provini.
2. **La rete di sicurezza è lessicale, non semantica.** Può promuovere per errore
   un obiettivo che condivide una parola (`leggere` in due compiti diversi): in
   quel caso l'episodio diventa condiviso e al completamento **riscrive il
   residuo** con il nuovo obiettivo. Rischio contenuto ma reale.
3. **La conclusione resta testuale**, con quattro guardie conservative. I falsi
   negativi sono voluti («Abbiamo finito, poi continuiamo» resta aperta) ma
   significano che **se Emi non dichiara mai la chiusura, H24 resta bloccata**:
   è la scelta della proposta (G5), ed è il limite più duro.
4. **Un `?` nella frase blocca la chiusura** anche quando è una retorica
   («Abbiamo finito, no?»): preferibile a chiudere male.
5. **Dichiarazione fatta a metà episodio**: non chiude in quel momento (la
   riscrittura del residuo la vanificherebbe); aspetta il messaggio successivo
   senza episodio aperto.
6. **Il passaggio si registra dopo `plan_action` e `start_staged`**: il
   Pianificatore lo legge dal turno successivo, non da quello in cui avvia la
   nuova attività.
7. **Tutto eseguito è con stub**: nessuna prova con LM Studio reale, nessuna
   finestra. Restano aperte **tutte** le prove pratiche di `ANALISI` sez. 4, i
   7 scenari dal vivo e il tarocco del campo `condivisa`.
8. **`ANALISI_riutilizzo_cervello.txt` non aggiornato** (tabella versioni già
   arretrata prima di questi interventi: vi dice controllore `0.4.2`, ora `0.8.2`).

---

## 5. Vincoli rispettati

- ✅ **nessuna chiusura automatica**: la chiave la toglie solo `dichiara_conclusione()`; una nuova azione, un cambio di attività o un passaggio **non** chiudono
- ✅ **nessun secondo motore, nessun worker, nessun file nuovo, nessuna tabella**: residuo in `isola_azione_stato.json` (già esistente), `room` e gli altri campi intatti
- ✅ **nessuna azione, mossa o decisione attribuita a Emi**
- ✅ archivi `.jsonl`, memoria, cronologia, `webui.db`, Statuto, prompt esterni **intatti**
- ✅ **UI, Pensieri, Desideri, Intuizioni non toccati**
- ✅ H24, sospensione/riprresa, rumore, ricongiungimento **invariati**
- ✅ modifiche circoscritte ai moduli esistenti: due nuove funzioni pure in `isola_controllore.py`, nessun parametro nuovo in `plan_action()` (firma verificata), `start_staged` retrocompatibile

---

## 6. Stato

**Correzione mirata completata: `isola_controllore.py 0.8.2`, `isola_azioni.py
0.10.2`, `PLANNER_VERSION`/`ACTION_ENGINE_VERSION` allineati, commenti della regola
revocata corretti, `test_condivisa` 91/91, regressione 417/417 + `test_pannelli`
invariato.**

**Non eseguito e quindi non dichiarato superato:** i 7 scenari **con LM Studio
acceso**, il comportamento reale di Gemma su prosecuzione/ampliamento/cambio, la
finestra reale, e tutte le prove pratiche di `ANALISI` sez. 4.
