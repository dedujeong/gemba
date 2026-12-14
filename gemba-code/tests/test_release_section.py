import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "skills", "release", "assets", "release-section.md")
SKILL = os.path.join(ROOT, "skills", "release", "SKILL.md")
NOTES = os.path.join(ROOT, "skills", "release", "assets", "release-notes.md")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def sections(text):
    """The `## Release` blocks the template shows as examples."""
    return re.findall(r"(?ms)^## Release\n(.*?)(?=^```)", text)


class ReleaseSectionTemplate(unittest.TestCase):
    def test_every_example_has_the_four_lines(self):
        examples = sections(read(TEMPLATE))
        self.assertGreaterEqual(len(examples), 3)
        for example in examples:
            for field in ("- Version:", "- Tag:", "- Deploy:"):
                self.assertIn(field, example)

    def test_an_example_with_a_deploy_says_how_it_is_checked(self):
        with_deploy = [e for e in sections(read(TEMPLATE)) if "- Deploy: none" not in e]
        self.assertTrue(with_deploy)
        for example in with_deploy:
            self.assertIn("- Check:", example)

    def test_a_project_without_a_version_file_takes_the_fix_version(self):
        self.assertTrue(any("fix version" in e for e in sections(read(TEMPLATE))))

    def test_the_section_names_files_and_never_copies_deploy_steps(self):
        for example in sections(read(TEMPLATE)):
            for command in ("wrangler", "npm run", "deploy --", "supabase db push", "vercel"):
                self.assertNotIn(command, example)


class SkillSavesTheSection(unittest.TestCase):
    def test_it_writes_the_section_from_the_template(self):
        self.assertIn("`assets/release-section.md`", read(SKILL))

    def test_it_saves_it_in_its_own_commit_on_the_release_task_branch(self):
        text = read(SKILL)
        self.assertIn("its own commit", text)
        self.assertIn("branch of the release Task", text)
        self.assertIn("apart from the bump", text)

    def test_it_never_copies_the_deploy_steps(self):
        self.assertIn("never copies the steps of the deploy", read(SKILL))


class SkillSaysWhenItRuns(unittest.TestCase):
    def test_it_runs_after_version_close_and_before_the_next_version_start(self):
        self.assertIn(
            "after Gemba Product's `version-close` and before the `version-start` of the next version",
            read(SKILL),
        )


class SkillTagsByThePlugins(unittest.TestCase):
    def test_a_repository_with_several_plugins_tags_with_claude_plugin_tag(self):
        text = read(SKILL)
        self.assertIn("When `plugins` lists two or more", text)
        self.assertIn("`claude plugin tag <plugin> --push`", text)

    def test_the_tag_is_created_and_checked_before_its_push(self):
        text = read(SKILL)
        self.assertIn("create it in its own command", text)
        self.assertIn("`git tag -l vX.Y.Z`", text)

    def test_any_other_repository_tags_vX_Y_Z(self):
        self.assertIn("in any other repository, the tag is `vX.Y.Z`", read(SKILL))


class SkillAsksWhichWorkflowDeploys(unittest.TestCase):
    def test_it_does_not_pick_one_even_as_its_own_reading(self):
        self.assertIn("not even as your own reading", read(SKILL))


class ReleaseNotesTemplate(unittest.TestCase):
    def test_the_skill_template_has_the_four_sections_and_the_full_changelog(self):
        text = read(NOTES)
        for heading in ("## Added", "## Changed", "## Fixed", "## Removed"):
            self.assertIn(heading, text)
        self.assertIn("**Full Changelog**", text)

    def test_the_project_template_wins_over_the_skill_one(self):
        text = read(SKILL)
        self.assertIn("When the project has `.github/release-notes.md`, use it; otherwise use `assets/release-notes.md`", text)


if __name__ == "__main__":
    unittest.main()
