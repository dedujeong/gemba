"""The manifest of Gemba Code declares the oldest Claude Code that runs it: the hooks in args form with `if`, and the
skills with `when_to_use`, `arguments` and `effort`, were checked on that version."""
import json
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
MINIMUM = ">=2.1.353"


class TheManifestDeclaresTheMinimumClaudeCode(unittest.TestCase):
    def manifest(self):
        with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            return json.load(f)

    def test_it_declares_the_version_the_plugin_was_checked_on(self):
        self.assertEqual(self.manifest().get("engines"), {"claude-code": MINIMUM})

    def test_the_minimum_is_one_that_knows_the_engines_field(self):
        # Claude Code before 2.1.323 rejects a manifest with `engines` instead of ignoring it.
        version = tuple(int(n) for n in re.fullmatch(r">=(\d+)\.(\d+)\.(\d+)", MINIMUM).groups())
        self.assertGreaterEqual(version, (2, 1, 323))


class TheManifestDescriptionIsInTheProjectLanguage(unittest.TestCase):
    ENGLISH_WORDS = {"the", "to", "and", "each", "one", "of", "from"}

    def test_the_description_has_no_english_words(self):
        with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            description = json.load(f)["description"]
        words = set(re.findall(r"[a-z]+", description.lower()))
        self.assertEqual(words & self.ENGLISH_WORDS, set())


if __name__ == "__main__":
    unittest.main()
