import os
import re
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


    def test_the_handoff_has_no_story_map_section(self):
        template = skill().split("```", 2)[1]
        self.assertNotIn("## Story Map", template)
        self.assertNotIn("Checked:", template)



class GembaCodeNamesNoFileOfGembaProduct(unittest.TestCase):
    """Gemba Code depends on no file of Gemba Product: a skill or a reference that points to one breaks when Gemba Product is missing or moves it."""

    POINTERS = re.compile(r"gemba-product/|compare_story_map|read_story_map|build_story_map|add_story_map|move_story_map|"
                          r"label_story_map|recolor_story_map|time_totals\.py|build_architecture")

    def test_no_skill_reference_asset_or_script_points_to_one(self):
        for folder, _, names in os.walk(ROOT):
            if "__pycache__" in folder or os.sep + "results" in folder:
                continue
            for name in names:
                path = os.path.join(folder, name)
                with open(path, encoding="utf-8", errors="ignore") as f:
                    found = self.POINTERS.search(f.read())
                with self.subTest(file=os.path.relpath(path, ROOT)):
                    self.assertIsNone(found, found and found.group(0))


if __name__ == "__main__":
    unittest.main()
