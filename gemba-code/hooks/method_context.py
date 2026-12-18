#!/usr/bin/env python3
"""SessionStart hook: load the context of the method, only in a project with a `## Gemba` block.

The rules of the method in `references/context.md` cost context in every session, so they are loaded only where they
apply: a project whose CLAUDE.md has the `## Gemba` section. After the rules it prints the values of that section, so
the session has them without reading the file, and names the required fields the section lacks. Without that section, or when anything fails, it prints nothing, so
the session always starts.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTEXT = os.path.join(os.path.dirname(HERE), "references", "context.md")
REQUIRED = ("Jira Project", "Jira Site", "Confluence Space", "Integration", "Language")


def project_section(gemba_block, folder):
    """The `- <field>: <value>` lines of the project's `## Gemba` section under their own heading, and the required
    fields it lacks."""
    lines = [line.strip() for line in gemba_block.gemba_section(folder).splitlines() if line.strip().startswith("- ")]
    text = "\n## Gemba: this project\n\n" + "".join(line + "\n" for line in lines)
    missing = [name for name in REQUIRED if not gemba_block.gemba_field(folder, name)]
    if missing:
        text += "\nMissing from the block: %s. Propose running `setup` to complete it.\n" % ", ".join(
            "`%s`" % name for name in missing)
    return text


def main():
    try:
        event = json.load(sys.stdin)
        sys.path.insert(0, HERE)
        import gemba_block
        folder = event.get("cwd") or os.getcwd()
        if not gemba_block.has_gemba(folder):
            return
        with open(CONTEXT, encoding="utf-8") as f:
            text = f.read() + project_section(gemba_block, folder)
    except Exception:
        return
    print(text, end="")


if __name__ == "__main__":
    main()
