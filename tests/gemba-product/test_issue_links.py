import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
REFERENCE = os.path.join(ROOT, "references", "issue-links.md")
LINE = "Every issue it mentions is a link, as in `../../references/issue-links.md`."
WRITERS = ("pitch", "interview-kit", "architecture", "story-map")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class LinksEveryIssueItMentions(unittest.TestCase):
    def test_the_reference_reads_each_key_once_with_the_call_it_names(self):
        text = read(REFERENCE)
        self.assertIn("`executeRead` → `getJiraIssue`", text)
        self.assertIn("once per key", text)

    def test_a_key_that_is_read_is_an_inline_smart_link_on_the_jira_site_of_the_block(self):
        text = read(REFERENCE)
        self.assertIn('`<a href="https://<Jira Site>/browse/<KEY>" data-card-appearance="inline"></a>`', text)
        self.assertIn("the `Jira Site` of the Gemba block", text)

    def test_it_covers_the_keys_of_another_project_of_the_same_site(self):
        self.assertIn("of another project of the same site", read(REFERENCE))

    def test_a_key_that_could_not_be_read_stays_as_plain_text_and_the_maintainer_is_told(self):
        self.assertIn("A key that could not be read stays as plain text: tell the maintainer which ones, once and in the "
                      "project's `Language`", read(REFERENCE))

    def test_every_skill_that_writes_a_page_points_to_the_reference(self):
        for name in WRITERS:
            with self.subTest(skill=name):
                self.assertIn(LINE, read(os.path.join(ROOT, "skills", name, "SKILL.md")))


if __name__ == "__main__":
    unittest.main()
