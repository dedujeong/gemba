#!/usr/bin/env python3
"""Installs the git hooks of the method in a repository: `git_hook.py`, next to this script, copied as
`reference-transaction` and as `pre-push` into the hooks folder git reads, the common one of every worktree.

Usage: python3 install_git_hooks.py <repository folder>

A hook of the project with the same name is kept, and the line for it says it was not installed. A copy of this
hook from an earlier run is replaced, so running it again updates the rules. A repository with `core.hooksPath`
gets none: that folder belongs to the project's own hook tool and may be versioned. Prints one line per hook.
Exits 1 when the folder is not a git repository.
"""
import os
import shutil
import subprocess
import sys

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "git_hook.py")
NAMES = ("reference-transaction", "pre-push")
MARKER = "# Gemba Code git hook"


def git(folder, *args):
    result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def is_ours(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return MARKER in f.read()
    except OSError:
        return False


def install(folder):
    """One line per hook: what was installed, and what was not and why."""
    hooks_path = git(folder, "config", "core.hooksPath")
    if hooks_path:
        return [f"{name}: not installed, the project reads its hooks from core.hooksPath `{hooks_path}`"
                for name in NAMES]
    hooks = os.path.join(folder, git(folder, "rev-parse", "--git-path", "hooks"))
    os.makedirs(hooks, exist_ok=True)
    lines = []
    for name in NAMES:
        target = os.path.join(hooks, name)
        if os.path.exists(target) and not is_ours(target):
            lines.append(f"{name}: not installed, the project already has its own {name} hook")
            continue
        shutil.copyfile(HOOK, target)
        os.chmod(target, 0o755)
        lines.append(f"{name}: installed")
    return lines


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    folder = os.path.abspath(sys.argv[1])
    if git(folder, "rev-parse", "--git-dir") is None:
        print(f"{folder} is not a git repository", file=sys.stderr)
        return 1
    for line in install(folder):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
