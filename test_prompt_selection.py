"""Test mirati per la selezione contestuale dei prompt di Isola.

Versione del test: 1.0.1.
Versione verificata di isola_conversazione.py nel branch Passaggio 296: 0.5.97.
"""

__version__ = "1.0.1"
VERSIONE_CONVERSAZIONE_ATTESA = "0.5.97"

import tempfile
import unittest
from pathlib import Path

from isola_conversazione import (
    Conversazione,
    _contesto_visivo_richiesto,
    _contesto_web_richiesto,
    _separa_contesto_dinamico,
    _aggiungi_istruzione_system,
    carica_prompt_da,
    seleziona_prompt_da,
)


class SelezionePromptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print(
            f"\n[test_prompt_selection] versione test={__version__} | "
            f"versione isola_conversazione attesa={VERSIONE_CONVERSAZIONE_ATTESA}",
            flush=True,
        )
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.cartella = Path(self.temp.name)
        for nome, testo in (
            ("01_identita.txt", "IDENTITA"),
            ("02_corpo.txt", "CORPO"),
            ("03_strumenti.txt", "STRUMENTI"),
            ("04_statuto.txt", "STATUTO"),
            ("05_casa.txt", "CASA"),
            ("06_punteggi.txt", "PUNTEGGI"),
            ("07_giardino.txt", "GIARDINO"),
            ("08_estensione.txt", "ESTENSIONE"),
        ):
            (self.cartella / nome).write_text(testo, encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_base_conserva_i_prompt_fondativi_e_ignora_i_moduli_opzionali(self):
        esito = seleziona_prompt_da(self.cartella)
        self.assertEqual(
            esito["file"],
            [
                "01_identita.txt",
                "02_corpo.txt",
                "04_statuto.txt",
                "06_punteggi.txt",
                "08_estensione.txt",
            ],
        )
        self.assertNotIn("STRUMENTI", esito["testo"])
        self.assertNotIn("CASA", esito["testo"])
        self.assertNotIn("GIARDINO", esito["testo"])

    def test_include_solamente_i_moduli_richiesti(self):
        esito = seleziona_prompt_da(self.cartella, includi=("03", "07"))
        self.assertIn("STRUMENTI", esito["testo"])
        self.assertIn("GIARDINO", esito["testo"])
        self.assertNotIn("CASA", esito["testo"])
        self.assertIn("STATUTO", esito["testo"])



    def test_prefissi_selettivi_senza_zero_iniziale(self):
        (self.cartella / "3_strumenti.txt").write_text(
            "STRUMENTI SENZA ZERO", encoding="utf-8"
        )
        base = seleziona_prompt_da(self.cartella)
        self.assertNotIn("STRUMENTI SENZA ZERO", base["testo"])
        selettivo = seleziona_prompt_da(self.cartella, includi=("03",))
        self.assertIn("STRUMENTI SENZA ZERO", selettivo["testo"])

    def test_lettura_utf8_bom_e_utf16(self):
        (self.cartella / "09_utf8_bom.txt").write_bytes(
            b"\xef\xbb\xbf" + "TEST UTF8".encode("utf-8")
        )
        (self.cartella / "10_utf16.txt").write_bytes(
            b"\xff\xfe" + "TEST UTF16".encode("utf-16-le")
        )
        esito = carica_prompt_da(self.cartella, forza=True)
        self.assertFalse(esito["errore"])
        self.assertIn("TEST UTF8", esito["testo"])
        self.assertIn("TEST UTF16", esito["testo"])

    def test_istruzioni_turno_condividono_il_system_iniziale(self):
        messaggi = [
            {"role": "system", "content": "DNA"},
            {"role": "user", "content": "Ciao"},
        ]
        _aggiungi_istruzione_system(messaggi, "Istruzione A")
        _aggiungi_istruzione_system(messaggi, "Istruzione B")
        self.assertEqual(
            [m["role"] for m in messaggi].count("system"), 1
        )
        self.assertIn("Istruzione A", messaggi[0]["content"])
        self.assertIn("Istruzione B", messaggi[0]["content"])

    def test_cartella_prompt_mancante_restituisce_errore(self):
        esito = carica_prompt_da(self.cartella / "inesistente", forza=True)
        self.assertTrue(esito["errore"])
        self.assertEqual(esito["testo"], "")

    def test_chat_ordinaria_non_carica_moduli_speciali(self):
        conversazione = Conversazione.__new__(Conversazione)
        self.assertEqual(
            conversazione._prompt_contestuali("Come stai?", "chat", False),
            (),
        )

    def test_contesto_web_attiva_strumenti_e_percezione(self):
        conversazione = Conversazione.__new__(Conversazione)
        self.assertEqual(
            conversazione._prompt_contestuali(
                "Puoi verificare questa ricerca Web?", "chat", False
            ),
            ("03",),
        )
        self.assertEqual(
            conversazione._prompt_contestuali(
                "Chi è Ada Lovelace?", "chat", False
            ),
            ("03",),
        )

    def test_contesto_giardino_e_casa_seleziona_i_moduli_corretti(self):
        conversazione = Conversazione.__new__(Conversazione)
        self.assertEqual(
            conversazione._prompt_contestuali(
                "Vorrei creare una suggestione nel Giardino",
                "chat", False,
            ),
            ("07",),
        )
        self.assertEqual(
            conversazione._prompt_contestuali(
                "Spostati in cucina", "chat", False,
            ),
            ("05",),
        )
        self.assertEqual(
            conversazione._prompt_contestuali(
                "Rimani nel giardino d'inverno", "chat", False,
            ),
            ("05",),
        )

    def test_la_cache_si_invalida_quando_cambia_un_file(self):
        primo = seleziona_prompt_da(self.cartella)
        self.assertNotIn("CASA", primo["testo"])
        (self.cartella / "05_casa.txt").write_text(
            "CASA AGGIORNATA", encoding="utf-8"
        )
        secondo = seleziona_prompt_da(self.cartella, includi=("05",))
        self.assertIn("CASA AGGIORNATA", secondo["testo"])

    def test_contesto_web_riconosce_url_preferiti_e_dati_aggiornati(self):
        for testo in (
            "Apri https://example.com/articolo",
            "Cerca il mio bookmark salvato",
            "Che tempo farà domani?",
            "Quali sono le ultime novità?",
        ):
            self.assertTrue(_contesto_web_richiesto(testo), testo)

    def test_contesto_visivo_riconosce_file_e_followup(self):
        self.assertTrue(_contesto_visivo_richiesto("Guarda tramonto.jpg"))
        self.assertTrue(_contesto_visivo_richiesto("Riguardala meglio", True))
        self.assertFalse(_contesto_visivo_richiesto("Riguardala meglio", False))

    def test_followup_riguardala_aggancia_ultima_immagine_memoryvision(self):
        conversazione = Conversazione.__new__(Conversazione)
        self.assertTrue(conversazione._messaggio_riferisce_immagine("Riguardala meglio"))
        self.assertTrue(conversazione._messaggio_riferisce_immagine("Puoi riguardarla?"))

    def test_separazione_prompt_usa_marker_strutturale_senza_fallire(self):
        marker = "\n\n[[ISOLA_CONTESTO_DINAMICO]]\n\n"
        self.assertEqual(
            _separa_contesto_dinamico("DNA stabile" + marker + "dato variabile"),
            ("DNA stabile", "dato variabile"),
        )
        self.assertEqual(_separa_contesto_dinamico("DNA senza marker"), ("DNA senza marker", ""))



if __name__ == "__main__":
    unittest.main()
