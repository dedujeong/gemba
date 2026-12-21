#!/usr/bin/env python3
"""PreToolUse hook: every write to Jira is checked in one process, with one decision.

A write can be a new issue (`createJiraIssue`), a move (`transitionJiraIssue`) or either one through `executeWrite`.
Each set of rules keeps its own module: `jira_issue_rules` checks the fields of a new issue and `transition_rules`
checks a move against git. This hook runs both on the same event, inside this process, and prints the strongest
decision they give: a deny before an ask. When neither has anything to say, it prints nothing, so the normal
permission flow is untouched.
"""
import contextlib
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STRENGTH = {"deny": 2, "ask": 1}


def decision_of(module, raw):
    """The hookSpecificOutput the rules of a module print for the event, or None."""
    out = io.StringIO()
    stdin = sys.stdin
    try:
        sys.stdin = io.StringIO(raw)
        with contextlib.redirect_stdout(out):
            module.main()
    finally:
        sys.stdin = stdin
    text = out.getvalue().strip()
    return json.loads(text)["hookSpecificOutput"] if text else None


def main():
    raw = sys.stdin.read()
    sys.path.insert(0, HERE)
    try:
        import jira_issue_rules
        import transition_rules
        found = [d for d in (decision_of(jira_issue_rules, raw), decision_of(transition_rules, raw)) if d]
    except Exception:  # a crash exits non-zero and does not block, so the write would pass unchecked: ask
        found = [{"hookEventName": "PreToolUse", "permissionDecision": "ask",
                  "permissionDecisionReason": "Gemba rule (Jira writes): the hook that checks a write to Jira failed."
                                              " Confirm the issue has its fields and the move matches git."}]
    if not found:
        return
    strongest = max(found, key=lambda d: STRENGTH.get(d.get("permissionDecision"), 0))
    print(json.dumps({"hookSpecificOutput": strongest}))


if __name__ == "__main__":
    main()
