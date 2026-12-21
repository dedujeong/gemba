#!/usr/bin/env python3
"""Rerun one eval case once and show its last response next to each grader.

Usage, from the root of the repository: python3 scripts/rerun_eval.py ./<plugin folder> <case> [--model M] [--allow-tools Bash]
       [--judge-model M], such as `python3 scripts/rerun_eval.py ./gemba-code knows-the-method-rules`. The folder
       starts with `./`: a bare `gemba-code` is read as the name of the installed plugin.

Runs `claude plugin eval` on that case alone, with no baseline arm and one run, running the case's
scaffold (the cases of this repository are its own) and keeping its sandbox to read the response
from its trace. A plugin whose manifest declares `dependencies` is evaluated from a temporary copy without them,
because `claude plugin eval` loads only the plugin under evaluation; that copy, and only it, runs with
`--trust-plugin`, since its new folder is not trusted yet. Prints `## Response` and `## Graders`, one line per grader, then removes the sandbox. Exits 0 when every grader passes, 1 when one fails and 2 when
the case does not run.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile


def last_response(trace_path):
    """The last text block the assistant wrote in a trace.jsonl."""
    last = ""
    with open(trace_path, encoding="utf-8") as f:
        for line in f:
            message = json.loads(line).get("message")
            if not isinstance(message, dict) or message.get("role") != "assistant":
                continue
            for block in message.get("content") or []:
                if isinstance(block, dict) and block.get("type") == "text":
                    last = block["text"]
    return last


def runs(result):
    for case in result.get("cases", []):
        for arm in case.get("arms", {}).values():
            yield from arm


def report(run):
    lines = ["## Response", "", last_response(run["tracePath"]) if run.get("tracePath") else "(no trace)", "", "## Graders", ""]
    for grader in run.get("graders", []):
        mark = "✓" if grader.get("passed") else "✗"
        lines.append(f"{mark} {grader['name']}: {grader.get('explanation', '')}")
    return "\n".join(lines)


def remove(folder):
    """Remove a sandbox, opening first the folders it seals with no permissions."""
    os.chmod(folder, 0o700)
    for top, dirs, _ in os.walk(folder):
        for name in dirs:
            path = os.path.join(top, name)
            if not os.path.islink(path):
                os.chmod(path, 0o700)
    shutil.rmtree(folder)


def sandbox_of(trace_path):
    """The sandbox folder of a trace, <sandbox>/out/trace.jsonl, or None when it is not an eval sandbox."""
    sandbox = os.path.dirname(os.path.dirname(os.path.abspath(trace_path)))
    return sandbox if os.path.basename(sandbox).startswith("claude-eval-") else None


def without_dependencies(plugin, folder):
    """The plugin to evaluate: a copy of its folder without `dependencies` when its manifest declares them, because
    `claude plugin eval` loads only the plugin under evaluation and a plugin whose dependencies are missing does not
    load; otherwise the plugin as it was given."""
    manifest = os.path.join(plugin, ".claude-plugin", "plugin.json")
    if not os.path.isfile(manifest):
        return plugin
    with open(manifest, encoding="utf-8") as f:
        data = json.load(f)
    if "dependencies" not in data:
        return plugin
    copy = os.path.join(folder, os.path.basename(os.path.normpath(plugin)))
    shutil.copytree(plugin, copy, ignore=shutil.ignore_patterns("results", "__pycache__"))
    del data["dependencies"]
    with open(os.path.join(copy, ".claude-plugin", "plugin.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return copy


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("plugin")
    parser.add_argument("case")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--judge-model", default="sonnet")
    parser.add_argument("--allow-tools", help="tools the eval may use, passed to claude plugin eval as they are (Bash, for a skill that injects a command)")
    args = parser.parse_args(argv)

    folder = tempfile.mkdtemp(prefix="rerun-eval-")
    out = os.path.join(folder, "result.json")
    try:
        plugin = without_dependencies(args.plugin, folder)
        command = ["claude", "plugin", "eval", plugin, "--case", args.case, "--ablation", "none",
                   "--runs", "1", "--model", args.model, "--judge-model", args.judge_model,
                   "--keep-temp", "--scaffold", "--json", out]
        if args.allow_tools:
            command += ["--allow-tools", args.allow_tools]
        if plugin != args.plugin:
            command.append("--trust-plugin")  # the copy is the plugin the maintainer trusts, without its dependencies
        done = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True)
        if not os.path.exists(out):
            sys.stderr.write(done.stderr or done.stdout or "the eval did not run\n")
            return 2
        with open(out, encoding="utf-8") as f:
            found = list(runs(json.load(f)))
        if not found:
            sys.stderr.write(f"no run of the case {args.case}\n")
            return 2
        passed = True
        for run in found:
            print(report(run))
            passed = passed and all(g.get("passed") for g in run.get("graders", []))
            sandbox = sandbox_of(run["tracePath"]) if run.get("tracePath") else None
            if sandbox:
                remove(sandbox)
        return 0 if passed else 1
    finally:
        shutil.rmtree(folder, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
