import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill():
    path = os.path.join(ROOT, "skills", "setup", "SKILL.md")
    with open(path, encoding="utf-8") as f:
        return f.read()


class SetupLeavesTheMergeMessageAlone(unittest.TestCase):
    """The merge into main keeps Git's default message, so setup sets nothing for it."""


    def test_the_eval_of_the_merge_message_is_gone(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, "evals", "sets-the-merge-message-with-into-main")))


class SetupAttribution(unittest.TestCase):
    def test_setup_turns_off_the_attribution_in_the_project_settings(self):
        text = skill()
        self.assertIn(".claude/settings.json", text)
        self.assertIn('"attribution": {"commit": "", "pr": ""}', text)


class SetupPushConfirmation(unittest.TestCase):
    def section(self):
        return skill().split("## 6. Ask for confirmation on every git push")[1].split("## 7. ")[0]


    def test_it_sets_the_ask_rule_for_git_push_in_the_project_settings(self):
        text = self.section()
        self.assertIn(".claude/settings.json", text)
        self.assertIn('"permissions": {"ask": ["Bash(git push *)"]}', text)


class SetupGitignore(unittest.TestCase):
    def test_setup_writes_the_base_gitignore_with_the_script(self):
        text = skill()
        self.assertIn("scripts/write_gitignore.py", text)
        for entry in (".claude/settings.local.json", "CLAUDE.local.md", ".claude/worktrees/", ".gemba/sessions/"):
            self.assertIn(entry, text)


class SetupReadme(unittest.TestCase):
    def section(self):
        return skill().split("## 9. Write the project README")[1].split("## 10. Write the code layout")[0]


    def test_it_is_written_from_the_template_of_the_assets(self):
        self.assertIn("assets/readme.md", self.section())


if __name__ == "__main__":
    unittest.main()
