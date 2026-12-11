import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = os.path.join(ROOT, "skills", "start")
HEURISTICS = os.path.join(START, "references", "version-heuristics.md")
CALLS = os.path.join(ROOT, "references", "jira-calls.md")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def whole_version_section():
    text = read(os.path.join(START, "SKILL.md"))
    return text.split("### Check the edge cases of a whole version", 1)[1].split("\n## ", 1)[0]


def call(name):
    parts = re.split(r"^## ", read(CALLS), flags=re.M)[1:]
    return {part.split("\n", 1)[0].strip(): part for part in parts}[name]


class RunOncePerVersion(unittest.TestCase):
    def test_the_reference_exists_in_english(self):
        text = read(HEURISTICS)
        self.assertNotRegex(text, r"[¿¡áéíóúñ]")
        self.assertIn("once per version", text)

    def test_start_runs_it_over_the_draft_and_the_delivered_criteria(self):
        section = whole_version_section()
        self.assertIn("references/version-heuristics.md", section)
        self.assertIn("once per version", section)
        self.assertIn("draft criteria of every Story of the version", section)
        self.assertIn("Done issues of the same component", section)
        self.assertIn("Search delivered issues", section)

    def test_delivered_issues_are_read_with_summary_and_criteria_only(self):
        found = call("Search delivered issues")
        self.assertIn("`executeRead`", found)
        self.assertIn('"fields": ["summary", "description"]', found)
        self.assertIn('status = Done', found)
        self.assertIn("Acceptance criteria", found)


if __name__ == "__main__":
    unittest.main()
