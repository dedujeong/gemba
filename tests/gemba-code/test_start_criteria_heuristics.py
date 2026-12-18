import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
HEURISTICS = os.path.join(ROOT, "skills", "start", "references", "criteria-heuristics.md")

# Each heuristic with a phrase of its question.


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class CriteriaHeuristics(unittest.TestCase):
    def setUp(self):
        self.text = read(HEURISTICS)


    def test_is_written_in_english(self):
        self.assertIsNone(re.search(r"[¿¡áéíóúñÁÉÍÓÚÑ]", self.text))


if __name__ == "__main__":
    unittest.main()
