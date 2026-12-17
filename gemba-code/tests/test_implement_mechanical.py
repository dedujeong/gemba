import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill():
    with open(os.path.join(ROOT, "skills", "implement", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def section(title, next_title):
    return skill().split(title)[1].split(next_title)[0]


class MechanicalChangeSkipsThePlan(unittest.TestCase):
    def plan(self):
        return section("## 7. Plan the work", "## 8. Build each criterion")


    def test_the_take_step_points_the_mechanical_case_to_the_plan_section(self):
        text = section("## 2. Take the issue", "## 3. Create the branch")
        self.assertIn("mechanical", text)


if __name__ == "__main__":
    unittest.main()
