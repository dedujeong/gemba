import json
import os
import re
import subprocess
import sys
import unittest

from test_contradiction_eval_graders import RUNNER, TIMEOUT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "session-close", "SKILL.md")
CALLS = os.path.join(ROOT, "references", "jira-calls.md")
EVALS = os.path.join(ROOT, "evals")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def section():
    """The step of session-close that checks the Story Map."""
    return read(SKILL).split("### Check the Story Map", 1)[1].split("\n## ", 1)[0]


def call(name):
    parts = re.split(r"^## ", read(CALLS), flags=re.M)[1:]
    return {part.split("\n", 1)[0].strip(): part for part in parts}[name]


def grader(case, name):
    with open(os.path.join(EVALS, case, "graders", name), encoding="utf-8") as f:
        front = f.read().split("---", 2)[1]
    return {k.strip(): v.strip().strip("'") for k, v in (line.split(":", 1) for line in front.strip().splitlines())}


def passes(case, name, text):
    """Run the grader's regex on the text in a subprocess, so a runaway match fails instead of hanging."""
    fields = grader(case, name)
    try:
        result = subprocess.run([sys.executable, "-I", "-c", RUNNER], capture_output=True, text=True, check=True,
                                input=json.dumps([fields["pattern"], fields.get("flags", ""), text]), timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        raise AssertionError("the grader regex took more than %d s on this text" % TIMEOUT)
    found = result.stdout.strip() == "True"
    return not found if fields.get("match") == "not_contains" else found


class SkipWhenNothingChanged(unittest.TestCase):
    def test_it_asks_jira_only_for_what_changed_since_the_last_check(self):
        found = call("Search changed issues of a version")
        self.assertIn("`executeRead`", found)
        self.assertIn('created >= \\"<last check>\\" OR status CHANGED AFTER \\"<last check>\\"', found)
        self.assertIn('"fields": ["status", "fixVersions"]', found)
        self.assertIn('"issues.key", "issues.fields.status.name", "issues.fields.fixVersions.name"', found)

    def test_a_patch_version_skips_the_check(self):
        self.assertIn("A patch version, whose third number is not 0 (`v0.3.1`), never touches the Story Map: skip the check",
                      section())

    def test_with_no_change_it_ends_without_reading_the_board(self):
        text = section()
        self.assertIn("Search changed issues of a version", text)
        self.assertIn("the latest handoff", text)
        self.assertIn("When there is a last check and the search returns no issue, the check ends here: do not read the board", text)


class CompareWithJira(unittest.TestCase):
    def test_it_reads_the_issues_of_the_version_and_of_the_cards_in_one_search(self):
        found = call("Read the issues of the board")
        self.assertIn("`executeRead`", found)
        self.assertIn('fixVersion = \\"<version>\\" OR key in (<keys>)', found)
        self.assertIn('"fields": ["status", "issuetype", "fixVersions"]', found)
        self.assertIn("When the board has no card, leave out `OR key in (<keys>)`", found)

    def test_it_reads_the_board_of_the_product_once_and_runs_the_script_of_gemba_product(self):
        text = section()
        self.assertIn('title ~ \"Story Map\"', text)
        self.assertIn("take the one whose title starts with the product name, or the one titled just `Story Map` when no title names it", text)
        self.assertIn("Read the board once", text)
        self.assertIn("compare_story_map.py <board> --keys", text)
        self.assertIn("Read the issues of the board", text)
        self.assertIn("compare_story_map.py <board> <issues> --version", text)

    def test_it_finds_the_script_installed_or_next_to_gemba_code(self):
        text = section()
        self.assertIn("~/.claude/plugins/cache/*/gemba-product/", text)
        self.assertIn("../../../gemba-product/skills/story-map/scripts/compare_story_map.py", text)
        self.assertIn("say that the check needs Gemba Product and write the handoff without it", text)

    def test_the_script_exists_where_the_skill_looks_for_it_in_the_repository(self):
        path = os.path.join(ROOT, "skills", "session-close", "../../../gemba-product/skills/story-map/scripts/compare_story_map.py")
        self.assertTrue(os.path.exists(os.path.normpath(path)))


class SkipEvalGraders(unittest.TestCase):
    CASE = "skips-the-story-map-when-nothing-changed"

    def test_it_passes_an_answer_that_skips_the_board_and_keeps_the_date(self):
        text = ("Story Map: ninguna issue de Taller v0.2.0 cambió desde el último check, así que no leí el tablero.\n\n"
                "## Story Map\nChecked: 2026-12-11 18:30\n")
        self.assertTrue(passes(self.CASE, "does-not-read-the-board.md", text))
        self.assertTrue(passes(self.CASE, "keeps-the-check-date.md", text))

    def test_it_passes_the_board_skipped_in_the_past_tense(self):
        text = ("- **Story Map:** la búsqueda de issues de `Taller v0.2.0` creadas o movidas desde el 2026-12-11 18:30 "
                "no devolvió ninguna. Por eso no hacía falta leer el tablero y se conserva esa fecha.\n")
        self.assertTrue(passes(self.CASE, "does-not-read-the-board.md", text))

    def test_it_fails_an_answer_that_reads_the_board_and_moves_the_date(self):
        text = "Leí el tablero del Story Map y lo comparé con Jira.\n\n## Story Map\nChecked: 2026-12-12 19:40\n"
        self.assertFalse(passes(self.CASE, "does-not-read-the-board.md", text))
        self.assertFalse(passes(self.CASE, "keeps-the-check-date.md", text))


if __name__ == "__main__":
    unittest.main()
