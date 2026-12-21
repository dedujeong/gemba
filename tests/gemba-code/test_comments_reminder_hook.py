"""At session start, a project with setup is told where the shared Jira comment templates are."""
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
TEMPLATES = os.path.join(ROOT, "references", "comment-templates.md")
PULL_REQUEST_TEMPLATES = os.path.join(ROOT, "references", "pull-request-comments.md")
GEMBA = "## Gemba\n\n- Jira Project: TALLER\n- Language: es-MX\n"


def session_start_commands(source):
    """The SessionStart commands that run for a session of this source, the way Claude Code picks them."""
    with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as f:
        entries = json.load(f)["hooks"]["SessionStart"]
    return [argv(hook) for entry in entries if entry.get("matcher") in (None, source)
            for hook in entry["hooks"]]


def run(folder, source="startup", stdin=None):
    if stdin is None:
        stdin = json.dumps({"hook_event_name": "SessionStart", "source": source, "cwd": folder})
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=ROOT)
    out = []
    for command in session_start_commands(source):
        if not command[-1].endswith("comments_reminder.py"):
            continue
        result = subprocess.run(command, cwd=folder, env=env, input=stdin, capture_output=True, text=True)
        if result.returncode != 0:
            raise AssertionError(f"exit {result.returncode}: {result.stderr}")
        out.append(result.stdout)
    return "".join(out)


class CommentTemplatesAtSessionStart(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        subprocess.run(["git", "init", "-q", self.project], check=True)

    def write(self, text):
        with open(os.path.join(self.project, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(text)

    def test_a_project_with_setup_is_told_the_absolute_path_of_the_templates(self):
        self.write(GEMBA)
        self.assertTrue(os.path.isfile(TEMPLATES))
        for source in ("startup", "resume", "compact"):
            self.assertIn(TEMPLATES, run(self.project, source), source)

    def test_a_project_with_setup_is_told_the_absolute_path_of_the_pull_request_templates(self):
        self.write(GEMBA)
        self.assertTrue(os.path.isfile(PULL_REQUEST_TEMPLATES))
        self.assertIn(PULL_REQUEST_TEMPLATES, run(self.project, "startup"))

    def test_it_says_a_comment_follows_the_template_of_its_type(self):
        self.write(GEMBA)
        self.assertIn("comment", run(self.project).lower())

    def test_a_project_without_setup_is_told_nothing(self):
        self.write("# Project\n")
        self.assertEqual(run(self.project), "")

    def test_a_broken_event_says_nothing(self):
        self.write(GEMBA)
        self.assertEqual(run(self.project, stdin="not json"), "")


if __name__ == "__main__":
    unittest.main()
