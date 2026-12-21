"""Print the facts of a repository that the release plan must not guess.

Usage: python3 release_facts.py <repository>

It prints a JSON object with:
- `section`: the text of the `## Release` section of the repository's `CLAUDE.md`, up to the
  next `## ` heading, or null when there is no `CLAUDE.md` or it has no such section.
- `missing`: each path the section names in code (a value with a `/` or a file extension, such
  as `package.json` or `.github/workflows/deploy.yml`) that does not exist in the repository. A bare name
  that ends a path the section also names (`deploy.yml` after `.github/workflows/deploy.yml`) is that file and is
  checked by its path.
- `deploy_on_main`: each workflow of `.github/workflows` that runs on a push to `main`, as a
  path from the repository root: a push filtered to `main` (on one line or as a block list) or
  a push with no branch filter. A schedule, a manual run, a push of tags only, a push to other
  branches or one that ignores `main` does not count, nor a `push:` key outside `on:`.
- `plugins`: each `.claude-plugin/plugin.json` of the repository, as a path from its root, leaving out hidden folders
  and `node_modules`.

It only reads files; deciding the plan is left to whoever reads its output.
"""
import json
import os
import re
import sys

PATH = re.compile(r"^[\w.\-/]+$")


def release_section(root):
    path = os.path.join(root, "CLAUDE.md")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        text = f.read()
    match = re.search(r"(?ms)^## Release[ \t]*\n(.*?)(?=^## |\Z)", text)
    return match.group(0).rstrip() + "\n" if match else None


def missing_paths(root, section):
    if section is None:
        return []
    missing = []
    values = re.findall(r"`([^`]+)`", section)
    # A bare name such as `deploy.yml` that ends a path the section also names is that file, which is checked by its path
    ends_a_path = {os.path.basename(value) for value in values if PATH.match(value) and "/" in value}
    for value in values:
        is_path = PATH.match(value) and ("/" in value or re.search(r"\.[a-z][a-z0-9]*$", value))
        if not is_path or ("/" not in value and value in ends_a_path):
            continue
        if not os.path.exists(os.path.join(root, value)) and value not in missing:
            missing.append(value)
    return missing


def push_block(text):
    """The lines under `push:` of the `on:` key, or None when the workflow has no push trigger."""
    if re.search(r"(?m)^on:\s*(push|\[[^\]]*\bpush\b[^\]]*\])\s*$", text):
        return ""
    on = re.search(r"(?m)^on:[ \t]*\n((?:[ \t]+.*\n?|[ \t]*\n)*)", text)
    if not on:
        return None
    match = re.search(r"(?m)^([ \t]+)push:[ \t]*(.*)\n?((?:\1[ \t]+.*\n?|[ \t]*\n)*)", on.group(1))
    if not match:
        return None
    return match.group(2) + "\n" + match.group(3)


def filter_names(key, block):
    """The branch names of `key` in the block, or None when the block has no such key."""
    match = re.search(r"(?m)^[ \t]*" + key + r":[ \t]*(\[[^\]]*\])?((?:\n[ \t]+-[ \t]*.*)*)", block)
    if not match:
        return None
    return re.findall(r"[\w*\-/.]+", (match.group(1) or "") + match.group(2))


def runs_on_main(text):
    block = push_block(text)
    if block is None:
        return False
    branches = filter_names("branches", block)
    if branches is not None:
        return "main" in branches
    ignored = filter_names("branches-ignore", block)
    if ignored is not None:
        return "main" not in ignored
    return not re.search(r"(?m)^[ \t]*tags(-ignore)?:", block)


def deploy_on_main(root):
    folder = os.path.join(root, ".github", "workflows")
    if not os.path.isdir(folder):
        return []
    found = []
    for name in sorted(os.listdir(folder)):
        if not name.endswith((".yml", ".yaml")):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            if runs_on_main(f.read()):
                found.append(f".github/workflows/{name}")
    return found


def plugins(root):
    found = []
    for folder, subfolders, files in os.walk(root):
        subfolders[:] = sorted(d for d in subfolders if d == ".claude-plugin" or not (d.startswith(".") or d == "node_modules"))
        if os.path.basename(folder) == ".claude-plugin" and "plugin.json" in files:
            found.append(os.path.relpath(os.path.join(folder, "plugin.json"), root))
    return sorted(found)


def main(root):
    section = release_section(root)
    print(json.dumps({
        "section": section,
        "missing": missing_paths(root, section),
        "deploy_on_main": deploy_on_main(root),
        "plugins": plugins(root),
    }, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.split("\n\n")[1])
    main(sys.argv[1])
