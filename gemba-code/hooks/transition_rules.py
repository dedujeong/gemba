#!/usr/bin/env python3
"""PreToolUse hook: a move of a Jira issue of the project's Jira Project is compared with the state of git.

Reads the hook event from stdin. It acts only on a `transitionJiraIssue` call of the Atlassian connector, direct or
through `executeWrite`, in a project with a `## Gemba` section, and only when the issue belongs to that section's Jira
Project. A move to Implement of an issue with no local branch `<type>/<KEY>-<slug>` asks first, unless the last read
of the issue in the session's transcript says it is an Epic, which has no branch. A move to Done while a branch of the
issue still exists, or while the local develop has commits that origin/develop lacks, is denied. It never fetches: it
compares the local refs, and a repository with no `origin` remote is not checked for the push. In every other case it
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


def issue_types(value, key):
    """The work types that the JSON `value` gives the issue `key`, in the order they appear."""
    if isinstance(value, dict):
        fields = value.get("fields")
        if value.get("key") == key and isinstance(fields, dict) and isinstance(fields.get("issuetype"), dict):
            yield named(fields["issuetype"])
        for child in value.values():
            yield from issue_types(child, key)
    elif isinstance(value, list):
        for child in value:
            yield from issue_types(child, key)


def result_texts(line):
    """The texts of the tool results of one transcript line."""
    content = (line.get("message") or {}).get("content") if isinstance(line, dict) else None
    for block in content if isinstance(content, list) else []:
        if isinstance(block, dict) and block.get("type") == "tool_result":
            inner = block.get("content")
            if isinstance(inner, str):
                yield inner
            for part in inner if isinstance(inner, list) else []:
                if isinstance(part, dict) and isinstance(part.get("text"), str):
                    yield part["text"]


def last_read_type(transcript, key):
    """The work type of the issue in its last read in the transcript, or '' when there is none."""
    found = ""
    try:
        with open(transcript, encoding="utf-8") as f:
            for raw in f:
                if key not in raw or "issuetype" not in raw:
                    continue
                try:
                    texts = list(result_texts(json.loads(raw)))
                except ValueError:
                    continue
                for text in texts:
                    try:
                        found = next(reversed(list(issue_types(json.loads(text), key))), found)
                    except ValueError:
                        continue
    except (OSError, TypeError):
        return ""
    return found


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
        if last_read_type(event.get("transcript_path"), key).lower() == "epic":
            return
        gemba_block.emit("ask", f"Gemba rule (transitions): {key} has no branch `<type>/{key}-<slug>`, and an issue"
                                " enters Implement when its branch is created from develop. Create the branch first;"
                                " confirm only if the issue is an Epic, which has no branch. This comes from the Gemba"
                                " Code plugin, not from Jira.")
    elif state == "done":
        deny_done(cwd, key)


def deny_done(cwd, key):
    alive = branches_of(cwd, key)
    if alive:
        gemba_block.emit("deny", f"Gemba rule (transitions): the branch {', '.join(alive)} of {key} still exists, and an"
                                 " issue is Done when its branch is merged into develop, pushed and deleted. Close it"
                                 " first; then move it to Done. This block comes from the Gemba Code plugin, not from"
                                 " Jira.")
        return
    why = unpushed_develop(cwd)
    if why:
        gemba_block.emit("deny", f"Gemba rule (transitions): {why}, and an issue is Done when its merge into develop"
                                 f" is pushed. Push develop first; then move {key} to Done. This block comes from the"
                                 " Gemba Code plugin, not from Jira.")


def unpushed_develop(cwd):
    """Why develop is not published, or '' when it is (or the repository has no origin to publish to)."""
    if not gemba_block.git(cwd, "remote", "get-url", "origin") or not gemba_block.git(cwd, "rev-parse", "--verify",
                                                                                         "--quiet", "develop"):
        return ""
    if not gemba_block.git(cwd, "rev-parse", "--verify", "--quiet", "origin/develop"):
        return "develop was never pushed to origin"
    ahead = gemba_block.git(cwd, "rev-list", "--count", "origin/develop..develop")
    return f"develop has {ahead} commit(s) that origin/develop lacks" if ahead not in ("", "0") else ""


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
