#!/usr/bin/env python3
"""SessionStart hook: load the context of the method, only in a project with a `## Gemba` block.

The rules of the method in `references/context.md` cost context in every session, so they are loaded only where they
apply: a project whose CLAUDE.md has the `## Gemba` section. Without that section, or when anything fails, it prints
nothing, so the session always starts.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTEXT = os.path.join(os.path.dirname(HERE), "references", "context.md")


def main():
    try:
        event = json.load(sys.stdin)
        sys.path.insert(0, HERE)
        import gemba_block
        if not gemba_block.has_gemba(event.get("cwd") or os.getcwd()):
            return
        with open(CONTEXT, encoding="utf-8") as f:
            context = f.read()
    except Exception:
        return
    print(context, end="")


if __name__ == "__main__":
    main()
