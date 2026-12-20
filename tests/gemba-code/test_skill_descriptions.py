import glob
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def descriptions():
    pattern = os.path.join(REPO, "*", "skills", "*", "SKILL.md")
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.startswith("description:"):
                    yield os.path.relpath(path, REPO), line
                    break


class SkillDescriptionsSyncWithClaudeAi(unittest.TestCase):
    def test_every_skill_has_a_description(self):
        self.assertGreater(len(list(descriptions())), 0)

    def test_no_description_contains_angle_brackets(self):
        for path, line in descriptions():
            with self.subTest(skill=path):
                self.assertNotRegex(line, r"[<>]", path + " has angle brackets in its description")


def frontmatter(name):
    with open(os.path.join(REPO, "gemba-code", "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read().split("---", 2)[1]


class TheSkillsThatTakeAnIssueShowItsKey(unittest.TestCase):
    def test_their_command_hint_names_the_issue_key(self):
        for name in ("implement", "review", "close", "start"):
            with self.subTest(skill=name):
                hints = [line for line in frontmatter(name).splitlines() if line.startswith("argument-hint:")]
                self.assertEqual(len(hints), 1)
                self.assertIn("issue-key", hints[0])
                self.assertNotRegex(hints[0], r"[<>]")

if __name__ == "__main__":
    unittest.main()
