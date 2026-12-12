import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "skills", "story-map", "scripts")
SCRIPT = os.path.join(SCRIPTS, "compare_story_map.py")
sys.path.insert(0, SCRIPTS)

import build_story_map  # noqa: E402
from card_story_map import card_svg  # noqa: E402
from test_card_story_map import apply, cards  # noqa: E402
from test_move_story_map import SPEC_3, stored  # noqa: E402
from test_read_story_map import as_read  # noqa: E402

SITE = "https://deducoder.atlassian.net"
VERSION = "Reminders v0.2.0"
CARDS = {"Save a date per customer": "GEMBA-1", "Send a WhatsApp reminder": "GEMBA-2",
         "Import dates from the notebook": "GEMBA-3", "Some day": "GEMBA-4"}


def with_cards(cards=CARDS):
    """The SPEC_3 board with each story of `cards` drawn as the card of its issue, as Confluence returns it."""
    svg = stored(build_story_map.build(SPEC_3))
    for text, key in cards.items():
        rect = re.search(r'<rect\b[^>]*id="([^"]+)"[^>]*>(?:</rect>)?(?=<text\b[^>]*belongs-to="\1"[^>]*>(?:(?!</text>).)*?'
                         + re.escape(text) + ")", svg, re.S)
        sid = rect.group(1)
        a = dict(re.findall(r'([\w:-]+)="([^"]*)"', rect.group(0)))
        svg = svg.replace(rect.group(0), card_svg(key, float(a["x"]), float(a["y"]), SITE))
        svg = re.sub(r'<text\b[^>]*belongs-to="%s"[^>]*>.*?</text>' % re.escape(sid), "", svg, flags=re.S)
    return as_read(svg)


def issue(key, status="In Progress", kind="Story", version=VERSION):
    return {"key": key, "fields": {"status": {"name": status}, "issuetype": {"name": kind},
                                   "fixVersions": [{"name": version}] if version else []}}


def run(*args):
    return subprocess.run([sys.executable, "-I", SCRIPT, *args], capture_output=True, text=True, timeout=30)


def compare(svg, issues, *extra):
    with tempfile.TemporaryDirectory() as tmp:
        board, found = os.path.join(tmp, "board.svg"), os.path.join(tmp, "issues.json")
        with open(board, "w", encoding="utf-8") as f:
            f.write(svg)
        with open(found, "w", encoding="utf-8") as f:
            json.dump({"issues": issues}, f)
        result = run(board, found, "--version", VERSION, *extra)
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def kinds(result):
    return {(d["kind"], d["key"]) for d in result["differences"]}


class Keys(unittest.TestCase):
    def test_it_lists_the_key_of_every_card_of_the_board(self):
        with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, encoding="utf-8") as f:
            f.write(with_cards())
        try:
            result = run(f.name, "--keys")
        finally:
            os.unlink(f.name)
        self.assertEqual(json.loads(result.stdout), ["GEMBA-1", "GEMBA-2", "GEMBA-3", "GEMBA-4"])


class RowOfTheVersion(unittest.TestCase):
    def test_the_row_of_a_version_is_the_one_with_most_of_its_cards(self):
        result = compare(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-3")])
        self.assertEqual(result["row"], "MVP")

    def test_a_version_with_no_card_asks_for_its_row(self):
        result = compare(with_cards({}), [issue("GEMBA-9")])
        self.assertIsNone(result["row"])
        self.assertEqual(kinds(result), {("missing-card", "GEMBA-9")})
        self.assertIsNone(result["differences"][0]["to"])

    def test_a_row_that_is_not_on_the_board_stops_and_lists_the_rows(self):
        with self.assertRaisesRegex(AssertionError, "No release labeled \"R2\".*Release 2"):
            compare(with_cards({}), [issue("GEMBA-9")], "--row", "R2")

    def test_the_row_given_by_the_maintainer_wins(self):
        result = compare(with_cards({}), [issue("GEMBA-9")], "--row", "Release 2")
        self.assertEqual(result["row"], "Release 2")
        self.assertEqual(result["differences"][0]["to"], "Release 2")


class Differences(unittest.TestCase):
    def test_a_board_that_matches_jira_has_no_difference(self):
        result = compare(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-3", version="Reminders v0.3.0"),
                                        issue("GEMBA-4", version=None)])
        self.assertEqual(result["differences"], [])

    def test_a_story_of_the_version_without_a_card(self):
        result = compare(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-5")])
        self.assertEqual(kinds(result), {("missing-card", "GEMBA-5")})
        self.assertEqual(result["differences"][0]["to"], "MVP")

    def test_an_epic_a_task_a_bug_or_a_cancelled_story_without_a_card_is_no_difference(self):
        result = compare(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-6", kind="Epic"),
                                        issue("GEMBA-7", kind="Task"), issue("GEMBA-8", kind="Bug"),
                                        issue("GEMBA-9", status="Cancelled")])
        self.assertEqual(result["differences"], [])

    def test_the_card_of_a_done_issue_that_is_still_in_later(self):
        result = compare(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-4", status="Done")])
        self.assertEqual(kinds(result), {("done-in-later", "GEMBA-4")})
        self.assertEqual({k: result["differences"][0][k] for k in ("from", "to")}, {"from": "Later", "to": "MVP"})

    def test_a_card_of_the_version_outside_its_row(self):
        result = compare(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-3")])
        self.assertEqual(kinds(result), {("outside-row", "GEMBA-3")})
        self.assertEqual({k: result["differences"][0][k] for k in ("from", "to")}, {"from": "Release 2", "to": "MVP"})

    def test_the_same_reading_gives_the_same_result(self):
        issues = [issue("GEMBA-1"), issue("GEMBA-3"), issue("GEMBA-4", status="Done"), issue("GEMBA-5")]
        self.assertEqual(compare(with_cards(), issues), compare(with_cards(), issues))


def patch(svg, issues, *extra):
    """Run --patch; returns (patch, stderr) or raises with the error."""
    with tempfile.TemporaryDirectory() as tmp:
        board, found = os.path.join(tmp, "board.svg"), os.path.join(tmp, "issues.json")
        with open(board, "w", encoding="utf-8") as f:
            f.write(svg)
        with open(found, "w", encoding="utf-8") as f:
            json.dump({"issues": issues}, f)
        result = run(board, found, "--version", VERSION, "--patch", "--site", SITE, *extra)
    if result.returncode:
        raise ValueError(result.stderr)
    return result.stdout, result.stderr


def applied(svg, text):
    """The board after the patch, with each insert_svg put before </svg>, numbered again like a new reading."""
    inserts = re.findall(r'<insert_svg line="\d+">\n?(.*?)\n?</insert_svg>', text, re.S)
    rest = apply(svg, re.sub(r"<insert_svg.*?</insert_svg>", "", text, flags=re.S))
    lines = [re.sub(r"^\d+\s*", "", l) for l in rest.splitlines()]
    lines[-1:-1] = [l for block in inserts for l in block.splitlines()]
    return "\n".join(f"{i}  {l}" for i, l in enumerate(lines, 1))


class Patch(unittest.TestCase):
    def test_cards_outside_the_row_of_the_version_move_into_it_in_their_column(self):
        svg = with_cards()
        issues = [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-3"), issue("GEMBA-4", status="Done")]
        text, _ = patch(svg, issues)
        after = applied(svg, text)
        self.assertEqual(compare(after, issues)["differences"], [])
        self.assertEqual(cards(after)["GEMBA-3"][0], cards(svg)["GEMBA-3"][0])

    def test_a_story_without_a_card_gets_its_card_in_the_column_of_the_task_the_maintainer_names(self):
        svg = with_cards()
        issues = [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-5")]
        text, _ = patch(svg, issues, "--task", "GEMBA-5=Send the reminder")
        after = applied(svg, text)
        self.assertEqual(compare(after, issues)["differences"], [])
        self.assertEqual(cards(after)["GEMBA-5"][0], cards(svg)["GEMBA-2"][0])

    def test_a_story_without_a_card_and_without_a_task_stops_and_names_it(self):
        with self.assertRaisesRegex(ValueError, "GEMBA-5"):
            patch(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-5")])

    def test_a_task_that_is_not_on_the_board_stops(self):
        with self.assertRaisesRegex(ValueError, "No task"):
            patch(with_cards(), [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-5")], "--task", "GEMBA-5=Fly")

    def test_a_difference_for_another_row_is_left_out_and_named(self):
        issues = [issue("GEMBA-1"), issue("GEMBA-2"), issue("GEMBA-3", version="Reminders v0.1.0"),
                  issue("GEMBA-4", status="Done", version="Reminders v0.1.0")]
        text, err = patch(with_cards(), issues)
        self.assertNotIn("update_elements_svg", text)
        self.assertIn("GEMBA-4", err)


if __name__ == "__main__":
    unittest.main()
