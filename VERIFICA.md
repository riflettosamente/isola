# VERIFICA — Separazione: archivio azioni / cronologia conversazionale

**Data:** 16-12-2026 · **Correzione circoscritta applicata · 2 file sorgente**
**Test: 210/210** (30 separazione · 47 passo 6 · 64 passi 1–4 · 69 passo 5 + A + B)
`tsc` ✅ · `build` ✅ · **Nessun test manuale su Windows eseguito.**

> **Archivio.** Risposte precedenti in `docs/VERIFICA_archivio.md`, invariate.
> Anche `isola/ANALISI_riutilizzo_cervello.txt` è stato aggiornato.

---

## 1. Il problema, confermato

| punto | fatto |
|---|---|
| `Conversazione.storia()` | leggeva **tutti** i record SQLite e filtrava **solo per ruolo** → un resoconto (`label="Isola"`) entrava nella cronologia come battuta di Isola |
| `Memoria.rigenera_proiezione()` | inseriva **tutti** i record in `isola_conversazione_ctk.txt` |
| `leggi_conversazione()` (tool) | legge quella proiezione → mostrava i resoconti come conversazione |
| `isola_chat_ponte.latest_isola_message()` | legge quella proiezione → l'**audit di posizione** (passo 3) poteva prendere un resoconto per l'ultimo messaggio di Isola |

## 2. Modifiche — 2 file

**`isola_conversazione.py` `0.5.0 → 0.5.1`**

```diff
  record = self.memoria.messaggi()
+ record = [r for r in record
+           if str(r.get("origine") or "") != "azione"]   # PRIMA di max_storia
  if n > 0:
      record = record[-n:]
```

**`isola_memoria.py` `0.2.2 → 0.2.3`**

```diff
  archivio = self.messaggi()
  totale_sqlite = len(archivio)                # invariato: prova che SQLite è intatto
+ cronologia = [r for r in archivio
+               if str(r.get("origine") or "") != "azione"]
  if limite > 0:
-     selezione = archivio[-limite:]
+     selezione = cronologia[-limite:]
```

Il filtro agisce **solo sul file derivato**: `messaggi()` (la lettura di
SQLite) **non** contiene il filtro — verificato da test. Nessuna `DELETE`,
`UPDATE` o `DROP`.

## 3. Intatto, come richiesto

| cosa | stato |
|---|---|
| tutti i record delle azioni in `isola.db` | ✅ **record identici, testo integro** (test 3a–3d) |
| `registro_azioni()` + contesto operativo nel system prompt | ✅ `RESOCONTO ARCHIVIATO: id=…; stato=…; passi…` |
| `contesto_assenza` (passo 5) | ✅ recupera l'attività autonoma con l'esito, senza ID |
| TAB Azioni, motore azioni, sospensione/riprresa H24 | ✅ invariati |
| Pensieri e passo 6 | ✅ invariati |

**Nota:** questa modifica **revoca la scelta R-D1** («niente filtri su
`origine="azione"` dalla cronologia») che avevo proposto e voi avevate approvato
al passo 5. La revoca è voluta e documentata in `ANALISI_riutilizzo_cervello.txt`.

## 4. Test eseguiti — 210/210 ✅

**`tools/test_separazione.py` — 30 OK** (file nuovo)

| blocco | casi |
|---|---|
| **1 `storia()`** | nessuna riga `origine=azione` · battuta di Emi presente · battuta di Isola presente · ruoli OpenAI `["user","assistant"]` · tetto `max_storia` applicato alle battute vere |
| **2 proiezione** | scritta · **nessun resoconto** · battute presenti · formato `[ts] Etichetta: testo` invariato · `totale_sqlite = 3` |
| **3 SQLite** | stesso numero di record · **record identici** (nessuna cancellazione/migrazione) · resoconto ancora presente · testo integro |
| **4 `registro_azioni()`** | `RESOCONTO ARCHIVIATO: id=…; stato=COMPLETATO; passi completati=3/3` · sintetico, non il rapporto |
| **5 `contesto_assenza`** | attività autonoma recuperata con esito · nessun ID |
| **6 `leggi_conversazione`** | battute **sì**, resoconti **no** |
| **7 ponte** | `latest_isola_message()` torna la battuta vera, **mai** un resoconto → l'audit di posizione non lo legge più come battuta di Isola |
| **8 invarianze** | versioni · filtro in `storia()` e proiezione e **NON** in `messaggi()` · nessuna `DELETE/UPDATE` · H24/Pensieri/passo 6 · `py_compile` 24 file |

**Regressione:** `test_p6` **47** · `test_h24` **64** · `test_p5` **69** → **totale 210**.

**`tsc --noEmit` ✅ · `npm run build` ✅ (1.784 kB) · 27 sorgenti.**

## 5. Criticità riscontrate

1. **`time.monotonic()` è tempo di BOOT.** In un test con finestra `-3600 s`
   su una macchina accesa da meno di un'ora il valore diventa **negativo** e
   `contesto_assenza()` ritorna `""`. In produzione non accade (il valore viene
   da `_ultimo_messaggio`, sempre positivo), ma è un vincolo da ricordare nei
   test: da qui la finestra del test è a 120 s.
2. **La proiezione esistente** contiene ancora i resoconti finché non viene
   riscritta: la rimozione avviene **alla prossima rigenerazione permessa** dal
   guard di digest. Nessuna migrazione manuale dei file, ma fino ad allora
   `leggi_conversazione` e il ponte leggono ancora il vecchio contenuto.
3. **`righe` nel resoconto della proiezione** ora conta solo le battute
   (`righe: 2` con `totale_sqlite: 3`): è coerente con il nuovo significato,
   ma è un valore che cambia rispetto a prima — se qualcosa lo leggesse come
   «quanti record ci sono in SQLite», sbaglierebbe. `totale_sqlite` resta la
   cifra giusta.
4. **Nessun test manuale su Windows**: da verificare che la chat e il ponte
   si comportino come atteso con i resoconti già presenti nei file reali.

## 6. File modificati

| file | versione |
|---|---|
| `isola_conversazione.py` | `0.5.0 → 0.5.1` |
| `isola_memoria.py` | `0.2.2 → 0.2.3` |
| `tools/test_separazione.py` | **nuovo** |
| `isola/ANALISI_riutilizzo_cervello.txt` | aggiornato |

**Non toccati:** pianificatore · Controllore · motore azioni · cognitive engine ·
shell · posizioni · UI Qt · prompt esterni · H24 · passi 5 e 6.

**Nessuna architettura introdotta, nessuna modifica estranea alla separazione.**
