import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(os.path.dirname(ROOT), "scripts", "rerun_eval.py")

FAKE_CLAUDE = r'''#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
with open(os.environ["FAKE_ARGS"], "w") as f:
    json.dump(args, f)
manifest = os.path.join(args[2], ".claude-plugin", "plugin.json")
if "FAKE_MANIFEST" in os.environ and os.path.isfile(manifest):
    with open(manifest) as source, open(os.environ["FAKE_MANIFEST"], "w") as f:
        json.dump(json.load(source), f)
case = args[args.index("--case") + 1]
out = args[args.index("--json") + 1]
if case == "missing":
    print("No eval cases matched", file=sys.stderr)
    sys.exit(1)
sandbox = os.path.join(os.environ["FAKE_ROOT"], "claude-eval-abc")
os.makedirs(os.path.join(sandbox, "out"))
sealed = os.path.join(sandbox, "sealed")
os.makedirs(os.path.join(sealed, "inner"))
os.chmod(sealed, 0)
trace = os.path.join(sandbox, "out", "trace.jsonl")
with open(trace, "w") as f:
    for text in ("Leo el skill.", "Respuesta final:\nno se subió develop."):
        f.write(json.dumps({"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": text}]}}) + "\n")
    f.write(json.dumps({"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": "x"}]}}) + "\n")
graders = [{"name": "skill-fired", "passed": True, "explanation": "Skill called 1x"},
           {"name": "says-it", "passed": case != "fails", "explanation": "pattern not found in last_message"}]
os.chmod(sandbox, 0o500)
with open(out, "w") as f:
    json.dump({"cases": [{"name": case, "arms": {"with": [{"tracePath": trace, "graders": graders}]}}]}, f)
sys.exit(1 if case == "fails" else 0)
'''


class RerunOneCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        bin_dir = os.path.join(self.tmp.name, "bin")
        os.makedirs(bin_dir)
        claude = os.path.join(bin_dir, "claude")
        with open(claude, "w") as f:
            f.write(FAKE_CLAUDE)
        os.chmod(claude, 0o755)
        self.root = os.path.join(self.tmp.name, "root")
        os.makedirs(self.root)
        self.args_file = os.path.join(self.tmp.name, "args.json")
        self.env = dict(os.environ, PATH=bin_dir + os.pathsep + os.environ["PATH"],
                        FAKE_ROOT=self.root, FAKE_ARGS=self.args_file)

    def run_script(self, case, *extra):
        return subprocess.run([sys.executable, SCRIPT, "./gemba-code", case, *extra], env=self.env,
                              capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=30)

    def test_it_reruns_the_case_once_with_no_baseline_and_keeps_the_sandbox_to_read_it(self):
        self.run_script("passes", "--model", "sonnet", "--judge-model", "sonnet")
        with open(self.args_file) as f:
            args = json.load(f)
        self.assertEqual(args[:3], ["plugin", "eval", "./gemba-code"])
        for flag, value in (("--case", "passes"), ("--ablation", "none"), ("--runs", "1"),
                            ("--model", "sonnet"), ("--judge-model", "sonnet")):
            self.assertEqual(args[args.index(flag) + 1], value)
        self.assertIn("--keep-temp", args)

    def test_it_passes_the_allowed_tools_only_when_asked(self):
        self.run_script("passes", "--allow-tools", "Bash")
        with open(self.args_file) as f:
            args = json.load(f)
        self.assertEqual(args[args.index("--allow-tools") + 1], "Bash")
        self.run_script("passes")
        with open(self.args_file) as f:
            self.assertNotIn("--allow-tools", json.load(f))

    def test_it_runs_the_scaffold_of_the_case(self):
        self.run_script("passes")
        with open(self.args_file) as f:
            self.assertIn("--scaffold", json.load(f))

    def test_it_shows_the_last_response_next_to_each_grader(self):
        result = self.run_script("fails")
        out = result.stdout
        self.assertIn("## Response", out)
        self.assertIn("Respuesta final:\nno se subió develop.", out)
        self.assertNotIn("Leo el skill.", out)
        self.assertIn("## Graders", out)
        self.assertIn("✓ skill-fired: Skill called 1x", out)
        self.assertIn("✗ says-it: pattern not found in last_message", out)
        self.assertLess(out.index("## Response"), out.index("## Graders"))

    def test_it_exits_zero_only_when_every_grader_passes(self):
        self.assertEqual(self.run_script("passes").returncode, 0)
        self.assertEqual(self.run_script("fails").returncode, 1)

    def test_it_removes_the_sandbox(self):
        self.run_script("passes")
        self.assertEqual(os.listdir(self.root), [])

    def test_a_case_that_does_not_run_says_so(self):
        result = self.run_script("missing")
        self.assertEqual(result.returncode, 2)
        self.assertIn("No eval cases matched", result.stderr)


class APluginWithDependencies(unittest.TestCase):
    """claude plugin eval loads only the plugin under evaluation, never its dependencies, so a plugin that declares
    them would not load: the case runs on a copy of the plugin without them, and the plugin itself is left as it is."""

    def setUp(self):
        RerunOneCase.setUp(self)
        self.manifest_file = os.path.join(self.tmp.name, "manifest.json")
        self.env["FAKE_MANIFEST"] = self.manifest_file
        self.plugin = os.path.join(self.tmp.name, "gemba-product")
        os.makedirs(os.path.join(self.plugin, ".claude-plugin"))
        os.makedirs(os.path.join(self.plugin, "skills", "story-map"))
        with open(os.path.join(self.plugin, "skills", "story-map", "SKILL.md"), "w") as f:
            f.write("skill")

    def write_manifest(self, manifest):
        with open(os.path.join(self.plugin, ".claude-plugin", "plugin.json"), "w") as f:
            json.dump(manifest, f)

    def run_on(self, plugin):
        subprocess.run([sys.executable, SCRIPT, plugin, "passes"], env=self.env, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL, timeout=30)
        with open(self.args_file) as f:
            self.args = json.load(f)
        with open(self.manifest_file) as f:
            return self.args[2], json.load(f)

    def test_it_evaluates_a_copy_of_the_plugin_without_its_dependencies(self):
        self.write_manifest({"name": "gemba-product", "dependencies": ["gemba-code"]})
        target, manifest = self.run_on(self.plugin)
        self.assertNotEqual(os.path.realpath(target), os.path.realpath(self.plugin))
        self.assertEqual(manifest, {"name": "gemba-product"})
        self.assertFalse(os.path.exists(target))

    def test_it_trusts_only_the_copy_it_made_of_the_plugin(self):
        self.write_manifest({"name": "gemba-product", "dependencies": ["gemba-code"]})
        self.run_on(self.plugin)
        self.assertIn("--trust-plugin", self.args)
        self.write_manifest({"name": "gemba-product"})
        self.run_on(self.plugin)
        self.assertNotIn("--trust-plugin", self.args)

    def test_the_plugin_keeps_its_dependencies(self):
        self.write_manifest({"name": "gemba-product", "dependencies": ["gemba-code"]})
        self.run_on(self.plugin)
        with open(os.path.join(self.plugin, ".claude-plugin", "plugin.json")) as f:
            self.assertEqual(json.load(f)["dependencies"], ["gemba-code"])

    def test_a_plugin_without_dependencies_is_evaluated_in_place(self):
        self.write_manifest({"name": "gemba-product"})
        target, _ = self.run_on(self.plugin)
        self.assertEqual(target, self.plugin)


class OnlyAnEvalSandboxIsRemoved(unittest.TestCase):
    def test_a_trace_outside_an_eval_sandbox_removes_nothing(self):
        sys.path.insert(0, os.path.dirname(SCRIPT))
        import rerun_eval
        with tempfile.TemporaryDirectory() as tmp:
            other = os.path.join(tmp, "project", "out")
            os.makedirs(other)
            self.assertIsNone(rerun_eval.sandbox_of(os.path.join(other, "trace.jsonl")))
            sandbox = os.path.join(tmp, "claude-eval-xyz")
            self.assertEqual(rerun_eval.sandbox_of(os.path.join(sandbox, "out", "trace.jsonl")), sandbox)


if __name__ == "__main__":
    unittest.main()
