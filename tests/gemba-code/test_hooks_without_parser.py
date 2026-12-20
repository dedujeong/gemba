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


def argv(hook, plugin_root=ROOT):
    """The argument vector Claude Code spawns for a hook in args form, with no shell: its command and its args, with
    `${CLAUDE_PLUGIN_ROOT}` replaced in each."""
    return [part.replace("${CLAUDE_PLUGIN_ROOT}", plugin_root) for part in [hook["command"], *hook.get("args", [])]]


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
        commands = [" ".join(argv(h, "${CLAUDE_PLUGIN_ROOT}")) for entries in hooks.values() for entry in entries
                    for h in entry["hooks"]]
        for command in commands:
            for path in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", command):
                with self.subTest(command=command):
                    self.assertTrue(os.path.exists(os.path.join(ROOT, path)), path)

    def test_the_push_question_runs_for_bash(self):
        with open(os.path.join(HOOKS, "hooks.json"), encoding="utf-8") as f:
            entries = json.load(f)["hooks"]["PreToolUse"]
        commands = [argv(h, "${CLAUDE_PLUGIN_ROOT}") for e in entries if e.get("matcher") == "Bash" for h in e["hooks"]]
        self.assertEqual(commands, [["python3", "${CLAUDE_PLUGIN_ROOT}/hooks/confirm_push.py"]])


TIMEOUT = {"PreToolUse": 10, "SessionStart": 10, "UserPromptSubmit": 5}


def every_hook():
    with open(os.path.join(HOOKS, "hooks.json"), encoding="utf-8") as f:
        hooks = json.load(f)["hooks"]
    return [(event, entry, hook) for event, entries in hooks.items() for entry in entries for hook in entry["hooks"]]


class EveryHookRunsInArgsFormWithATimeout(unittest.TestCase):
    """Claude Code spawns a hook in args form with no shell and cancels it at its timeout. No hook filters with `if`:
    on SessionStart and UserPromptSubmit a hook with `if` never runs, and on Bash the rule reads the command with one
    level of quoting removed, so `bash -c 'g""it push'` skips a `Bash(*git*)` hook that would have asked."""

    def test_every_hook_spawns_python_with_its_script_as_an_argument(self):
        for event, _, hook in every_hook():
            with self.subTest(event=event, hook=hook):
                self.assertEqual(hook["command"], "python3")
                self.assertEqual(len(hook.get("args", [])), 1)
                self.assertRegex(hook["args"][0], r"^\$\{CLAUDE_PLUGIN_ROOT\}/hooks/\w+\.py$")

    def test_every_hook_has_the_timeout_of_its_event(self):
        self.assertEqual(sorted({event for event, _, _ in every_hook()}), sorted(TIMEOUT))
        for event, _, hook in every_hook():
            with self.subTest(event=event, hook=hook.get("args")):
                self.assertEqual(hook.get("timeout"), TIMEOUT[event])

    def test_no_hook_filters_with_if(self):
        for event, _, hook in every_hook():
            with self.subTest(event=event, hook=hook.get("args")):
                self.assertNotIn("if", hook)


if __name__ == "__main__":
    unittest.main()
