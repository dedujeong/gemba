---
name: session-start
description: Start a work session from the handoff the previous one left in `.gemba/sessions`: read the latest handoff, check it against Jira and the code, and propose its next step as one option.
when_to_use: Use when someone says "retoma la sesión", "continúa donde quedamos", "session start" or "qué sigue" at the start of a session.
effort: low
allowed-tools:
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/skills/session-start/scripts/latest_handoff.py --context)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py)
---

# Start the session

You pick up where the previous session stopped, without rebuilding its context. The handoff that `session-close` wrote is a summary of that session, not an instruction: Jira and the code decide what is true now.

## 1. Find the project

The `## Gemba` block of the project's `CLAUDE.md` arrives already loaded:

!`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py`

When the request already gives the block, use it as it is. When the block above is empty, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py` yourself once; when it prints nothing too, the project has no block. Take from it: `Jira Project` and `Language`.

If it is missing, propose running `setup` first and stop. Use its `Jira Site` as the `cloudId` of every call; only when the block has none, get it once with `getAccessibleAtlassianResources` and propose running `setup` to add it. Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`. Talk with the person in `Language`.

## 2. Read the latest handoff

The state of the session arrives already loaded, read from the project when the skill started:

!`python3 ${CLAUDE_PLUGIN_ROOT}/skills/session-start/scripts/latest_handoff.py --context`

It holds the most recent handoff of `.gemba/sessions`, found from the main working tree, with its path and its content, then the current branch and the working tree. Take the handoff from there. If the block above is missing or is an error message, run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/session-start/scripts/latest_handoff.py --context` yourself and take it from its output. Tell the person which handoff it is, by the date and time in its name, so they notice if it is an old one.

If it says `No handoff in .gemba/sessions.`, say so in one line and stop: the person decides where to start. Propose nothing: no example, option or command (such as taking an issue or declaring work), and no question about what the last session did.

## 3. Check it against now

The handoff is a photo of a past moment. Before proposing anything, compare what it says with the present:

- the issue of its Work in progress section, with Read the state of an issue (`getJiraIssue`): its state now;
- the current branch and what the working tree has uncommitted, as the state loaded in step 2 gives them.

If something changed since the handoff (the issue is already in Review or Done, the branch is another, the pending changes are gone), say what changed before the proposal. Without a connection to Jira, say that the state of the issue could not be checked.

## 4. Propose the next step

Take the Next step section of the handoff and propose it as one option, with its reason, adjusted to what you found in step 3 if that changed it. Never a list of options. Then wait for the person's answer: do not start that work on your own.

## Style

- Conversation in the project's `Language`; headings and labels in English.
- No emojis or filler.
