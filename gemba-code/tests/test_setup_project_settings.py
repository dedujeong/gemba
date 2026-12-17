import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill():
    path = os.path.join(ROOT, "skills", "setup", "SKILL.md")
    with open(path, encoding="utf-8") as f:
        return f.read()


class SetupScope(unittest.TestCase):
    def test_setup_no_longer_claims_to_write_only_the_claude_md(self):
        self.assertNotIn("You write nothing else to the repository", skill())


class SetupLeavesTheMergeMessageAlone(unittest.TestCase):
    """The merge into main keeps Git's default message, so setup sets nothing for it."""


    def test_the_eval_of_the_merge_message_is_gone(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, "evals", "sets-the-merge-message-with-into-main")))

    def test_the_readme_does_not_mention_it(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            self.assertNotIn("write `into main`", f.read())


class SetupAttribution(unittest.TestCase):
    def test_setup_turns_off_the_attribution_in_the_project_settings(self):
        text = skill()
        self.assertIn(".claude/settings.json", text)
        self.assertIn('"attribution": {"commit": "", "pr": ""}', text)


class SetupPushConfirmation(unittest.TestCase):
    def section(self):
        return skill().split("## 6. Ask for confirmation on every git push")[1].split("## 7. ")[0]

    def test_the_step_comes_after_the_attribution_and_before_the_gitignore(self):
        text = skill()
        self.assertLess(text.index("## 5. Turn off the Claude attribution"), text.index("## 6. Ask for confirmation on every git push"))
        self.assertLess(text.index("## 6. Ask for confirmation on every git push"), text.index("## 7. Write the base .gitignore"))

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

    def test_the_gitignore_comes_after_the_attribution_and_before_the_report(self):
        text = skill()
        self.assertLess(text.index("Turn off the Claude attribution"), text.index("scripts/write_gitignore.py"))
        self.assertLess(text.index("scripts/write_gitignore.py"), text.index("## 12. Report"))


class SetupLicense(unittest.TestCase):
    def section(self):
        return skill().split("## 8. Write the license")[1].split("## 9. Write the project README")[0]

    def test_the_license_comes_after_the_gitignore_and_before_the_readme(self):
        text = skill()
        self.assertLess(text.index("## 7. Write the base .gitignore"), text.index("## 8. Write the license"))
        self.assertLess(text.index("## 8. Write the license"), text.index("## 9. Write the project README"))


class SetupReadme(unittest.TestCase):
    def section(self):
        return skill().split("## 9. Write the project README")[1].split("## 10. Write the code layout")[0]

    def test_the_readme_comes_after_the_gitignore_and_before_the_report(self):
        text = skill()
        self.assertLess(text.index("## 7. Write the base .gitignore"), text.index("## 9. Write the project README"))
        self.assertLess(text.index("## 9. Write the project README"), text.index("## 12. Report"))

    def test_it_is_written_from_the_template_of_the_assets(self):
        self.assertIn("assets/readme.md", self.section())


class SetupCodeLayout(unittest.TestCase):
    def section(self):
        return skill().split("## 10. Write the code layout")[1].split("## 12. Report")[0]

    def test_the_code_layout_comes_after_the_readme_and_before_the_report(self):
        text = skill()
        self.assertLess(text.index("## 9. Write the project README"), text.index("## 10. Write the code layout"))
        self.assertLess(text.index("## 10. Write the code layout"), text.index("## 12. Report"))


if __name__ == "__main__":
    unittest.main()
