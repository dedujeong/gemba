"""At session start, a project with setup whose git hooks are not installed is told that the rules are not checked."""
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_session_start_hook import ROOT, read_context, run_session_start  # noqa: E402

INSTALLER = os.path.join(ROOT, "skills", "setup", "scripts", "install_git_hooks.py")
GEMBA = "## Gemba\n\n- Jira Project: ABC\n- Integration: merge\n- Language: es-MX\n"


def install(repo):
    spec = importlib.util.spec_from_file_location("install_git_hooks", INSTALLER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.install(repo)


class GitHooksAtSessionStart(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        subprocess.run(["git", "init", "-q", "-b", "main", self.project], check=True)

    def gemba(self):
        with open(os.path.join(self.project, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(GEMBA)

    def warning(self):
        """The git hooks section of what the session start says, or "" without one."""
        text = run_session_start(ROOT, self.project).replace(read_context(ROOT), "")
        match = re.search(r"^## Gemba: git hooks\n.*?(?=^## |\Z)", text, re.M | re.S)
        return match.group(0) if match else ""

    def test_a_project_without_the_git_hooks_is_told_and_setup_is_proposed(self):
        self.gemba()
        warning = self.warning()
        self.assertIn("not checked", warning)
        self.assertIn("setup", warning)
        self.assertIn("reference-transaction", warning)
        self.assertIn("pre-push", warning)

    def test_a_project_with_one_hook_missing_names_only_that_one(self):
        self.gemba()
        install(self.project)
        os.remove(os.path.join(self.project, ".git", "hooks", "pre-push"))
        warning = self.warning()
        self.assertIn("pre-push", warning)
        self.assertNotIn("reference-transaction", warning)

    def test_a_hook_of_the_project_with_the_same_name_is_not_the_methods(self):
        self.gemba()
        install(self.project)
        with open(os.path.join(self.project, ".git", "hooks", "pre-push"), "w", encoding="utf-8") as f:
            f.write("#!/bin/sh\nexit 0\n")
        self.assertIn("pre-push", self.warning())

    def test_a_copy_of_an_earlier_setup_is_out_of_date(self):
        self.gemba()
        install(self.project)
        path = os.path.join(self.project, ".git", "hooks", "reference-transaction")
        with open(path, "a", encoding="utf-8") as f:
            f.write("# an earlier version\n")
        warning = self.warning()
        self.assertIn("reference-transaction", warning)
        self.assertIn("out of date", warning)
        self.assertIn("setup", warning)
        self.assertNotIn("pre-push", warning)

    def test_a_project_with_both_hooks_installed_is_told_nothing(self):
        self.gemba()
        install(self.project)
        self.assertEqual(self.warning(), "")

    def test_a_project_without_the_gemba_section_is_told_nothing(self):
        self.assertEqual(self.warning(), "")


if __name__ == "__main__":
    unittest.main()
