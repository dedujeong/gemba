import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class SetupAsksForTheChangelog(unittest.TestCase):
    def test_the_block_has_the_changelog_line(self):
        block = read("skills", "setup", "assets", "gemba-block.md")
        self.assertIn("- Changelog: <CHANGELOG.md | none>", block)
        self.assertLess(block.index("- Language:"), block.index("- Changelog:"))

    def test_setup_asks_whether_the_project_keeps_one(self):
        text = read("skills", "setup", "SKILL.md")
        self.assertIn("| Changelog |", text)
        self.assertIn("Ask whether the project keeps a changelog", text)

    def test_release_treats_a_block_without_the_line_as_none(self):
        self.assertIn("A `## Gemba` block without a `Changelog` line is `Changelog: none`", read("skills", "release", "SKILL.md"))


class DailySkillsLeaveTheChangelogAlone(unittest.TestCase):
    def test_start_implement_review_and_close_never_name_it(self):
        for name in ("start", "implement", "review", "close"):
            with self.subTest(skill=name):
                text = read("skills", name, "SKILL.md")
                self.assertNotIn("CHANGELOG.md", text)
                self.assertNotIn("Changelog:", text)


if __name__ == "__main__":
    unittest.main()
