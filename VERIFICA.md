# VERIFICA — Chiusura della race sulla ripresa (Parte A)

**Data:** 16-12-2026 · **Correzione applicata · `isola_controllore.py 0.6.1 → 0.6.2`**
**Regressione completa: 64/64** (passi 1, 2, 2b, 3, 4 + race)
`tsc` ✅ · `build` ✅ · **Fermo qui: passo 5 non iniziato.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.

---

## 1. La race: confermata

Avevate ragione. Il controllo stava **fuori** dal lock:

```
thread "isola-ripresa"                     thread invio
─────────────────────                      ────────────
rileva 60 s di silenzio ✓
                                           segnala_attivita_chat()
                                             _ultimo_messaggio = ora
                                             _messaggio_arrivato = ora   ← latch
                                             _sospendi_se_autonomo() → ASPETTA il lock
_libera_sospensione() → PRENDE il lock
  azzera il latch
  _sospeso = False        ← RIATTIVA
                                           …entra, ma è troppo tardi
```

L'episodio ripartiva **nonostante il nuovo messaggio**, e il latch veniva
cancellato.

## 2. Correzione — controllo e rilascio nella stessa sezione critica

`_libera_sospensione()` accetta ora `verifica_messaggio: bool = False`:

```python
with self._mx_avanzamento:
    if verifica_messaggio and (
            self.cognizione.chat_attiva
            or time.monotonic() - self._ultimo_messaggio < ATTESA_RIPRESA_S):
        LOGGER.info("ripresa rimandata: e' arrivato un messaggio di Emi …")
        return                      # ESCA senza toccare nessun campo
    … compensa la scadenza …
    self._messaggio_arrivato = 0.0
    self._sospeso = False
```

- **Atomicità:** il controllo dei 60 s e la liberazione stanno **entrambi**
  dentro `_mx_avanzamento`. Se il messaggio è arrivato, si esce **prima** di
  toccare qualsiasi campo → **resta sospeso, latch intatto**.
- **Perché il controllo vede il messaggio:** `segnala_attivita_chat()`
  aggiorna `chat_attiva` e `_ultimo_messaggio` **prima** di prendere
  `_mx_avanzamento` (il latch è ancora più in anticipo, è lock-free). Chi entra
  nel lock dopo vede tutto.
- **Nessun lock nuovo, nessun ordine nuovo:** solo `_mx_avanzamento`, già usato
  in altri due punti — **sempre 3 occorrenze**, verificato.

**Dove si usa `verifica_messaggio=True`:**
- percorso **`riprendi`** di `_applica_esito_ripresa()` (il controllo esterno è
  stato **rimosso**: un solo arbitro, dentro il lock)
- ramo **«pianificatore assente»** di `_valuta_ripresa_autonoma()` (stesso
  percorso `riprendi`)

**Dove NO, e resta immediato:**
- **`abbandona`** → `_libera_sospensione()` senza verifica: **invariato, C-4**
  (annullato anche con un messaggio appena arrivato)
- i rami degenerati (nessun episodio, `requester != "isola"`, episodio
  terminato): non c'è nulla da tenere sospeso.

## 3. Test — la interleaving esatta, deterministica

**R1 (la race ricostruita):** lock preso dal test → thread che chiama
`_libera_sospensione(verifica_messaggio=True)` **resta in attesa** (evento non
alzato, thread vivo) → **nel frattempo arriva il messaggio** (`chat_attiva`,
 `_ultimo_messaggio`, latch) → rilascio del lock → esito:

- **episodio RESTA SOSPESO** ✅
- **LATCH NON CANCELLATO** ✅
- `_sospeso_da` invariato (la durata della sospensione non si perde) ✅
- thread termina senza errore ✅

**Controlli:**
- **R2** senza nuovo messaggio → liberato, latch a 0, scadenza compensata (30 s
  restanti sul passo) ✅
- **R3** nessun blocco permanente: rifiutato a 0 s → rifiutato a 10 s →
  **liberato a 61 s** ✅
- **R4** `abbandona` **subito**, anche col messaggio appena arrivato →
  `ANNULLATO`, sospensione sciolta ✅
- **R5** il percorso `riprendi` passa davvero dal controllo atomico: con
  messaggio fresco resta sospeso, con 61 s si libera ✅
- **R6** invarianze: `0.6.2` · guard dentro il lock · **3 lock** ·
  `verifica_messaggio=True` in **esattamente 2** chiamate e **0** nella branca
  `abbandona` · gate/saluto/resoconti/H24/Fase 1 · `py_compile` 24 file ✅

**Totale suite race: 27/27.**

## 4. Regressione completa ✅ — 64/64

| blocco | test |
|---|---|
| **Passo 1** (13) | sanitize · ritorno · prompt proprio · argomenti · budget/lock · `None` sui tre modi di fallire · divieto ID/dialoghi · metodi precedenti |
| **Passi 2/2b** (13) | sospeso al messaggio · `_sospeso_da` invariato · R-P5 · terminato · 5 tick fermi · decisioni progressive libere · **compensazione 60 s** · episodio di Emi completa e parla · invio bloccato sul lock · lock in 3 punti · **500 tick dopo l'arrivo senza `begin`** |
| **Passo 3** (14) | gate 60 s · prenotazione/rilascio · `finally` · `riprendi` · `abbandona` · `None` · invalido · eccezione · pianificatore assente · R-P5 |
| **Passo 4** (13) | `emi_attivo` (4) · porta unica (2) · corsa lunga + `finally` (2) · rumore con stimolo presente/assente (2) · `_emi_attivo` in 2 punti · percorso Emi senza guard · nessun `emi_attivo` in `_percezione_e_movimento` |
| **Race** (7) | R1–R3 |
| **Invarianze** (4) | versioni `0.11.4`/`0.6.2`/`1.3.2` · `verifica_messaggio` in 2 punti · funzioni intatte · latch + 3 lock · `py_compile` |

**`tsc --noEmit` ✅ · `npm run build` ✅ (1.749 kB) · 27 sorgenti.**

*Note sui test:* tre tentativi sono falliti per **bug dei test**, non del codice —
e li elenco perché si possano controllare:
(1) l'evento di fine era posizionato **prima** della chiamata, non dopo;
(2) provavo il rifiuto con silenzio vecchio invece che con un messaggio
appena arrivato;
(3) il fake `Azioni` aveva `status="IN_CORSO"` di default, quindi
`_episodio_attivo()` rifiutava la richiesta di iniziativa — **comportamento
corretto del codice**, caso sbagliato nel test.

## 5. Cosa NON è cambiato

- **`abbandona` immediato** (C-4) — non toccato, testato in R4.
- **Motore delle azioni** — nessuna riga.
- **Ricongiungimento** — nessuna modifica (il rumore resta senza soglia).
- **R-P5** — episodi `requester="emi"` fuori da tutto.
- **Fase 1, Fase 3, memoria, resoconti, TAB Azioni, UI Qt, prompt esterni** —
  intatti (testati nelle invarianze).

## 6. Limiti residui

1. **Residuo già documentato (Parte A precedente):** un passo **già dentro**
   `complete_current_step()` quando il messaggio arriva viene concluso — non
   interrompibile senza toccare il motore. La finestra della race qui trattata
   era un'altra (fra controllo e rilascio) ed è **chiusa**.
2. **Finestra residua, dimensionata:** se il thread di invio non ha *ancora*
   cominciato `segnala_attivita_chat()` quando il rilascio avviene, il rilascio è
   legittimo e l'invio **risospende subito** (il lock è lo stesso). Resta solo la
   possibilità che un singolo passo si inserisca fra le due acquisizioni — la
   stessa classe del residuo 1, e **auto-guariente** perché la sospensione
   segue comunque.
3. **`ATTESA_RIPRESA_S = 60 s`** resta un valore iniziale, non misurato.

## 7. In attesa

**Passo 5 — contesto dell'assenza**: `contesto_assenza()` + `da_ts` in
`Memoria.messaggi()` + il blocco in `system_prompt()`, perché Isola possa
raccontare — **se lo ritiene** — ciò che ha fatto durante l'assenza di Emi.

**Mi fermo qui.** In attesa della vostra verifica.
