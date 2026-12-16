import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Claude Code cuts what a SessionStart hook prints at this many characters.
SESSION_START_CAP = 10_000


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def section(text, title, next_title):
    return text.split(title)[1].split(next_title)[0]


class TheMethodContext(unittest.TestCase):
    def value(self):
        return section(read("references", "context.md"), "## No shortcuts", "\n## ")

    def test_it_carries_the_no_shortcuts_value_with_the_failure_it_prevents(self):
        text = self.value()
        self.assertIn("at its root", text)
        self.assertIn("not worked around", text)
        self.assertIn("only of what was run", text)
        self.assertIn("named as not verified", text)
        self.assertIn("Prevents:", text)

    def test_it_still_fits_in_what_the_session_start_hook_may_print(self):
        self.assertLess(len(read("references", "context.md")), SESSION_START_CAP)


def implement(title, next_title):
    return section(read("skills", "implement", "SKILL.md"), title, next_title)


def build():
    return implement("## 8. Build each criterion", "## 9. Finish")


class AFailingTestOrRuleWhileBuilding(unittest.TestCase):
    def test_it_is_fixed_in_the_piece_where_its_cause_lives_and_not_worked_around(self):
        text = build()
        self.assertIn("say what it protects", text)
        self.assertIn("the piece where the cause lives", text)
        self.assertIn("Never change the approach only to get around it", text)


class AFileThatOtherFilesUse(unittest.TestCase):
    def test_the_walk_runs_its_own_tests(self):
        self.assertIn("a file that other files use", implement("## 6. Walk the work", "## 7. Plan the work"))

    def test_each_step_of_the_build_runs_its_own_tests_besides_those_of_the_change(self):
        text = build()
        self.assertIn("a file that other files use", text)
        self.assertIn("its own tests", text)


class ABuildThatContradictsTheApprovedPlan(unittest.TestCase):
    def test_it_stops_and_tells_the_maintainer_before_the_change(self):
        text = build()
        self.assertIn("contradict the approved plan", text)
        self.assertIn("stop and tell the maintainer before making the change", text)


def review(title, next_title):
    return section(read("skills", "review", "SKILL.md"), title, next_title)


def code_reviews():
    return review("### Code reviews of the change", "## 4. Return an unmet criterion to Implement")


class ARealFinding(unittest.TestCase):
    def test_the_report_names_its_cause_and_the_piece_where_it_is_produced(self):
        text = code_reviews()
        self.assertIn("name its cause and the piece where it is produced", text)
        self.assertIn("fix it there, not where it shows", text)

    def test_rejecting_hiding_or_skipping_a_case_the_code_produces_is_not_a_fix(self):
        self.assertIn("rejecting, hiding or skipping the case is not a fix", code_reviews())

    def test_it_is_fixed_red_first_and_one_finding_at_a_time(self):
        text = code_reviews()
        self.assertIn("see it fail because of that finding", text)
        self.assertIn("one finding at a time", text)


class TheReportOfTheReview(unittest.TestCase):
    def report(self):
        return review("## 6. Report and stop", "## 7. Review an Epic")

    def test_it_names_what_no_test_shows_in_merge_mode_too(self):
        text = self.report()
        self.assertIn("Not verified", text)
        self.assertIn("in `merge` mode too", text)

    def test_it_says_that_something_passes_only_when_it_was_run(self):
        self.assertIn("only of what was run in this review", self.report())


if __name__ == "__main__":
    unittest.main()
