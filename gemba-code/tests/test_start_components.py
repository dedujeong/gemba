import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill(name):
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class StartProposesTheComponent(unittest.TestCase):
    def component_row(self):
        rows = [line for line in skill("start").splitlines() if line.startswith("| Component |")]
        self.assertEqual(len(rows), 1)
        return rows[0]


    def test_the_component_is_not_the_commit_scope(self):
        self.assertNotIn("commit scope", self.component_row())


if __name__ == "__main__":
    unittest.main()
