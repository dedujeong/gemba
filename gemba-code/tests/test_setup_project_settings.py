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

    def test_setup_keeps_the_other_settings(self):
        self.assertIn("Keep every other key", skill())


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

    def test_it_asks_which_license_among_apache_mit_or_none_when_there_is_no_license(self):
        text = self.section()
        self.assertIn("has no `LICENSE`", text)
        for choice in ("Apache-2.0", "MIT", "none"):
            self.assertIn(choice, text)
        self.assertIn("do not choose for the person", text)

    def test_the_holder_the_holder_url_and_the_year_are_proposed_and_confirmed_before_writing(self):
        text = self.section()
        for source in ("git config user.name", "git remote get-url origin"):
            self.assertIn(source, text)
        self.assertIn("year", text)
        self.assertIn("Never write the files before the person confirms", text)


class SetupReadme(unittest.TestCase):
    def section(self):
        return skill().split("## 9. Write the project README")[1].split("## 10. Write the code layout")[0]

    def test_the_readme_comes_after_the_gitignore_and_before_the_report(self):
        text = skill()
        self.assertLess(text.index("## 7. Write the base .gitignore"), text.index("## 9. Write the project README"))
        self.assertLess(text.index("## 9. Write the project README"), text.index("## 12. Report"))

    def test_it_is_written_from_the_template_of_the_assets(self):
        self.assertIn("assets/readme.md", self.section())

    def test_the_name_the_description_and_what_it_is_come_from_the_product_brief(self):
        text = self.section()
        self.assertIn("Product Brief", text)
        for field in ("product name", "one-line description", "What it is"):
            self.assertIn(field, text)

    def test_install_run_and_test_come_only_from_what_the_repository_states(self):
        text = self.section()
        self.assertIn("Install, Run and Test", text)
        self.assertIn("only from what the repository states", text)
        self.assertIn("Install, Run and Test are written only when the repository states their commands", text)
        self.assertIn("a section with no command is left out", text)
        self.assertNotIn("When the repository states none, the field stays as a field to fill", text)

    def test_a_project_with_no_stack_gets_only_the_title_and_what_it_is(self):
        self.assertIn("only the title, its one-line description and What it is", self.section())

    def test_it_is_written_only_when_the_repository_has_no_readme(self):
        self.assertIn("no `README.md`", self.section())


    def test_the_content_is_in_the_project_language_and_the_structure_in_english(self):
        text = self.section()
        self.assertIn("project's `Language`", text)
        self.assertIn("section names and every field that stays to fill are kept exactly as the template has them, in English", text)


class SetupExistingReadme(unittest.TestCase):
    def section(self):
        return skill().split("## 9. Write the project README")[1].split("## 10. Write the code layout")[0]

    def test_an_existing_readme_is_never_replaced_or_rewritten(self):
        text = self.section()
        self.assertIn("already has a `README.md`", text)
        self.assertIn("never replace or rewrite it", text)

    def test_its_headings_are_compared_with_the_four_of_the_template(self):
        text = self.section()
        self.assertIn("Compare its headings", text)
        self.assertIn("counts as present", text)
        self.assertIn('"Installation" for Install', text)

    def test_only_the_missing_sections_are_proposed_and_not_written(self):
        text = self.section()
        self.assertIn("Propose only the sections it lacks", text)
        self.assertIn("do not write them", text)

    def test_a_proposed_section_with_no_command_keeps_its_command_as_a_field(self):
        self.assertIn("A proposed Install, Run or Test whose command the repository does not state is still proposed, "
                      "with its command as a field to fill", self.section())


class SetupCodeLayout(unittest.TestCase):
    def section(self):
        return skill().split("## 10. Write the code layout")[1].split("## 12. Report")[0]

    def test_the_code_layout_comes_after_the_readme_and_before_the_report(self):
        text = skill()
        self.assertLess(text.index("## 9. Write the project README"), text.index("## 10. Write the code layout"))
        self.assertLess(text.index("## 10. Write the code layout"), text.index("## 12. Report"))


    def test_it_writes_one_line_per_component_with_its_name_type_and_path(self):
        text = self.section()
        self.assertIn("`## Code layout`", text)
        self.assertIn("one line per component", text)
        for part in ("name", "`domain`", "`technical`", "path"):
            self.assertIn(part, text)

    def test_it_writes_the_named_layout_the_adr_cites_the_two_rules_and_the_validator_command(self):
        text = self.section()
        self.assertIn("named layout", text)
        self.assertIn("what changes together stays together", text)
        self.assertIn("one direction", text)
        self.assertIn("validator", text)

    def test_it_copies_no_fixed_list_of_folders(self):
        text = self.section()
        self.assertIn("no fixed list of folders", text)
        self.assertNotIn("**Folders:**", text)


    def test_without_an_adr_it_invents_no_layout_and_says_architecture_has_not_decided_it(self):
        text = self.section()
        self.assertIn("invent no layout", text)
        self.assertIn("`architecture` has not decided it yet", text)


if __name__ == "__main__":
    unittest.main()
