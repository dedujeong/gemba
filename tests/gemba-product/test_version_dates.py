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

    def test_an_epic_after_one_the_maintainer_dated_on_the_delivery_gets_its_own_day_and_is_named(self):
        plan = dict(TALLER, delivery="2026-11-05",
                    epics=[{"name": "A", "estimates": [1], "due": "2026-11-05"}, {"name": "B", "estimates": [1]}])
        result = dates(plan)
        self.assertEqual([e["due"] for e in result["epics"]], ["2026-11-05", "2026-11-06"])
        self.assertEqual(result["dateProblems"], [{"name": "B", "due": "2026-11-06", "problem": "after the delivery"}])

    def test_a_due_date_the_maintainer_gave_after_the_delivery_is_named(self):
        plan = dict(TALLER, delivery="2026-11-05", epics=[{"name": "A", "estimates": [1], "due": "2026-11-09"}])
        self.assertEqual(dates(plan)["dateProblems"], [{"name": "A", "due": "2026-11-09", "problem": "after the delivery"}])

    def test_a_due_date_the_maintainer_gave_on_or_before_the_previous_epic_is_named(self):
        plan = dict(TALLER, epics=[{"name": "A", "estimates": [9]}, {"name": "B", "estimates": [1], "due": "2026-11-03"}])
        self.assertEqual(dates(plan)["dateProblems"],
                         [{"name": "B", "due": "2026-11-03", "problem": "not after the previous Epic"}])

    def test_dates_within_the_delivery_have_no_problems(self):
        self.assertEqual(dates(TALLER)["dateProblems"], [])

    def test_with_fewer_days_than_epics_it_gives_no_dates_and_says_so(self):
        plan = dict(TALLER, delivery="2026-11-02",
                    epics=[{"name": "A", "estimates": [1]}, {"name": "B", "estimates": [1]}])
        result = dates(plan)
        self.assertEqual(result["epics"], [])
        self.assertIn("2 Epics", result["epicsError"])

    def test_with_fewer_days_than_epics_it_still_gives_the_delivery_and_its_calibration(self):
        plan = dict(TALLER, delivery="2026-11-02", others=[],
                    epics=[{"name": "A", "estimates": [9]}, {"name": "B", "estimates": [10]}])
        delivery = dates(plan, totals(1.5))["delivery"]
        self.assertEqual((delivery["estimated"], delivery["calibrated"], delivery["afterGiven"]),
                         ("2026-11-05", "2026-11-06", True))

    def test_dates_that_can_be_given_have_no_error(self):
        self.assertIsNone(dates(TALLER)["epicsError"])

    def test_the_delivery_from_the_estimates_counts_every_issue_of_the_version(self):
        delivery = dates(TALLER)["delivery"]
        self.assertEqual((delivery["hours"], delivery["estimated"], delivery["given"]), (20, "2026-11-05", "2026-11-20"))



class NamesTheEpicsThatDoNotFit(unittest.TestCase):
    def test_an_epic_fits_when_its_hours_are_not_more_than_the_hours_available(self):
        result = dates(TALLER)
        self.assertEqual([(e["available"], e["fits"]) for e in result["epics"]], [(12, True), (12, True)])
        self.assertEqual(result["notFitting"], [])

    def test_each_epic_that_does_not_fit_is_named_with_its_hours_and_the_hours_available(self):
        plan = dict(TALLER, delivery="2026-11-03", hoursPerDay=2,
                    epics=[{"name": "Record a service", "estimates": [4, 4]}, {"name": "Remind", "estimates": [4, 4]}])
        self.assertEqual(dates(plan)["notFitting"], [{"name": "Record a service", "hours": 8, "available": 2},
                                                     {"name": "Remind", "hours": 8, "available": 2}])

    def test_a_due_date_the_maintainer_gave_that_leaves_too_few_hours_does_not_fit(self):
        plan = dict(TALLER, epics=[{"name": "A", "estimates": [9]}, {"name": "B", "estimates": [10], "due": "2026-11-04"}])
        self.assertEqual(dates(plan)["notFitting"], [{"name": "B", "hours": 10, "available": 6}])



def totals(ratio):
    """The output of time_totals.py for the last released version."""
    return {"issues": [], "total": {"estimateSeconds": 21600, "timeSeconds": 32400, "ratio": ratio,
                                    "ratioBasis": {"estimateSeconds": 21600, "timeSeconds": 32400},
                                    "withoutEstimate": [], "withoutTime": []}}


class CalibratesTheDelivery(unittest.TestCase):
    def test_the_ratio_of_the_last_version_gives_the_calibrated_hours_and_delivery(self):
        plan = dict(TALLER, others=[])
        delivery = dates(plan, totals(1.5))["delivery"]
        self.assertEqual((delivery["hours"], delivery["ratio"], delivery["calibratedHours"], delivery["calibrated"]),
                         (19, 1.5, 28.5, "2026-11-06"))

    def test_it_is_shown_next_to_the_delivery_the_maintainer_gave(self):
        delivery = dates(TALLER, totals(1.5))["delivery"]
        self.assertEqual((delivery["given"], delivery["afterGiven"]), ("2026-11-20", False))

    def test_it_says_when_the_calibrated_delivery_falls_after_the_given_one(self):
        plan = dict(TALLER, delivery="2026-11-05")
        self.assertTrue(dates(plan, totals(1.5))["delivery"]["afterGiven"])

    def test_the_epics_due_dates_stay_counted_with_the_estimates(self):
        self.assertEqual([e["due"] for e in dates(TALLER, totals(1.5))["epics"]], ["2026-11-03", "2026-11-05"])



class SaysWhyTheDeliveryIsNotCalibrated(unittest.TestCase):
    def test_without_a_released_version_it_comes_from_the_estimates_and_says_so(self):
        delivery = dates(TALLER)["delivery"]
        self.assertEqual((delivery["notCalibrated"], delivery["calibrated"], delivery["estimated"]),
                         ("no released version", None, "2026-11-05"))

    def test_without_recorded_time_it_comes_from_the_estimates_and_says_so(self):
        delivery = dates(TALLER, totals(None))["delivery"]
        self.assertEqual((delivery["notCalibrated"], delivery["calibrated"], delivery["ratio"]),
                         ("no recorded time", None, None))

    def test_a_calibrated_delivery_has_no_reason(self):
        self.assertIsNone(dates(TALLER, totals(1.5))["delivery"]["notCalibrated"])



class KeepsNoRatio(unittest.TestCase):
    def test_running_it_leaves_no_file_behind(self):
        with tempfile.TemporaryDirectory() as folder:
            plan, totals_path = os.path.join(folder, "plan.json"), os.path.join(folder, "totals.json")
            with open(plan, "w", encoding="utf-8") as f:
                json.dump(TALLER, f)
            with open(totals_path, "w", encoding="utf-8") as f:
                json.dump(totals(1.5), f)
            before = {name: open(os.path.join(folder, name), encoding="utf-8").read() for name in os.listdir(folder)}
            result = subprocess.run([sys.executable, SCRIPT, plan, "--totals", totals_path],
                                    capture_output=True, text=True, cwd=folder)
            self.assertEqual(result.returncode, 0, result.stderr)
            after = {name: open(os.path.join(folder, name), encoding="utf-8").read() for name in os.listdir(folder)}
            self.assertEqual(after, before)
            self.assertIn('"ratio": 1.5', result.stdout)


if __name__ == "__main__":
    unittest.main()
