#!/usr/bin/env python3
"""UserPromptSubmit hook: remind, on every prompt, the language the project's `## Gemba` block configures.

The method's language rule is injected once at SessionStart and each skill repeats it, but both fade as a long
session fills with English. This reads `Language` from the `## Gemba` section of the repository's CLAUDE.md and adds
one line of context to the prompt. Without that section or that line it prints nothing. It is a reminder, never a
check: it does not read the reply, and when anything fails it prints nothing so the prompt is never blocked.
"""
import json
import os
import sys


def reminder(language):
    return (f"Gemba: reply to the person in {language}, the project's language. Headings, labels, code, commit"
            " messages, branch names and Jira Summaries stay in English.")


def main():
    try:
        event = json.load(sys.stdin)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import git_commands
        language = git_commands.gemba_field(event.get("cwd") or os.getcwd(), "Language")
    except Exception:
        return
    if language:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": reminder(language)}}))


if __name__ == "__main__":
    main()
