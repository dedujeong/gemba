#!/usr/bin/env python3
"""SessionStart hook: load the context of the method, only in a project with a `## Gemba` block.

The rules of the method in `references/context.md` cost context in every session, so they are loaded only where they
apply: a project whose CLAUDE.md has the `## Gemba` section. After the rules it prints the values of that section, so
the session has them without reading the file. Without that section, or when anything fails, it prints nothing, so
the session always starts.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTEXT = os.path.join(os.path.dirname(HERE), "references", "context.md")


def project_section(section):
    """The `- <field>: <value>` lines of the project's `## Gemba` section, under their own heading."""
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("- ")]
    return "\n## Gemba: this project\n\n" + "".join(line + "\n" for line in lines)


def main():
    try:
        event = json.load(sys.stdin)
        sys.path.insert(0, HERE)
        import gemba_block
        section = gemba_block.gemba_section(event.get("cwd") or os.getcwd())
        if section is None:
            return
        with open(CONTEXT, encoding="utf-8") as f:
            context = f.read()
    except Exception:
        return
    print(context + project_section(section), end="")


if __name__ == "__main__":
    main()
