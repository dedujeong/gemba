import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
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

    def test_an_example_with_a_version_file_says_the_bump_message(self):
        with_file = [e for e in sections(read(TEMPLATE)) if "- Version: none" not in e]
        self.assertTrue(with_file)
        for example in with_file:
            self.assertRegex(example, r"- Bump: `chore(\([a-z]+\))?: bump [^`]*vX\.Y\.Z`")

    def test_an_example_without_a_version_file_has_no_bump(self):
        for example in sections(read(TEMPLATE)):
            if "- Version: none" in example:
                self.assertNotIn("- Bump:", example)

    def test_an_example_with_a_deploy_says_how_it_is_checked(self):
        with_deploy = [e for e in sections(read(TEMPLATE)) if "- Deploy: none" not in e]
        self.assertTrue(with_deploy)
        for example in with_deploy:
            self.assertIn("- Check:", example)


    def test_the_section_names_files_and_never_copies_deploy_steps(self):
        for example in sections(read(TEMPLATE)):
            for command in ("wrangler", "npm run", "deploy --", "supabase db push", "vercel"):
                self.assertNotIn(command, example)


class SkillSavesTheSection(unittest.TestCase):
    def test_it_writes_the_section_from_the_template(self):
        self.assertIn("`assets/release-section.md`", read(SKILL))


class ReleaseNotesTemplate(unittest.TestCase):
    def test_the_skill_template_has_the_four_sections_and_the_full_changelog(self):
        text = read(NOTES)
        for heading in ("## Added", "## Changed", "## Fixed", "## Removed"):
            self.assertIn(heading, text)
        self.assertIn("**Full Changelog**", text)


class BreakingInTheNotes(unittest.TestCase):
    def test_the_template_opens_with_breaking(self):
        text = read(NOTES)
        self.assertIn("## Breaking", text)
        self.assertLess(text.index("## Breaking"), text.index("## Added"))

    def test_the_skill_reads_the_commits_marked_with_a_bang(self):
        self.assertIn("Breaking", read(SKILL))
        self.assertIn("`!`", read(SKILL))


class DeprecatedInTheNotes(unittest.TestCase):
    def test_the_template_has_deprecated_after_changed(self):
        text = read(NOTES)
        self.assertIn("## Deprecated", text)
        self.assertLess(text.index("## Changed"), text.index("## Deprecated"))

    def test_the_skill_asks_what_is_deprecated(self):
        self.assertRegex(read(SKILL), r"ask[^.]*deprecated")


REPO_NOTES = os.path.join(os.path.dirname(ROOT), ".github", "release-notes.md")


def body_lines(text):
    """The lines of a notes template after its title comment, without blanks."""
    body = re.sub(r"(?s)\A<!--.*?-->", "", text)
    return [line for line in body.splitlines() if line.strip()]


def sections_with_guidance(text):
    lines = body_lines(text)
    return [(line, lines[i + 1]) for i, line in enumerate(lines) if line.startswith("## ")]


class RepoReleaseNotesTemplate(unittest.TestCase):
    def test_the_repo_template_opens_like_the_plugin_template(self):
        self.assertEqual(body_lines(read(REPO_NOTES))[0], body_lines(read(NOTES))[0])

    def test_the_repo_template_has_the_sections_of_the_plugin_template(self):
        self.assertEqual(sections_with_guidance(read(REPO_NOTES)), sections_with_guidance(read(NOTES)))

    def test_the_repo_template_compares_with_the_same_plugin(self):
        line = [l for l in body_lines(read(REPO_NOTES)) if l.startswith("**Full Changelog**")]
        self.assertEqual(len(line), 1)
        self.assertIn("same plugin", line[0])


if __name__ == "__main__":
    unittest.main()
