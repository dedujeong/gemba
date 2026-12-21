"""Claude Code keeps 10,000 characters of a hook's stdout: past them, Claude only sees a path and a preview. Every hook
of the plugin, run as hooks.json registers it on the event that makes it write the most, stays under that cap."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_hooks_without_parser import HOOKS, argv  # noqa: E402

CAP = 10000
# Every field setup writes, with values as long as the ones of this repository, in pull request mode.
GEMBA = """# Project

## Gemba

- Jira Project: ABC
- Jira Site: a-long-site-name-for-the-workshop.atlassian.net
- Confluence Space: ABC
- Team size: 3
- Integration: pull request
- Language: es-MX
- Changelog: CHANGELOG.md
- Tests: `python3 -m unittest discover -s tests/gemba-code -p 'test_*.py' && python3 -m unittest discover -s tests/gemba-product -p 'test_*.py'`
- Related tests: `python3 -m unittest {files}`
- Design source: https://claude.ai/artifact/00000000-0000-0000-0000-000000000000
"""
MCP = "mcp__claude_ai_Atlassian_MCP__"


def events(cwd):
    """The events of each hook event name that make the hooks of the plugin write the most."""
    create = {"projectKey": "ABC", "summary": "S", "issueType": "Epic"}
    return {
        "SessionStart": [{"hook_event_name": "SessionStart", "source": source, "cwd": cwd}
                         for source in ("startup", "resume", "clear", "compact")],
        "UserPromptSubmit": [{"hook_event_name": "UserPromptSubmit", "prompt": "next", "cwd": cwd}],
        "PreToolUse": [
            {"tool_name": "Bash", "tool_input": {"command": "git push --no-verify origin develop"}},
            {"tool_name": "Bash", "tool_input": {"command": "git push origin develop && git branch -D story/ABC-1"}},
            {"tool_name": MCP + "createJiraIssue", "tool_input": dict(create, cloudId="c1")},
            {"tool_name": MCP + "createJiraIssue", "tool_input": dict(create, cloudId="c1", issueType="Story")},
            {"tool_name": MCP + "executeWrite", "tool_input": {
                "cloudId": "c1", "name": "transitionJiraIssue",
                "inputs": {"issueIdOrKey": "ABC-1", "transitionName": "to Done"}}},
            {"tool_name": MCP + "executeWrite", "tool_input": {
                "cloudId": "c1", "name": "transitionJiraIssue",
                "inputs": {"issueIdOrKey": "10001", "transitionName": "to Implement"}}},
        ],
    }


class EveryHookStaysUnderTheOutputCap(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        with open(os.path.join(self.project, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(GEMBA)
        for args in (["init", "-q", "-b", "develop"], ["remote", "add", "origin", "https://example.com/r.git"]):
            subprocess.run(["git", *args], cwd=self.project, check=True)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m",
                        "c"], cwd=self.project, check=True)
        subprocess.run(["git", "branch", "story/ABC-1"], cwd=self.project, check=True)

    def test_every_hook_prints_less_than_the_cap(self):
        with open(os.path.join(HOOKS, "hooks.json"), encoding="utf-8") as f:
            registered = json.load(f)["hooks"]
        by_event = events(self.project)
        self.assertEqual(sorted(registered), sorted(by_event))
        runs = 0
        for name, groups in registered.items():
            for group in groups:
                for event in by_event[name]:
                    if name == "PreToolUse" and not re.search(group["matcher"], event["tool_name"]):
                        continue
                    if name == "SessionStart" and group.get("matcher") not in (None, event["source"]):
                        continue
                    if name == "PreToolUse":
                        event = dict(event, hook_event_name="PreToolUse", cwd=self.project)
                    for hook in group["hooks"]:
                        result = subprocess.run(argv(hook), input=json.dumps(event), cwd=self.project,
                                                capture_output=True, text=True, timeout=hook["timeout"])
                        runs += bool(result.stdout)
                        with self.subTest(hook=hook["args"][0], event=event.get("tool_name") or event.get("source")):
                            self.assertEqual(result.returncode, 0, result.stderr)
                            self.assertLess(len(result.stdout), CAP)
        self.assertGreater(runs, 10)  # the events reach the hooks: each one writes something


if __name__ == "__main__":
    unittest.main()
