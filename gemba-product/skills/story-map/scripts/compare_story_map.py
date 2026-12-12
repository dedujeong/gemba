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

--patch prints, instead, the patch that fixes the differences whose "to" is the row of the version: each card moves
into that row in its own column, and each Story with no card gets one in the column of the task the maintainer
names with --task KEY=TASK, one per Story. A Story with no --task, or a task that is not on the board, stops
everything and prints nothing. A difference for another row is left out and named on stderr. --site is the URL
of the Jira site, the one a new card links to. The patch is built against the line numbers of the SVG it was
given, so it is applied right after reading; read the board again afterwards and compare once more to verify it.

The board in Confluence is the only source; nothing is copied anywhere.
"""
import argparse
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I does not add it

from add_story_map import end_line
from card_story_map import card_svg
from move_story_map import row_top, shift_patch, stack_y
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


def fix_patch(svg, found, version, tasks, site, row=None):
    """The patch for the differences that go into the row of the version, and the ones it leaves out."""
    result = compare(svg, found, version, row)
    row = result["row"]
    if row is None:
        raise ValueError(f"No card of {version} is on the board: give its row with --row")
    fixing = [d for d in result["differences"] if d["to"] == row]
    left = [d for d in result["differences"] if d["to"] != row]
    labels, bands = read_bands(svg)
    columns = {s["text"]: s["x"] for s in bands.get("Tasks", [])}
    missing = [d["key"] for d in fixing if d["kind"] == "missing-card" and d["key"] not in tasks]
    if missing:
        raise ValueError("Name the task of each Story without a card with --task KEY=TASK: " + ", ".join(missing))
    unknown = [tasks[d["key"]] for d in fixing if d["kind"] == "missing-card" and tasks[d["key"]] not in columns]
    if unknown:
        raise ValueError(f'No task "{unknown[0]}" on the board; the tasks are: {", ".join(columns)}')

    cards = card_rows(svg)
    moving = [cards[d["key"]][1]["id"] for d in fixing if d["kind"] != "missing-card"]
    label = next(l for l in labels if l["name"] == row)
    top = row_top(bands, label, moving)
    placed = [s for s in bands[row] if s["id"] not in moving]
    moves, new = [], []
    for d in fixing:
        if d["kind"] == "missing-card":
            x = columns[tasks[d["key"]]]
        else:
            card = cards[d["key"]][1]
            x = card["x"]
        y = stack_y(placed, x, top)
        placed.append({"id": d["key"], "x": x, "y": y})
        if d["kind"] == "missing-card":
            new.append(card_svg(d["key"], x, y, site))
        else:
            moves.append(f'<update_elements_svg ids="{card["id"]}">\n<attr x="{x}" y="{y}"/>\n</update_elements_svg>')
    label_ops, sticky_ops = shift_patch(svg, labels, bands, label, max(s["y"] for s in placed), moving)
    inserts = [f'<insert_svg line="{end_line(svg)}">\n' + "\n".join(new) + "\n</insert_svg>"] if new else []
    return "\n".join(label_ops + inserts + moves + sticky_ops), left


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare a story map board with the issues of a version.")
    parser.add_argument("board", help="the board SVG as getConfluenceContent returns it")
    parser.add_argument("issues", nargs="?", help="the Jira search of the version and of the cards of the board, as JSON")
    parser.add_argument("--keys", action="store_true", help="print the key of every issue card of the board")
    parser.add_argument("--version", help="the fix version to check, for example Reminders v0.2.0")
    parser.add_argument("--row", help="the row of the version, when the board has no card of it yet")
    parser.add_argument("--patch", action="store_true", help="print the patch that fixes the differences of the row of the version")
    parser.add_argument("--task", action="append", default=[], metavar="KEY=TASK", help="the task whose column a Story without a card takes")
    parser.add_argument("--site", help="the URL of the Jira site, for the link of a new card")
    args = parser.parse_args()
    try:
        svg = open(args.board, encoding="utf-8").read()
        if args.keys:
            print(json.dumps(keys(svg)))
        else:
            if not args.issues or not args.version:
                parser.error("give the issues JSON and --version, or --keys")
            found = json.load(open(args.issues, encoding="utf-8"))
            if args.patch:
                if not args.site:
                    parser.error("--patch needs --site, the URL of the Jira site")
                tasks = dict(t.split("=", 1) for t in args.task)
                text, left = fix_patch(svg, found, args.version, tasks, args.site, args.row)
                if left:
                    print("Left out, for another row: " + ", ".join(f'{d["key"]} ({d["kind"]}, to {d["to"]})' for d in left),
                          file=sys.stderr)
                print(text)
            else:
                print(json.dumps(compare(svg, found, args.version, args.row), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))
