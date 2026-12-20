#!/usr/bin/env python3
"""PreToolUse hook: every `git push`, and every forced deletion of a branch, of a project with setup asks the
maintainer first.

Reads the hook event from stdin. When the text of a Bash command has `git` and, after it, `push`, and the session's
project has a `## Gemba` section in its CLAUDE.md, it prints an `ask` decision; the question shows the command. It
reads only the text, with no parser, after dropping quotes and backslashes, so a push behind a `cd`, `-C`, `bash -c`,
`sudo` or a quoted alias (`git -c alias.x='pu''sh' x`) asks too, and so does a command that only mentions one
(`echo "git push"`). A push with `--no-verify` is denied: it skips the pre-push hook that checks the push rules. In
every other case it prints nothing, so the normal permission flow is untouched. It never allows and never pushes.

A forced deletion of a branch (`git branch -D`, `-df`, `--delete --force`) loses the commits that are not in develop,
as cancelling an issue does, so it asks too, read the same way from the text of the command.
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
BRANCH = re.compile(r"\bgit\b[^\n;&|]*\bbranch\b([^\n;&|]*)")
DELETION = ("git branch: the forced deletion of a branch loses its commits that are not in develop; "
            "it is confirmed by the maintainer first.")


def text_of(command):
    """The command without quotes and backslashes, so `pu''sh` reads as `push`."""
    return re.sub(r"[\\'\"]", "", command)


def forces_a_deletion(command):
    """Whether a `git branch` of the command deletes a branch by force: `-D`, or `-d` with `-f` or `--force`."""
    for match in BRANCH.finditer(command):
        words = match.group(1).split()
        short = "".join(word[1:] for word in words if re.fullmatch(r"-[a-zA-Z]+", word))
        # git takes any unambiguous prefix of a long option: `--del` is `--delete`, `--forc` is `--force`
        deletes = "d" in short or any(len(w) > 4 and "--delete".startswith(w) for w in words)
        forces = "f" in short or any(len(w) > 3 and "--force".startswith(w) for w in words)
        if "D" in short or (deletes and forces):
            return True
    return False


def check(command):
    """The `(decision, reason)` the command calls for in a project with setup, or None: a push that skips the git
    hooks is denied, and any other push, or a forced deletion of a branch, asks."""
    if PUSH.search(command):
        return ("deny", NO_VERIFY) if SKIPS_HOOKS.search(command) else ("ask", REASON)
    if forces_a_deletion(command):
        return "ask", DELETION
    return None


def emit(decision, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": decision, "permissionDecisionReason": reason}}))


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    if event.get("tool_name") != "Bash":
        return
    found = check(text_of(event.get("tool_input", {}).get("command", "")))
    if not found:
        return
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gemba_block
        if not gemba_block.has_gemba(event.get("cwd") or os.getcwd()):
            return
    except Exception:  # a crash exits non-zero, which does not block: ask instead
        found = ("ask", found[1]) if found[0] == "ask" else ("ask", REASON)
    emit(*found)


if __name__ == "__main__":
    main()
