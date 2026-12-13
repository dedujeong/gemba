import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

from test_confirm_push_hook import git, make_repo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOK = os.path.join(ROOT, "hooks", "history_rules.py")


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


class TheWrittenCommandPassesTheHook(unittest.TestCase):
    def test_the_hook_lets_the_command_of_implement_through(self):
        repo = make_repo()
        bare = tempfile.mkdtemp()
        self.addCleanup(subprocess.run, ["rm", "-rf", repo, bare])
        git(bare, "init", "-q", "--bare")
        git(repo, "remote", "set-url", "origin", bare)
        git(repo, "push", "-q", "origin", "develop")
        git(repo, "checkout", "-q", "-b", "story/ABC-1-export")
        git(repo, "commit", "-q", "--allow-empty", "-m", "feat: one")
        command = rebuild_command().replace("<sha>", "abc1234").replace("<Tests>", "python3 -m unittest")
        event = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command}, "cwd": repo}
        result = subprocess.run([sys.executable, HOOK], input=json.dumps(event), cwd=repo, capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stdout), (0, ""), command)

    def test_the_fixup_of_implement_passes_after_develop_moved(self):
        repo = make_repo()
        bare = tempfile.mkdtemp()
        self.addCleanup(subprocess.run, ["rm", "-rf", repo, bare])
        git(bare, "init", "-q", "--bare")
        git(repo, "remote", "set-url", "origin", bare)
        git(repo, "push", "-q", "origin", "develop")
        git(repo, "checkout", "-q", "-b", "story/ABC-1-export")
        git(repo, "commit", "-q", "--allow-empty", "-m", "feat: one")
        git(repo, "checkout", "-q", "develop")
        git(repo, "commit", "-q", "--allow-empty", "-m", "feat: newer")
        git(repo, "checkout", "-q", "story/ABC-1-export")
        command = re.search(r"`(GIT_SEQUENCE_EDITOR=: git rebase[^`]*)`", build_section()).group(1)
        self.assertIn("--keep-base", read("references", "context.md").split("git commit --fixup")[1].split(")")[0])
        event = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command}, "cwd": repo}
        result = subprocess.run([sys.executable, HOOK], input=json.dumps(event), cwd=repo, capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stdout), (0, ""), command)


if __name__ == "__main__":
    unittest.main()
