"""Print the due date of each Epic and the delivery date of a version, counted from its estimates.

Usage: python3 version_dates.py <plan.json>

The plan is a JSON object with `start` (YYYY-MM-DD), `hoursPerDay`, `delivery` (optional), `epics`
in board order, each with its `name`, the `estimates` in hours of its Stories and an optional `due`
the maintainer gave, and `others`, the estimates of the issues with no Epic, the release Task too.
Days run in a row from the start date, which is day 1. An Epic is due the day the hours since the
start reach the estimates of the Epics so far, rounded up to a whole day, at least one day after the
previous Epic and no later than the delivery minus one day per Epic after it. A due date the
maintainer gave is kept as it is. An Epic fits when its hours are not more than the hours available
from the day after the previous Epic's due date (from the start, for the first) through its own;
`notFitting` names each one that does not, with its hours and the hours available.
With fewer days than Epics it prints nothing and fails.
It prints a JSON object and writes no file.
"""
import datetime
import json
import math
import sys


def day(text):
    return datetime.date.fromisoformat(text)


def reached(start, hours, per_day):
    """The day on which `hours` of work since `start` are reached, the start being day 1."""
    return start + datetime.timedelta(days=max(math.ceil(hours / per_day), 1) - 1)


def epic_dates(plan):
    start, per_day = day(plan["start"]), plan["hoursPerDay"]
    delivery = day(plan["delivery"]) if plan.get("delivery") else None
    epics = plan["epics"]
    if delivery and (delivery - start).days + 1 < len(epics):
        raise ValueError(f"{len(epics)} Epics do not get different due dates in {(delivery - start).days + 1} days "
                         f"from {start} to {delivery}")
    rows, so_far, previous = [], 0, None
    for index, epic in enumerate(epics):
        hours = sum(epic["estimates"])
        so_far += hours
        if epic.get("due"):
            due = day(epic["due"])
        else:
            due = reached(start, so_far, per_day)
            if previous and due <= previous:
                due = previous + datetime.timedelta(days=1)
            if delivery:
                due = min(due, delivery - datetime.timedelta(days=len(epics) - index - 1))
        first = previous + datetime.timedelta(days=1) if previous else start
        available = max((due - first).days + 1, 0) * per_day
        rows.append({"name": epic["name"], "hours": hours, "due": due.isoformat(), "available": available,
                     "fits": hours <= available})
        previous = due
    return rows


def delivery_dates(plan):
    start, per_day = day(plan["start"]), plan["hoursPerDay"]
    hours = sum(sum(epic["estimates"]) for epic in plan["epics"]) + sum(plan.get("others", []))
    return {"hours": hours, "estimated": reached(start, hours, per_day).isoformat(), "given": plan.get("delivery")}


def dates(plan):
    epics = epic_dates(plan)
    not_fitting = [{"name": e["name"], "hours": e["hours"], "available": e["available"]} for e in epics if not e["fits"]]
    return {"epics": epics, "notFitting": not_fitting, "delivery": delivery_dates(plan)}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        plan = json.load(f)
    try:
        result = dates(plan)
    except ValueError as error:
        sys.exit(str(error))
    print(json.dumps(result))
