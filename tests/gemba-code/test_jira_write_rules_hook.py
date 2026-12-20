"""One process checks every write to Jira: the rules of a new issue and the rules of a move, with one decision."""
import json
import os
import re
import shutil
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_confirm_push_hook import decision, make_repo  # noqa: E402
import test_jira_issue_rules_hook as issues  # noqa: E402
import test_transition_rules_hook as moves  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "hooks", "jira_write_rules.py")
TOOLS = ("createJiraIssue", "transitionJiraIssue", "executeWrite")


def run(repo, tool_name, tool_input):
    event = {"hook_event_name": "PreToolUse", "tool_name": tool_name, "tool_input": tool_input, "cwd": repo}
    return subprocess.run([sys.executable, SCRIPT], input=json.dumps(event), cwd=repo, capture_output=True, text=True)


def pre_tool_use():
    with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as f:
        return json.load(f)["hooks"]["PreToolUse"]


class OneProcessChecksEveryJiraWrite(unittest.TestCase):
    def setUp(self):
        self.repo = make_repo()
        self.addCleanup(shutil.rmtree, self.repo)

    def check(self, call):
        result = run(self.repo, *call)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertLessEqual(result.stdout.count("hookSpecificOutput"), 1, result.stdout)
        return decision(result)

    def test_a_new_issue_without_its_fields_is_denied(self):
        for shape in issues.SHAPES:
            with self.subTest(shape=shape.__name__):
                self.assertEqual(self.check(shape({}))["permissionDecision"], "deny")

    def test_a_move_to_implement_without_a_branch_asks(self):
        for shape in moves.SHAPES:
            with self.subTest(shape=shape.__name__):
                self.assertEqual(self.check(shape("ABC-1", "to Implement"))["permissionDecision"], "ask")

    def test_another_write_is_left_alone(self):
        call = (moves.CLAUDE_CODE + "executeWrite",
                {"cloudId": "c1", "name": "addOrEditJiraIssueComment", "inputs": {"issueIdOrKey": "ABC-1"}})
        self.assertIsNone(self.check(call))


class EachWriteRunsOneHook(unittest.TestCase):
    def test_every_write_tool_matches_one_hook_of_one_group(self):
        for prefix in (moves.CLAUDE_CODE, moves.CLAUDE_AI):
            for tool in TOOLS + ("Bash",):
                name = tool if tool == "Bash" else prefix + tool
                with self.subTest(tool=name):
                    groups = [g for g in pre_tool_use() if re.search(g.get("matcher", ""), name)]
                    self.assertEqual(len(groups), 1, groups)
                    self.assertEqual(len(groups[0]["hooks"]), 1)

    def test_a_read_matches_no_hook(self):
        name = moves.CLAUDE_CODE + "getJiraIssue"
        self.assertFalse([g for g in pre_tool_use() if re.search(g.get("matcher", ""), name)])


if __name__ == "__main__":
    unittest.main()
