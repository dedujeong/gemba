#!/usr/bin/env python3
# Gemba Code git hook: setup installs this file as reference-transaction and pre-push. Do not edit the copy.
"""The rules of the method for the commands git runs under Claude Code, checked by git itself.

Setup copies this one file into the repository's hooks folder twice, as `reference-transaction` and as `pre-push`;
it tells which one it is from the name it was called by. It checks only a repository whose CLAUDE.md has a
`## Gemba` section, and only when git runs under a `claude` process: the person's own terminal is never checked.
It reads what git is about to do, not how the command was written, so a missing `CLAUDECODE` or `bash -c` change
nothing; `git push --no-verify` skips the pre-push hook, and the plugin's push hook denies it. It depends on nothing but Python and git, because the copy outlives the plugin version.
"""
import functools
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


def rule(kind, problem, fix):
    """The message of a broken rule: `kind` is commits, branches or history."""
    return f"Gemba rule ({kind}): {problem}. {fix}."


def message_problem(message, project=None):
    """The reason a message breaks the commit rules, or None when it follows them."""
    message = message.rstrip("\n")
    if message == "initial commit" or MERGE.fullmatch(message) or re.fullmatch(r"(?:fixup|squash)! [^\n]+", message):
        return None
    if REVERT.fullmatch(message):
        return None
    if "\n" in message:
        return rule("commits", "the message has more than one line (a body or a footer)",
                           f"Use one line only, {FORMAT}, with no body and no footer")
    header = HEADER.fullmatch(message)
    if header is None:
        return rule("commits", f"the message is not {FORMAT}", f"Start it with a type and a colon, {EXAMPLE}")
    kind, scope = header.group(1), header.group(2)
    if kind not in TYPES:
        return rule("commits", f"`{kind}` is not an allowed type", f"Use one of {', '.join(TYPES)}, {EXAMPLE}")
    if project and re.search(rf"\b(?i:{re.escape(project)})-\d+\b", message):
        return rule("commits", "the message has a Jira key",
                           "Remove it: the branch and the work item link the commit, not the message")
    if scope == "":
        return rule("commits", "the scope is empty",
                           "Name the scope, the name of the Code layout area the change touches, or remove the parentheses")
    if scope is not None and not re.fullmatch(r"[a-z0-9-]+", scope):
        return rule("commits", f"the scope `{scope}` is not in lowercase",
                           "Write the scope in lowercase, the name of the Code layout area the change touches")
    if message.endswith("."):
        return rule("commits", "the description ends with a period", "Remove the final period")
    return None


def project_folders():
    """The folders whose CLAUDE.md may hold the Gemba section: the top of the working tree, and the folder of the
    repository's common git directory, for a hook git runs outside any working tree (`git push .` runs it from
    inside the git directory, and `--git-dir` from any folder)."""
    top = git("rev-parse", "--show-toplevel")
    if top:
        yield top
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
    if common and os.path.dirname(common.rstrip("/")) != top:
        yield os.path.dirname(common.rstrip("/"))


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


def field_of(section, name):
    match = re.search(rf"^- {name}:[ \t]*(.*?)[ \t]*$", section, re.M)
    return match.group(1) if match and match.group(1) else None


def project_of(section):
    value = field_of(section, "Jira Project")
    return value.split()[0] if value else None


MODES = ("merge", "pull request")


def integration_problem(mode, short):
    """The reason the push of the work branch `short` breaks the Integration mode, or None."""
    if mode is None:
        return rule("integration: missing", f"the Integration line is missing in the Gemba section of CLAUDE.md, so "
                    f"`{short}` cannot be pushed", "Run setup to set it to merge or pull request")
    if mode not in MODES:
        return rule("integration: invalid", f"the Integration value `{mode}` is not merge or pull request, so "
                    f"`{short}` cannot be pushed", "Run setup to set it")
    if mode == "merge":
        return rule("integration: merge", f"work branches are not pushed, only develop, main and the tags of the "
                    f"versions (`{short}`)", "Merge the branch locally into develop and push develop")
    return None


def proc_arguments(pid):
    """The command line of a process read from /proc, or None where /proc cannot tell."""
    try:
        with open(f"/proc/{pid}/cmdline", "rb") as f:
            return [word.decode(errors="replace") for word in f.read().split(b"\0") if word]
    except OSError:
        return None


def parent_and_names(pid):
    """(parent pid, names of the process) read from /proc, or None when /proc cannot tell."""
    try:
        with open(f"/proc/{pid}/stat", encoding="utf-8") as f:
            stat = f.read()
    except OSError:
        return None
    argv = proc_arguments(pid)
    if argv is None:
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


def new_messages(new):
    """The messages of the commits of `new` that no branch, tag or remote branch has yet: the ones this update
    brings."""
    out = subprocess.run(["git", "log", "--format=%B%x00", new, "--not", "--branches", "--tags", "--remotes"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        return []
    return [message.strip("\n") for message in out.stdout.split("\0")[:-1]]


@functools.lru_cache(maxsize=None)
def remote_tips(name):
    out = git("for-each-ref", "--format=%(objectname)", f"refs/remotes/*/{name}")
    return set(out.split()) if out else set()


@functools.lru_cache(maxsize=None)
def tip_of(name):
    return git("rev-parse", "-q", "--verify", f"refs/heads/{name}^{{commit}}")


def parents_of(commit):
    out = git("rev-list", "--parents", "-n", "1", commit)
    return out.split()[1:] if out else []


def protected_problem(old, new, name):
    """The reason an update of main or develop breaks the rules, or None. They move only by a merge onto their
    previous tip; they are created only as setup creates them."""
    if old == ZERO:
        others = git("for-each-ref", "--format=%(refname)", "refs/heads/")
        if name == "main" and not others:
            return None
        if name == "develop" and new == tip_of("main"):
            return None
        return rule("branches", f"`{name}` is created only from `main`, as setup creates it",
                           "Let setup prepare the repository, or create it with `git branch develop main`")
    parents = parents_of(new)
    if len(parents) >= 2 and parents[0] == old:
        if not MERGE.fullmatch(git("log", "-1", "--format=%B", new) or ""):
            return rule("branches", f"the merge into `{name}` has its own message",
                        "Merge with Git's default message: `git merge --no-ff --no-edit <branch>`")
        if name == "develop" or parents[1] in {tip_of("develop"), *remote_tips("develop")}:
            return None
        return rule("branches", "`main` takes only merges of develop",
                           "Merge the work item into develop first, and merge develop into main when the version is released")
    return rule("branches", f"`{name}` moves only by a `git merge --no-ff` onto its tip, and nothing is committed, reset, "
                       "fast-forwarded, squashed or cherry-picked onto main or develop",
                       "Create a branch for the work item (`story/`, `task/`, `bug/` or `spike/`, then its key and a short "
                       "name), commit there, and merge it with `git merge --no-ff`")


def is_ancestor(commit, of):
    """Whether `commit` is in the history of `of`; False too when either is not in the repository."""
    return git("merge-base", "--is-ancestor", commit, of) is not None


def deletion_problem(old, name):
    """The reason the deletion of a branch breaks the rules, or None: only a branch already in develop, or a
    Spike's, which is never merged, is deleted."""
    if name in PROTECTED:
        return rule("branches", f"`{name}` is never deleted", "Leave main and develop in place")
    if name.startswith("spike/"):
        return None
    develop = tip_of("develop")
    if old == ZERO or (develop and is_ancestor(old, develop)):
        return None
    return rule("branches", f"`{name}` has commits that are not in develop, and deleting it would lose them",
                       "Merge it into develop first, through review and close, and then delete it with `git branch -d`")


def creation_problem(new, name):
    """The reason a new work branch breaks the rules, or None: its name is `<type>/<KEY>-<slug>` and it starts at
    the tip of develop."""
    if not NAME.fullmatch(name):
        return rule("branches", f"`{name}` is not `<type>/<KEY>-<slug>`",
                           "Name it story/, task/, bug/ or spike/, then the Jira key and the Summary as a slug of "
                           "lowercase letters, digits and single hyphens, for example `story/ABC-12-export-invoices-as-csv`")
    if new != tip_of("develop"):
        return rule("branches", f"`{name}` does not start at the tip of develop",
                           f"Create it from develop: `git switch -c {name} develop`")
    return None


def count(*revisions):
    out = git("rev-list", "--count", *revisions)
    return int(out) if out else 0


def rewrite_problem(old, new, name):
    """The reason a rewrite of a work branch (a rebase, an amend) breaks the rules, or None: it keeps the branch on
    its base in develop, and it rewrites no commit that a remote branch already has."""
    # The base is checked against develop and its remote copies: a `pull --rebase` replays the branch onto what
    # the remote develop has, even when the local develop has not moved yet.
    bases = {tip_of("develop"), *remote_tips("develop")} - {None}
    if any(git("merge-base", old, tip) != git("merge-base", new, tip) for tip in bases):
        return rule("history", f"this moves `{name}` off its base in develop",
                            "Keep the base: `GIT_SEQUENCE_EDITOR=: git rebase -i --keep-base --autosquash develop`, "
                            "and bring in new work from develop with `git merge develop`")
    if count(old, f"^{new}") != count(old, f"^{new}", "--not", "--remotes"):
        return rule("history", f"this rewrites commits of `{name}` that were already pushed",
                            "Leave them as they are and add a new commit with the correction")
    return None


def update_problem(old, new, ref, project, mode=None):
    name = ref[len("refs/heads/"):]
    if old == ZERO:
        old = tip_of(name) or ZERO  # git leaves the old value out when it does not verify it, as `branch -D` does
    if new == ZERO:
        return deletion_problem(old, name)
    if new in remote_tips(name):
        problem = None  # the branch takes its own remote copy: a pull, or a branch taken back from the remote
    elif name in PROTECTED and mode == "pull request" and old != ZERO:
        problem = rule("integration: pull request", f"in pull request mode `{name}` moves only to the tip of its "
                       "remote copy", "Let the maintainer merge the pull "
                       f"request on GitHub, then bring it in with `git pull --ff-only origin {name}`")
    elif name in PROTECTED:
        problem = protected_problem(old, new, name)
    elif old == ZERO:
        problem = creation_problem(new, name)
    elif not is_ancestor(old, new):
        problem = rewrite_problem(old, new, name)
    else:
        problem = None
    if problem:
        return problem
    for message in new_messages(new):
        problem = message_problem(message, project)
        if problem:
            return problem
    return None


FETCHERS = ("fetch", "pull", "clone", "remote")


def git_arguments():
    """The arguments of the git process that runs this hook, read from /proc or with `ps`; [] when they cannot be read."""
    pid = os.getppid()
    argv = proc_arguments(pid)
    if argv is not None:
        return argv
    try:
        result = subprocess.run(["ps", "-o", "args=", "-p", str(pid)], capture_output=True, text=True)
    except OSError:
        return []
    return result.stdout.split() if result.returncode == 0 else []


def brought_from_a_remote():
    """Whether the git that runs this hook brings refs from a remote (a fetch, a pull, a clone, `remote update`): the
    tags it writes are the remote's, not created here. A word of git's own arguments, not of the shell command."""
    return any(word in FETCHERS for word in git_arguments())


def tag_problem(old, new, ref):
    """The reason a tag breaks the rules, or None: the agent creates only the tags of a version, and never moves or
    deletes one."""
    name = ref[len("refs/tags/"):]
    if VERSION_TAG.fullmatch(name):
        current = git("rev-parse", "-q", "--verify", ref)
        if new == ZERO or (current and current != new):
            return rule("history", f"this {'deletes' if new == ZERO else 'moves'} `{name}`, the tag of a version",
                        "Leave it where it is: the tag of a released version never moves")
        return None
    if old != ZERO or new == ZERO:
        return None
    return rule("history", f"`{name}` is not the tag of a version",
                "Tag only a version: `vX.Y.Z`, or `<plugin>--vX.Y.Z` with `claude plugin tag` in a repository of plugins")


def reference_transaction(phase, lines, project, mode=None):
    if phase != "prepared":
        return []
    refs = [line.split() for line in lines if len(line.split()) == 3]
    fetch = any(ref.startswith("refs/tags/") for _, _, ref in refs) and brought_from_a_remote()
    problems = []
    for parts in refs:
        if parts[2].startswith("refs/tags/") and not fetch:
            problem = tag_problem(*parts)
            if problem:
                problems.append(problem)
            continue
        if not parts[2].startswith("refs/heads/"):
            continue
        problem = update_problem(*parts, project, mode)
        if problem:
            problems.append(problem)
    return problems


def push_problem(local_ref, local_sha, remote_ref, remote_sha, mode=None):
    """The reason a pushed ref breaks the rules, or None: a push never rewrites a remote ref, never deletes main,
    develop or the tag of a version, sends to the remote main or develop only the local branch of that name,
    which the reference-transaction hook keeps moving by merge, and pushes a work branch only in pull request
    mode (`mode` is the Integration value, None when the line is missing)."""
    short = remote_ref.split("/", 2)[-1]
    branch = remote_ref.startswith("refs/heads/")
    protected = branch and short in PROTECTED
    if local_sha == ZERO:
        if protected or (remote_ref.startswith("refs/tags/") and VERSION_TAG.fullmatch(short)):
            return rule("history", f"this push deletes `{short}` from the remote",
                                "Leave it there: main, develop and the tags of the versions are never deleted")
        return None
    if branch and not protected:
        problem = integration_problem(mode, short)
        if problem:
            return problem
    if protected and local_ref != remote_ref:
        return rule("history", f"this push sends `{local_ref}` to `{short}` on the remote, which takes only the local `{short}`",
                            f"Merge the work into the local `{short}` with `git merge --no-ff` and push `{short}`")
    if remote_sha == ZERO:  # a ref new on the remote, as setup creates main and develop
        return None
    if not is_ancestor(remote_sha, local_sha):
        return rule("history", f"this push rewrites `{short}` on the remote",
                            "Push only commits added on top of what the remote has; never force a push")
    if protected and mode == "pull request":
        return rule("integration: pull request", f"in pull request mode `{short}` is not pushed",
                    "Push the work branch and open its pull request; the maintainer merges it on GitHub")
    return None


def pushes_into_itself(url):
    """Whether the push goes into this same repository (`git push .`), which reaches no remote: its refs are checked
    by the reference-transaction hook."""
    if url == ".":
        return True
    if not os.path.isdir(url):
        return False
    here = {git("rev-parse", "--path-format=absolute", "--git-common-dir"), git("rev-parse", "--show-toplevel")}
    return os.path.realpath(url) in {os.path.realpath(p) for p in here if p}


def pre_push(lines, mode=None):
    problems = []
    for line in lines:
        parts = line.split()
        if len(parts) == 4:
            problem = push_problem(*parts, mode)
            if problem:
                problems.append(problem)
    return problems


def main():
    name = os.path.basename(sys.argv[0])
    phase = sys.argv[1] if len(sys.argv) > 1 else ""
    lines = sys.stdin.read().splitlines()
    if name == "reference-transaction":
        if phase != "prepared" or not any(" refs/heads/" in line or " refs/tags/" in line for line in lines):
            return 0
    elif name != "pre-push" or not lines:
        return 0
    section = gemba_section()
    if section is None:
        return 0
    agent = runs_under_claude()
    if agent is False:
        return 0
    project = project_of(section)
    mode = field_of(section, "Integration")
    mode = mode and mode.lower()
    if name == "reference-transaction":
        problems = reference_transaction(phase, lines, project, mode)
    else:
        url = sys.argv[2] if len(sys.argv) > 2 else ""
        problems = [] if pushes_into_itself(url) else pre_push(lines, mode)
    if agent is None:
        print(UNKNOWN_PROCESS, file=sys.stderr)
    for problem in dict.fromkeys(problems):
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
