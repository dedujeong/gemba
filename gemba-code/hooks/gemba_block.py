"""Reads the `## Gemba` block of a project's CLAUDE.md and prints a hook's decision, for the hooks of the plugin.

Standard library only, and it runs nothing but `git rev-parse` to find the top of the repository:

- `gemba_section(folder)`: the text of the `## Gemba` section of the repository's CLAUDE.md, or None.
- `has_gemba(folder)`: whether that section exists.
- `gemba_field(folder, name)`: the value of its `- <name>: <value>` line, or None.
- `emit(decision, reason)`: prints the PreToolUse decision (`allow`, `ask` or `deny`) a hook answers with.
"""
import functools
import json
import os
import re
import subprocess


def git(folder, *args):
    result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


@functools.lru_cache(maxsize=None)
def toplevel(folder):
    """The top folder of the repository of `folder` (the folder itself outside one). Read once per folder."""
    return git(folder, "rev-parse", "--show-toplevel") or folder


@functools.lru_cache(maxsize=None)
def _read(path, mtime, size):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return None


def read_claude_md(folder):
    """The CLAUDE.md of the repository of `folder`, or None. Read once per file version within a hook run."""
    path = os.path.join(toplevel(folder), "CLAUDE.md")
    try:
        info = os.stat(path)
    except OSError:
        return None
    return _read(path, info.st_mtime_ns, info.st_size)


def gemba_section(folder):
    """The text of the `## Gemba` section of the repository's CLAUDE.md, or None."""
    text = read_claude_md(folder)
    if text is None:
        return None
    section = re.search(r"^## Gemba\s*$(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return section.group(1) if section else None


def has_gemba(folder):
    return gemba_section(folder) is not None


def gemba_field(folder, name):
    """The value of the `- <name>: <value>` line inside the `## Gemba` section of CLAUDE.md, or None."""
    section = gemba_section(folder)
    if section is None:
        return None
    line = re.search(rf"^- {re.escape(name)}:[ \t]*(.*?)[ \t]*$", section, re.MULTILINE)
    return line.group(1) if line else None


def emit(decision, reason):
    """Prints the PreToolUse decision a hook answers with: `allow`, `ask` or `deny`, and why."""
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}))
