#!/usr/bin/env python3
"""SessionStart hook: say when the git hooks of the method are not installed in a project with setup.

The commit, branch and push rules are checked by two git hooks that setup installs, `reference-transaction` and
`pre-push`. They live in the repository's hooks folder, which is not versioned, so a new clone or a project set up
before them has none, and a copy from an earlier setup lacks the rules added since. In a project with a `## Gemba`
section this prints which of the two is missing (absent, or a hook of the project with that name) or out of date
(not the same as the plugin's) and proposes setup. With both installed, or without that section, it prints
nothing; when anything fails it prints nothing, so the session always starts.
"""
import json
import os
import sys

NAMES = ("reference-transaction", "pre-push")
MARKER = "# Gemba Code git hook"  # the line setup's copy of the hook carries
SOURCE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "setup", "scripts",
                      "git_hook.py")


def hooks_folder(folder):
    """The folder git reads the hooks of the repository from; `--git-path` already follows `core.hooksPath`."""
    import gemba_block
    path = gemba_block.git(folder, "rev-parse", "--git-path", "hooks")
    return os.path.join(folder, path) if path else None


def read(path):
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError:
        return None


def problems(folder):
    """`(missing, out_of_date)`: the names of the hooks that are not the method's, and of those that are an older copy."""
    hooks = hooks_folder(folder)
    if hooks is None:
        return [], []
    source = read(SOURCE)
    missing, old = [], []
    for name in NAMES:
        copy = read(os.path.join(hooks, name))
        if copy is None or MARKER.encode() not in copy:
            missing.append(name)
        elif source is not None and copy != source:
            old.append(name)
    return missing, old


def listed(names):
    return ", ".join(f"`{n}`" for n in names)


def warning(missing, old):
    lines = ["## Gemba: git hooks\n"]
    if missing:
        lines.append(f"- The git hooks of the method are not installed here ({listed(missing)}), so the commit, "
                     "branch and push rules are not checked. Propose running setup to install them.")
    if old:
        lines.append(f"- The git hooks of the method are out of date here ({listed(old)}): the rules added since "
                     "they were installed are not checked. Propose running setup to update them.")
    return "\n".join(lines) + "\n"


def main():
    try:
        event = json.load(sys.stdin)
        folder = event.get("cwd") or os.getcwd()
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gemba_block
        if not gemba_block.has_gemba(folder):
            return
        missing, old = problems(folder)
    except Exception:
        return
    if missing or old:
        print(warning(missing, old), end="")


if __name__ == "__main__":
    main()
