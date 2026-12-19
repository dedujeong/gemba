"""The report of review and close: one shared template in the references."""
import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
REFERENCE = os.path.join(ROOT, "references", "review-report.md")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheReportOfAClose(unittest.TestCase):
    def test_has_the_table_then_checks_then_close_then_the_next_step(self):
        text = read("references", "review-report.md")
        marks = ["| # | Criterion | Verdict | Evidence |", "**Checks**", "**Close**", "**Next step:**"]
        places = [text.find(mark) for mark in marks]
        self.assertNotIn(-1, places, places)
        self.assertEqual(places, sorted(places))

    def test_close_reports_with_the_shared_template(self):
        self.assertIn("../../references/review-report.md", read("skills", "close", "SKILL.md"))


if __name__ == "__main__":
    unittest.main()
