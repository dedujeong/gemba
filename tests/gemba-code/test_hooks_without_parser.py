"""No hook of the plugin reads the git command line with a parser of its own: the git hooks check the rules."""
import ast
import json
import os
import re
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
HOOKS = os.path.join(ROOT, "hooks")
PLUGIN_MODULES = {"gemba_block", "jira_issue_rules", "transition_rules"}  # the modules of the plugin a hook may import


def hook_scripts():
    return sorted(name for name in os.listdir(HOOKS) if name.endswith(".py"))


def imports(path):
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            yield from (alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            yield node.module.split(".")[0]


class NoHookParsesTheGitCommandLine(unittest.TestCase):
    def test_every_hook_imports_only_the_standard_library_and_the_gemba_block(self):
        for name in hook_scripts():
            for module in imports(os.path.join(HOOKS, name)):
                with self.subTest(hook=name, module=module):
                    self.assertTrue(module in sys.stdlib_module_names or module in PLUGIN_MODULES,
                                    f"{name} imports {module}")

    def test_no_hook_splits_a_shell_command_into_words(self):
        for name in hook_scripts():
            with open(os.path.join(HOOKS, name), encoding="utf-8") as f:
                text = f.read()
            with self.subTest(hook=name):
                self.assertNotIn("shlex", text)


class EveryRegisteredHookExists(unittest.TestCase):
    def test_every_command_of_hooks_json_runs_a_script_that_is_there(self):
        with open(os.path.join(HOOKS, "hooks.json"), encoding="utf-8") as f:
            hooks = json.load(f)["hooks"]
        commands = [h["command"] for entries in hooks.values() for entry in entries for h in entry["hooks"]]
        for command in commands:
            for path in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", command):
                with self.subTest(command=command):
                    self.assertTrue(os.path.exists(os.path.join(ROOT, path)), path)

    def test_the_push_question_runs_for_bash(self):
        with open(os.path.join(HOOKS, "hooks.json"), encoding="utf-8") as f:
            entries = json.load(f)["hooks"]["PreToolUse"]
        commands = [h["command"] for e in entries if e.get("matcher") == "Bash" for h in e["hooks"]]
        self.assertEqual(commands, ['python3 "${CLAUDE_PLUGIN_ROOT}/hooks/confirm_push.py"'])


if __name__ == "__main__":
    unittest.main()
