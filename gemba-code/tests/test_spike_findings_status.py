import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill(name):
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class TheStatusOfTheFindingsPage(unittest.TestCase):
    def test_close_sets_verified_with_the_call_that_sets_a_status(self):
        text = skill("close")
        self.assertNotIn("Verified with `updateConfluenceContent`", text)
        self.assertIn("Set its findings page to Verified with Set the status of a page (`setConfluenceContentStatus`)",
                      text)

    def test_implement_sets_rough_draft_with_the_call_that_sets_a_status(self):
        self.assertIn("Set it to Rough draft with Set the status of a page (`setConfluenceContentStatus`)",
                      skill("implement"))
