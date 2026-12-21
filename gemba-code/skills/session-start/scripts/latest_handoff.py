"""Print the path of the most recent session handoff.

Usage: python3 latest_handoff.py [--context]

Run it in the project. The handoffs are the .md files of .gemba/sessions in the main working
tree, which is the one that holds the git directory, so it also works from the worktree of a
Spike. Their names are the date and time of the session, so the last one by name is the most
recent. It prints nothing when there is no handoff.

With --context it prints what session-start injects instead: the latest handoff with its path and
its content, or that there is none, then the current branch and the working tree as
`git status --short` gives it. Outside a repository it says so instead of failing.
"""
import glob
import os
import subprocess
import sys


def main_working_tree(folder):
    """The folder that holds the git directory, or the folder itself outside a repository."""
    result = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            cwd=folder, capture_output=True, text=True)
    if result.returncode != 0:
        return folder
    return os.path.dirname(result.stdout.strip())


def latest_handoff(folder):
    handoffs = sorted(glob.glob(os.path.join(main_working_tree(folder), ".gemba", "sessions", "*.md")))
    return handoffs[-1] if handoffs else None


def git(folder, *args):
    result = subprocess.run(["git", *args], cwd=folder, capture_output=True, text=True)
    return result.stdout.rstrip("\n") if result.returncode == 0 else None


def context(folder):
    handoff = latest_handoff(folder)
    if handoff:
        try:
            with open(handoff, encoding="utf-8") as f:
                lines = ["Handoff: " + handoff, "", f.read().rstrip("\n"), ""]
        except (OSError, UnicodeDecodeError):
            lines = ["Handoff unreadable: " + handoff, ""]
    else:
        lines = ["No handoff in .gemba/sessions.", ""]
    branch = git(folder, "branch", "--show-current")
    if branch is None:
        return "\n".join(lines + ["Not a git repository."])
    status = git(folder, "status", "--short")
    lines.append("Branch: " + (branch or "detached HEAD"))
    if status is None:
        lines.append("Working tree: unknown")
    else:
        lines += ["Working tree:", status] if status else ["Working tree: clean"]
    return "\n".join(lines)


if __name__ == "__main__":
    if sys.argv[1:] == ["--context"]:
        print(context(os.getcwd()))
    else:
        handoff = latest_handoff(os.getcwd())
        if handoff:
            print(handoff)
