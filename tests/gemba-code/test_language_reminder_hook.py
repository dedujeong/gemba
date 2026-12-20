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

GEMBA = "# Project\n\n## Gemba\n\n- Jira Project: TALLER\n- Language: {language}\n\n## Other\n\n- Language: en\n"


def prompt_commands(plugin_root):
    with open(os.path.join(plugin_root, "hooks", "hooks.json"), encoding="utf-8") as f:
        hooks = json.load(f)["hooks"].get("UserPromptSubmit", [])
    return [argv(h, plugin_root) for entry in hooks for h in entry["hooks"] if h["type"] == "command"]


def submit(folder, stdin=None):
    """Run every UserPromptSubmit command the way Claude Code does; the results, one per command."""
    if stdin is None:
        stdin = json.dumps({"hook_event_name": "UserPromptSubmit", "prompt": "next", "cwd": folder})
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=ROOT)
    commands = prompt_commands(ROOT)
    if not commands:
        raise AssertionError("no UserPromptSubmit hook")
    return [subprocess.run(command, cwd=folder, env=env, input=stdin, capture_output=True, text=True)
            for command in commands]


def reminder(folder, stdin=None):
    results = submit(folder, stdin)
    for result in results:
        if result.returncode != 0:
            raise AssertionError(f"exit {result.returncode}: {result.stderr}")
    contexts = [json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"] for r in results if r.stdout.strip()]
    return "\n".join(contexts)


class LanguageReminder(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        subprocess.run(["git", "init", "-q", self.project], check=True)

    def write(self, text):
        with open(os.path.join(self.project, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(text)

    def test_reminds_the_language_of_the_gemba_block_on_every_prompt(self):
        self.write(GEMBA.format(language="es-MX"))
        text = reminder(self.project)
        self.assertIn("es-MX", text)
        self.assertNotIn("in en", text)

    def test_reminds_it_from_a_folder_inside_the_repository(self):
        self.write(GEMBA.format(language="es-MX"))
        folder = os.path.join(self.project, "src", "deep")
        os.makedirs(folder)
        self.assertIn("es-MX", reminder(folder))

    def test_says_nothing_in_a_project_without_a_gemba_block(self):
        self.write("# Project\n\n- Language: es-MX\n")
        self.assertEqual(reminder(self.project), "")

    def test_says_nothing_when_the_gemba_block_has_no_language(self):
        self.write("## Gemba\n\n- Jira Project: TALLER\n")
        self.assertEqual(reminder(self.project), "")

    def test_says_nothing_without_a_claude_md(self):
        self.assertEqual(reminder(self.project), "")

    def test_a_broken_event_never_blocks_the_prompt(self):
        self.write(GEMBA.format(language="es-MX"))
        self.assertEqual(reminder(self.project, stdin="not json"), "")
