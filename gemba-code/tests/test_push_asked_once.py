import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ONCE = "Every `git push` of this skill is authorized once, in the question the hook asks"
NOT_AGAIN = "never ask for it in your text"


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def skill(name):
    return read("skills", name, "SKILL.md")


class ThePushIsAskedOnlyByTheHook(unittest.TestCase):
    def test_close_leaves_the_question_to_the_hook(self):
        text = skill("close")
        self.assertIn(ONCE, text)
        self.assertIn(NOT_AGAIN, text)

    def test_the_session_rule_says_the_question_is_the_hook_s(self):
        text = read("references", "context.md")
        self.assertIn("through the hook's question, the only one", text)

    def test_release_and_review_leave_the_question_to_the_hook(self):
        for name in ("release", "review"):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertIn(ONCE, text)
                self.assertIn(NOT_AGAIN, text)
