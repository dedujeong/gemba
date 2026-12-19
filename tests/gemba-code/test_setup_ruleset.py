"""The ruleset that setup creates on GitHub: develop and main change only through a pull request the code owner approves."""
import json
import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "gemba-code")
ASSET = os.path.join(ROOT, "skills", "setup", "assets", "ruleset.json")
SKILL = os.path.join(ROOT, "skills", "setup", "SKILL.md")


def ruleset():
    with open(ASSET, encoding="utf-8") as f:
        return json.load(f)


def rule(kind):
    return next(r for r in ruleset()["rules"] if r["type"] == kind)


class RulesetOfSetup(unittest.TestCase):
    def test_applies_to_develop_and_main_only(self):
        found = ruleset()
        self.assertEqual(found["target"], "branch")
        self.assertEqual(found["enforcement"], "active")
        self.assertEqual(sorted(found["conditions"]["ref_name"]["include"]), ["refs/heads/develop", "refs/heads/main"])

    def test_asks_for_a_pull_request_the_code_owner_approves(self):
        parameters = rule("pull_request")["parameters"]
        self.assertGreaterEqual(parameters["required_approving_review_count"], 1)
        self.assertTrue(parameters["require_code_owner_review"])

    def test_integrates_only_with_a_merge_commit(self):
        self.assertEqual(rule("pull_request")["parameters"]["allowed_merge_methods"], ["merge"])

    def test_the_branches_change_only_through_a_pull_request(self):
        kinds = {r["type"] for r in ruleset()["rules"]}
        self.assertLessEqual({"deletion", "non_fast_forward", "pull_request"}, kinds)

    def test_the_maintainer_bypasses_it_only_through_a_pull_request(self):
        self.assertEqual(ruleset()["bypass_actors"],
                         [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}])

    def test_setup_creates_it_from_the_asset(self):
        with open(SKILL, encoding="utf-8") as f:
            text = f.read()
        self.assertIn("rulesets --input ${CLAUDE_SKILL_DIR}/assets/ruleset.json", text)


if __name__ == "__main__":
    unittest.main()
