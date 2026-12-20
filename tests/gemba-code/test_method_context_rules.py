import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


# Rules that must hold with no skill open, each by a mark of its text in the method context.
RULES_WITHOUT_A_SKILL = {
    "the branch name": "<type>/<KEY>-<slug>",
    "the merge without fast-forward": "--no-ff",
    "no squash": "never squash",
    "the fold rebase": "--autosquash develop",
    "the rebuild rebase": "--exec \"<Tests>\" develop",
    "the merge of a pull request": 'gh pr merge --merge --body ""',
    "the edit only in Backlog": "edited only while it is in Backlog",
    "the push asked by the hook": "every `git push` asks the maintainer first",
    "the language": "`Language`",
}


class KeepsTheRulesThatHoldWithoutASkill(unittest.TestCase):
    def test_the_method_context_keeps_each_rule(self):
        context = read("references", "context.md")
        for rule, mark in RULES_WITHOUT_A_SKILL.items():
            self.assertIn(mark, context, rule)


# Rules that apply only inside a skill, each by a mark of its text and the skill that already holds it.
RULES_OF_ONE_SKILL = {
    "the findings page of a Spike": ("Rough draft", "implement"),
    "the steps to publish a version": ("claude plugin tag", "release"),
}


class LeavesToEachSkillItsOwnRules(unittest.TestCase):
    def test_each_rule_lives_in_its_skill_and_not_in_the_method_context(self):
        context = read("references", "context.md")
        for rule, (mark, skill) in RULES_OF_ONE_SKILL.items():
            self.assertIn(mark, read("skills", skill, "SKILL.md"), rule)
            self.assertNotIn(mark, context, rule)


if __name__ == "__main__":
    unittest.main()
