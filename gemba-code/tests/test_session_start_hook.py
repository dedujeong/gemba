import json
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def session_start_commands(plugin_root, source="startup"):
    """The SessionStart commands Claude Code runs for that source: an entry with no matcher, or one that matches it."""
    with open(os.path.join(plugin_root, "hooks", "hooks.json"), encoding="utf-8") as f:
        hooks = json.load(f)["hooks"]["SessionStart"]
    return [h["command"] for entry in hooks if entry.get("matcher") in (None, "", "*", source)
            for h in entry["hooks"] if h["type"] == "command"]


def run_session_start(plugin_root, project):
    """Run every SessionStart command the way Claude Code does: in the project, with CLAUDE_PLUGIN_ROOT set."""
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=plugin_root)
    outputs = []
    for command in session_start_commands(plugin_root):
        event = json.dumps({"hook_event_name": "SessionStart", "source": "startup", "cwd": project})
        result = subprocess.run(command, shell=True, cwd=project, env=env, input=event,
                                capture_output=True, text=True, check=True)
        outputs.append(result.stdout)
    return "".join(outputs)


BLOCK = (
    "## Gemba\n\n"
    "- Jira Project: TALLER\n"
    "- Jira Site: taller.atlassian.net\n"
    "- Confluence Space: TALLER\n"
    "- Integration: merge\n"
    "- Language: es-MX\n"
)


def write_claude_md(project, text):
    with open(os.path.join(project, "CLAUDE.md"), "w", encoding="utf-8") as f:
        f.write(text)


def read_context(plugin_root):
    with open(os.path.join(plugin_root, "references", "context.md"), encoding="utf-8") as f:
        return f.read()


class SessionStart(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        write_claude_md(self.project, BLOCK)

    def test_injects_the_method_rules(self):
        self.assertIn(read_context(ROOT), run_session_start(ROOT, self.project))

    def test_uses_the_rules_of_the_installed_plugin_without_touching_the_project(self):
        plugin = os.path.join(tempfile.mkdtemp(), "gemba-code")
        self.addCleanup(shutil.rmtree, os.path.dirname(plugin))
        shutil.copytree(ROOT, plugin, ignore=shutil.ignore_patterns("evals", "tests"))
        with open(os.path.join(plugin, "references", "context.md"), "a", encoding="utf-8") as f:
            f.write("\n- A rule changed in the plugin.\n")
        self.assertIn("A rule changed in the plugin.", run_session_start(plugin, self.project))

    def test_shows_the_values_of_the_block(self):
        output = run_session_start(ROOT, self.project)
        self.assertIn("## Gemba: this project", output)
        for line in BLOCK.splitlines()[2:]:
            self.assertIn(line, output.split("## Gemba: this project", 1)[1])

    def test_writes_no_file_in_the_project(self):
        run_session_start(ROOT, self.project)
        self.assertEqual(os.listdir(self.project), ["CLAUDE.md"])


class WithoutAGembaBlock(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)

    def test_a_project_without_claude_md_gets_no_method_context(self):
        self.assertNotIn("# Gemba method", run_session_start(ROOT, self.project))

    def test_a_claude_md_without_the_block_gets_no_method_context(self):
        write_claude_md(self.project, "# Another project\n\n## Tests\n\n- npm test\n")
        self.assertNotIn("# Gemba method", run_session_start(ROOT, self.project))


if __name__ == "__main__":
    unittest.main()
