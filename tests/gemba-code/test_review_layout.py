import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def skill():
    with open(os.path.join(ROOT, "skills", "review", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def layout_section():
    return skill()


class NewFileOutsideTheLayout(unittest.TestCase):

    def test_each_new_file_is_checked_against_the_code_layout_of_the_claude_md(self):
        text = layout_section()
        self.assertIn("`## Code layout`", text)
        self.assertIn("`CLAUDE.md`", text)


if __name__ == "__main__":
    unittest.main()
