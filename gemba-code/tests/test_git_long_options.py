import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "generate_git_long_options.py")
TABLE = os.path.join(ROOT, "hooks", "git_long_options.py")


def recorded_version():
    with open(TABLE, encoding="utf-8") as f:
        return re.search(r"Generated from git (\S+)", f.read()).group(1)


class TheTableMatchesGit(unittest.TestCase):
    def test_the_table_is_what_the_recorded_git_generates(self):
        installed = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.split()[-1]
        if installed != recorded_version():
            self.skipTest(f"the table comes from git {recorded_version()}, this is git {installed}")
        result = subprocess.run([sys.executable, SCRIPT, "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, "hooks/git_long_options.py is stale: run scripts/generate_git_long_options.py")


class EverySubcommandIsGenerated(unittest.TestCase):
    def test_every_subcommand_with_value_options_but_worktree_is_generated(self):
        sys.path.insert(0, os.path.join(ROOT, "hooks"))
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import git_commands, generate_git_long_options
        self.assertLessEqual(git_commands.OPTIONS_WITH_A_VALUE.keys() - {"worktree"}, set(generate_git_long_options.SUBCOMMANDS))


if __name__ == "__main__":
    unittest.main()
