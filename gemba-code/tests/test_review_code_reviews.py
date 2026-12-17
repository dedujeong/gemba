import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill():
    with open(os.path.join(ROOT, "skills", "review", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class ChangeThatOnlyTouchesDocsSkillsOrBehavior(unittest.TestCase):
    def test_the_choice_of_code_reviews_comes_after_the_layout_check_and_before_section_4(self):
        text = skill()
        self.assertLess(text.index("### New files against the layout"), text.index("### Code reviews of the change"))
        self.assertLess(text.index("### Code reviews of the change"), text.index("## 4. "))


if __name__ == "__main__":
    unittest.main()
