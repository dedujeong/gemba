import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFERENCE = os.path.join(ROOT, "references", "confluence-calls.md")


def section(title):
    with open(REFERENCE, encoding="utf-8") as f:
        text = f.read()
    parts = text.split(f"\n## {title}\n", 1)
    if len(parts) < 2:
        raise AssertionError(f"no section {title}")
    return parts[1].split("\n## ", 1)[0]


SECTIONS = {
    "Check a space": ("executeRead", "listConfluenceSpaces", '"keys"'),
    "Search content": ("executeRead", "searchConfluence", '"cql"'),
    "Read a page": ("executeRead", "getConfluenceContent", '"detail": "full"'),
    "Read a whiteboard": ("executeRead", "getConfluenceContent", '"content_format": "svg"'),
    "Create a folder": ("createConfluenceContent", '"contentType": "folder"', '"parent"'),
    "Create a page": ("createConfluenceContent", '"contentType": "page"', '"parent"'),
    "Set the status of a page": ("listConfluenceAvailableContentStatuses", "setConfluenceContentStatus", '"id"'),
    "Patch a whiteboard": ("updateConfluenceContent", '"format": "svg"', "context"),
}


class ConfluenceCalls(unittest.TestCase):
    def test_every_call_has_its_operation_and_inputs(self):
        for title, words in SECTIONS.items():
            with self.subTest(call=title):
                text = section(title)
                for word in words:
                    self.assertIn(word, text)

    def test_a_whiteboard_patch_carries_the_current_svg_and_is_read_again(self):
        text = section("Patch a whiteboard")
        self.assertIn("context.content", text)
        self.assertIn("read the board again", text)

    def test_the_status_of_a_page_is_never_set_with_an_update(self):
        self.assertNotIn("updateConfluenceContent", section("Set the status of a page"))


import re

CONFLUENCE_SKILLS = ("setup", "implement", "close", "session-close")
OPERATIONS = ("listConfluenceSpaces", "searchConfluence", "getConfluenceContent", "createConfluenceContent",
              "updateConfluenceContent", "setConfluenceContentStatus", "listConfluenceAvailableContentStatuses")


def skill(name):
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class SkillsMakeTheCallsFromTheReference(unittest.TestCase):
    def test_the_skills_that_call_confluence_point_to_the_reference(self):
        for name in CONFLUENCE_SKILLS:
            with self.subTest(skill=name):
                self.assertIn("Every call to Confluence is the one written in `../../references/confluence-calls.md`",
                              skill(name))

    def test_every_confluence_operation_a_skill_names_is_named_by_its_call(self):
        with open(REFERENCE, encoding="utf-8") as f:
            titles = re.findall(r"^## (.+)$", f.read(), re.MULTILINE)
        for name in sorted(os.listdir(os.path.join(ROOT, "skills"))):
            text = skill(name)
            for operation in OPERATIONS:
                for match in re.finditer(rf"`{operation}`", text):
                    before = text[max(0, match.start() - 60):match.start()]
                    with self.subTest(skill=name, operation=operation):
                        self.assertTrue(any(f"{title} (" in before for title in titles),
                                        f"{operation} is not named by a call of the reference: ...{before}")
