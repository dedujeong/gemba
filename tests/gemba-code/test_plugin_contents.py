"""The folder of the plugin holds only what an install uses: its tests and development scripts live outside it."""
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.join(REPO, "gemba-code")


class TheInstalledPluginHasNoTests(unittest.TestCase):
    def test_no_tests_folder_and_no_test_file_in_the_plugin(self):
        found = []
        for folder, dirs, files in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d not in ("evals", "__pycache__")]
            found += [os.path.join(folder, d) for d in dirs if d == "tests"]
            found += [os.path.join(folder, f) for f in files if f.startswith("test_") and f.endswith(".py")]
        self.assertEqual(found, [])

    def test_the_eval_runner_lives_outside_the_plugin(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, "scripts", "rerun_eval.py")))
        self.assertTrue(os.path.isfile(os.path.join(REPO, "scripts", "rerun_eval.py")))


if __name__ == "__main__":
    unittest.main()
