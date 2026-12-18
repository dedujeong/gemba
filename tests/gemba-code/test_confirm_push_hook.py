"""The push question: every command whose text has a git push asks the maintainer, read with no parser."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "hooks", "confirm_push.py")

GEMBA_CLAUDE_MD = "## Gemba\n\n- Jira Project: ABC\n- Confluence Space: ABC\n- Integration: merge\n- Language: es-MX\n"


def git(repo, *args):
    subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True)


def make_repo(claude_md=GEMBA_CLAUDE_MD):
    """A repository on develop with an origin remote, and a CLAUDE.md when one is given."""
    repo = tempfile.mkdtemp()
    git(repo, "init", "-q", "-b", "develop")
    git(repo, "remote", "add", "origin", "https://example.com/acme/app.git")
    if claude_md is not None:
        with open(os.path.join(repo, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(claude_md)
    return repo


def alone():
    """A copy of the hook with only the Gemba block module next to it: no parser to import."""
    folder = tempfile.mkdtemp()
    shutil.copy(SCRIPT, folder)
    shutil.copy(os.path.join(ROOT, "hooks", "gemba_block.py"), folder)
    return folder, os.path.join(folder, "confirm_push.py")


def run_hook(script, cwd, command, tool="Bash"):
    """Runs the hook the way Claude Code does: JSON on stdin, in the project."""
    event = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": {"command": command}, "cwd": cwd}
    return subprocess.run([sys.executable, script], input=json.dumps(event), cwd=cwd, capture_output=True, text=True)


def decision(result):
    """The hook output as the object Claude Code reads, or None when the hook printed nothing."""
    if not result.stdout.strip():
        return None
    return json.loads(result.stdout)["hookSpecificOutput"]


class Hook(unittest.TestCase):
    def setUp(self):
        self.repo = make_repo()
        self.addCleanup(shutil.rmtree, self.repo)
        folder, self.script = alone()
        self.addCleanup(shutil.rmtree, folder)

    def run_in(self, cwd, command, tool="Bash"):
        result = run_hook(self.script, cwd, command, tool)
        self.assertEqual(result.returncode, 0, result.stderr)
        return decision(result)


class AsksOnEveryPush(Hook):
    def test_every_way_of_writing_a_push_asks(self):
        for command in ("git push",
                        "git push origin develop",
                        "cd sub && git push origin develop",
                        "git -C . push",
                        "git -c push.default=current push",
                        'bash -c "git push origin develop"',
                        "sudo git push",
                        "git status\ngit push origin --delete story/ABC-1-a-story"):
            out = self.run_in(self.repo, command)
            self.assertIsNotNone(out, command)
            self.assertEqual(out["permissionDecision"], "ask", command)
            self.assertIn("git push", out["permissionDecisionReason"], command)

    def test_a_push_written_with_quotes_or_backslashes_asks(self):
        for command in ("git pu''sh origin develop", "git -c alias.x='pu''sh' x origin develop", 'git p\\ush',
                        'git config alias.up "pu""sh"'):
            out = self.run_in(self.repo, command)
            self.assertIsNotNone(out, command)
            self.assertEqual(out["permissionDecision"], "ask", command)

    def test_a_push_that_skips_the_git_hooks_is_denied(self):
        for command in ("git push --no-verify origin develop", "git push -q --no-verify --force origin develop"):
            out = self.run_in(self.repo, command)
            self.assertEqual(out["permissionDecision"], "deny", command)
            self.assertIn("--no-verify", out["permissionDecisionReason"], command)

    def test_a_command_that_only_mentions_a_push_asks_too(self):
        out = self.run_in(self.repo, 'echo "git push"')
        self.assertEqual(out["permissionDecision"], "ask")

    def test_the_project_is_found_from_a_subfolder(self):
        sub = os.path.join(self.repo, "docs")
        os.mkdir(sub)
        self.assertEqual(self.run_in(sub, "git push origin develop")["permissionDecision"], "ask")


class AsksOnEveryForcedDeletionOfABranch(Hook):
    def test_every_way_of_forcing_the_deletion_of_a_branch_asks(self):
        for command in ("git branch -D story/ABC-1-a-story",
                        "git branch -q -D story/ABC-1-a-story",
                        "git branch -df story/ABC-1-a-story",
                        "git branch -fd story/ABC-1-a-story",
                        "git branch --delete --force story/ABC-1-a-story",
                        "git branch --del --forc story/ABC-1-a-story",
                        "git branch -d --force story/ABC-1-a-story",
                        "git -C . branch -D story/ABC-1-a-story",
                        "git switch develop && git branch -D story/ABC-1-a-story"):
            out = self.run_in(self.repo, command)
            self.assertIsNotNone(out, command)
            self.assertEqual(out["permissionDecision"], "ask", command)
            self.assertIn("branch", out["permissionDecisionReason"], command)

    def test_a_deletion_of_a_merged_branch_and_a_listing_print_nothing(self):
        for command in ("git branch -d story/ABC-1-a-story", "git branch", "git branch --show-current",
                        "git switch -c story/ABC-2-other develop"):
            self.assertIsNone(self.run_in(self.repo, command), command)


class StaysOutOfTheWay(Hook):
    def test_a_command_with_no_git_push_prints_nothing(self):
        for command in ("git status", "git pull origin develop", "ls push", "git log --oneline -3"):
            self.assertIsNone(self.run_in(self.repo, command), command)

    def test_a_tool_that_is_not_bash_prints_nothing(self):
        self.assertIsNone(self.run_in(self.repo, "git push origin develop", tool="Read"))

    def test_a_project_without_the_gemba_section_prints_nothing(self):
        for claude_md in (None, "## Notes\n\nNothing about the method.\n"):
            repo = make_repo(claude_md)
            self.addCleanup(shutil.rmtree, repo)
            self.assertIsNone(self.run_in(repo, "git push origin develop"), repr(claude_md))
            self.assertIsNone(self.run_in(repo, "git branch -D story/ABC-1-a-story"), repr(claude_md))


class FailsClosed(unittest.TestCase):
    def test_a_push_asks_when_the_gemba_block_module_cannot_be_loaded(self):
        folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, folder)
        shutil.copy(SCRIPT, folder)
        result = run_hook(os.path.join(folder, "confirm_push.py"), folder, "git push origin develop")
        self.assertEqual(decision(result)["permissionDecision"], "ask")
        result = run_hook(os.path.join(folder, "confirm_push.py"), folder, "git branch -D story/ABC-1-a-story")
        self.assertEqual(decision(result)["permissionDecision"], "ask")


if __name__ == "__main__":
    unittest.main()
