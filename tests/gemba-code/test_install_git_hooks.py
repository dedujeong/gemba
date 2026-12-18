import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "skills", "setup", "scripts", "install_git_hooks.py")
HOOK = os.path.join(ROOT, "skills", "setup", "scripts", "git_hook.py")
NAMES = ("reference-transaction", "pre-push")


def git(folder, *args):
    return subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True).stdout.strip()


class InstallGitHooks(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.folder)
        self.repo = os.path.join(self.folder, "repo")
        os.mkdir(self.repo)
        git(self.repo, "init", "-q", "-b", "main")
        self.hooks = os.path.join(self.repo, ".git", "hooks")

    def run_script(self, folder=None):
        return subprocess.run([sys.executable, SCRIPT, folder or self.repo], capture_output=True, text=True)

    def read(self, name):
        with open(os.path.join(self.hooks, name), encoding="utf-8") as f:
            return f.read()

    def test_both_hooks_are_installed_executable(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        with open(HOOK, encoding="utf-8") as f:
            source = f.read()
        for name in NAMES:
            self.assertEqual(self.read(name), source)
            self.assertTrue(os.access(os.path.join(self.hooks, name), os.X_OK))
            self.assertIn(name, result.stdout)

    def test_running_it_again_updates_its_own_hooks(self):
        self.run_script()
        path = os.path.join(self.hooks, "pre-push")
        with open(path, "a", encoding="utf-8") as f:
            f.write("# an old copy\n")
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("# an old copy", self.read("pre-push"))

    def test_a_hook_of_the_project_is_kept_and_named(self):
        own = "#!/bin/sh\necho the project's own hook\n"
        with open(os.path.join(self.hooks, "pre-push"), "w", encoding="utf-8") as f:
            f.write(own)
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.read("pre-push"), own)
        self.assertIn("pre-push", result.stdout)
        self.assertIn("not installed", result.stdout)
        self.assertIn("Gemba Code git hook", self.read("reference-transaction"))

    def test_a_worktree_gets_them_in_the_common_folder(self):
        subprocess.run(["git", "-C", self.repo, "-c", "user.name=a", "-c", "user.email=a@example.com",
                        "commit", "-q", "--allow-empty", "-m", "initial commit"], check=True)
        worktree = os.path.join(self.folder, "worktree")
        git(self.repo, "worktree", "add", "-q", "-b", "other", worktree)
        result = self.run_script(worktree)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Gemba Code git hook", self.read("pre-push"))

    def test_a_project_with_its_own_hooks_path_gets_none(self):
        git(self.repo, "config", "core.hooksPath", ".husky")
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("core.hooksPath", result.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.repo, ".husky", "pre-push")))
        self.assertFalse(os.path.exists(os.path.join(self.hooks, "pre-push")))

    def test_a_folder_that_is_not_a_repository_fails(self):
        result = self.run_script(self.folder)
        self.assertEqual(result.returncode, 1)
        self.assertIn("not a git repository", result.stderr)


if __name__ == "__main__":
    unittest.main()
