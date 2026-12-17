import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def walk_section():
    with open(os.path.join(ROOT, "skills", "implement", "SKILL.md"), encoding="utf-8") as f:
        text = f.read()
    match = re.search(r"^## 6\. Walk the work\n(.*?)(?=^## 7\. )", text, re.S | re.M)
    assert match, "no section 6"
    return match.group(1)


class ImplementReadsOnlyTheNamedArtboards(unittest.TestCase):


    def test_without_named_artboards_it_stops_and_asks_which_before_reading_the_design(self):
        text = walk_section()
        self.assertIn("has no `### Artboards`", text)
        self.assertIn("stop and ask which artboards it uses", text)
        self.assertIn("before reading the design", text)


if __name__ == "__main__":
    unittest.main()
