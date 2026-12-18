#!/usr/bin/env python3
"""Print the moves an Epic makes after one of its children moved, from the states of its children.

Usage: python3 epic_move.py --epic <State of the Epic>

Reads on stdin the children as Search issues (`parent = <KEY>`) returned them, one or more pages one after another,
as they came. Prints a JSON list of the transitions to make on the Epic, in order (`["to Implement"]`), or `[]` when
it stays where it is. An Epic whose children are all Cancelled does not move: cancelling it is the maintainer's
decision.
"""
import argparse
import json
import sys


def read_pages(text):
    decoder = json.JSONDecoder()
    position, pages = 0, []
    while True:
        while position < len(text) and text[position].isspace():
            position += 1
        if position >= len(text):
            return pages
        page, position = decoder.raw_decode(text, position)
        pages.append(page)


def child_states(pages):
    states = []
    for page in pages:
        data = page.get("data", page) if isinstance(page, dict) else {}
        for issue in data.get("issues", []):
            states.append(((issue.get("fields") or {}).get("status") or {}).get("name", ""))
    return states


def moves(epic, states):
    building = {"Backlog", "Implement"}
    if epic in ("Implement", "Review") and "Done" in states and set(states) <= {"Done", "Cancelled"}:
        return (["to Review"] if epic == "Implement" else []) + ["to Done"]
    if epic == "Backlog" and any(state != "Backlog" for state in states):
        return ["to Implement"]
    if epic == "Implement" and "Review" in states and not building & set(states):
        return ["to Review"]
    if epic == "Review" and building & set(states):
        return ["to Implement"]
    return []


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--epic", required=True)
    args = parser.parse_args(argv)
    print(json.dumps(moves(args.epic, child_states(read_pages(sys.stdin.read())))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
