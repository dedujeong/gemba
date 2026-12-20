import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SKILL = os.path.join(ROOT, "skills", "session-close", "SKILL.md")


def skill():
    with open(SKILL, encoding="utf-8") as f:
        return f.read()


class SessionCloseLeavesTheStoryMapToGembaProduct(unittest.TestCase):
    """The check of the Story Map lives in Gemba Product's story-map and version-close."""

    def test_it_neither_looks_for_nor_runs_the_comparison(self):
        text = skill()
        for word in ("compare_story_map", "Check the Story Map", "Read a whiteboard", "Patch a whiteboard"):
            with self.subTest(word=word):
                self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main()
