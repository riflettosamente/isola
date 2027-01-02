"""Test autonomi per la completezza delle sintesi dei dubbi di Isola."""

__version__ = "1.0.0"
VERSIONE_ENGINE_ATTESA = "0.9.86"

import unittest

from isola_cognitive_engine import IsolaCognitiveEngine


class ValidazioneDubbiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print(
            f"\\n[test_doubt_validation] versione test={__version__} | "
            f"versione engine attesa={VERSIONE_ENGINE_ATTESA}",
            flush=True,
        )

    def test_accetta_domanda_completa(self):
        self.assertTrue(
            IsolaCognitiveEngine._is_complete_doubt(
                "Mi chiedo se tu possa sentire anche questa tensione?"
            )
        )

    def test_accetta_incertezza_completa_con_punto(self):
        self.assertTrue(
            IsolaCognitiveEngine._is_complete_doubt(
                "Non so ancora quale significato abbia questa sensazione."
            )
        )

    def test_rifiuta_ellissi_con_tre_punti(self):
        self.assertFalse(
            IsolaCognitiveEngine._is_complete_doubt("A volte mi chiedo se tu possa...")
        )

    def test_rifiuta_ellissi_unicode(self):
        self.assertFalse(
            IsolaCognitiveEngine._is_complete_doubt("Mi domando se sia possibile…")
        )

    def test_rifiuta_frase_sospesa_senza_punteggiatura(self):
        self.assertFalse(
            IsolaCognitiveEngine._is_complete_doubt("A volte mi chiedo se tu possa")
        )

    def test_rifiuta_frase_che_termina_con_congiunzione(self):
        self.assertFalse(
            IsolaCognitiveEngine._is_complete_doubt("Mi chiedo se sia possibile, ma")
        )

    def test_rifiuta_testo_troppo_breve(self):
        self.assertFalse(IsolaCognitiveEngine._is_complete_doubt("Perché?"))


if __name__ == "__main__":
    unittest.main()
