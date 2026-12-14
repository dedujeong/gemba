"""Add the confirmed notes of a version to the top of the project's changelog.

Usage: python3 add_to_changelog.py <CHANGELOG.md> --version X.Y.Z --date YYYY-MM-DD --notes <file>

The notes are the ones of the release, written from its template. They go under `## [X.Y.Z] - <date>`, above the
first version already there and below the header of the file; every heading goes one level down, so `## ` becomes `### `, and
their `**Full Changelog**` line stays out, since it only makes sense on GitHub. When the file does not exist, it is
created from `assets/changelog.md`. When the version is already there, the file is left as it is, so a release that
is resumed does not add it twice.
"""
import argparse
import os
import re

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "changelog.md")


def entry(version, date, notes):
    lines = [line for line in notes.strip().splitlines() if not line.startswith("**Full Changelog**")]
    body = "\n".join(("#" + line) if re.match(r"#+ ", line) else line for line in lines).strip()
    return f"## [{version}] - {date}\n\n{body}\n"


def add(text, version, date, notes):
    if re.search(rf"(?m)^## \[{re.escape(version)}\]", text):
        return text
    new = entry(version, date, notes)
    first = re.search(r"(?m)^## \[", text)
    if first:
        return text[:first.start()] + new + "\n" + text[first.start():]
    return text.rstrip("\n") + "\n\n" + new


def main():
    parser = argparse.ArgumentParser(description="Add the notes of a version to the changelog.")
    parser.add_argument("changelog")
    parser.add_argument("--version", required=True)
    parser.add_argument("--date", required=True)
    parser.add_argument("--notes", required=True)
    args = parser.parse_args()
    path = args.changelog if os.path.exists(args.changelog) else TEMPLATE
    with open(path, encoding="utf-8") as f:
        text = f.read()
    with open(args.notes, encoding="utf-8") as f:
        notes = f.read()
    with open(args.changelog, "w", encoding="utf-8") as f:
        f.write(add(text, args.version.lstrip("v"), args.date, notes))


if __name__ == "__main__":
    main()
