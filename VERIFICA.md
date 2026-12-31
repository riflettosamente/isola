# VERIFICA — Stato aggiornato (31-12-2026)

**Snapshot sorgenti:** Passaggio 230, storico persistente Ricerca Web.
**Ultimo passaggio codice:** Passaggio 230.

## Passaggio 230 — storico persistente della Ricerca Web (31-12-2026)

- `isola_ricercatore.py` **0.1.8**: aggiunge `storico(limite=15)`, lettura in sola lettura dell'archivio JSONL. Ricostruisce esclusivamente record `record_type == "ricerca_web_event"` con `session_id` e `RICERCA_AVVIATA`; raggruppa gli eventi in ordine, riallinea `utilizzo_previsto` a `utilizzo`, ricostruisce pensieri, ricerche, fonti, pagine, valutazioni e osservazioni. Le sessioni senza `RICERCA_CONCLUSA` risultano `INTERROTTA`. Non modifica `self._sessione` né riscrive il file.
- `isola_finestra_qt_modificato.py` **1.8.99**: aggiunge un selettore compatto `Attuale` + ultime 15 sessioni. All'avvio seleziona la ricerca attiva, se presente, altrimenti l'ultima sessione salvata. La selezione storica resta ferma quando inizia una nuova ricerca live; la sessione attiva resta disponibile sotto `Attuale`. Le sessioni interrotte sono etichettate e non vengono riprese.
- Il menu esclude l'ID della sessione live dal gruppo storico, evitando una seconda voce che la classificherebbe prematuramente come interrotta. Le sessioni prive di evento iniziale non vengono mostrate.
- Nessuna modifica a Shell, Conversazione, Controllore, strumenti di Gemma4, prompt o ciclo cognitivo.

File e versioni: `isola_ricercatore.py` **0.1.8**; `isola_finestra_qt_modificato.py` **1.8.99**.

Verifiche statiche testuali e refetch GitHub `main`. Non eseguiti `py_compile`, `ast.parse`, test automatici, test su JSONL runtime locale, UI o runtime Windows/PySide6/LM Studio.

