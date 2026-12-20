import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
WHITEBOARD = os.path.join(ROOT, "skills", "story-map", "references", "whiteboard.md")


def text():
    with open(WHITEBOARD, encoding="utf-8") as f:
        return f.read()


def sections():
    """The `##` headings of the reference, in order, without the index."""
    return [h for h in re.findall(r"(?m)^## (.+)$", text()) if h != "Contents"]


def index():
    return text().split("## Contents\n")[1].split("\n## ")[0]


class WhiteboardOpensWithAnIndex(unittest.TestCase):
    def test_the_first_section_is_the_index(self):
        self.assertEqual(re.findall(r"(?m)^## (.+)$", text())[0], "Contents")

    def test_the_index_links_every_section_in_order(self):
        links = re.findall(r"\[([^\]]+)\]\(#([^)]+)\)", index())
        self.assertEqual(links, [(name, name.lower().replace(" ", "-")) for name in sections()])

    def test_it_keeps_every_section(self):
        self.assertEqual(sections(), ["Reading", "Elements", "Colors", "Creating", "Patching"])


if __name__ == "__main__":
    unittest.main()
