"""The transition check: a move of a Jira issue of the project is compared with the state of git."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_confirm_push_hook import git, make_repo  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "hooks", "transition_rules.py")
MATCHER = r"mcp__.*__(transitionJiraIssue|executeWrite)"
CLAUDE_CODE = "mcp__claude_ai_Atlassian_MCP__"
CLAUDE_AI = "mcp__Atlassian_MCP__"


def by_name(key, transition, prefix=CLAUDE_CODE):
    """The call of jira-calls.md: executeWrite with the name of the transition."""
    return prefix + "executeWrite", {"cloudId": "c1", "name": "transitionJiraIssue",
                                     "inputs": {"issueIdOrKey": key, "transitionName": transition}}


def direct(key, transition, prefix=CLAUDE_AI):
    """The direct tool, with the transition as {"name": ..}."""
    return prefix + "transitionJiraIssue", {"cloudId": "c1", "issueIdOrKey": key, "transition": {"name": transition}}


def to_status(key, transition, prefix=CLAUDE_CODE):
    """The direct tool, with the status it lands on instead of the transition."""
    return prefix + "transitionJiraIssue", {"cloudId": "c1", "issueIdOrKey": key,
                                            "targetStatus": {"name": transition.replace("to ", "")}}


SHAPES = (by_name, direct, to_status)


def run_hook(repo, call, transcript=None):
    tool_name, tool_input = call
    event = {"hook_event_name": "PreToolUse", "tool_name": tool_name, "tool_input": tool_input, "cwd": repo}
    if transcript:
        event["transcript_path"] = transcript
    return subprocess.run([sys.executable, SCRIPT], input=json.dumps(event), cwd=repo, capture_output=True, text=True)


def decision(result):
    if not result.stdout.strip():
        return None
    return json.loads(result.stdout)["hookSpecificOutput"]


class HookCase(unittest.TestCase):
    def setUp(self):
        self.repo = make_repo()
        self.addCleanup(shutil.rmtree, self.repo)
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "init")

    def branch(self, name):
        git(self.repo, "branch", name)

    def check(self, call, transcript=None):
        result = run_hook(self.repo, call, transcript)
        self.assertEqual(result.returncode, 0, result.stderr)
        return decision(result)


class ImplementWithoutABranch(HookCase):
    def test_asks_before_moving_an_issue_with_no_branch(self):
        for shape in SHAPES:
            with self.subTest(shape=shape.__name__):
                found = self.check(shape("ABC-1", "to Implement"))
                self.assertEqual(found["permissionDecision"], "ask")
                self.assertIn("ABC-1", found["permissionDecisionReason"])

    def test_passes_an_issue_whose_branch_exists(self):
        self.branch("story/ABC-1-export-invoices")
        for shape in SHAPES:
            with self.subTest(shape=shape.__name__):
                self.assertIsNone(self.check(shape("ABC-1", "to Implement")))

    def test_the_branch_of_another_issue_does_not_count(self):
        self.branch("story/ABC-12-export-invoices")
        self.assertEqual(self.check(by_name("ABC-1", "to Implement"))["permissionDecision"], "ask")

    def test_leaves_an_issue_of_another_project_alone(self):
        self.assertIsNone(self.check(by_name("XYZ-1", "to Implement")))

    def test_leaves_a_project_without_the_block_alone(self):
        os.remove(os.path.join(self.repo, "CLAUDE.md"))
        self.assertIsNone(self.check(by_name("ABC-1", "to Implement")))

    def test_asks_when_the_transition_is_given_only_by_its_id(self):
        call = (CLAUDE_AI + "transitionJiraIssue", {"cloudId": "c1", "issueIdOrKey": "ABC-1", "transition": {"id": "41"}})
        self.assertEqual(self.check(call)["permissionDecision"], "ask")

    def test_asks_when_the_issue_is_given_by_its_numeric_id(self):
        self.assertEqual(self.check(by_name("10234", "to Done"))["permissionDecision"], "ask")

    def test_leaves_other_transitions_and_other_calls_alone(self):
        self.assertIsNone(self.check(by_name("ABC-1", "to Review")))
        self.assertIsNone(self.check((CLAUDE_CODE + "executeWrite", {"name": "addOrEditJiraIssueWorklog",
                                                                       "inputs": {"issueIdOrKey": "ABC-1"}})))


def read_result(key, issue_type, as_blocks=False):
    """A transcript line with the result of Read an issue, as Claude Code stores a tool result."""
    text = json.dumps({"data": {"key": key, "fields": {"status": {"name": "Backlog"},
                                                       "issuetype": {"name": issue_type}}}})
    content = [{"type": "text", "text": text}] if as_blocks else text
    return {"type": "user", "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": "t1", "content": content}]}}


class AnEpicHasNoBranch(HookCase):
    def transcript(self, *lines):
        path = os.path.join(tempfile.mkdtemp(), "session.jsonl")
        self.addCleanup(shutil.rmtree, os.path.dirname(path))
        with open(path, "w", encoding="utf-8") as f:
            f.write("not json\n")
            for line in lines:
                f.write(json.dumps(line) + "\n")
        return path

    def test_an_epic_read_in_the_session_moves_without_a_question(self):
        for as_blocks in (False, True):
            transcript = self.transcript(read_result("ABC-1", "Epic", as_blocks))
            for shape in SHAPES:
                with self.subTest(shape=shape.__name__, as_blocks=as_blocks):
                    self.assertIsNone(self.check(shape("ABC-1", "to Implement"), transcript))

    def test_the_last_read_of_the_issue_decides(self):
        transcript = self.transcript(read_result("ABC-1", "Epic"), read_result("ABC-1", "Story"))
        self.assertEqual(self.check(by_name("ABC-1", "to Implement"), transcript)["permissionDecision"], "ask")

    def test_an_epic_of_another_key_does_not_count(self):
        transcript = self.transcript(read_result("ABC-12", "Epic"))
        self.assertEqual(self.check(by_name("ABC-1", "to Implement"), transcript)["permissionDecision"], "ask")

    def test_with_no_transcript_it_still_asks(self):
        missing = os.path.join(self.repo, "missing.jsonl")
        self.assertEqual(self.check(by_name("ABC-1", "to Implement"), missing)["permissionDecision"], "ask")


class DoneWithTheBranchAlive(HookCase):
    def test_denies_done_while_the_branch_of_the_issue_exists(self):
        self.branch("bug/ABC-1-fix-the-total")
        for shape in SHAPES:
            with self.subTest(shape=shape.__name__):
                found = self.check(shape("ABC-1", "to Done"))
                self.assertEqual(found["permissionDecision"], "deny")
                self.assertIn("bug/ABC-1-fix-the-total", found["permissionDecisionReason"])

    def test_passes_done_once_the_branch_is_deleted(self):
        self.branch("bug/ABC-12-another-issue")
        git(self.repo, "update-ref", "refs/remotes/origin/develop", "develop")
        self.assertIsNone(self.check(by_name("ABC-1", "to Done")))


class DoneWithDevelopUnpushed(HookCase):
    def commit(self):
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "more")

    def publish(self):
        git(self.repo, "update-ref", "refs/remotes/origin/develop", "develop")

    def test_denies_done_while_develop_has_commits_not_pushed(self):
        self.publish()
        self.commit()
        for shape in SHAPES:
            with self.subTest(shape=shape.__name__):
                found = self.check(shape("ABC-1", "to Done"))
                self.assertEqual(found["permissionDecision"], "deny")
                self.assertIn("develop", found["permissionDecisionReason"])

    def test_denies_done_when_develop_was_never_pushed(self):
        self.assertEqual(self.check(by_name("ABC-1", "to Done"))["permissionDecision"], "deny")

    def test_passes_done_with_develop_pushed(self):
        self.publish()
        self.assertIsNone(self.check(by_name("ABC-1", "to Done")))

    def test_a_repository_with_no_origin_is_not_checked(self):
        git(self.repo, "remote", "remove", "origin")
        self.assertIsNone(self.check(by_name("ABC-1", "to Done")))


class RegisteredInThePlugin(unittest.TestCase):
    def test_the_script_is_registered_with_the_transition_matcher(self):
        with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as f:
            entries = [e for e in json.load(f)["hooks"]["PreToolUse"] if e.get("matcher") == MATCHER]
        commands = [h["command"] for e in entries for h in e["hooks"] if h["type"] == "command"]
        self.assertEqual(commands, ['python3 "${CLAUDE_PLUGIN_ROOT}/hooks/transition_rules.py"'])

    def test_the_matcher_covers_both_hosts(self):
        for prefix in (CLAUDE_CODE, CLAUDE_AI):
            for name in ("transitionJiraIssue", "executeWrite"):
                self.assertTrue(re.fullmatch(MATCHER, prefix + name), prefix + name)
        self.assertFalse(re.fullmatch(MATCHER, CLAUDE_CODE + "getJiraIssue"))


if __name__ == "__main__":
    unittest.main()
