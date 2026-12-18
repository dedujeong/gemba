import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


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

    def test_the_skills_that_log_time_use_the_one_script_of_the_plugin_folder(self):
        self.assertTrue(os.path.exists(os.path.join(ROOT, "scripts", "state_time.py")))
        for name in ("implement", "review", "close", "release"):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertIn("python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py", text)
                self.assertNotIn("`python3 scripts/state_time.py", text)

    def test_no_skill_calls_a_script_of_the_folder_of_another_skill(self):
        for name in sorted(os.listdir(os.path.join(ROOT, "skills"))):
            if os.path.exists(os.path.join(ROOT, "skills", name, "SKILL.md")):
                with self.subTest(skill=name):
                    self.assertNotIn("${CLAUDE_SKILL_DIR}/../", skill(name))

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


