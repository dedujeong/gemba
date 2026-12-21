import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_hooks_without_parser import argv  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
GEMBA = "## Gemba\n\n- Jira Project: TALLER\n- Language: es-MX\n"


def compact_entries():
    with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as f:
        return [entry for entry in json.load(f)["hooks"]["SessionStart"] if entry.get("matcher") == "compact"]


def after_compaction(folder, stdin=None):
    """Run the SessionStart commands that match a compaction, the way Claude Code does."""
    if stdin is None:
        stdin = json.dumps({"hook_event_name": "SessionStart", "source": "compact", "cwd": folder})
    entries = compact_entries()
    if not entries:
        raise AssertionError("no SessionStart hook for compact")
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=ROOT)
    out = []
    for command in (argv(h) for entry in entries for h in entry["hooks"]):
        result = subprocess.run(command, cwd=folder, env=env, input=stdin, capture_output=True, text=True)
        if result.returncode != 0:
            raise AssertionError(f"exit {result.returncode}: {result.stderr}")
        out.append(result.stdout)
    return "".join(out)


class CallsReminderAfterACompaction(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        subprocess.run(["git", "init", "-q", self.project], check=True)

    def write(self, text):
        with open(os.path.join(self.project, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(text)

    def test_it_runs_only_on_a_compaction(self):
        self.assertEqual([entry["matcher"] for entry in compact_entries()], ["compact"])

    def test_it_names_the_absolute_path_of_the_jira_calls(self):
        self.write(GEMBA)
        path = os.path.join(ROOT, "references", "jira-calls.md")
        self.assertTrue(os.path.isfile(path))
        self.assertIn(path, after_compaction(self.project))

    def test_it_names_the_absolute_path_of_the_confluence_calls(self):
        self.write(GEMBA)
        path = os.path.join(ROOT, "references", "confluence-calls.md")
        self.assertTrue(os.path.isfile(path))
        self.assertIn(path, after_compaction(self.project))

    def test_it_says_where_the_confluence_calls_are_and_to_load_the_schemas_first(self):
        self.write(GEMBA)
        text = after_compaction(self.project)
        self.assertIn("Confluence", text)
        self.assertIn("ToolSearch", text)

    def test_it_says_nothing_in_a_project_without_setup(self):
        self.write("# Project\n")
        self.assertEqual(after_compaction(self.project), "")

    def test_a_broken_event_says_nothing(self):
        self.write(GEMBA)
        self.assertEqual(after_compaction(self.project, stdin="not json"), "")
