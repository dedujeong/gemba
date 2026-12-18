#!/usr/bin/env python3
"""PreToolUse hook: every `git push` of a project with setup asks the maintainer first.

Reads the hook event from stdin. When the text of a Bash command has `git` and, after it, `push`, and the session's
project has a `## Gemba` section in its CLAUDE.md, it prints an `ask` decision; the question shows the command. It
reads only the text, with no parser, after dropping quotes and backslashes, so a push behind a `cd`, `-C`, `bash -c`,
`sudo` or a quoted alias (`git -c alias.x='pu''sh' x`) asks too, and so does a command that only mentions one
(`echo "git push"`). A push with `--no-verify` is denied: it skips the pre-push hook that checks the push rules. In
every other case it prints nothing, so the normal permission flow is untouched. It never allows and never pushes.
"""
import json
import os
import re
import sys

PUSH = re.compile(r"\bgit\b.*\bpush\b", re.DOTALL)
REASON = "git push: every push is confirmed by the maintainer before anything reaches the remote."
SKIPS_HOOKS = re.compile(r"\bpush\b[^\n;&|]*\s--no-verify\b")
NO_VERIFY = ("Gemba rule (history): `--no-verify` skips the git hook that checks the push rules. "
             "Push without it; if the hook denies the push, fix what it names.")


def text_of(command):
    """The command without quotes and backslashes, so `pu''sh` reads as `push`."""
    return re.sub(r"[\\'\"]", "", command)

def decide(command, cwd):
    """`("deny", reason)` for a push that skips the git hooks, `("ask", reason)` for any other, or None outside a
    project with setup. `command` is already known to have a push."""
    import gemba_block
    if not gemba_block.has_gemba(cwd):
        return None
    if SKIPS_HOOKS.search(command):
        return "deny", NO_VERIFY
    return "ask", REASON


def emit(decision, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": decision, "permissionDecisionReason": reason}}))


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    command = text_of(event.get("tool_input", {}).get("command", ""))
    if event.get("tool_name") != "Bash" or not PUSH.search(command):
        return
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        found = decide(command, event.get("cwd") or os.getcwd())
    except Exception:  # a crash exits non-zero, which does not block: ask for the push instead
        found = ("ask", REASON)
    if found:
        emit(*found)


if __name__ == "__main__":
    main()
