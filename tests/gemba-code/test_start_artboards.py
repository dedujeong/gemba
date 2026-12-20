import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class StartNamesTheArtboards(unittest.TestCase):


    def test_the_story_template_has_the_section_after_the_criteria(self):
        template = read("skills", "start", "assets", "story.md")
        self.assertIn("### Artboards", template)
        self.assertLess(template.index("### Acceptance criteria"), template.index("### Artboards"))


if __name__ == "__main__":
    unittest.main()
