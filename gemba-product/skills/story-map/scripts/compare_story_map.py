"""Compare a story map board with the issues of a version in Jira and say what the board is missing.

Usage: python3 compare_story_map.py board.svg --keys
       python3 compare_story_map.py board.svg issues.json --version NAME [--row ROW]

Accepts the SVG exactly as getConfluenceContent returns it, like read_story_map.py, and finds the rows and the
cards the same way.

--keys prints, as a JSON list, the key of every issue card on the board, so the skill can read their state in Jira
in one search.

issues.json is that search as Jira returns it, {"issues": [{"key", "fields": {"status", "issuetype", "fixVersions"}}]}:
the issues of the version and every issue that has a card on the board. NAME is the fix version being checked.

The row of a version is the row, never Later, that holds most of the cards of its issues: the board does not name
its versions, and a card is always gray, so its color says nothing. When no card of the version is on the board,
the row is unknown and the script says so with "row": null; --row ROW gives it, as the maintainer names it.

It prints JSON {"version", "row", "differences"}, each difference with its "kind", "key", "from" and "to":
- "missing-card": a Story of the version, not Cancelled, with no card. An Epic has no card of its own, and a Task
  or a Bug does not come from the map, so they never count. "from" is null; "to" is the row of the version.
- "done-in-later": the card of a Done issue that is still in Later. "to" is the row of its own fix version, or null
  when that version has no row on the board.
- "outside-row": a card of an issue of the version, not Cancelled, in a row that is not the version's.
The differences are sorted by kind and key, so the same reading always gives the same result.

The board in Confluence is the only source; nothing is copied anywhere.
"""
import argparse
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I does not add it

from read_story_map import BACKBONE, read_bands

LATER = "Later"
KINDS = ("missing-card", "done-in-later", "outside-row")


def card_rows(svg):
    """{key: (row, card)} for each issue card of the board, read the way read_story_map.py reads it."""
    labels, bands = read_bands(svg)
    return {s["key"]: (l["name"], s) for l in labels if l["name"] not in BACKBONE for s in bands[l["name"]] if s["key"]}


def keys(svg):
    return sorted(card_rows(svg), key=lambda k: (k.split("-")[0], int(k.split("-")[1])))


def fields(issue):
    f = issue["fields"]
    return {"status": (f.get("status") or {}).get("name", ""), "type": (f.get("issuetype") or {}).get("name", ""),
            "versions": [v["name"] for v in f.get("fixVersions") or []]}


def row_of(version, cards, issues):
    """The row, never Later, with most cards of the version; on a tie, the one that comes first on the board."""
    counts = Counter(row for key, (row, _) in cards.items()
                     if row != LATER and key in issues and version in issues[key]["versions"])
    if not counts:
        return None
    top = max(counts.values())
    return next(row for row in dict.fromkeys(row for row, _ in sorted(cards.values(), key=lambda c: c[1]["y"]))
                if counts.get(row) == top)


def compare(svg, found, version, row=None):
    cards = card_rows(svg)
    issues = {i["key"]: fields(i) for i in found["issues"]}
    if row is not None:
        names = [l["name"] for l in read_bands(svg)[0] if l["name"] not in BACKBONE]
        if row not in names:
            raise ValueError(f'No release labeled "{row}" on the board; the labels are: {", ".join(names)}')
    row = row or row_of(version, cards, issues)
    differences = []
    for key, issue in issues.items():
        if version not in issue["versions"] or issue["status"].lower() == "cancelled":
            continue
        if key not in cards and issue["type"] == "Story":
            differences.append({"kind": "missing-card", "key": key, "from": None, "to": row})
    for key, (where, _) in cards.items():
        issue = issues.get(key)
        if issue is None or issue["status"].lower() == "cancelled":
            continue
        if where == LATER and issue["status"].lower() == "done":
            own = issue["versions"][0] if issue["versions"] else None
            to = row if own == version else (row_of(own, cards, issues) if own else None)
            differences.append({"kind": "done-in-later", "key": key, "from": where, "to": to})
        elif version in issue["versions"] and row and where != row:
            differences.append({"kind": "outside-row", "key": key, "from": where, "to": row})
    differences.sort(key=lambda d: (KINDS.index(d["kind"]), d["key"].split("-")[0], int(d["key"].split("-")[1])))
    return {"version": version, "row": row, "differences": differences}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare a story map board with the issues of a version.")
    parser.add_argument("board", help="the board SVG as getConfluenceContent returns it")
    parser.add_argument("issues", nargs="?", help="the Jira search of the version and of the cards of the board, as JSON")
    parser.add_argument("--keys", action="store_true", help="print the key of every issue card of the board")
    parser.add_argument("--version", help="the fix version to check, for example Reminders v0.2.0")
    parser.add_argument("--row", help="the row of the version, when the board has no card of it yet")
    args = parser.parse_args()
    try:
        svg = open(args.board, encoding="utf-8").read()
        if args.keys:
            print(json.dumps(keys(svg)))
        else:
            if not args.issues or not args.version:
                parser.error("give the issues JSON and --version, or --keys")
            found = json.load(open(args.issues, encoding="utf-8"))
            print(json.dumps(compare(svg, found, args.version, args.row), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))
