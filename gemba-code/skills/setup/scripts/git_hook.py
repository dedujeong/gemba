#!/usr/bin/env python3
# Gemba Code git hook: setup installs this file as reference-transaction and pre-push. Do not edit the copy.
"""The rules of the method for the commands git runs under Claude Code, checked by git itself.

Setup copies this one file into the repository's hooks folder twice, as `reference-transaction` and as `pre-push`;
it tells which one it is from the name it was called by. It checks only a repository whose CLAUDE.md has a
`## Gemba` section, and only when git runs under a `claude` process: the person's own terminal is never checked.
It reads what git is about to do, not how the command was written, so `--no-verify`, a missing `CLAUDECODE` or
`bash -c` change nothing. It depends on nothing but Python and git, because the copy outlives the plugin version.
"""
import os
import re
import subprocess
import sys

TYPES = ("build", "chore", "ci", "docs", "feat", "fix", "perf", "refactor", "revert", "style", "test")
HEADER = re.compile(r"(\w+)(?:\(([^)]*)\))?!?: \S.*", re.DOTALL)
MERGE = re.compile(r"Merge (?:branch|remote-tracking branch|tag|commit) '[^'\n]+'(?: of \S+)?(?: into \S*[^\s.])?"
                   r"|Merge pull request #\d+ from \S+")
REVERT = re.compile(r'Revert ".+"(\n\nThis reverts commit [0-9a-f]{7,40}\.)?')
FORMAT = "`<type>(<scope>): <description>`"
EXAMPLE = "for example `feat(hooks): block commit messages that break the commit format`"
ZERO = "0" * 40
PROTECTED = ("main", "develop")
VERSION_TAG = re.compile(r"v\d+\.\d+\.\d+|[a-z0-9][a-z0-9-]*--v\d+\.\d+\.\d+")
NAME = re.compile(r"(story|task|bug|spike)/[A-Z][A-Z0-9]*-\d+-[a-z0-9]+(-[a-z0-9]+)*")


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def commit_rule(problem, fix):
    return f"Gemba rule (commits): {problem}. {fix}."


def message_problem(message, project=None):
    """The reason a message breaks the commit rules, or None when it follows them."""
    message = message.rstrip("\n")
    if message == "initial commit" or MERGE.fullmatch(message) or re.fullmatch(r"(?:fixup|squash)! [^\n]+", message):
        return None
    if REVERT.fullmatch(message):
        return None
    if "\n" in message:
        return commit_rule("the message has more than one line (a body or a footer)",
                           f"Use one line only, {FORMAT}, with no body and no footer")
    header = HEADER.fullmatch(message)
    if header is None:
        return commit_rule(f"the message is not {FORMAT}", f"Start it with a type and a colon, {EXAMPLE}")
    kind, scope = header.group(1), header.group(2)
    if kind not in TYPES:
        return commit_rule(f"`{kind}` is not an allowed type", f"Use one of {', '.join(TYPES)}, {EXAMPLE}")
    if project and re.search(rf"\b(?i:{re.escape(project)})-\d+\b", message):
        return commit_rule("the message has a Jira key",
                           "Remove it: the branch and the work item link the commit, not the message")
    if scope == "":
        return commit_rule("the scope is empty",
                           "Name the scope, the name of the Code layout area the change touches, or remove the parentheses")
    if scope is not None and not re.fullmatch(r"[a-z0-9-]+", scope):
        return commit_rule(f"the scope `{scope}` is not in lowercase",
                           "Write the scope in lowercase, the name of the Code layout area the change touches")
    if message.endswith("."):
        return commit_rule("the description ends with a period", "Remove the final period")
    return None


def project_folders():
    """The folders whose CLAUDE.md may hold the Gemba section: the top of the working tree, and the folder of the
    repository's common git directory, for a hook git runs outside any working tree (`git push .` runs it from
    inside the git directory, and `--git-dir` from any folder)."""
    folders = [git("rev-parse", "--show-toplevel")]
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
    if common:
        folders.append(os.path.dirname(common.rstrip("/")))
    return [folder for folder in dict.fromkeys(folders) if folder]


def gemba_section():
    """The `## Gemba` section of the project's CLAUDE.md, or None."""
    for folder in project_folders():
        try:
            with open(os.path.join(folder, "CLAUDE.md"), encoding="utf-8") as f:
                text = f.read()
        except OSError:
            continue
        match = re.search(r"^## Gemba[ \t]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if match:
            return match.group(1)
    return None


def project_of(section):
    match = re.search(r"^- Jira Project:\s*(\S+)", section, re.M)
    return match.group(1) if match else None


def parent_and_names(pid):
    """(parent pid, names of the process) read from /proc, or None when /proc cannot tell."""
    try:
        with open(f"/proc/{pid}/stat", encoding="utf-8") as f:
            stat = f.read()
        with open(f"/proc/{pid}/cmdline", "rb") as f:
            argv = [word.decode(errors="replace") for word in f.read().split(b"\0") if word]
    except OSError:
        return None
    comm = stat[stat.index("(") + 1:stat.rindex(")")]
    return int(stat[stat.rindex(")") + 2:].split()[1]), [comm, *argv[:2]]


def ps_parent_and_names(pid):
    """(parent pid, names of the process) read with `ps`, where there is no /proc (macOS), or None. The names are
    the first two words of its command line, so a `claude` run by `node` is found as /proc finds it."""
    try:
        result = subprocess.run(["ps", "-o", "ppid=", "-o", "args=", "-p", str(pid)], capture_output=True, text=True)
    except OSError:
        return None
    fields = result.stdout.split()
    if result.returncode != 0 or len(fields) < 2 or not fields[0].isdigit():
        return None
    return int(fields[0]), fields[1:3]


def is_claude(names):
    return any(os.path.basename(name) == "claude" for name in names)


def runs_under_claude():
    """True when an ancestor of this process is a `claude` process, False when none is, and None when the
    ancestry cannot be read."""
    pid = os.getpid()
    while pid > 1:
        found = parent_and_names(pid) or ps_parent_and_names(pid)
        if found is None:
            return None
        pid, names = found
        if is_claude(names):
            return True
    return False


UNKNOWN_PROCESS = ("Gemba: this hook could not tell which process runs git, so it checks the rules of the method "
                   "as if Claude Code ran it.")


def new_commits(new):
    """The commits of `new` that no branch, tag or remote branch has yet: the ones this update brings."""
    out = git("rev-list", new, "--not", "--branches", "--tags", "--remotes")
    return out.split() if out else []


def message_of(commit):
    return git("log", "-1", "--format=%B", commit) or ""


def branch_rule(problem, fix):
    return f"Gemba rule (branches): {problem}. {fix}."


def remote_tips(name):
    out = git("for-each-ref", "--format=%(objectname)", f"refs/remotes/*/{name}")
    return set(out.split()) if out else set()


def tip_of(name):
    return git("rev-parse", "-q", "--verify", f"refs/heads/{name}^{{commit}}")


def parents_of(commit):
    out = git("rev-list", "--parents", "-n", "1", commit)
    return out.split()[1:] if out else []


def protected_problem(old, new, name):
    """The reason an update of main or develop breaks the rules, or None. They move only by a merge onto their
    previous tip, or to the tip of their remote branch; they are created only as setup creates them."""
    if new in remote_tips(name):
        return None
    if old == ZERO:
        others = git("for-each-ref", "--format=%(refname)", "refs/heads/")
        if name == "main" and not others:
            return None
        if name == "develop" and new == tip_of("main"):
            return None
        return branch_rule(f"`{name}` is created only from `main`, as setup creates it",
                           "Let setup prepare the repository, or create it with `git branch develop main`")
    parents = parents_of(new)
    if len(parents) >= 2 and parents[0] == old:
        if name == "develop" or parents[1] in {tip_of("develop"), *remote_tips("develop")}:
            return None
        return branch_rule("`main` takes only merges of develop",
                           "Merge the work item into develop first, and merge develop into main when the version is released")
    return branch_rule(f"`{name}` moves only by a `git merge --no-ff` onto its tip, and nothing is committed, reset, "
                       "fast-forwarded, squashed or cherry-picked onto main or develop",
                       "Create a branch for the work item (`story/`, `task/`, `bug/` or `spike/`, then its key and a short "
                       "name), commit there, and merge it with `git merge --no-ff`")


def is_ancestor(commit, of):
    return subprocess.run(["git", "merge-base", "--is-ancestor", commit, of], capture_output=True).returncode == 0


def deletion_problem(old, name):
    """The reason the deletion of a branch breaks the rules, or None: only a branch already in develop, or a
    Spike's, which is never merged, is deleted."""
    if name in PROTECTED:
        return branch_rule(f"`{name}` is never deleted", "Leave main and develop in place")
    if name.startswith("spike/"):
        return None
    develop = tip_of("develop")
    if old == ZERO or (develop and is_ancestor(old, develop)):
        return None
    return branch_rule(f"`{name}` has commits that are not in develop, and deleting it would lose them",
                       "Merge it into develop first, through review and close, and then delete it with `git branch -d`")


def creation_problem(new, name):
    """The reason a new work branch breaks the rules, or None: its name is `<type>/<KEY>-<slug>` and it starts at
    the tip of develop, or at its own remote copy when it is taken back from the remote."""
    if not NAME.fullmatch(name):
        return branch_rule(f"`{name}` is not `<type>/<KEY>-<slug>`",
                           "Name it story/, task/, bug/ or spike/, then the Jira key and the Summary as a slug of "
                           "lowercase letters, digits and single hyphens, for example `story/ABC-12-export-invoices-as-csv`")
    if new != tip_of("develop") and new not in remote_tips(name):
        return branch_rule(f"`{name}` does not start at the tip of develop",
                           f"Create it from develop: `git switch -c {name} develop`")
    return None


def history_rule(problem, fix):
    return f"Gemba rule (history): {problem}. {fix}."


def count(*revisions):
    out = git("rev-list", "--count", *revisions)
    return int(out) if out else 0


def rewrite_problem(old, new, name):
    """The reason a rewrite of a work branch (a rebase, an amend) breaks the rules, or None: it keeps the branch on
    its base in develop, and it rewrites no commit that a remote branch already has."""
    develop = tip_of("develop")
    if develop and git("merge-base", old, develop) != git("merge-base", new, develop):
        return history_rule(f"this moves `{name}` off its base in develop",
                            "Keep the base: `GIT_SEQUENCE_EDITOR=: git rebase -i --keep-base --autosquash develop`, "
                            "and bring in new work from develop with `git merge develop`")
    if count(old, f"^{new}") != count(old, f"^{new}", "--not", "--remotes"):
        return history_rule(f"this rewrites commits of `{name}` that were already pushed",
                            "Leave them as they are and add a new commit with the correction")
    return None


def update_problem(old, new, ref, project):
    name = ref[len("refs/heads/"):]
    if old == ZERO:
        old = tip_of(name) or ZERO  # git leaves the old value out when it does not verify it, as `branch -D` does
    if new == ZERO:
        return deletion_problem(old, name)
    if name in PROTECTED:
        problem = protected_problem(old, new, name)
        if problem:
            return problem
    elif old == ZERO:
        problem = creation_problem(new, name)
        if problem:
            return problem
    elif not is_ancestor(old, new):
        problem = rewrite_problem(old, new, name)
        if problem:
            return problem
    for commit in new_commits(new):
        problem = message_problem(message_of(commit), project)
        if problem:
            return problem
    return None


def reference_transaction(phase, lines, project):
    if phase != "prepared":
        return []
    problems = []
    for line in lines:
        parts = line.split()
        if len(parts) != 3 or not parts[2].startswith("refs/heads/"):
            continue
        problem = update_problem(*parts, project)
        if problem:
            problems.append(problem)
    return problems


def has_commit(sha):
    return subprocess.run(["git", "cat-file", "-e", f"{sha}^{{commit}}"], capture_output=True).returncode == 0


def push_problem(local_ref, local_sha, remote_ref, remote_sha):
    """The reason a pushed ref breaks the rules, or None: a push never rewrites a remote ref, never deletes main,
    develop or the tag of a version, and sends to the remote main or develop only the local branch of that name,
    which the reference-transaction hook keeps moving by merge."""
    if local_sha == ZERO:
        short = remote_ref.split("/", 2)[-1]
        if remote_ref in ("refs/heads/main", "refs/heads/develop") or (
                remote_ref.startswith("refs/tags/") and VERSION_TAG.fullmatch(short)):
            return history_rule(f"this push deletes `{short}` from the remote",
                                "Leave it there: main, develop and the tags of the versions are never deleted")
        return None
    if remote_ref in ("refs/heads/main", "refs/heads/develop") and local_ref != remote_ref:
        short = remote_ref.split("/", 2)[-1]
        return history_rule(f"this push sends `{local_ref}` to `{short}` on the remote, which takes only the local `{short}`",
                            f"Merge the work into the local `{short}` with `git merge --no-ff` and push `{short}`")
    if remote_sha == ZERO:
        return None
    if not has_commit(remote_sha) or not is_ancestor(remote_sha, local_sha):
        return history_rule(f"this push rewrites `{remote_ref.split('/', 2)[-1]}` on the remote",
                            "Push only commits added on top of what the remote has; never force a push")
    return None


def pre_push(lines):
    problems = []
    for line in lines:
        parts = line.split()
        if len(parts) == 4:
            problem = push_problem(*parts)
            if problem:
                problems.append(problem)
    return problems


def main():
    name = os.path.basename(sys.argv[0])
    lines = sys.stdin.read().splitlines()
    section = gemba_section()
    if section is None:
        return 0
    agent = runs_under_claude()
    if agent is False:
        return 0
    project = project_of(section)
    if name == "reference-transaction":
        problems = reference_transaction(sys.argv[1] if len(sys.argv) > 1 else "", lines, project)
    elif name == "pre-push":
        problems = pre_push(lines)
    else:
        problems = []
    if agent is None:
        print(UNKNOWN_PROCESS, file=sys.stderr)
    for problem in dict.fromkeys(problems):
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
