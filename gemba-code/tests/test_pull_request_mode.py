import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
TEMPLATE = os.path.join(ROOT, "skills", "review", "assets", "pull-request.md")
GITHUB_TEMPLATE = os.path.join(REPO, ".github", "pull_request_template.md")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def section(text, heading):
    """The text of a '## ' section of a SKILL, up to the next one."""
    match = re.search(r"^## " + re.escape(heading) + r"\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    assert match, "no section " + heading
    return match.group(1)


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
        self.assertIn("Integration", section(self.skill(), "1. Find the project"))


class CloseLeavesTheMergeToTheMaintainer(unittest.TestCase):
    def skill(self):
        return read("skills", "close", "SKILL.md")

    def test_close_reads_the_integration_of_the_project(self):
        self.assertIn("Integration", section(self.skill(), "1. Find the project"))

    def test_in_merge_mode_close_still_merges_with_no_ff(self):
        self.assertIn("git merge --no-ff", section(self.skill(), "2. Merge and move to Done"))


    def test_a_merged_pull_request_syncs_develop_and_removes_the_branch_before_done(self):
        text = section(self.skill(), "5. Close in pull request mode")
        for step in ("git switch develop", "git pull origin develop", "git branch -d", "addOrEditJiraIssueWorklog"):
            self.assertIn(step, text)
        self.assertLess(text.index("git pull origin develop"), text.index("transitionJiraIssue"))
        self.assertLess(text.index("addOrEditJiraIssueWorklog"), text.index("transitionJiraIssue"))


class SessionCloseOffersTheBackup(unittest.TestCase):
    def skill(self):
        return read("skills", "session-close", "SKILL.md")

    def test_session_close_reads_the_integration_of_the_project(self):
        self.assertIn("Integration", section(self.skill(), "1. Find the project"))


    def test_the_handoff_is_written_before_the_offer(self):
        text = self.skill()
        self.assertLess(text.index("## 4. Write the handoff"), text.index("## 5. Offer to back up the branch"))


class MethodRulesDescribePullRequestMode(unittest.TestCase):
    def rules(self):
        return read("references", "context.md")

    def test_the_pull_request_is_opened_by_review_with_the_key_and_the_summary(self):
        text = section(self.rules(), "Merges")
        self.assertIn("`review`", text)
        self.assertIn("`<KEY> <Summary>`", text)


    def test_the_rules_still_fit_the_session_start_hook(self):
        self.assertLess(len(self.rules()), 10000)


if __name__ == "__main__":
    unittest.main()
