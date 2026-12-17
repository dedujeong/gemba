import os
import re
import unittest

from test_history_rules_hook import BranchWithUnpushedCommits, move_develop

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*path):
    with open(os.path.join(ROOT, *path), encoding="utf-8") as f:
        return f.read()


def build_section():
    return read("skills", "implement", "SKILL.md").split("## 8. Build each criterion")[1].split("## 9.")[0]


def rebuild_command():
    return re.search(r"`(GIT_SEQUENCE_EDITOR=[^`]*git rebase -i --keep-base[^`]*)`", build_section()).group(1)


class TheWrittenCommandsPassTheHook(BranchWithUnpushedCommits):
    def test_the_hook_lets_the_rebuild_of_implement_through(self):
        self.passes(rebuild_command().replace("<sha>", "abc1234").replace("<Tests>", "python3 -m unittest"))

    def test_the_fixup_of_implement_passes_after_develop_moved(self):
        move_develop(self.repo)
        self.passes(re.search(r"`(GIT_SEQUENCE_EDITOR=: git rebase[^`]*)`", build_section()).group(1))

if __name__ == "__main__":
    unittest.main()
