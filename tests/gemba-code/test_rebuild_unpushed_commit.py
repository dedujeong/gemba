"""The commands implement writes to rebuild or fold an unpushed commit pass the git hook of the method."""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_git_hook import Repository, git, plain  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def build_section():
    with open(os.path.join(ROOT, "skills", "implement", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def rebuild_command():
    return re.search(r"`(GIT_SEQUENCE_EDITOR=[^`]*git rebase -i --keep-base[^`]*)`", build_section()).group(1)


class TheWrittenCommandsPassTheHook(Repository):
    def setUp(self):
        super().setUp()
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        plain(self.repo, "commit", "-q", "--allow-empty", "--fixup", "HEAD")

    def passes(self, command):
        result = self.agent(command)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("Gemba rule", result.stderr)

    def test_the_hook_lets_the_rebuild_of_implement_through(self):
        sha = git(self.repo, "rev-parse", "--short", "HEAD~1")
        self.passes(rebuild_command().replace("<sha>", sha).replace("<Tests>", "true") + " && git rebase --continue")

    def test_the_fixup_of_implement_passes_after_develop_moved(self):
        plain(self.repo, "switch", "-q", "-c", "story/ABC-2-other", "develop")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add another thing")
        plain(self.repo, "switch", "-q", "develop")
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-2-other")
        plain(self.repo, "switch", "-q", "story/ABC-1-a-story")
        self.passes(re.search(r"`(GIT_SEQUENCE_EDITOR=: git rebase[^`]*)`", build_section()).group(1))
        self.assertEqual(self.tip(), "feat: add a thing")


if __name__ == "__main__":
    unittest.main()
