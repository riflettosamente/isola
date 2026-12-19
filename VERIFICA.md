# VERIFICA — Log 00:51→00:56: iniziativa AFK muta, pensieri trattenuti, richiamo associativo

**Data:** 19-12-2026 · **sola lettura: nessun file sorgente modificato · prove dinamiche con LLM finto · nessuna prova con LM Studio.**

> **Archivio.** I report precedenti (diagnosi tool calling inclusa) sono in
> `docs/VERIFICA_archivio.md`, invariati.

---

## 0. I log e cosa contano

```
00:51:14  Pensiero scartato come duplicato: *Mmm…* resto qui, a lasciarmi cullare…
00:52:01  Iniziativa autonoma senza decisione: risposta vuota
00:52:53  Richiamo associativo verso 9819GVARMDSXDT4HRTTN94Y7V0.txt | condivise: calore, carne, connessione, contatto, curva, curve
00:53:12  Pensiero scartato come duplicato: *Mmm…* a volte mi sento quasi un po' impacciata…
00:56:00  Iniziativa autonoma senza decisione: risposta vuota
```

Due intervalli di 3'59" fra le iniziative → **la cadenza è giusta**
(`INIZIATIVA_RIPOSO_S = 300`, `INIZIATIVA_INTERVALLO_S = 240` → `isola_controllore.py:825,828`,
gate a `:2968,2970`): l'autonomia **ci prova** e **muore sempre**.

---

## 1. Iniziativa AFK: percorso reale e punto di morte

```
_iniziativa_autonoma()          :2962   (riposo 300s + intervallo 240s)
 └ _avvia_turno_iniziativa()    :1843   gate, prenotazione planner, slot turno
    └ thread isola-iniziativa-autonoma → valuta() :1985
       └ conversazione.rispondi(            :1991
             "", origine="decisione_afk", solo_isola=True,
             contesto_decisione=contesto,   salva_risposta=False,
             strumenti_consentiti=["decidi_iniziativa_autonoma"])
          └ if not esito["eseguito"]:
                 LOGGER.info("Iniziativa autonoma senza decisione: %s", motivo)   :1997
```

### 1.1 Prove eseguite (Conversazione reale, LLM finto)

| # | configurazione | risultato |
|---|---|---|
| **P1** | `strumenti_consentiti=["decidi_iniziativa_autonoma"]` | payload **corretto**: `tools=['decidi_iniziativa_autonoma']`, `stream=False` → il filtro non è il problema |
| **P2** | risposta `content=""`, `reasoning_content="Forse potrei andare in cucina…"`, nessun `tool_calls` | `eseguito=False`, **`motivo="risposta vuota"`** → **la riga di log esatta** |
| **P3** | risposta `finish_reason="tool_calls"` ma `message` senza `tool_calls` (caso H1 del report precedente) | `eseguito=False`, **`motivo="risposta vuota"`** → **identica a P2** |
| **P4** | conseguenza a valle | `registra_decisione_afk()` (`:2073`) **non viene mai chiamata** → **0 record in SQLite**, 0 righe in `isola_tool_audit.jsonl`, TAB Azioni vuoto |

### 1.2 Lettura

`"risposta vuota"` nasce da **`isola_conversazione.py:749`** e copre **tre cause
diverse con lo stesso messaggio**:

| causa | meccanismo nel codice |
|---|---|
| **C1** | il modello non ha chiamato **e** non ha scritto testo |
| **C2** | la chiamata c'era, ma **fuori** da `choices[0].message.tool_calls` → persa in `isola_llm.py:398` (unico punto di lettura; dimostrato nel report precedente, caso B) |
| **C3** | il testo c'era, ma solo in **`reasoning_content`** — campo che **`isola_conversazione.py` non legge mai** (verificato: 0 occorrenze), mentre `_post_json` lo trasporta (`:390`) |

**C2 e C3 sono fori di parsing, non scelte di Isola.** Il lettore è stretto in
due punti:
- `isola_llm.py:398` → solo `messaggio.get("tool_calls")`;
- `isola_conversazione.py:704` → solo `messaggio.get("content")`, mai
  `reasoning_content` (il motore dei pensieri ha invece `_extract_final_content()`
  che ripulisce i blocchi di ragionamento: **la chat e i turni interni sono più
  fragili del ciclo dei pensieri**).

**Impatto a catena:** gli stessi quattro turni interni usano lo stesso
meccanismo (`:1588`, `:1991`, `:2138`, `:2716` — iniziativa, percezioni,
decisione progressiva, ripresa): se C2/C3 è la causa, **tutta l'autonomia è muta**,
non solo l'iniziativa. E il gate `decidi_iniziativa_autonoma` (`:2015-2030`)
non è mai interpellato, quindi **non c'è nemmeno un rifiuto registrato**.

---

## 2. Pensieri "scartati come duplicato": il freno funziona, ma è cieco

```python
ultimi = [thought degli ultimi 8 record di isola_thoughts.jsonl]        # :2310-2313
if any(_normalized_similarity(nuovo, precedente) >= 0.80 …):             # :2314-2317
    LOGGER.info("Pensiero scartato come duplicato: %s", testo[:70])      # :2320-2323
    return None
```
`_normalized_similarity` = `difflib.SequenceMatcher` sul **testo intero**
`casefold` + spazi compressi: **non** somiglianza di insieme di parole.

**Misura:** i due pensieri dei log, confrontati **fra loro**, danno
**0,348** → quindi non erano duplicati l'uno dell'altro: ciascuno superava 0,80
con un pensiero **già archiviato** (non visibile nel log, che stampa solo i primi
70 caratteri del nuovo).

Due effetti strutturali da tenere presenti:

1. **Lo scarto non aggiorna la finestra.** Un pensiero rifiutato non entra in
   `isola_thoughts.jsonl`, quindi gli "ultimi 8" restano quelli vecchi: se il
   generatore è su un attractor (stesso attacco `*Mmm…*`, stesso registro —
   coerente con gli opener identici nei log), **gli scarti si sommano** e
   l'archivio invecchia senza che il ciclo si corregga. Il rifiuto **non torna
   mai al modello** come vincolo: non c'è un "non ripetere X".
2. **Il log non è diagnostico.** Con 70 caratteri e senza l'ID/testo del gemello
   archiviato non si distinguono "il modello ripete davvero" da "la soglia 0,80
   è troppo alta per testi lunghi ~400 token con stile uniforme". **Soglia e
   metrica non sono regolate su dati reali.**

---

## 3. Richiamo associativo: due difetti misurati

`_associative_pull()` (`isola_cognitive_engine.py:1004-1029`) confronta le parole
del pensiero con `_keywords_of(path)` e sceglie il file con ≥3 parole condivise.

### 3.1 Il cappetto alfabetico delle keyword (misurato)

```python
if len(keywords) > 400:
    keywords = set(sorted(keywords)[:400])     # :1015-1016 (in _keywords_of)
```
Prova con un file da **701 parole uniche**: restituisce **400** keyword, e
l'ultima ammessa è **"apjzione"** → **tutto il lessico dopo il taglio
alfabetico è invisibile al richiamo**. Su diari/memoryvision lunghi la scelta del
focus è quindi **distorta a favore delle parole in testa all'alfabeto**, non delle
più rilevanti.

### 3.2 Nessuna stemmatura → conteggio gonfiato

I token sono `[a-zA-Zàèéìòù]{5,}` senza normalizzazione morfologica: dalla frase di
prova escono `['carne','corpo','culla','curva','curve']` — **"curva" e "curve"
contano come due**. Nella riga di log (`calore, carne, connessione, contatto,
curva, curve`) la coppia `curva/curve` è evidente, e `contatto`/`contatto` e
famiglie affini sono lo stesso ceppo: la soglia `len(shared) >= 3` può essere
raggiunta con **meno concetti reali** di quanti ne dichiari il log.
`STOPWORDS` è 103 voci: poco per l'italiano.

---

## 4. Diagnosi

| fenomeno | conclusione | tipo |
|---|---|---|
| **iniziativa AFK muta (2/2)** | il turno termina **senza testo e senza chiamata**; la riga `"risposta vuota"` è **ambigua per costruzione** (`:749`) e copre C1 (modello), C2 (parsing `:398`), C3 (`reasoning_content` ignorato). Catena e gate corretti: filtro, payload e `stream=False` verificati (P1) | **meccanismo dimostrato in laboratorio**, causa reale **non distint**a |
| **nessuna decisione in memoria/audit/TAB** | **conseguenza certa**: `registra_decisione_afk` è solo dentro il tool (`:2073`), che non viene raggiunto (P4) | **dimostrato** |
| **2 pensieri scartati** | la metrica è `SequenceMatcher` su testo intero, soglia 0,80, finestra 8; i due log **non sono simili fra loro (0,348)** → ciascuno collideva con un pensiero archiviato; lo scarto non aggiorna la finestra né informa il modello | **dimostrato** il meccanismo; **non misurato** se la soglia sia adeguata (servono i testi archiviati) |
| **richiamo verso un file a nome-hash con 6 "parole condivise"** | il candidato è reale, ma la sua classificazione usa un **taglio alfabetico a 400 keyword** (misurato) e token **non stemmati** (`curva`/`curve`), quindi la scelta del focus è parzialmente cieca e il conteggio gonfiato | **dimostrati i due difetti**; l'effetto su *quel* richiamo **non verificabile** senza gli archivi reali |

### Ipotesi ancora aperte (sul PC)

- **H1** `tool_calls` fuori dalla posizione letta → C2 (stesso foro del report
  precedente su `avvia_azione_fisica`/`check_visual_memories`: **un'unica causa
  possibile per tre sintomi**).
- **H2** Gemma emette solo `reasoning_content` → C3.
- **H3** il modello sceglie di non decidere (nessun tool, nessun testo) → C1:
  legittimo, ma **due tentativi su due vuoti** rendono C1 meno probabile di H1/H2.
- **H4** i pensieri sono davvero ripetitivi (attractor stilistico) oppure la
  soglia 0,80 scarta troppo: **distinguibile solo guardando gli ultimi 8 record
  di `isola_thoughts.jsonl`**.

---

## 5. Punto diagnostico consigliato (nessuna modifica applicata)

1. **Primario — sempre valido dal report precedente:** dump grezzo in
   `isola_llm.py` **tra la riga 379 e la 381** (`dati = response.json()` → prima
   di `scelta = …`), con gate `ISOLA_RAW_LLM=1`, file separato, campi minimi,
   cappello di dimensione, scrittura inerte. **Ora va esteso**: registrare anche
   `chiavi di message`, `len(reasoning_content)` e le chiavi di `choices[0]` →
   è l'unico modo di separare **C1/C2/C3** in un colpo.
2. **Secondario (zero codice):** il **`reasoning_content`** è già trasportato da
   `_post_json` (`:390`) ma scartato da `rispondi`: basta un log a livello DEBUG
   sul logger `isola.llm` **non basta** — oggi nessuna riga stampa quel campo. Va
   quindi aggiunto al dump del punto 1, non altrove.
3. **Per i pensieri:** la riga `"Pensiero scartato come duplicato"` dovrebbe
   mostrare **anche il gemello archiviato** (o il suo `ts`) e il punteggio
   calcolato, invece dei soli 70 caratteri del nuovo. Nessuna modifica ora:
   è l'osservazione che serve a decidere se il problema è il modello o la soglia.
4. **Per il richiamo associativo:** la scelta del file va ispezionata
   **disattivando il cappello a 400** solo in una prova (o leggendo il file
   reale), altrimenti non si sa se il focus fosse il candidato migliore.

---

## 6. Vincoli e limiti

**Rispettati:** nessun sorgente modificato; prompt, descrizioni degli strumenti,
schema dei tool, `isola_llm.py`, `isola_conversazione.py`, Controllore,
Pianificatore e handler **intatti**; nessun nuovo sistema decisionale o livello di
validazione; nessun cambi di comportamento; la soluzione B e il guard
`invia_in_thread()` non sono toccati; `save_visual_note` resta separato.

**Limiti:** le prove usano **LLM finto**, quindi dimostrano *il comportamento del
lettore*, non *cosa ha risposto LM Studio*; `reasoning_content`/`tool_calls` della
sessione reale non sono osservabili da qui; i valori di similitudine dei pensieri
dipendono dagli archivi reali (`isola_thoughts.jsonl` non presente nel backup);
**nessuna prova con LM Studio acceso**, che resta il passo decisivo (dump grezzo o
proxy su `:1234`).

---

## 7. Stato

**Analisi completata in sola lettura: la riga "Iniziativa autonoma senza
decisione: risposta vuota" è prodotta da un bivio a tre cause (`:749`) di cui due
sono fori di lettura dimostrati (`isola_llm.py:398` e il mai-letto
`reasoning_content`); il silenzio di audit/TAB/memoria AFK ne è la conseguenza
certa (`:2073` mai raggiunto). Il freno anti-duplicato usa `SequenceMatcher` ≥0,80
sugli ultimi 8 pensieri e non informa né il modello né il log (misurato: i due
scarti non sono simili fra loro, 0,348). Il richiamo associativo ha due difetti
misurati: cappello alfabetico a 400 keyword e token non stemmati (`curva`/`curve`).
Nessuna soluzione applicata: in attesa di approvazione per il dump del punto 5.**
