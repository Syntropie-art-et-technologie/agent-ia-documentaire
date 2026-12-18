"""Tests de l'agent documentaire — bibliothèque standard (unittest).

Lancement : python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from agent import DocumentAgent, DocumentIndex
from agent.index import tokenize

ROOT = Path(__file__).resolve().parent.parent


class TestTokenize(unittest.TestCase):
    def test_accents_et_mots_outils(self):
        tokens = tokenize("La résonance est le cœur du système")
        self.assertIn("resonance", tokens)
        self.assertIn("coeur", tokens)
        self.assertNotIn("la", tokens)
        self.assertNotIn("est", tokens)


class TestAgent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = DocumentIndex.from_folder(ROOT / "data" / "exemples")
        cls.agent = DocumentAgent(cls.index)

    def test_index_non_vide(self):
        self.assertGreaterEqual(len(self.index), 8)

    def test_recherche_pertinente(self):
        results = self.agent.retrieve("Quels sont les prix de l'offre automatisation ?")
        self.assertTrue(results)
        self.assertEqual(results[0][0].source, "offre-automatisation.txt")

    def test_reponse_avec_citations(self):
        result = self.agent.answer("Comment les missions sont-elles facturées ?")
        self.assertIn("citations", result)
        self.assertTrue(result["citations"])
        self.assertIn("[", result["answer"])
        for source in result["sources"]:
            self.assertIn("source", source)
            self.assertIn("passage", source)

    def test_question_hors_corpus(self):
        result = self.agent.answer("xyzzy plugh quantumzephyr")
        self.assertEqual(result["citations"], [])

    def test_prompt_contient_le_contexte(self):
        prompt = self.agent.build_prompt("Qu'est-ce que Syntropie ?")
        self.assertIn("Question : Qu'est-ce que Syntropie ?", prompt)
        self.assertIn("[", prompt)  # au moins une citation de passage


if __name__ == "__main__":
    unittest.main()
