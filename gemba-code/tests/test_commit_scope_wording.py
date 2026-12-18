import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_git_hook import HOOK, load  # noqa: E402


class TheScopeIsTheCodeLayoutAreaTheChangeTouches(unittest.TestCase):
    def test_the_hook_reasons_name_the_area_and_not_the_jira_component(self):
        hook = load(HOOK)
        for message in ("feat(): add the export", "feat(Orders): add the export"):
            reason = hook.message_problem(message)
            self.assertNotIn("Jira component", reason, message)
            self.assertIn("Code layout", reason, message)


if __name__ == "__main__":
    unittest.main()
