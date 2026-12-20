import glob
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SPEC_FIELDS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}


def skills():
    for path in sorted(glob.glob(os.path.join(ROOT, "gemba-product", "skills", "*", "SKILL.md"))):
        with open(path, encoding="utf-8") as f:
            yield os.path.basename(os.path.dirname(path)), f.read().split("---", 2)[1]


class TheFrontmatterUsesOnlyTheFieldsOfTheSkillSpec(unittest.TestCase):
    """Gemba Product also runs in claude.ai, which reads only the fields of the skill spec."""

    def test_every_field_is_one_of_the_spec(self):
        for name, frontmatter in skills():
            fields = {line.split(":", 1)[0] for line in frontmatter.splitlines() if line and not line.startswith(" ")}
            with self.subTest(skill=name):
                self.assertLessEqual(fields, SPEC_FIELDS)



def description(frontmatter):
    return next(line for line in frontmatter.splitlines() if line.startswith("description:"))[len("description:"):].strip()


class EachDescriptionLeadsWithItsMainCase(unittest.TestCase):
    """The list of skills cuts long descriptions, so the main case comes first, in a short sentence."""

    def test_the_first_sentence_is_short_and_the_second_says_when_to_use_it(self):
        for name, frontmatter in skills():
            first, rest = description(frontmatter).split(". ", 1)
            with self.subTest(skill=name):
                self.assertLessEqual(len(first) + 1, 120, first)
                self.assertTrue(rest.startswith("Use when"), rest[:60])


if __name__ == "__main__":
    unittest.main()
