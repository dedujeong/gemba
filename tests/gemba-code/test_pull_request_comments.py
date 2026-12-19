"""The shared reference of pull request comments: six types, each with the fields it requires and allows."""
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
TEMPLATES = os.path.join(ROOT, "references", "pull-request-comments.md")

TYPES = {
    "Review updated": (["Changes"], ["Still open"]),
    "Thread reply": (["Commit", "Reason"], []),
    "Back to Implement": (["Gap"], ["Needed"]),
    "Develop merged": (["Merge", "Tests"], ["Conflicts"]),
    "Checks failed": (["Check", "Failure"], ["Run"]),
    "Cancelled": (["Reason"], ["Replaced by"]),
}


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def section(text, title):
    match = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else None


class TheSixPullRequestTemplates(unittest.TestCase):
    def test_each_type_has_its_section_with_its_required_and_optional_fields(self):
        text = read("references", "pull-request-comments.md")
        for kind, (required, optional) in TYPES.items():
            body = section(text, kind)
            self.assertIsNotNone(body, kind)
            self.assertIn(f"**{kind}**", body, kind)
            for field in required:
                self.assertRegex(body, rf"Required:.*`{re.escape(field)}`", f"{kind}: {field}")
            for field in optional:
                self.assertRegex(body, rf"Optional:.*`{re.escape(field)}`", f"{kind}: {field}")

    def test_there_are_only_the_six_types(self):
        text = read("references", "pull-request-comments.md")
        types = [title for title in re.findall(r"^## (.+)$", text, re.M) if "Required:" in section(text, title)]
        self.assertEqual(sorted(types), sorted(TYPES))

    def test_a_comment_that_fits_no_type_is_not_left(self):
        self.assertIn("A comment that fits none of the six types is not left", read("references", "pull-request-comments.md"))

    def test_close_cancels_with_the_cancelled_template(self):
        self.assertIn("`Cancelled` template of `../../references/pull-request-comments.md`", read("skills", "close", "SKILL.md"))


if __name__ == "__main__":
    unittest.main()
