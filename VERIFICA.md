# Analisi architetturale di isola_validazione_piano.py

**Repository:** `riflettosamente/isola` (branch `main`, commit `2e35350`)  
**File analizzati:** `isola_validazione_piano.py` (149 righe) e `isola_pianificatore.py` (863 righe, `PLANNER_VERSION = "v0.14.2-validazione-estratta"`)  
**Stato:** sola analisi, nessuna modifica al codice né al repository.

---

## 1. Ruolo effettivo di `isola_validazione_piano.py`

È un modulo di **validazione e normalizzazione strutturale pura**, privo di effetti collaterali: non chiama LM Studio, non esegue I/O su file e non modifica lo stato del Controllore o del motore azioni.

- **Unico importatore verificato**: in tutto il repository è importato esclusivamente da `isola_pianificatore.py` (righe 94–100), che importa `_clip` *(funzione privata)*, `sanitize_judgement`, `sanitize_ripresa`, `sanitize_step` e `validate_plan`.
- **Contenuto esportato**:
  - Costanti: `REFUSAL_CATEGORIES`, `ALLOWED_INTENTS`, `MAX_STEP_CHARS = 280`, `MAX_RESUME_STEPS = 6`.
  - Helper interni: `_clip()` (righe 24–25) e `_number()` (righe 28–33).
  - Funzioni pubbliche:
    - `sanitize_step()` (righe 36–51): normalizza un singolo passo (testo, durata, intent, oggetto, luogo).
    - `validate_plan()` (righe 54–129): normalizza un esito di `plan_action()` in piano eseguibile, risposta conversazionale/rifiuto oppure `None`.
    - `sanitize_judgement()` (righe 132–139): normalizza l'esito di `judge_reply()` (`risolto`, `annulla`, `non_correlato`).
    - `sanitize_ripresa()` (righe 142–149): normalizza l'esito di `valuta_ripresa()` (`riprendi`, `abbandona`).

---

## 2. Controlli puramente tecnici vs. regole con impatto decisionale/semantico

La maggior parte del modulo è **tecnica**, ma non è interamente neutra.

### Controlli puramente tecnici
- Verifica del tipo `dict` e scarto dell'output se malformato (`None`) — `sanitize_step:39`, `validate_plan:64`, `sanitize_judgement:133`, `sanitize_ripresa:144`.
- Compressione spazi e taglio lunghezza stringhe con `_clip()` (`MAX_STEP_CHARS`, limiti 60/80/160/300/400) e massimo numero di elementi (`passi[:max_steps]`, `condizioni[:3]`, `passi_dopo[:MAX_RESUME_STEPS]`).
- Conversione numerica sicura e clamping con `_number()` (`durata` in `[1.0, 30.0]`, `probabilita` in `[0.1, 0.6]`).
- Eliminazione dei passi con testo vuoto (`sanitize_step:42-43`) e verifica che `len(steps) >= min_steps` (`validate_plan:93-94`).

### Regole con effetto decisionale, semantico o di alterazione silenziosa
- **Valutazione booleana lassa (`truthiness`) su `azione`** (`validate_plan:66`): `if not raw.get("azione"):` accetta qualsiasi valore *truthy* (ad esempio una stringa `"false"` generata per errore dal modello verrebbe trattata come `True` e potrebbe avviare un'azione negata, se accompagnata da `passi`). In `isola_pianificatore.py:230-232`, `sanitize_afk()` applica invece un controllo stretto `isinstance(azione, bool)`.
- **Valutazione booleana lassa su `condivisa`** (`validate_plan:100`): `bool(raw.get("condivisa", False))` presenta la stessa asimmetria rispetto al controllo booleano stretto.
- **Sovrascrittura dei rifiuti di Isola** (`validate_plan:69-76`): se `raw.get("rifiuto")` è valorizzato, il testo originale del modello viene **sempre sostituito** dalla stringa fissa `"non_accettata"`; se `categoria` manca o non appartiene a `REFUSAL_CATEGORIES`, viene forzata a `"PRINCIPIO"`; se `rivalutabile` manca, viene assunto `True` di default. Si tratta di scelte di classificazione/politica implicite, non di pura sanitizzazione sintattica.
- **Fallback testuale su `obiettivo`** (`validate_plan:98`): se il modello lascia `obiettivo` vuoto, viene imposto `"Compiere l'azione"`.
- **Declassamento silenzioso di `intent`** (`sanitize_step:48`): ogni intent non presente in `ALLOWED_INTENTS` viene riscritto in `"altro"` senza segnalazione.
- **Azzeramento della nota in `sanitize_judgement()`** (`riga 138`): se `esito != "risolto"`, l'eventuale `nota` fornita dal modello viene scartata silenziosamente (`""`).
- **Scarto silenzioso verso fallback del chiamante in `sanitize_ripresa()`** (`righe 146-149`): qualunque valore fuori da `("riprendi", "abbandona")` restituisce `None`, e come documentato in `isola_pianificatore.py:826-828` il Controllore traduce `None` in `"riprendi"` (bias implicito verso la ripresa dell'attività).
- **Costruzione di `imprevisto` poi resa inerte** (`validate_plan:107-128`): il modulo valida e costruisce `plan["imprevisto"]` (con default `probabilita=0.3`, vincolo `1 <= after <= len(steps) - 1`), ma `isola_pianificatore.py:605` lo sovrascrive subito con `plan["imprevisto"] = None`.

---

## 3. Come condiziona il comportamento di `isola_pianificatore.py`

1. **`plan_action()` (`isola_pianificatore.py:598-621`) → `sanitize_plan()` (`346-366`) → `validate_plan()`**:
   - `sanitize_plan()` aggiunge soltanto il `LOGGER.warning` in caso di troncamento dei passi oltre `max_steps` e poi delega a `validate_plan()`.
   - Subito dopo (`riga 605`), `plan_action()` annulla comunque `plan["imprevisto"] = None`, rendendo inattiva la sezione `imprevisto` appena validata.
   - Se `validate_plan()` restituisce `None` (es. meno di `min_steps` validi), il Pianificatore logga `"piano scartato perché non valido"` e ritorna `None` (flusso che ricade su chat/nessuna azione nel Controllore).
2. **`plan_next_phase()` (`isola_pianificatore.py:762-785`)**:
   - Usa `sanitize_step()` (riga 775) e applica `[:3]` direttamente, **ma valida `esito` (`completato`, `chiarimento`, `continua`) inline dentro `isola_pianificatore.py`**.
3. **`judge_reply()` (`isola_pianificatore.py:808`)**:
   - Delega integralmente il risultato di `_ask_json()` a `sanitize_judgement()`.
4. **`valuta_ripresa()` (`isola_pianificatore.py:863`)**:
   - Delega integralmente il risultato a `sanitize_ripresa()`; eventuali errori o risposte non ammesse diventano `None` (interpretato come `"riprendi"` dal chiamante).
5. **Asimmetria con `decidi_afk()` (`isola_pianificatore.py:663`)**:
   - `decidi_afk()` non usa `isola_validazione_piano.py` ma chiama `sanitize_afk()` (`isola_pianificatore.py:211-242`), che applica controlli di tipo più rigorosi (`isinstance(azione, bool)` e rifiuto di `decisione` non valida).

Ne risulta una **validazione spaccata a metà tra due file**: parte in `isola_validazione_piano.py` e parte inline in `isola_pianificatore.py`, con standard di rigore disomogenei.

---

## 4. Mantenere separato o incorporare nel Pianificatore?

- **Pro del mantenimento separato**: assenza di dipendenze da `requests`/rete/logger e facilità di test unitari puri. **Limite verificato oggi**: la cartella `tests/` non è più nel repository (rimossa in `a6ab345`), esiste un solo importatore (`isola_pianificatore.py`), viene importata la funzione privata `_clip`, e la logica pura risulta comunque divisa tra i due file (`sanitize_afk` e `plan_next_phase` sono già rimasti nel Pianificatore).
- **Pro dell'incorporazione nel Pianificatore**: elimina un file con singolo consumatore, elimina l'import del simbolo privato `_clip`, ricompone in un unico punto tutta la validazione degli output di `IsolaPlanner` e rende più semplice uniformare i controlli (ad es. `isinstance(..., bool)` sia su `sanitize_afk` sia su `validate_plan`), mantenendo al 100% le stesse protezioni strutturali perché le funzioni restano comunque pure e senza effetti collaterali.

---

## 5. Coerenza con il principio «Isola unica entità decisionale»

- **Fatto verificato**: `isola_validazione_piano.py` **non è un secondo cervello**. Non formula intenzioni, non chiama LLM, non decide se parlare o agire e non si sostituisce al ragionamento di Gemma 4 / Isola.
- **Scostamenti limitati ma reali** rispetto alla massima trasparenza decisionale:
  - Le sovrascritture silenziose di `validate_plan()` (`rifiuto="non_accettata"`, `categoria="PRINCIPIO"`, `rivalutabile=True`, `obiettivo="Compiere l'azione"`) possono alterare o uniformare forzatamente ciò che il modello ha espresso.
  - La *truthiness* su `azione` (`validate_plan:66`) espone al rischio teorico che una risposta malformata avvii un'azione non voluta.
  - La regola di ripresa (`valuta_ripresa()` → `None` interpretato come `"riprendi"`) è un fallback operativo del contratto Pianificatore/Controllore, non di `isola_validazione_piano.py`.
- Il **vero punto architetturale da presidiare** rispetto al principio dell'unica entità decisionale non è `isola_validazione_piano.py`, bensì il confine tra `IsolaPlanner` (i suoi prompt di sistema e `self.charter`) e la Conversazione/Controllore (soprattutto nel passaggio dal tool-calling nativo alla pianificazione fisica).

---

## 6. Raccomandazione motivata

**Raccomandazione: incorporare `isola_validazione_piano.py` in `isola_pianificatore.py`** (in una futura modifica circoscritta, solo dopo approvazione).

**Motivazione basata sul codice:**
1. Oggi il modulo ha **149 righe**, **un solo importatore** (`isola_pianificatore.py`) e **nessuna suite di test separata** che lo importi autonomamente; tenerlo esterno aggiunge indirezione senza un reale riuso trasversale.
2. La separazione è già incompleta (`sanitize_afk()` e parte della validazione di `plan_next_phase()` vivono già in `isola_pianificatore.py`) e ha prodotto **incoerenze verificabili** (controllo booleano stretto in `sanitize_afk` vs. *truthiness* in `validate_plan`, import della funzione privata `_clip`, blocco `imprevisto` validato e subito azzerato).
3. Incorporandolo come sezione di funzioni pure interne al Pianificatore **si conservano tutte le protezioni tecniche** (clipping, clamping numerico, limiti passi, scarto di JSON invalidi) e, quando si approverà l'intervento, si potranno correggere in modo chirurgico e uniforme le piccole forzature silenziose (`azione` booleana stretta, preservazione del testo originale del rifiuto, rimozione del ramo `imprevisto` inerte).

*(Alternativa valida solo se si decide di ripristinare una suite di test unitari dedicati senza importare `requests`: mantenere il file separato, ma allora completare la separazione spostandovi anche `sanitize_afk()` e la validazione di `plan_next_phase()`, rendendo pubblico `clip`, e rimuovendo le regole di fallback silenziose.)*
