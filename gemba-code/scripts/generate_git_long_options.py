#!/usr/bin/env python3
"""Writes hooks/git_long_options.py from the git installed here: the long options of each subcommand the hook
rules read, as `git <subcommand> --git-completion-helper-all` lists them, and the ones it marks with `=`, which take a value.

Usage: python3 scripts/generate_git_long_options.py [--check]
With --check it writes nothing and exits 1 when the file differs from what this git would generate.
"""
import os
import subprocess
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(ROOT, "hooks", "git_long_options.py")
SUBCOMMANDS = ("am", "branch", "checkout", "cherry-pick", "commit", "merge", "pull", "push", "rebase", "revert", "switch", "tag")


def git_version():
    return subprocess.run(["git", "--version"], capture_output=True, text=True, check=True).stdout.split()[-1]


def table(name, sets):
    lines = [f"{name} = {{"]
    for subcommand, names in sets.items():
        body = textwrap.fill(" ".join(sorted(names)), 110, initial_indent=" " * 8, subsequent_indent=" " * 8,
                             break_on_hyphens=False, break_long_words=False)
        lines.append(f'    "{subcommand}": frozenset("""\n{body}\n    """.split()),')
    return lines + ["}"]


def generate():
    lines = ['"""The long options git knows for each subcommand the hook rules read, so the parser can read a unique prefix',
             'of one (`--ont` for `--onto`) and the value of one that takes it as git does.', '',
             f'Generated from git {git_version()} by `scripts/generate_git_long_options.py`, which runs',
             '`git <subcommand> --git-completion-helper-all`. `LONG_OPTIONS` are all its long options, without the `=`;',
             '`VALUE_OPTIONS` the ones git marks with `=`, which take a value. Regenerate it when the release raises the',
             'git it is tested on.', '"""', '']
    options, values = {}, {}
    for subcommand in SUBCOMMANDS:
        out = subprocess.run(["git", subcommand, "--git-completion-helper-all"], capture_output=True, text=True,
                             cwd=ROOT, check=True).stdout
        words = [word for word in out.split() if word.startswith("--") and word != "--"]
        options[subcommand] = {word.rstrip("=") for word in words}
        values[subcommand] = {word[:-1] for word in words if word.endswith("=")}
    return "\n".join(lines + table("LONG_OPTIONS", options) + [""] + table("VALUE_OPTIONS", values)) + "\n"


def main():
    text = generate()
    if "--check" in sys.argv[1:]:
        with open(TARGET, encoding="utf-8") as f:
            sys.exit(0 if f.read() == text else 1)
    with open(TARGET, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
