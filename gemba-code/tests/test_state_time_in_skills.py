import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def skill(name):
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class WorklogTimeFromTheScript(unittest.TestCase):
    def test_the_skills_that_log_time_read_the_changelog_with_the_tool_that_returns_it(self):
        for name in ("implement", "review", "close"):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertIn("listJiraIssueChangelogs", text)
                self.assertNotIn("expand: changelog", text)

    def test_the_skills_that_log_time_get_it_from_the_script(self):
        for name in ("implement", "review", "close", "release"):
            with self.subTest(skill=name):
                self.assertIn("python3 ${CLAUDE_SKILL_DIR}/", skill(name))

    def test_the_script_is_found_by_its_absolute_path_from_any_project(self):
        for name, path in (("implement", "${CLAUDE_SKILL_DIR}/scripts/state_time.py"),
                           ("review", "${CLAUDE_SKILL_DIR}/../implement/scripts/state_time.py"),
                           ("close", "${CLAUDE_SKILL_DIR}/../implement/scripts/state_time.py"),
                           ("release", "${CLAUDE_SKILL_DIR}/../implement/scripts/state_time.py")):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertIn(f"python3 {path}", text)
                self.assertNotIn("`python3 scripts/state_time.py", text)
                self.assertNotIn("`python3 ../implement/scripts/state_time.py", text)


if __name__ == "__main__":
    unittest.main()


TIME_SKILLS = ("implement", "review", "close", "release")


def jira_calls_section(title):
    with open(os.path.join(ROOT, "references", "jira-calls.md"), encoding="utf-8") as f:
        return f.read().split(f"## {title}\n", 1)[1].split("\n## ", 1)[0]


class AskBeforeLoggingAStretchFarOverTheEstimate(unittest.TestCase):


    def test_reading_an_issue_returns_its_original_estimate(self):
        section = jira_calls_section("Read an issue")
        self.assertIn('"timetracking"', section)
        self.assertIn('"fields.timetracking.originalEstimateSeconds"', section)


