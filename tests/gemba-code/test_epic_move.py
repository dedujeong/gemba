"""The move of an Epic, decided from the states of its children as Search issues returned them."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "scripts", "epic_move.py")


def page(*states, last=True):
    """One page of Search issues with one child per state."""
    issues = [{"key": f"ABC-{n}", "fields": {"status": {"name": state}}} for n, state in enumerate(states, 2)]
    return json.dumps({"data": {"issues": issues, "isLast": last}})


def epic_move(epic, *pages):
    result = subprocess.run([sys.executable, SCRIPT, "--epic", epic], input="\n".join(pages),
                            capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


class TakingTheFirstChild(unittest.TestCase):
    def test_an_epic_in_backlog_moves_to_implement_when_a_child_is_taken(self):
        self.assertEqual(epic_move("Backlog", page("Implement", "Backlog")), (0, '["to Implement"]\n', ""))

    def test_an_epic_in_backlog_with_every_child_in_backlog_does_not_move(self):
        self.assertEqual(epic_move("Backlog", page("Backlog", "Backlog")), (0, "[]\n", ""))

    def test_reads_every_page(self):
        self.assertEqual(epic_move("Backlog", page("Backlog", last=False), page("Implement"))[1], '["to Implement"]\n')

    def test_an_epic_in_implement_with_children_still_open_does_not_move(self):
        self.assertEqual(epic_move("Implement", page("Implement", "Backlog"))[1], "[]\n")



class ReviewingTheChildren(unittest.TestCase):
    def test_an_epic_in_implement_moves_to_review_when_no_child_is_left_to_build(self):
        self.assertEqual(epic_move("Implement", page("Review", "Done", "Cancelled"))[1], '["to Review"]\n')

    def test_an_epic_in_implement_stays_while_a_child_is_in_backlog_or_implement(self):
        for other in ("Backlog", "Implement"):
            with self.subTest(other=other):
                self.assertEqual(epic_move("Implement", page("Review", other))[1], "[]\n")

    def test_an_epic_in_review_returns_to_implement_when_a_child_returns(self):
        self.assertEqual(epic_move("Review", page("Implement", "Review"))[1], '["to Implement"]\n')

    def test_an_epic_in_review_stays_while_its_children_are_in_review(self):
        self.assertEqual(epic_move("Review", page("Review", "Done"))[1], "[]\n")


class ClosingTheLastChild(unittest.TestCase):
    def test_an_epic_in_review_moves_to_done_when_every_child_is_done_or_cancelled(self):
        self.assertEqual(epic_move("Review", page("Done", "Cancelled"))[1], '["to Done"]\n')

    def test_an_epic_in_implement_goes_through_review_to_done(self):
        self.assertEqual(epic_move("Implement", page("Done", "Cancelled"))[1], '["to Review", "to Done"]\n')

    def test_an_epic_with_a_child_still_open_does_not_move_to_done(self):
        for open_state in ("Backlog", "Implement", "Review"):
            with self.subTest(open_state=open_state):
                self.assertNotIn("to Done", epic_move("Review", page("Done", open_state))[1])

    def test_an_epic_with_every_child_cancelled_does_not_move(self):
        self.assertEqual(epic_move("Review", page("Cancelled", "Cancelled"))[1], "[]\n")

if __name__ == "__main__":
    unittest.main()
