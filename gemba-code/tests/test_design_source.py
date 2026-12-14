import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheBlockNamesTheDesignSource(unittest.TestCase):
    def test_the_block_has_the_design_source_after_the_related_tests(self):
        block = read("skills", "setup", "assets", "gemba-block.md")
        self.assertIn("- Design source: <claude.ai artifact link | none>", block)
        self.assertLess(block.index("- Related tests:"), block.index("- Design source:"))
        self.assertIn("| Design source |", block)

    def test_setup_asks_for_it_and_proposes_the_link_of_the_prototype_section(self):
        text = read("skills", "setup", "SKILL.md")
        self.assertIn("| Design source |", text)
        self.assertIn("`Prototype` section of the `Design` page", text)
        self.assertIn("wait for the person to confirm it", text)

    def test_the_readme_lists_the_design_source_among_the_block_fields(self):
        self.assertIn("the design source", read("README.md"))


if __name__ == "__main__":
    unittest.main()
