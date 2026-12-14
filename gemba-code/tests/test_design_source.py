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


def section(skill, start, end):
    text = read("skills", skill, "SKILL.md")
    return text.split(start, 1)[1].split(end, 1)[0]


class TheArtboardsComeFromTheDesignArtifact(unittest.TestCase):
    def test_the_reference_has_the_three_artifact_reads(self):
        text = read("references", "artifact-calls.md")
        for call in ("## List the files", "## Read the index", "## Read an artboard"):
            self.assertIn(call, text)
        self.assertIn("`project/stories.json`", text)
        self.assertIn("`project/<Name>.dc.html`", text)

    def test_the_reference_passes_the_link_as_is_and_takes_no_other_way_in(self):
        text = read("references", "artifact-calls.md")
        self.assertIn("the `Design source` link as it is", text)
        self.assertIn("even when the error offers another way to read it", text)

    def test_start_reads_the_index_of_the_artifact_and_the_design_page_without_one(self):
        text = section("start", "### Name the artboards of an interface Story", "### Check the edge cases of a whole version")
        self.assertIn("`Design source`", text)
        self.assertIn("`project/stories.json`", text)
        self.assertIn("../../references/artifact-calls.md", text)
        self.assertIn("`none`, or a block with no `Design source`", text)
        self.assertIn("`Prototype` section of the `Design` page", text)

    def test_implement_opens_only_the_named_artboards_of_the_artifact(self):
        text = section("implement", "## 6. Walk the work", "## 7. ")
        self.assertIn("`Design source`", text)
        self.assertIn("`project/<Name>.dc.html`", text)
        self.assertIn("../../references/artifact-calls.md", text)
        self.assertIn("`none`, or a block with no `Design source`", text)


class AnArtifactThatDoesNotOpenStops(unittest.TestCase):
    RULE = "never read the `Design` page in its place"

    def test_start_stops_and_says_so(self):
        text = section("start", "### Name the artboards of an interface Story", "### Check the edge cases of a whole version")
        self.assertIn("cannot be opened", text)
        self.assertIn(self.RULE, text)

    def test_implement_stops_and_says_so(self):
        text = section("implement", "## 6. Walk the work", "## 7. ")
        self.assertIn("cannot be opened", text)
        self.assertIn(self.RULE, text)


class AnIndexWithoutTheStoryAsks(unittest.TestCase):
    def test_start_asks_when_the_artifact_has_no_index_or_the_index_lacks_the_story(self):
        text = section("start", "### Name the artboards of an interface Story", "### Check the edge cases of a whole version")
        self.assertIn("has no `project/stories.json`", text)
        self.assertIn("its index does not list the story", text)
        self.assertIn("«Artboards: ¿...?»", text)


if __name__ == "__main__":
    unittest.main()
