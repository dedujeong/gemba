"""Print the time an issue spent in a state, from its Jira changelog.

Usage: python3 state_time.py [<changelog.json>] <State> [--now <ISO datetime>] [--estimate <seconds>]

The file is what listJiraIssueChangelogs returned (its `data`, or just its `values`). With no file,
the script reads stdin: one or more responses of that read pasted one after another, as they came,
one per page, and it joins their entries. The time
is the last span the issue spent in the state: from the status change that last moved it in to
the one that moved it out, or until --now (the current time when it is not given) when the issue
has not left the state yet. `confirm` is true when the span lasts three times the issue's original estimate
(--estimate, in seconds) or more, so the time is confirmed with the maintainer before it is logged; it is false
without an estimate. Earlier spans are not counted: the method logs each span when the
issue leaves the state, so they are logged already. A state the issue never entered prints an
error and exits 1.
It prints a JSON object with `seconds`, `timeSpent` in the form Jira takes for a worklog
(`1h 5m`), `started`, when that last span began, and `confirm`.
"""
import json
import sys
from datetime import datetime, timezone


def entries_of(data):
    if isinstance(data, dict):
        data = data.get("data", data).get("values", [])
    return data


def read_entries(path):
    with open(path, encoding="utf-8") as f:
        return entries_of(json.load(f))


def read_pages(text):
    """The entries of every response pasted in the text, one after another."""
    decoder, entries, position = json.JSONDecoder(), [], 0
    while True:
        while position < len(text) and text[position].isspace():
            position += 1
        if position == len(text):
            return entries
        page, position = decoder.raw_decode(text, position)
        entries.extend(entries_of(page))


def status_changes(entries):
    """Every status change as (created, from, to), oldest first."""
    changes = []
    for entry in entries:
        for item in entry.get("items", []):
            if item.get("field") == "status":
                changes.append((entry["created"], item.get("fromString"), item.get("toString")))
    return sorted(changes, key=lambda change: datetime.fromisoformat(change[0]))


def time_in_state(entries, state, now):
    """The last span in the state, the one not logged yet: still open, or the one that just closed."""
    started = left = None
    for created, source, target in status_changes(entries):
        if target == state:
            started, left = created, None
        elif source == state and started is not None:
            left = created
    if started is None:
        raise ValueError(f"the issue never entered {state}")
    end = datetime.fromisoformat(left) if left else now
    seconds = int((end - datetime.fromisoformat(started)).total_seconds())
    return {"seconds": seconds, "timeSpent": time_spent(seconds), "started": started}


def confirm(seconds, estimate):
    """True when the span lasts three times the original estimate or more; an issue without one never asks."""
    return bool(estimate) and seconds >= 3 * estimate


def time_spent(seconds):
    minutes = max(1, round(seconds / 60))
    hours, minutes = divmod(minutes, 60)
    return " ".join(part for part in (f"{hours}h" if hours else "", f"{minutes}m" if minutes else "") if part)


if __name__ == "__main__":
    arguments = sys.argv[1:]
    now = datetime.now(timezone.utc)
    estimate = 0
    if "--estimate" in arguments:
        position = arguments.index("--estimate")
        estimate = int(arguments[position + 1])
        del arguments[position:position + 2]
    if "--now" in arguments:
        position = arguments.index("--now")
        now = datetime.fromisoformat(arguments[position + 1])
        del arguments[position:position + 2]
    try:
        entries = read_entries(arguments[0]) if len(arguments) > 1 else read_pages(sys.stdin.read())
        result = time_in_state(entries, arguments[-1], now)
        result["confirm"] = confirm(result["seconds"], estimate)
        print(json.dumps(result))
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
