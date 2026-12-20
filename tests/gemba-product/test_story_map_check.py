"""story-map checks the board against the open version in Jira, the check session-close used to run."""
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
SKILL = os.path.join(ROOT, "skills", "story-map", "SKILL.md")
HEADING = "11. Check the board against the open version"
COMPARE = "python3 ${CLAUDE_SKILL_DIR}/scripts/compare_story_map.py"


def skill():
    with open(SKILL, encoding="utf-8") as f:
        return f.read()


def section(text, heading):
    """The body of a `## <heading>` section, up to the next `## ` heading."""
    parts = text.split("## " + heading)
    return parts[1].split("\n## ")[0] if len(parts) > 1 else ""


def check():
    return section(skill(), HEADING)


class TheCheckNamesTheDifferences(unittest.TestCase):
    def test_the_description_names_the_check(self):
        description = re.search(r"(?m)^description: (.*)$", skill()).group(1)
        self.assertIn("checked against the open version", description)

    def test_it_reads_the_board_and_lists_its_cards_with_the_script(self):
        text = check()
        self.assertIn("content_format: svg", text)
        self.assertIn(COMPARE + " board.svg --keys", text)

    def test_it_reads_the_issues_of_the_version_and_of_the_cards(self):
        text = check()
        self.assertIn('fixVersion = "<version>" OR key in (<keys>)', text)
        self.assertIn("leave out `OR key in (<keys>)`", text)

    def test_the_script_decides_the_three_kinds_of_difference(self):
        text = check()
        self.assertIn(COMPARE + ' board.svg issues.json --version "<version>"', text)
        for kind in ("missing-card", "done-in-later", "outside-row"):
            with self.subTest(kind=kind):
                self.assertIn("`" + kind + "`", text)
        self.assertIn("The script decides the differences, never you", text)

    def test_each_difference_is_named_with_its_issue_as_a_link(self):
        self.assertIn("Name each difference on its own line", check())


if __name__ == "__main__":
    unittest.main()
