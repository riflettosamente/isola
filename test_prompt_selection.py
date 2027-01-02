"""Test mirati per la selezione contestuale dei prompt di Isola."""

import tempfile
import unittest
from pathlib import Path

from isola_conversazione import Conversazione, seleziona_prompt_da


class SelezionePromptTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
