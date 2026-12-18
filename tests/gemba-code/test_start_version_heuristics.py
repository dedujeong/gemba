import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
START = os.path.join(ROOT, "skills", "start")
HEURISTICS = os.path.join(START, "references", "version-heuristics.md")
CALLS = os.path.join(ROOT, "references", "jira-calls.md")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def call(name):
    parts = re.split(r"^## ", read(CALLS), flags=re.M)[1:]
    return {part.split("\n", 1)[0].strip(): part for part in parts}[name]


class RunOncePerVersion(unittest.TestCase):


    def test_delivered_issues_are_read_with_summary_and_criteria_only(self):
        found = call("Search delivered issues")
        self.assertIn("`executeRead`", found)
        self.assertIn('"fields": ["summary", "description"]', found)
        self.assertIn('status = Done', found)
        self.assertIn("Acceptance criteria", found)


def rows():
    text = read(HEURISTICS)
    return {line.split("|")[1].strip(): line for line in text.splitlines()
            if line.startswith("| ") and line.count("|") >= 4}


class SameSingleRound(unittest.TestCase):

    def test_every_version_heuristic_is_in_the_same_table(self):
        for name in ("Contradiction", "Duplicate", "Missing producer", "Next consumer", "Order"):
            self.assertIn(name, rows())


if __name__ == "__main__":
    unittest.main()
