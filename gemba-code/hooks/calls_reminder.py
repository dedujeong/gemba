#!/usr/bin/env python3
"""SessionStart hook for a compaction: remind where the Jira and Confluence calls are and to load their schemas.

After a compaction the skills' pointer to `references/jira-calls.md` is gone and the Atlassian connector's tools are
deferred again, so a call is made with a wrong operation name or wrong inputs. In a project with a `## Gemba` section
this prints the absolute paths of the Jira and the Confluence calls, and that each connector tool's schema
is loaded with ToolSearch before it is called. Without that section it prints nothing; when anything fails it prints
nothing, so the session always starts.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
JIRA_CALLS = os.path.join(os.path.dirname(HERE), "references", "jira-calls.md")
CONFLUENCE_CALLS = os.path.join(os.path.dirname(HERE), "references", "confluence-calls.md")


def reminder():
    return ("## Gemba: Jira and Confluence calls\n\n"
            f"- Every call to Jira is the one written in `{JIRA_CALLS}`, with its `fields` and `responseFields`:"
            " read the section of the call before making it.\n"
            f"- Every call to Confluence is the one written in `{CONFLUENCE_CALLS}`, with its `inputs` and"
            " `responseFields`.\n"
            "- The Atlassian connector's tools are deferred after a compaction: load each tool's schema with"
            " ToolSearch (`select:<tool name>`) before calling it.\n")


def main():
    try:
        event = json.load(sys.stdin)
        sys.path.insert(0, HERE)
        import git_commands
        if not git_commands.has_gemba(event.get("cwd") or os.getcwd()):
            return
    except Exception:
        return
    print(reminder(), end="")


if __name__ == "__main__":
    main()
