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

    def test_started_and_time_spent_are_the_ones_the_script_prints(self):
        for name in ("implement", "review", "close"):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertIn("`started`", text)
                self.assertIn("`timeSpent`", text)
                self.assertNotIn("the time from then until now", text)


class OneStepFromThePagesOfTheChangelog(unittest.TestCase):
    def test_the_skills_pass_every_page_to_the_script_as_the_read_returned_it(self):
        for name in ("implement", "review", "close", "release"):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertIn("every page on stdin, each as the read returned it", text)
                self.assertNotIn("in one list, to a temporary file", text)
                self.assertNotIn("state_time.py <file>", text)

    def test_the_call_reference_passes_the_pages_as_they_came(self):
        with open(os.path.join(ROOT, "references", "jira-calls.md"), encoding="utf-8") as f:
            text = f.read()
        call = text[text.index("## Read the changelog"):]
        call = call[:call.index("\n## ", 3)]
        self.assertIn("each as the read returned it", call)
        self.assertNotIn("in one list, to a temporary file", call)


class NothingLoggedWithoutAStretch(unittest.TestCase):
    def test_the_skills_log_nothing_and_say_so_when_the_issue_never_was_in_the_state(self):
        for name in ("implement", "review", "close", "release"):
            with self.subTest(skill=name):
                self.assertIn("When the script says the issue never entered the state, log nothing and say so", skill(name))


class OnlyTheTimeNotLoggedYet(unittest.TestCase):
    def test_the_skills_take_the_last_stretch_and_never_add_up_every_one(self):
        for name in ("implement", "review", "close"):
            with self.subTest(skill=name):
                text = skill(name)
                self.assertNotIn("adds up every stretch", text)
                self.assertIn("which is the one not logged yet", text)


if __name__ == "__main__":
    unittest.main()


TIME_SKILLS = ("implement", "review", "close", "release")


def jira_calls_section(title):
    with open(os.path.join(ROOT, "references", "jira-calls.md"), encoding="utf-8") as f:
        return f.read().split(f"## {title}\n", 1)[1].split("\n## ", 1)[0]


class AskBeforeLoggingAStretchFarOverTheEstimate(unittest.TestCase):
    def test_the_skills_pass_the_original_estimate_to_the_script(self):
        for name in TIME_SKILLS:
            with self.subTest(skill=name):
                self.assertIn("`--estimate <originalEstimateSeconds>` when the issue has an original estimate",
                              skill(name))

    def test_the_skills_ask_before_logging_when_the_script_says_confirm(self):
        for name in TIME_SKILLS:
            with self.subTest(skill=name):
                self.assertIn("When the script prints `confirm` true, show `started` and `timeSpent` and ask the"
                              " maintainer before logging; otherwise log without asking.", skill(name))

    def test_reading_an_issue_returns_its_original_estimate(self):
        section = jira_calls_section("Read an issue")
        self.assertIn('"timetracking"', section)
        self.assertIn('"fields.timetracking.originalEstimateSeconds"', section)


class TheMaintainersOwnTime(unittest.TestCase):
    def test_the_skills_log_the_time_the_maintainer_gives_instead(self):
        for name in TIME_SKILLS:
            with self.subTest(skill=name):
                self.assertIn("When the maintainer gives another time, log theirs, with the same `started`.",
                              skill(name))
