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


class ScriptsFoundFromAnyFolder(unittest.TestCase):
    def test_every_script_a_skill_runs_exists_from_the_plugin(self):
        calls = 0
        for folder, path in skill_files():
            for script in re.findall(r"python3 (\S+\.py)", read(path)):
                calls += 1
                with self.subTest(file=os.path.relpath(path, ROOT), script=script):
                    self.assertRegex(script, r"^\$\{CLAUDE_(SKILL_DIR|PLUGIN_ROOT)\}/")
                    resolved = script.replace("${CLAUDE_SKILL_DIR}", folder).replace("${CLAUDE_PLUGIN_ROOT}", ROOT)
                    self.assertTrue(os.path.isfile(resolved))
        self.assertGreater(calls, 0)


if __name__ == "__main__":
    unittest.main()
