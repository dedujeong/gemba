"""Print the due date of each Epic and the delivery date of a version, counted from its estimates.

Usage: python3 version_dates.py <plan.json> [--totals <totals.json>]

The plan is a JSON object with `start` (YYYY-MM-DD), `hoursPerDay`, `delivery` (optional), `epics`
in board order, each with its `name`, the `estimates` in hours of its Stories and an optional `due`
the maintainer gave, and `others`, the estimates of the issues with no Epic, the release Task too.
Days run in a row from the start date, which is day 1. An Epic is due the day the hours since the
start reach the estimates of the Epics so far, rounded up to a whole day, at least one day after the
previous Epic and no later than the delivery minus one day per Epic after it. A due date the
maintainer gave is kept as it is; an Epic after it never takes its day or an earlier one, even past
the delivery, and `dateProblems` names each Epic due after the delivery or not after the previous one. An Epic fits when its hours are not more than the hours available
from the day after the previous Epic's due date (from the start, for the first) through its own;
`notFitting` names each one that does not, with its hours and the hours available.
With fewer days than Epics it gives no Epic dates and says why in `epicsError`, and still prints
the delivery.
`--totals` is the output of time_totals.py for the last released version: its `total.ratio` turns
the hours of the version into `calibratedHours` and the `calibrated` delivery date, and `afterGiven`
says whether that date falls after the `delivery` the maintainer gave. The Epics' dates stay counted
with the estimates. With no `--totals`, or a null `total.ratio`, `notCalibrated` says why
(`no released version` or `no recorded time`) and `calibrated` stays null.
It prints a JSON object and writes no file.
"""
import argparse
import datetime
import json
import math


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
                latest = delivery - datetime.timedelta(days=len(epics) - index - 1)
                if not previous or latest > previous:
                    due = min(due, latest)
        first = previous + datetime.timedelta(days=1) if previous else start
        available = max((due - first).days + 1, 0) * per_day
        rows.append({"name": epic["name"], "hours": hours, "due": due.isoformat(), "available": available,
                     "fits": hours <= available})
        previous = due
    return rows


def delivery_dates(plan, totals=None):
    start, per_day = day(plan["start"]), plan["hoursPerDay"]
    hours = sum(sum(epic["estimates"]) for epic in plan["epics"]) + sum(plan.get("others", []))
    result = {"hours": hours, "estimated": reached(start, hours, per_day).isoformat(), "given": plan.get("delivery"),
              "ratio": None, "calibratedHours": None, "calibrated": None, "afterGiven": None,
              "notCalibrated": None}
    ratio = (totals or {}).get("total", {}).get("ratio")
    if totals is None:
        result["notCalibrated"] = "no released version"
    elif ratio is None:
        result["notCalibrated"] = "no recorded time"
    else:
        calibrated_hours = round(hours * ratio, 2)
        calibrated = reached(start, calibrated_hours, per_day)
        result.update(ratio=ratio, calibratedHours=calibrated_hours, calibrated=calibrated.isoformat(),
                      afterGiven=bool(plan.get("delivery")) and calibrated > day(plan["delivery"]))
    return result


def dates(plan, totals=None):
    try:
        epics, error = epic_dates(plan), None
    except ValueError as message:
        epics, error = [], str(message)
    not_fitting = [{"name": e["name"], "hours": e["hours"], "available": e["available"]} for e in epics if not e["fits"]]
    problems = []
    for index, epic in enumerate(epics):
        if index and epic["due"] <= epics[index - 1]["due"]:
            problems.append({"name": epic["name"], "due": epic["due"], "problem": "not after the previous Epic"})
        elif plan.get("delivery") and epic["due"] > plan["delivery"]:
            problems.append({"name": epic["name"], "due": epic["due"], "problem": "after the delivery"})
    return {"epics": epics, "epicsError": error, "notFitting": not_fitting, "dateProblems": problems,
            "delivery": delivery_dates(plan, totals)}


def read(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("plan")
    parser.add_argument("--totals")
    args = parser.parse_args()
    print(json.dumps(dates(read(args.plan), read(args.totals) if args.totals else None)))
