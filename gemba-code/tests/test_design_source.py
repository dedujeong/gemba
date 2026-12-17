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


    def test_the_readme_lists_the_design_source_among_the_block_fields(self):
        self.assertIn("the design source", read("README.md"))


class TheArtboardsComeFromTheDesignArtifact(unittest.TestCase):
    def test_the_reference_has_the_three_artifact_reads(self):
        text = read("references", "artifact-calls.md")
        for call in ("## List the files", "## Read the index", "## Read an artboard"):
            self.assertIn(call, text)
        self.assertIn("`project/stories.json`", text)
        self.assertIn("`project/<Name>.dc.html`", text)


if __name__ == "__main__":
    unittest.main()
