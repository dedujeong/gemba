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


class TheWayToRebuildIsWritten(unittest.TestCase):
    def test_implement_rebuilds_in_place_and_runs_the_tests_on_each_commit(self):
        text = build_section()
        for words in ("rebuilt, not only corrected", "--keep-base", '--exec "<Tests>"', "git reset HEAD~1",
                      'git commit --amend -m', "never `reword`", "git rebase --continue", "`none`",
                      "run `<Tests>` yourself after each earlier commit", "sed -i.bak", "git log --oneline",
                      "Check with `git status` that the rebase stopped"):
            self.assertIn(words, text)

    def test_the_method_names_both_rebases_and_neither_moves_the_base(self):
        text = read("references", "context.md")
        self.assertIn("git rebase -i --keep-base", text)
        self.assertIn("never `reword`", text)
        self.assertIn("neither moves the branch off its base", text)
        self.assertIn("--keep-base", text.split("git commit --fixup")[1].split(")")[0])


class TheWrittenCommandsPassTheHook(BranchWithUnpushedCommits):
    def test_the_hook_lets_the_rebuild_of_implement_through(self):
        self.passes(rebuild_command().replace("<sha>", "abc1234").replace("<Tests>", "python3 -m unittest"))

    def test_the_fixup_of_implement_passes_after_develop_moved(self):
        move_develop(self.repo)
        self.passes(re.search(r"`(GIT_SEQUENCE_EDITOR=: git rebase[^`]*)`", build_section()).group(1))

if __name__ == "__main__":
    unittest.main()
