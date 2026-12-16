# VERIFICA — Rapporti tecnici in chat: correzione applicata

**Data:** 16-12-2026 · **Intervento: 2 file, nell'ordine richiesto**
**Test: 28/28** · Invariati: resoconti completi in SQLite, etichetta `Isola`, TAB Azione, H24.

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. Modifica 1 — `Controllore.registro_azioni()` (`isola_controllore.py`, `0.4.8 → 0.4.9`)

**PRIMA**
```python
for record in archivio:
    testo = " ".join(str(record.get("testo") or "").split())
    if testo:
        righe.append(f"RESOCONTO ARCHIVIATO: {testo[:900]}")
```
→ nel prompt finiva l'intero resoconto, display narrativi compresi.

**DOPO**
```python
for record in archivio:
    # Il testo ORIGINALE, riga per riga: la normalizzazione in
    # una riga sola serve solo a capire se c'e' qualcosa.
    grezzo = str(record.get("testo") or "")
    if not grezzo.strip():
        continue
    riepilogo = _riepilogo_resoconto(grezzo)      # ← nuovo helper
    if riepilogo:
        righe.append(f"RESOCONTO ARCHIVIATO: {riepilogo}")
```

**Nuovo helper `_riepilogo_resoconto()`** (modulo, prima di `class Controllore`)
legge il resoconto **riga per riga** e restituisce **solo**:

```
id=a1b2c3d4-1111; stato=COMPLETATO; passi completati=4/5
```

Conserva gli stati che servono alla regola anti-illusionismo —
`COMPLETATO` · `ANNULLATO` · **`NON_AVVIATO`** (quest'ultimo è importante: è
l'esito di `_salva_azione_non_avviata` e impedisce di dichiarare un'azione che
non è nemmeno partita). Se il formato non è riconosciuto → `""`, **meglio non
esporre che esporre mezzo testo**.

Le costanti regex `_RP_*` sono state **rimosse** (l'helper ora fa parsing
lineare).

## 2. Modifica 2 — `Conversazione.system_prompt()` (`isola_conversazione.py`, `0.4.8 → 0.4.9`)

**DOPO** la regola esistente, aggiunto:

```
IMPORTANTE: questo registro e' CONTESTO OPERATIVO INTERNO. Non e' un messaggio
tuo ne' di Emi, non e' parte della conversazione: non mostrarlo, non citarlo e
non riportarne il contenuto in chat. Se un dato serve, parafrazialo con le tue
parole, senza elenchi tecnici, ID o numeri di passo.
```

La regola precedente (`dichiara un'azione come compiuta SOLO se… COMPLETATO`)
è **invariata**. Prompt esterni in `prompts/` **non toccati**.

## 3. Test eseguiti ✅ — 28/28

**P1 — riepilogo sintetico (10)**
ID presente · stato presente · passi `4/5` · **nessun testo narrativo dei passi**
(niente `teiera`, `bollitore`, `->`) · **nessun obiettivo narrativo** · nessun
`ID episodio:`/`Passi pianificati` grezzo · `NON_AVVIATO` conservato e senza
narrativa · testo non riconosciuto → `""` → vuoto → `""`

**P1 — `registro_azioni()` (4)**
riepiloghi sintetici presenti · **registro senza narrativa** ·
regola anti-illusionismo ancora presente · nessuna riga vuota
Output osservato: `RESOCONTO ARCHIVIATO: id=…; stato=COMPLETATO; passi completati=4/5`

**P2 — `system_prompt()` (5)**
riepilogo sintetico presente · **system prompt senza narrativa** ·
nuova regola presente · divieto di citare esplicito · regola anti-illusionismo intatta

**Invarianze richieste (6)**
- **`storia()`** → ruoli `['user','assistant','assistant']` ✓ e contiene **ancora
  il resoconto completo** (la `label="Isola"` non è stata toccata) ✓
- `memoria.rigenera_proiezione()` → proiezione rigenerata ✓
- **`latest_isola_message()`** → `('ciao Emi!', 'fdf646a89243dbb5')` ✓
- `py_compile` sui **24 file** ✓

**Non toccati (4)** — `_salva_resoconto` con `label="Isola", origine="azione"`
invariato · `_parla_in_chat` invariato · `INIZIATIVA_RIPOSO_S = 300` e
`_iniziativa_autonoma` invariati · `isola_pianificatore.py` non importato da
questo intervento.

## 4. Criticità incontrate — **separate** dall'intervento

**C-a · Un errore mio, trovato dal test (corretto).**
La prima versione dell'helper usava regex ancorate `^…$`. Ma
`registro_azioni()` normalizza il testo con `" ".join(testo.split())`, quindi il
resoconto diventava **una riga sola** e `^ID episodio:\s*(.+?)\s*$` catturava
*l'intero resoconto* come se fosse l'ID: il riepilogo conteneva comunque la
narrativa. Il test l'ha scoperto (`FAIL registro SENZA narrativa`).
**Correzione:** parsing riga per riga sul testo originale + difesa che taglia il
campo al successivo (`Origine:` / `Richiesta` / `Obiettivo:` / `Passi `) nel caso
il testo arrivi normalizzato. Rieseguito: 28/28.

**C-b · La regola anti-illusionismo perde un pezzo (da decidere voi).**
Prima il resoconto archiviato conteneva `Richiesta di Emi: …`, quindi il modello
poteva abbinare *quella* richiesta a *quello* stato. Ora ha solo
`id / stato / passi`. L'abbinamento resta disponibile per l'episodio più recente
attraverso `ULTIMO EPISODIO: …; richiesta=…; stato=…` (che è invariato), ma per
episodi più vecchi Isola non può più dire *quale* richiesta è stata completata.
**Effetto possibile:** affermazioni generiche tipo «l'ho fatto» senza poterle
riferire — oppure, al contrario, maggiore prudenza. **Non ho aggiunto la
richiesta al riepilogo perché l'ordine diceva «soltanto ID, stato e numero di
passi»**: se in prova vedessi affermazioni non supportate, l'aggiunta è in una
riga (una `origine=` o una `richiesta=` abbreviata).

**C-c · Non verificabile qui.** Se i rapporti in chat **non** sparissero, il
secondo canale già individuato resta in piedi: `CicloPonte._mostra` →
`_mostra_in_chat` porta in chat `event.display` con i prefissi di
`_ETICHETTE_EVENTO`. Quella strada non è stata toccata (fuori ordine).

## 5. Da verificare sul PC ⚠️

1. **Che i rapporti tecnici non compaiono più** dopo un messaggio di Emi (era
   il sintomo). Fotografare la risposta a «ciao».
2. Che Isola continui a **non** dichiarare azioni non completate: leggere una
   richiesta di un'attività autonoma e vedere se la risposta è prudente.
3. Che il **TAB Azione** mostri ancora tutto come prima (non dovrebbe cambiare:
   legge il motore, non il prompt).
4. Che le **attività H24** restino silenti in chat e che il **saluto di
   ricongiungimento** (0.4.8) funzioni ancora.
5. Che `latest_isola_message()` continui a dare all'audit l'ultimo messaggio di
   Isola (testato qui solo in forma unitaria).

## 6. Vincoli rispettati

- ✅ `isola_pianificatore.py` non toccato · ✅ `_parla_in_chat` non toccato
- ✅ `_salva_resoconto` non toccato (resoconti completi in SQLite, etichetta `Isola`)
- ✅ prompt esterni in `prompts/` non toccati · ✅ struttura della memoria invariata
- ✅ TAB Azione e autonomia H24 invariati
- ✅ intervento non ampliato ad altri problemi (il secondo canale è solo segnalato)
