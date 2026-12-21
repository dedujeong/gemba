"""Print the `## Gemba` section of the project's CLAUDE.md.

Usage: python3 gemba_block.py

Run it in the project. Every skill injects it when it loads, so the block arrives with the skill and
no skill reads the whole CLAUDE.md to find it. The CLAUDE.md is the one at the root of the git
repository that holds the folder, or the one of the folder itself outside a repository. The section
runs from its `## Gemba` heading to the next `# ` or `## ` heading or the end of the file. It prints nothing
when there is no CLAUDE.md or no such section.
"""
import os
import subprocess

HEADING = "## Gemba"


def project_root(folder):
    try:
        result = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=folder, capture_output=True, text=True)
    except OSError:
        return folder
    return result.stdout.strip() if result.returncode == 0 else folder


def gemba_block(folder):
    path = os.path.join(project_root(folder), "CLAUDE.md")
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()
    except (OSError, UnicodeDecodeError):
        return ""
    block = []
    for line in lines:
        if block and (line.startswith("# ") or line.startswith("## ")):
            break
        if block or line.rstrip() == HEADING:
            block.append(line)
    return "\n".join(block).rstrip("\n")


if __name__ == "__main__":
    text = gemba_block(os.getcwd())
    if text:
        print(text)
