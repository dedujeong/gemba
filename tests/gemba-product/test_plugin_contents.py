"""The folder of the plugin holds only what an install uses: its tests live outside it."""
import json
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.join(REPO, "gemba-product")
MANIFEST = os.path.join(ROOT, ".claude-plugin", "plugin.json")


def manifest():
    with open(MANIFEST, encoding="utf-8") as file:
        return json.load(file)


class TheManifestDependsOnGembaCode(unittest.TestCase):
    def test_lists_gemba_code_in_its_dependencies(self):
        names = [entry if isinstance(entry, str) else entry.get("name")
                 for entry in manifest().get("dependencies", [])]
        self.assertIn("gemba-code", names)


class TheHooksComeFromGembaCode(unittest.TestCase):
    def test_has_no_hooks_folder(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, "hooks")))

    def test_the_manifest_declares_no_hooks(self):
        self.assertNotIn("hooks", manifest())


class TheInstalledPluginHasNoTests(unittest.TestCase):
    def test_no_tests_folder_and_no_test_file_in_the_plugin(self):
        found = []
        for folder, dirs, files in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d not in ("evals", "__pycache__")]
            found += [os.path.join(folder, d) for d in dirs if d == "tests"]
            found += [os.path.join(folder, f) for f in files if f.startswith("test_") and f.endswith(".py")]
        self.assertEqual(found, [])


if __name__ == "__main__":
    unittest.main()
