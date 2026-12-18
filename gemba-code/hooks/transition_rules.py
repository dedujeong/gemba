#!/usr/bin/env python3
"""PreToolUse hook: a move of a Jira issue of the project's Jira Project is compared with the state of git.

Reads the hook event from stdin. It acts only on a `transitionJiraIssue` call of the Atlassian connector, direct or
through `executeWrite`, in a project with a `## Gemba` section, and only when the issue belongs to that section's Jira
Project. A move to Implement of an issue with no local branch `<type>/<KEY>-<slug>` asks first. In every other case it
prints nothing. A crash while handling a transition asks, so the move never passes unchecked.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
gemba_block = None  # imported by main() once the call is known to be a transition


def transition_arguments(event):
    """The arguments of a transitionJiraIssue call, direct or inside executeWrite, or None for any other call."""
    name = event.get("tool_name") or ""
    tool_input = event.get("tool_input") or {}
    if name.endswith("__transitionJiraIssue"):
        return tool_input
    if name.endswith("__executeWrite") and tool_input.get("name") == "transitionJiraIssue":
        inputs = tool_input.get("inputs") or {}
        return json.loads(inputs) if isinstance(inputs, str) else inputs
    return None


def named(value):
    if isinstance(value, dict):
        value = value.get("name")
    return value.strip() if isinstance(value, str) else ""


def target(args):
    """The state the move lands on, from the transition `to <State>` or from the target status."""
    transition = named(args.get("transitionName")) or named(args.get("transition"))
    if transition:
        return re.sub(r"^to\s+", "", transition, flags=re.IGNORECASE).lower()
    return named(args.get("targetStatus")).lower()


def branches_of(folder, key):
    """The local branches `<type>/<KEY>-<slug>` of the issue."""
    names = gemba_block.git(folder, "for-each-ref", "--format=%(refname:short)", "refs/heads").splitlines()
    return [name for name in names if re.fullmatch(rf"[a-z]+/{re.escape(key)}-.+", name)]


def decide(event, args):
    cwd = event.get("cwd") or os.getcwd()
    mine = gemba_block.gemba_field(cwd, "Jira Project")
    if not mine:
        return
    key = str(args.get("issueIdOrKey") or "").strip().upper()
    state = target(args)
    if key.isdigit() or (not state and key.startswith(mine.upper() + "-")):
        gemba_block.emit("ask", f"Gemba rule (transitions): the move of {key} gives the issue by its id or the"
                                " transition by its id, so the hook cannot compare it with git. Use the key and"
                                " `transitionName`, as jira-calls.md writes the call. This comes from the Gemba Code"
                                " plugin, not from Jira.")
        return
    if not key.startswith(mine.upper() + "-"):
        return
    if state == "implement" and not branches_of(cwd, key):
        gemba_block.emit("ask", f"Gemba rule (transitions): {key} has no branch `<type>/{key}-<slug>`, and an issue"
                                " enters Implement when its branch is created from develop. Create the branch first;"
                                " confirm only if the issue is an Epic, which has no branch. This comes from the Gemba"
                                " Code plugin, not from Jira.")


def main():
    global gemba_block
    try:
        event = json.load(sys.stdin)
        args = transition_arguments(event)
    except (ValueError, AttributeError):
        return
    if args is None:
        return
    try:
        sys.path.insert(0, HERE)
        import gemba_block
        decide(event, args)
    except Exception:
        # A crash exits non-zero and does not block, so the move would pass unchecked: fail closed.
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": "ask",
            "permissionDecisionReason": "Gemba rule (transitions): the hook that checks a move of a Jira issue"
                                        " against git failed. Confirm the move matches the branch and develop."}}))


if __name__ == "__main__":
    main()
