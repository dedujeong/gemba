#!/usr/bin/env python3
"""SessionStart hook: say where the templates of the Jira and pull request comments are, in a project with setup.

Every comment Gemba leaves on an issue or a pull request follows one of six shared templates, in
`references/comment-templates.md` or `references/pull-request-comments.md` of the plugin, which no skill nests. The
context of the method cannot give their absolute paths, so in a project with a `## Gemba` section this prints them, at
the start of a session and after a compaction. Without that section, or when anything fails, it prints nothing, so the
session always starts.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(os.path.dirname(HERE), "references", "comment-templates.md")
PULL_REQUEST_TEMPLATES = os.path.join(os.path.dirname(HERE), "references", "pull-request-comments.md")


def reminder():
    return ("## Gemba: Jira comments\n\n"
            f"- Every comment left on a Jira issue follows the template of its type in `{TEMPLATES}`:"
            " read it before writing one.\n"
            f"- Every comment left on a pull request follows the template of its type in `{PULL_REQUEST_TEMPLATES}`:"
            " read it before writing one.\n")


def main():
    try:
        event = json.load(sys.stdin)
        sys.path.insert(0, HERE)
        import gemba_block
        if not gemba_block.has_gemba(event.get("cwd") or os.getcwd()):
            return
    except Exception:
        return
    print(reminder(), end="")


if __name__ == "__main__":
    main()
