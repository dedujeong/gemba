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


if __name__ == "__main__":
    unittest.main()
