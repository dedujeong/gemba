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
