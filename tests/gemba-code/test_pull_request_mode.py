import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
REPO = os.path.dirname(ROOT)
TEMPLATE = os.path.join(ROOT, "skills", "review", "assets", "pull-request.md")
GITHUB_TEMPLATE = os.path.join(REPO, ".github", "pull_request_template.md")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class PullRequestTemplate(unittest.TestCase):
    def test_the_template_has_the_three_sections_in_order(self):
        with open(TEMPLATE, encoding="utf-8") as f:
            headings = re.findall(r"^## (.*)$", f.read(), re.M)
        self.assertEqual(headings, ["Criteria", "For the maintainer's decision", "Not verified"])

    def test_the_template_has_no_issue_or_commits_section(self):
        with open(TEMPLATE, encoding="utf-8") as f:
            text = f.read()
        self.assertNotIn("## Commits", text)
        self.assertNotIn("**Issue**", text)

    def test_github_shows_the_same_template_that_review_fills(self):
        with open(TEMPLATE, encoding="utf-8") as f:
            skill_copy = f.read()
        with open(GITHUB_TEMPLATE, encoding="utf-8") as f:
            self.assertEqual(f.read(), skill_copy)


class ReviewOpensThePullRequest(unittest.TestCase):
    def skill(self):
        return read("skills", "review", "SKILL.md")

    def test_review_reads_the_integration_of_the_project(self):
        self.assertIn("Integration", self.skill())


class CloseLeavesTheMergeToTheMaintainer(unittest.TestCase):
    def skill(self):
        return read("skills", "close", "SKILL.md")

    def test_close_reads_the_integration_of_the_project(self):
        self.assertIn("Integration", self.skill())


class SessionCloseOffersTheBackup(unittest.TestCase):
    def skill(self):
        return read("skills", "session-close", "SKILL.md")

    def test_session_close_reads_the_integration_of_the_project(self):
        self.assertIn("Integration", self.skill())


class MethodRulesDescribePullRequestMode(unittest.TestCase):
    def rules(self):
        return read("references", "context.md")

    def test_the_pull_request_is_opened_by_review_with_the_key_and_the_summary(self):
        text = self.rules()
        self.assertIn("`review`", text)
        self.assertIn("`<KEY> <Summary>`", text)


    def test_the_rules_still_fit_the_session_start_hook(self):
        self.assertLess(len(self.rules()), 10000)


if __name__ == "__main__":
    unittest.main()
