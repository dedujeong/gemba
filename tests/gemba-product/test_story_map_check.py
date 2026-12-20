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
        self.assertIn("name each difference on its own line", check())



class TheBoardIsPatchedOnlyWithTheYes(unittest.TestCase):
    def test_it_proposes_the_fix_of_each_difference_and_asks_once(self):
        text = check()
        self.assertIn("the fix you propose", text)
        self.assertIn("ask in the same message the task whose column its card takes", text)
        self.assertIn("Then ask once whether to fix them", text)

    def test_it_writes_nothing_on_the_board_without_the_yes(self):
        self.assertIn("Write nothing on the board until the person says yes", check())

    def test_with_the_yes_it_reads_the_board_again_and_compares_before_the_patch(self):
        text = check()
        self.assertIn("read the board again", text)
        self.assertIn("When its differences are not the ones shown, show them and ask again", text)

    def test_the_patch_comes_from_the_script_and_is_applied_once(self):
        text = check()
        self.assertIn(COMPARE + ' board.svg issues.json --version "<version>" --patch --site "https://<Jira Site>"', text)
        self.assertIn('--task "<KEY>=<task>"', text)
        self.assertIn("Apply the patch once with `updateConfluenceContent`", text)

    def test_after_the_patch_it_reads_the_board_again_to_verify(self):
        self.assertIn("it must give no difference of the row of the version", check())

    def test_with_a_no_the_board_stays_as_it_is(self):
        self.assertIn("With a no, the board stays as it is", check())



class ABoardUpToDate(unittest.TestCase):
    def test_it_says_so_in_one_line_and_asks_nothing(self):
        text = check()
        self.assertIn("When the script gives no difference, say so in one line, with the version and its row, and ask nothing", text)
        self.assertIn("go on with what was under way", text)



class AVersionWithNoCardOnTheBoard(unittest.TestCase):
    def test_it_asks_the_row_before_naming_any_difference(self):
        text = check()
        self.assertIn('`"row": null`', text)
        self.assertIn("ask the person which row is the version's before naming any difference", text)
        self.assertIn('run it again with `--row "<row>"`', text)



class APatchVersion(unittest.TestCase):
    def test_the_board_of_a_patch_version_is_not_read_or_touched(self):
        text = check()
        self.assertIn("A patch version, whose third number is not 0", text)
        self.assertIn("never touches the Story Map", text)


if __name__ == "__main__":
    unittest.main()
