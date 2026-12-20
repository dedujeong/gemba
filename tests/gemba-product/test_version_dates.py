import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
SCRIPT = os.path.join(ROOT, "skills", "version-start", "scripts", "version_dates.py")


def run(plan, totals=None):
    """Run the script on a plan, and on the output of time_totals.py when given, from an empty folder."""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "plan.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(plan, f)
        args = [sys.executable, SCRIPT, path]
        if totals is not None:
            totals_path = os.path.join(folder, "totals.json")
            with open(totals_path, "w", encoding="utf-8") as f:
                json.dump(totals, f)
            args += ["--totals", totals_path]
        return subprocess.run(args, capture_output=True, text=True, cwd=folder)


def dates(plan, totals=None):
    result = run(plan, totals)
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


TALLER = {"start": "2026-11-02", "hoursPerDay": 6, "delivery": "2026-11-20",
          "epics": [{"name": "Record a service", "estimates": [4, 5]},
                    {"name": "Remind", "estimates": [4, 6]}],
          "others": [1]}


class DatesTheEpics(unittest.TestCase):
    def test_each_epic_is_due_the_day_its_hours_so_far_are_reached(self):
        result = dates(TALLER)
        self.assertEqual([(e["name"], e["hours"], e["due"]) for e in result["epics"]],
                         [("Record a service", 9, "2026-11-03"), ("Remind", 10, "2026-11-05")])

    def test_two_epics_that_would_fall_on_the_same_day_get_different_days(self):
        plan = dict(TALLER, epics=[{"name": "A", "estimates": [1]}, {"name": "B", "estimates": [1]}])
        self.assertEqual([e["due"] for e in dates(plan)["epics"]], ["2026-11-02", "2026-11-03"])

    def test_no_epic_is_due_after_the_delivery_and_each_leaves_room_for_the_next(self):
        plan = dict(TALLER, delivery="2026-11-03", hoursPerDay=2,
                    epics=[{"name": "A", "estimates": [4, 4]}, {"name": "B", "estimates": [4, 4]}])
        self.assertEqual([e["due"] for e in dates(plan)["epics"]], ["2026-11-02", "2026-11-03"])

    def test_a_due_date_the_maintainer_gave_is_kept(self):
        plan = dict(TALLER, epics=[{"name": "A", "estimates": [9]}, {"name": "B", "estimates": [10], "due": "2026-11-10"}])
        self.assertEqual([e["due"] for e in dates(plan)["epics"]], ["2026-11-03", "2026-11-10"])

    def test_with_fewer_days_than_epics_it_gives_no_dates_and_says_so(self):
        plan = dict(TALLER, delivery="2026-11-02",
                    epics=[{"name": "A", "estimates": [1]}, {"name": "B", "estimates": [1]}])
        result = run(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("2 Epics", result.stderr)

    def test_the_delivery_from_the_estimates_counts_every_issue_of_the_version(self):
        delivery = dates(TALLER)["delivery"]
        self.assertEqual((delivery["hours"], delivery["estimated"], delivery["given"]), (20, "2026-11-05", "2026-11-20"))


if __name__ == "__main__":
    unittest.main()
