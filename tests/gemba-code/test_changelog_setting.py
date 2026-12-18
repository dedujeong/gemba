import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class SetupAsksForTheChangelog(unittest.TestCase):
    def test_the_block_has_the_changelog_line(self):
        block = read("skills", "setup", "assets", "gemba-block.md")
        self.assertIn("- Changelog: <CHANGELOG.md | none>", block)
        self.assertLess(block.index("- Language:"), block.index("- Changelog:"))


class DailySkillsLeaveTheChangelogAlone(unittest.TestCase):
    def test_start_implement_review_and_close_never_name_it(self):
        for name in ("start", "implement", "review", "close"):
            with self.subTest(skill=name):
                text = read("skills", name, "SKILL.md")
                self.assertNotIn("CHANGELOG.md", text)
                self.assertNotIn("Changelog:", text)


if __name__ == "__main__":
    unittest.main()
