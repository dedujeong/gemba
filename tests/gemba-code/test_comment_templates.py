"""The shared reference of Jira comments: six types, each with the fields it requires and allows."""
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
TEMPLATES = os.path.join(ROOT, "references", "comment-templates.md")
CALLS = os.path.join(ROOT, "references", "jira-calls.md")

TYPES = {
    "Cancelled": (["Reason"], ["Replaced by", "Discarded"]),
    "Returned": (["Gap"], ["Needed"]),
    "Rescheduled": (["Move", "Reason"], []),
    "Dependency": (["Needs"], []),
    "Contract gap": (["Gap", "Decision"], ["Follow-up"]),
    "Manual check": (["Check", "Result", "Verified by"], ["Evidence"]),
}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def section(text, title):
    match = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else None


class TheSixTemplates(unittest.TestCase):
    def test_each_type_has_its_section_with_its_required_and_optional_fields(self):
        text = read(TEMPLATES)
        for kind, (required, optional) in TYPES.items():
            body = section(text, kind)
            self.assertIsNotNone(body, kind)
            self.assertIn(f"**{kind}**", body, kind)
            for field in required:
                self.assertRegex(body, rf"Required:.*`{re.escape(field)}`", f"{kind}: {field}")
            for field in optional:
                self.assertRegex(body, rf"Optional:.*`{re.escape(field)}`", f"{kind}: {field}")

    def test_there_are_only_the_six_types(self):
        text = read(TEMPLATES)
        types = [title for title in re.findall(r"^## (.+)$", text, re.M) if "Required:" in section(text, title)]
        self.assertEqual(sorted(types), sorted(TYPES))

    def test_the_decision_of_a_contract_gap_mentions_who_decided(self):
        body = section(read(TEMPLATES), "Contract gap")
        decision = re.search(r"`Decision`: (.*?)(?=\. `\w[\w -]*`:|$)", body, re.M).group(1)
        self.assertIn("as a mention", decision)
        self.assertIn("getJiraCurrentUser", body)

    def test_the_jira_calls_have_the_call_that_leaves_a_comment_in_html(self):
        body = section(read(CALLS), "Comment on an issue")
        self.assertIsNotNone(body)
        self.assertIn("addOrEditJiraIssueComment", body)
        self.assertIn('"contentFormat": "html"', body)


if __name__ == "__main__":
    unittest.main()
