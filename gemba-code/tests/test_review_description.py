import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill(name):
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def description(name):
    return next(line for line in skill(name).splitlines() if line.startswith("description:"))


class ReviewFiresInAnyState(unittest.TestCase):
    def test_review_is_used_for_an_issue_in_any_other_state_done_included(self):
        text = description("review")
        self.assertIn("Also use when the issue is in any other state, Done included", text)
        self.assertIn("even when you already know its state", text)

    def test_review_goes_first_when_the_request_also_says_cierra(self):
        self.assertIn("when the same request also says cierra, review goes first", description("review"))
        self.assertIn("When the same request also says revisa, review goes first", description("close"))

    def test_an_issue_in_another_state_is_not_closed_either(self):
        section = skill("review").split("## 2. Move the issue to Review")[1].split("## 3.")[0]
        self.assertIn("in any other state, Done included", section)
        self.assertIn("do not go on to close it either", section)
