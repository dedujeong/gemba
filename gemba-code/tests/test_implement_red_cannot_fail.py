import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill():
    with open(os.path.join(ROOT, "skills", "implement", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def section(title, next_title):
    return skill().split(title)[1].split(next_title)[0]


def plan():
    return section("## 7. Plan the work", "## 8. Build each criterion")


def build():
    return section("## 8. Build each criterion", "## 9. Finish")


class ACriterionTheCodeAlreadyMeets(unittest.TestCase):
    def test_the_plan_names_it_and_gives_its_test_its_own_test_commit(self):
        text = plan()
        self.assertIn("A criterion the code already meets", text)
        self.assertIn("its own `test:` commit, which passes from the start", text)

    def test_a_test_that_passes_before_the_code_is_wrong_only_when_the_plan_did_not_say_so(self):
        text = build()
        self.assertNotIn("A test that passes before the code, or fails for another reason, is wrong", text)
        self.assertIn("When the plan said the code already meets the criterion", text)
        self.assertIn("tell the maintainer", text)


class ARedTestThatFailsForAnotherReason(unittest.TestCase):
    def test_its_fix_goes_in_its_own_test_commit_before_the_criterion(self):
        text = build()
        self.assertNotIn("A test that fails for another reason is wrong: fix the test first.", text)
        self.assertIn("A test that fails for another reason than the criterion, such as the harness or a fixture", text)
        self.assertIn("in its own `test:` commit, before the commit of the criterion", text)
        self.assertIn("until it fails for the expected reason", text)
