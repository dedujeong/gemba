"""Every skill runs its scripts by an absolute path, so they are found from any folder."""
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.join(REPO, "gemba-product")
SKILLS = os.path.join(ROOT, "skills")


def skill_files():
    """The SKILL.md and references of each skill, as (skill folder, path)."""
    for skill in sorted(os.listdir(SKILLS)):
        folder = os.path.join(SKILLS, skill)
        yield folder, os.path.join(folder, "SKILL.md")
        references = os.path.join(folder, "references")
        if os.path.isdir(references):
            for name in sorted(os.listdir(references)):
                if name.endswith(".md"):
                    yield folder, os.path.join(references, name)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class NoRelativeScriptPaths(unittest.TestCase):
    def test_no_skill_calls_a_script_by_a_relative_path(self):
        for _, path in skill_files():
            with self.subTest(file=os.path.relpath(path, ROOT)):
                self.assertEqual(re.findall(r"python3 (?:\.\./|scripts/)\S*", read(path)), [])


if __name__ == "__main__":
    unittest.main()
