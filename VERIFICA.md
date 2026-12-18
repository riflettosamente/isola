# VERIFICA — Regressione degli strumenti dopo le modifiche al Controllore

**Data:** 18-12-2026 · **sola diagnosi: nessun codice, prompt, schema o configurazione modificato · nessun tool_choice forzato · nessuna chiamata LLM aggiunta.**

> **Archivio.** I report precedenti sono in `docs/VERIFICA_archivio.md`, invariati.

---

## 0. Confronto versioni (Git)

| riferimento | valore |
|---|---|
| **prima** | `be2434b` *«Portare la decisione delle azioni nel turno di Isola (#6)»* — è il commit che introduce `_azione_chat_abilitata`/`_richiesta_corrente` |
| **dopo (corrente)** | `248b2d3` *«Correggi escaping delle istruzioni sulle azioni fisiche»* (= HEAD, identico a `isola/`) |
| metodo | `git show be2434b:isola_controllore.py` / `:isola_conversazione.py` confrontati con i file attuali, più `git log -S` su ogni simbolo |

**Commit intermedi rilevanti:** `f5e0dae` (chiarimenti progressivi nel turno) ·
`07f0e2a` (**+`strumenti_consentiti`**) · `4dc800f` (**+blocco di system prompt
sulle azioni fisiche**) · `6b9f248` (contesto completo nei turni interni) ·
`2aa1986` (+370 righe: iniziativa H24 e reazioni sensoriali nel turno) ·
`c849c41` (+295: decisioni progressive nel turno) · `571c00d`, `131e81c`
(gate fra decisioni progressive e chat) · `087c7b8`, `6fbd11f` (**serializzazione
Ponte/turni interni**) · `7bf7ec2`, `4e78966`, `3cf7651` (riprresa AFK).

**Contatori prima/dopo (isola_controllore.py / isola_conversazione.py):**

| simbolo | prima | dopo |
|---|---|---|
| `_azione_chat_abilitata` | 3 | 4 |
| `_richiesta_corrente` | 3 | 4 |
| `contesto_operativo` | 5 | 6 |
| `_voce_isola` (chiamate) | 15 | 9 |
| `threading.Thread` | 8 | **11** |
| `_mx_avanzamento` | 15 | 17 |
| `strumenti_consentiti` (conv.) | **0** | **4** |
| `Decisione ed esecuzione` (conv.) | **0** | **1** |
| `contesto_decisione` (conv.) | 3 | 4 |
| `usa_strumenti`, `MAX_GIRI_STRUMENTI`, `payload.pop`, `tool_calls` | 3/3/1/3 | **3/3/1/3 — invariati** |

---

## 1. Ordine effettivo delle chiamate (ricostruito)

```
finestra Qt  _invia()
  └─ Controllore.invia_in_thread()                      isola_controllore.py:3811
       └─ _inoltra(testo)                               :3670
            ├─ gate/annullamento/episodio (nessun lock intorno a _chat)
            ├─ self._richiesta_corrente = testo         :3759
            ├─ costruzione contesto_operativo[]         :3761-3797
            ├─ self._azione_chat_abilitata = True       :3799
            ├─ self._chat(...)                          :3802 / :3805   ← UNA USCITA
            │    └─ Conversazione.rispondi()            :3580
            │         ├─ strumenti = _elenco_strumenti()  (29 registrati, NESSUN filtro)
            │         ├─ payload["tools"], stream=False
            │         ├─ ciclo: llm.esegui(PRIORITA_CHAT) → _post_json → tool_calls
            │         │        → esegui_strumento() → handler → isola_tool_audit.jsonl
            │         └─ nessuna tool_calls → contenuto narrativo → break
            └─ finally: _azione_chat_abilitata=False; _richiesta_corrente=""  :3807-3808

handler fisici: avvia_azione_fisica → gate a :3258   |   gestisci_chiarimento_attivita → gate a :3354
```

**Verificato:** le **due sole** chiamate `self._chat()` di tutto il modulo stanno
**dopo** il set del flag (`3802, 3805 > 3799`) → nella risposta ordinaria a Emi
il flag è **True**.

---

## 2. Regressioni DIMOSTRATE (dal codice del repo)

| # | regressione | prova |
|---|---|---|
| **D1** | **Durante le narrazioni interne `_voce_isola()` il flag è `False`, ma il payload contiene comunque `avvia_azione_fisica`**: se il modello lo chiama lì, il handler lo **rifiuta** («disponibile solo durante una richiesta chat di Emi») e il modello continua **narrando** | `_voce_isola` (`:3599`) chiama `rispondi(..., solo_isola=True)` **senza** `strumenti_consentiti` → tutti i29 tool; gate a `:3258` con `getattr(..., False)`. Siti: `EPISODE_COMPLETED:1756`, `WAITING_EMI:1774`, `STEP_COMPLETED:1785`, saluto `:2857` |
| **D2** | **Filtraggio incoerente**: i turni interni hanno **1 solo** tool, le narrazioni interne **tutti i29** pur avendo lo stesso flag=False | `strumenti_consentiti` solo a `:1568, :1968, :2115, :2693`; `_voce_isola` non lo passa |
| **D3** | **System prompt cambiato dopo `be2434b`**: + blocco *«[Decisione ed esecuzione delle azioni fisiche]… non sostituire la chiamata con una descrizione narrativa»* (`4dc800f`) e + blocchi `contesto_operativo` («ATTIVITÀ FISICA IN CORSO…», «CHIARIMENTO…», «attività condivisa…») → il contesto visto dal modello non è più quello di prima | `git diff be2434b → HEAD` su `isola_conversazione.py` e `isola_controllore.py:3761-3797` |
| **D4** | **`_richiesta_corrente` è un campo singolo sovrascrivibile** (nessun lock): due turni concorrenti (interno + chat) si sovrappongono e il gate può leggere la richiesta di un altro turno | `:3759` set, `:3807` clear, nessuna sezione critica |
| **D5** | **+3 thread** (`8 → 11`) e 4 nuovi turni interni a **priorità chat** (`2aa1986`, `c849c41`, `087c7b8`, `6fbd11f`): non cancellano la chat (si annullano solo le priorità > CHAT) ma **possono ritardarla in coda** | `threading.Thread` 8→11; `esegui()` annulla solo `priorita > PRIORITA_CHAT` |

**Nota:** D1-D2 spiegano «chiamate narrate ma non eseguite» **per le azioni
fisiche**. Per **`save_visual_note`** il gate non c'è (il suo handler non legge
`_azione_chat_abilitata`) → la causa di quel tool resta **fuori** da D1/D2: vedi §4.

---

## 3. Possibili, ma NON dimostrati

| # | ipotesi | perché non è dimostrata qui |
|---|---|---|
| **P1** | Il modello **non produce `tool_calls`** (o li produce in una posizione non letta da `_post_json:398`) | serve il JSON grezzo della risposta (PC) |
| **P2** | Il **system prompt cambiato (D3)** ha alterato il comportamento del modello, spingendolo a narrare | serve un A/B con lo stesso messaggio (PC) |
| **P3** | I **nuovi thread/turni** (D5) ritardano o interrompono un turno chat in coda | serve il log della coda (PC) |
| **P4** | `max_tokens=1024` **tronca** gli argomenti della chiamata → `json.loads` fallisce → `argomenti={}` → rifiuto | serve `finish_reason` + righe `ERROR` in audit (PC) |
| **P5** | Il turno di `_voce_isola` in cui il tool viene rifiutato si verifica davvero in esecuzione | serve una prova con LM Studio |

---

## 4. Problemi ESCLUSI

| # | escluso | prova |
|---|---|---|
| **E1** | strumento non registrato / schema invalido | payload dinamico: `tools = [avvia_azione_fisica, …]` · 29 registrazioni contate |
| **E2** | `strumenti_consentiti` che toglie i tool dalla chat ordinaria | `_chat()` **non lo passa**; i 4 filtri stanno solo in turni interni (`:1568, :1968, :2115, :2693`) |
| **E3** | flag `False` nella risposta ordinaria a Emi | entrambe le `self._chat()` di `_inoltra` sono **dopo** il set (`3802/3805 > 3799`) |
| **E4** | `_post_json` perde `tool_calls` nel formato standard | `:398` passa l'oggetto **intero** (id, nome, argomenti) |
| **E5** | `save_visual_note` bloccata dal flag | il suo handler è nel modulo del tool: **non legge** `_azione_chat_abilitata` |
| **E6** | flag/lock non rilasciati | `try/finally` a `:3807-3808` |
| **E7** | annullamento reciproco fra chat e turni interni | `esegui()` annulla solo `priorita > PRIORITA_CHAT`; i turni interni sono a priorità chat → **si accodano, non si annullano** |
| **E8** | il ciclo dei tool strutturalmente cambiato | `usa_strumenti`, `MAX_GIRI_STRUMENTI`, `payload.pop`, `tool_calls`: conteggi **identici** prima/dopo |

---

## 5. Test minimi necessari per confermare la causa

| # | test | dove | discrimina |
|---|---|---|---|
| **T1** | JSON **grezzo** della risposta al messaggio «Isola, vai in Cucina…» | **PC** | `tool_calls` assente → **P1**; in `choices[0].tool_calls` → P1 (posizione) |
| **T2** | handler `avvia_azione_fisica` con `_azione_chat_abilitata=False` → atteso `{"avviata": false, "motivo": "…solo durante una richiesta chat…"}`; con `True` → prosegue nella validazione | unit, eseguibile **ora** | **conferma D1** |
| **T3** | `_inoltra` imposta e azzera il flag attorno a **entrambe** le `_chat` | unit, ora | integrità di E3 |
| **T4** | payload di un turno chat → contiene **tutti e 29** gli strumenti | unit, ora (già fatto in parte) | conferma E1/E2 |
| **T5** | turno `_voce_isola` con il flag False + tool fisico nel payload → il handler rifiuta | unit, ora | **conferma D1/D2** |
| **T6** | `isola_tool_audit.jsonl` della sessione reale: righe per `avvia_azione_fisica` e `save_visual_note` | **PC** | assente → P1 · `ERROR` → P4 |

---

## 6. Proposta (solo perché esiste una causa plausibile documentata)

**Causa plausibile per le azioni fisiche:** D1 + D2 (il tool viene **offerto** in
turni dove il gate lo **rifiuta**) affiancata da D3 (prompt cambiato).
**Causa plausibile per `save_visual_note`:** resta P1/P2 (modello o parser), non
toccata da D1-D5.

Soluzione proposta, **in ordine, da approvare prima di applicarla**:

1. **Allineare l'offerta allo stato del flag** (1 riga per chiamata): nei turni
   con flag `False` (`_voce_isola`) passare `strumenti_consentiti` **senza** i
   tool fisici — così il modello non riceve più uno strumento che verrà rifiutato.
   Alternativa equivalente: nei due gate restituire un motivo **leggibile dal
   modello** (oggi è una frase chiusa) e registrarlo in audit.
2. Per P1/P2: procedere con **B1** (leggere `tool_calls` in entrambe le
   posizioni) e **B2** (`max_tokens` dedicato con i tool) della sez. 8 precedente.
3. Per P4: verificare `finish_reason` e le righe `ERROR` dell'audit.

**Non proposto:** `tool_choice` forzato, un secondo decisore, chiamate LLM
aggiuntive, modifiche a `plan_action`, al movore del movimento o alla memoria.

---

## 7. Limiti

1. Diagnosi **statica + confronto Git + payload dinamico**: **nessuna** prova con
   LM Studio, finestra o PC di Emi → P1-P5 restano aperti.
2. Il confronto usa `be2434b` come «prima»: se le modifiche al Controllore che
   intendi sono **precedenti** a quel commit, i commit da riesaminare sono
   `2aa1986`, `c849c41`, `f5e0dae` (tutti elencati in sez. 0).
3. Nessun file sorgente, prompt, schema o configurazione modificato in questa fase.

---

## 8. Stato

**Diagnosi consegnata: 5 regressioni dimostrate (D1-D5), 5 ipotesi aperte
(P1-P5), 8 problemi esclusi (E1-E8), 6 test minimi (T1-T6). Nessuna soluzione
applicata: si procede solo dopo la conferma di T1/T5.**
