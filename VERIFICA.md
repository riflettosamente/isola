# VERIFICA — Regressione strumenti: test T2-T5, concorrenza e confronto Git

**Data:** 18-12-2026 · **21 verifiche eseguite, 0 FAIL · nessun codice, prompt, schema o configurazione modificato · nessuna soluzione applicata.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.
> Nuova suite: `tools/test_diagnosi_tool.py`.

---

## 0. Confronto Git — nota preliminare sul commit richiesto

**`7e08b9` NON ESISTE.** Ricerca effettuata su:

| dove | esito |
|---|---|
| `isola` — tutti i commit (`git log --all`, **259 commit**, 7 branch: `main`, `architettura/mente-corpo-ingresso-chat`, `fix/memoryvision-jfif`, `fix/memoryvision-routing`, `fix/tab-azioni-decisione-unica`, `refactor/decisione-azioni-nella-chat`, `refactor/validazione-piani-pura`) | **non trovato** |
| `git cat-file -t 7e08b9` (anche per prefisso parziale) | `Not a valid object name` |
| `BACKUP_ISOLA` (tutti i rami) | **non trovato** |

**Sostituto usato (il più vicino disponibile):** `9590128` *«Estrarre la
validazione pura dei piani (#5)»* = **`be2434b~1`**, cioè letteralmente la
versione precedente a `be2434b`. Da `9590128` a HEAD ci sono **61 commit**.

| riferimento | valore |
|---|---|
| prima | `9590128` (= `be2434b~1`) |
| modifica chiave | **`be2434b`** *«Portare la decisione delle azioni nel turno di Isola (#6)»*: `isola_controllore.py` **481 righe riscritte** (269+ / 322−), `isola_customtkinter.pyw` +58, nuovo `docs/VERIFICA_MENTE_CORPO_CHAT.md` |
| dopo (corrente) | `248b2d3` = HEAD = `isola/` |

---

## 1. Test eseguiti — `tools/test_diagnosi_tool.py`: **21 OK, 0 FAIL**

| blocco | verifica | esito |
|---|---|---|
| **T2a** | `avvia_azione_fisica` con `_azione_chat_abilitata=False` | **rifiuto**: `{"avviata": false, "motivo": "Lo strumento è disponibile solo durante una richiesta chat di Emi."}` |
| **T2b** | con flag `True` il gate **non scatta** (si entra nel corpo del metodo) | **OK** |
| **T3a** | `_inoltra` → **entrambe** le `self._chat()` con flag `True` e `_richiesta_corrente` corretta | **OK** |
| **T3b** | due turni concorrenti sullo stesso Controllore → `_richiesta_corrente` **sovrascritto** durante il turno | **OK** — osservato: da `("messaggio lungo di Emi", True, "messaggio lungo di Emi")` a `("dopo", False, "ALTRO_TURNO")` |
| **T3c** | il flag diventa `False` mentre il primo turno è ancora in corso | **OK** |
| **T4a** | payload di un turno chat → **tutti** gli strumenti (`avvia_azione_fisica`, `save_visual_note`, `check_visual_memories`) | **OK** |
| **T4b** | nessun filtro (`strumenti_consentiti` assente) e turno eseguito | **OK** |
| **T4c** | system prompt con il blocco sulle azioni fisiche | **OK** |
| **T5a-c** | `_voce_isola` **non** imposta il flag, **non** passa `strumenti_consentiti`, chiama `rispondi(..., solo_isola=True)` | **OK** |
| **T5d** | con flag `False` il handler fisico viene rifiutato (la scena di `_voce_isola`) | **OK** |
| **T5e** | i siti di `_voce_isola` sono narrativi | **OK** |
| **C1a-c** | **stessa istanza di `Conversazione` su 2 thread**: nessuna eccezione, ogni risposta alla propria richiesta, strumenti intatti | **OK** |
| **C2a-e** | **coda `IsolaLLM`**: 6 thread · **mai 2 richieste in parallelo (max=1)** · payload **invariati** (confronto profondo) · 6 risposte = gli echi delle 6 richieste · messaggi dei payload non riscritti | **OK** |

---

## 2. Risposte alle quattro domande

### 2.1 `_voce_isola()` può ricevere e tentare di usare `avvia_azione_fisica` con il flag `False`?

**SÌ (dimostrato).**
- `_voce_isola` (`isola_controllore.py:3599`) chiama `Conversazione.rispondi(..., solo_isola=True)` **senza** `strumenti_consentiti` → **tutti gli strumenti registrati finiscono nel payload** (T5b/T5c).
- Nel suo corpo **non compare mai** `_azione_chat_abilitata = True` (T5a) → il flag resta `False`.
- Con flag `False` il handler restituisce **rifiuto** (T2a/T5d): la chiamata *viene tentata* e *respinta*, non eseguita.
- Siti narrativi: `EPISODE_COMPLETED` (`:1756`), `WAITING_EMI` (`:1774`), `STEP_COMPLETED` (`:1785`), saluto di ricongiungimento (`:2857`).

→ **Conseguenza:** in quei turni il modello **può** chiamare uno strumento fisico che verrà rifiutato: è il meccanismo di **D1/D2**.

### 2.2 Due turni concorrenti possono sovrascrivere `_richiesta_corrente` o interferire con il flag?

**SÌ (dimostrato, T3b/T3c).** `_richiesta_corrente` (`:3759`) e `_azione_chat_abilitata` (`:3799`) sono **campi singoli senza lock**; il `finally` (`:3807-3808`) li azzera alla **fine** del proprio turno. Nella prova, mentre il primo turno era dentro `_chat`, un secondo turno ha scritto `ALTRO_TURNO` e ha azzerato il flag: il primo ha osservato `("dopo", False, "ALTRO_TURNO")`. Il gate (`:3258`, `:3354`) legge quindi un valore che **può appartenere a un altro turno**.

### 2.3 La stessa istanza di `Conversazione` può essere usata da più thread?

**SÌ, senza errori e senza incrocio nelle prove (C1a-C1c).** Due thread sullo stesso oggetto: nessuna eccezione; ogni `rispondi()` restituisce esito vero; i payload sono distinti; `self.strumenti` resta invariato. Perché regge: `rispondi()` costruisce `messaggi`/`payload` **locali**, `self.strumenti` è in lettura, la scrittura passa da `memoria` (lock rientrante su SQLite). **Limite:** il test copre 2 thread × 1 turno con LLM finto — non prova l'intera catena (storia + proiezione + prompt cache) sotto carico reale.

### 2.4 La coda di `IsolaLLM` serializza senza alterare nulla?

**SÌ (C2a-C2e).** 6 thread, `stream=False` (il percorso dei tool):
- **mai due richieste in parallelo** (`max parallelo = 1`, contatore nel fake);
- **payload identici** al confronto profondo pre/post;
- **6 risposte = gli echi delle 6 richieste**, nessun incrocio;
- **messaggi dei payload non riscritti** durante il giro.

**Limite:** coperto solo il percorso **non-streaming** (`_post_json`); `_post_stream` (chat senza tool) non è stato esercitato in questa prova.

---

## 3. Attribuzione delle regressioni ai commit

Poiché `7e08b9` non esiste, il confronto è su `9590128` (= `be2434b~1`).

| regressione | commit introduttivo | righe/simboli |
|---|---|---|
| **D1** — gate che rifiuta lo strumento fisico nei turni con flag `False` | **`be2434b`** (diff: `+if not getattr(self, "_azione_chat_abilitata", False):` nel handler; riscrittura di 481 righe in `isola_controllore.py`) | gate `:3258`, `:3354`; flag `:3799`, `:3807` |
| **D2** — offerta incoerente (`_voce_isola` offre tutti i tool con flag `False`) | **`be2434b`** (nato il flag) + **assenza** di un filtro in `_voce_isola`, mai introdotto dai commit successivi | `_voce_isola:3599`, nessun `strumenti_consentiti` |
| **D3** — system prompt cambiato (blocco «[Decisione ed esecuzione delle azioni fisiche]») | **`4dc800f`** *«Rendi esplicito il passaggio dalla decisione fisica al tool»* — **dopo** `be2434b` (`git log -S` lo indica come unico commit che lo introduce) | `isola_conversazione.py:316` |
| **D4** — `_richiesta_corrente` campo singolo sovrascrivibile | **`be2434b`** (`+self._richiesta_corrente = testo`, `+self._azione_chat_abilitata = True`, nessun lock) | `:3759`, `:3799`, `:3807` |
| **D5** — +3 thread e 4 turni interni a priorità chat | **`c849c41`/`0481594`** (decisioni progressive nel turno), **`2aa1986`** (iniziativa H24 + percezioni nel turno), **`087c7b8`/`6fbd11f`** (serializzazione), **`07f0e2a`** (+`strumenti_consentiti`), **`71b413d`** (rimuove l'ingresso H24 legacy `richiedi_iniziativa`) | `threading.Thread` 8→11; filtri `:1568, :1968, :2115, :2693` |
| (nota) | **`71b413d`** spiega il crash delle nostre suite (`CicloPonte` senza `richiedi_iniziativa`) | — |

**Se `7e08b9` è un commit di un branch non pubblicato**, va fornito (clone o
hash completo): finché non esiste, l'attribuzione resta quella sopra.

---

## 4. Sintesi: dimostrato vs ipotesi

**Dimostrato (eseguito qui):** D1 (rifiuto del gate con flag `False`) · D2
(offerta senza filtro in `_voce_isola`) · D4 (sovrascrizione del campo fra turni
concorrenti) · T4 (nessun filtro nella chat ordinaria) · C1 (istanza
`Conversazione` condivisa sicura) · C2 (coda `IsolaLLM` serializzata e non
alterata). **D3 e D5** sono **fatti di codice** (commit e conteggi), ma il loro
**effetto sul comportamento del modello** resta un'ipotesi.

**Ipotesi aperte (non provate):** P1 il modello non produce `tool_calls` · P2 il
prompt cambiato (D3) altera il comportamento · P3 i nuovi thread ritardano la coda
(chat) · P4 `max_tokens=1024` tronca gli argomenti · P5 il rifiuto di D1 si
verifica in esecuzione reale. Tutte richiedono il PC.

**Esclusi:** registrazione strumenti · filtro `strumenti_consentiti` sulla chat
ordinaria · flag `False` nella risposta ordinaria a Emi · perdita di `tool_calls`
nel formato standard · blocco di `save_visual_note` (non legge il flag) ·
rilascio del flag (`try/finally`) · annullamento reciproco chat/turni interni ·
struttura del ciclo dei tool.

**Per `save_visual_note`:** D1-D5 **non** lo spiegano (il suo handler non legge
il flag). La causa resta **P1/P2** (modello o posizione dei `tool_calls`).

---

## 5. Soluzioni

**Nessuna applicata**, come richiesto. Le proposte della sezione precedente (B1
`tool_calls` in entrambe le posizioni, B2 `max_tokens` dedicato, allineamento
dell'offerta al flag) restano **in attesa** della conferma di **P1/P5** (JSON
grezzo + audit della sessione reale su PC).

---

## 6. Limiti

1. Tutte le prove sono con **oggetti finto/LLM finto**: **nessuna** con LM Studio,
   finestra o PC di Emi → P1-P5 aperti.
2. `7e08b9` **irreperibile**: confronto fatto su `9590128` (`be2434b~1`).
3. La concorrenza è stata esercitata con 2 thread (Controllore) e 6 thread
   (`IsolaLLM`): copre l'interleaving, non il carico reale.
4. `tools/test_condivisa`, `test_afk`, `test_problemi`, `test_h24`, `test_p6`
   restano **non allineati** al codice importato (crash su `richiedi_iniziativa` /
   `AFK_SYSTEM_PROMPT`, asserzioni di versione): è la lacuna già documentata,
   **non una nuova regressione**.

---

## 7. Stato

**Diagnosi completata: 21/21 verifiche eseguite (T2, T3, T4, T5, C1, C2), 4
risposte fornite con riferimenti a file e righe, attribuzione delle regressioni a
`be2434b` / `4dc800f` / `c849c41`-`2aa1986`-`087c7b8`-`6fbd11f`-`07f0e2a`-`71b413d`,
distinzione fra dimostrato e ipotesi. Nessuna soluzione applicata, nessun codice
modificato.**
