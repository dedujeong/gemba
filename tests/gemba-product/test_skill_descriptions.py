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


if __name__ == "__main__":
    unittest.main()
