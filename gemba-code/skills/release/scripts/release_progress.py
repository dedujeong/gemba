"""Print which git steps of a release are already done, so a release that stopped goes on from the first pending one.

Usage: python3 release_progress.py <repository> --branch <release Task branch> --version X.Y.Z --tag <tag>
       [--bump-message "<message>"] [--no-bump] [--no-branch] [--remote origin]

Fetch from the remote first, so its refs are current. It prints a JSON object with `steps`, in order, each with its
`name` and `state` (`done` or `pending`), and `next`, the name of the first pending step, or null when every git step
is done:
- `branch`: the release Task branch exists, or it was already merged into `develop`.
- `bump`: a commit with the bump message of the plan (`--bump-message`, with the version and the plugin filled in;
  `chore: bump the version to vX.Y.Z` when it is not given) is on the branch, `develop` or `main`. Left out with
  `--no-bump`.
- `develop`: `develop` has the merge of the branch (`Merge branch '<branch>'` or a pull request from `<branch>`).
- `main`: that merge, or the tip of `develop` with `--no-branch`, is in `main`.
- `main_pushed`: `main` is the same commit as `<remote>/main`.
- `tag`: the tag is on the remote.
`--no-branch` leaves out `branch`, `bump` and `develop`, for a project with no version file whose release plan is
already saved. A later step done counts the earlier ones as done. The steps of GitHub and Jira are not read here.
"""
import argparse
import json
import subprocess


def git(repo, *args):
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def merge_of(repo, branch):
    """The commit of `develop` that merged the branch, or None."""
    for line in (git(repo, "log", "develop", "--merges", "--format=%H %s") or "").splitlines():
        sha, _, subject = line.partition(" ")
        if f"'{branch}'" in subject or subject.endswith(f"/{branch}"):
            return sha
    return None


def is_ancestor(repo, commit, ref):
    return commit is not None and git(repo, "merge-base", "--is-ancestor", commit, ref) is not None


def progress(repo, branch, version, tag, bump=True, has_branch=True, remote="origin", bump_message=None):
    merge = merge_of(repo, branch) if has_branch else None
    facts = []
    if has_branch:
        exists = git(repo, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}") is not None
        facts.append(("branch", exists or merge is not None))
        if bump:
            refs = [r for r in (branch, "develop", "main") if git(repo, "rev-parse", "--verify", "--quiet", r)]
            subjects = (git(repo, "log", *refs, "--format=%s") or "").splitlines() if refs else []
            facts.append(("bump", (bump_message or f"chore: bump the version to v{version}") in subjects))
        facts.append(("develop", merge is not None))
    on_main = is_ancestor(repo, merge if has_branch else git(repo, "rev-parse", "develop"), "main")
    facts.append(("main", on_main))
    pushed = git(repo, "rev-parse", "main") == git(repo, "rev-parse", f"refs/remotes/{remote}/main")
    facts.append(("main_pushed", on_main and pushed))
    facts.append(("tag", bool(git(repo, "ls-remote", "--tags", remote, f"refs/tags/{tag}"))))

    done = False
    states = []
    for name, fact in reversed(facts):
        done = done or fact
        states.append({"name": name, "state": "done" if done else "pending"})
    states.reverse()
    pending = [step["name"] for step in states if step["state"] == "pending"]
    return {"steps": states, "next": pending[0] if pending else None}


def main():
    parser = argparse.ArgumentParser(description="Report which git steps of a release are done.")
    parser.add_argument("repository")
    parser.add_argument("--branch", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--bump-message")
    parser.add_argument("--no-bump", action="store_true")
    parser.add_argument("--no-branch", action="store_true")
    parser.add_argument("--remote", default="origin")
    args = parser.parse_args()
    result = progress(args.repository, args.branch, args.version.lstrip("v"), args.tag,
                      bump=not args.no_bump, has_branch=not args.no_branch, remote=args.remote,
                      bump_message=args.bump_message)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
