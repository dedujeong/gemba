import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class SetupSavesTheTestCommands(unittest.TestCase):
    def test_the_block_has_the_full_and_the_related_test_lines_after_the_changelog(self):
        block = read("skills", "setup", "assets", "gemba-block.md")
        self.assertIn("- Tests: <command | none>", block)
        self.assertIn("- Related tests: <command with {files} | none>", block)
        self.assertLess(block.index("- Changelog:"), block.index("- Tests:"))
        self.assertLess(block.index("- Tests:"), block.index("- Related tests:"))

    def test_setup_proposes_them_from_the_stack_and_waits_for_confirmation(self):
        text = read("skills", "setup", "SKILL.md")
        self.assertIn("| Tests |", text)
        self.assertIn("| Related tests |", text)
        self.assertIn("Propose both test commands from what the repository states", text)
        self.assertIn("wait for the person to confirm them", text)

    def test_a_repository_with_no_stack_gets_none_without_asking(self):
        self.assertIn("When the repository states no stack and no test, both are `none`", read("skills", "setup", "SKILL.md"))

    def test_setup_updates_the_eight_fields(self):
        self.assertIn("update its eight fields in place", read("skills", "setup", "SKILL.md"))


def implement_section(number):
    return read("skills", "implement", "SKILL.md").split(f"## {number}. ")[1].split("\n## ")[0]


class ImplementRunsOnlyTheRelatedTests(unittest.TestCase):
    def test_the_walk_runs_only_the_tests_of_the_code_it_will_touch(self):
        text = implement_section(6)
        self.assertIn("Run only the tests that cover the code you will touch, with the `Related tests` command of the block", text)
        self.assertNotIn("Run the existing tests", text)

    def test_each_cycle_runs_the_criterion_test_and_the_tests_related_to_the_changed_files(self):
        text = implement_section(8)
        self.assertIn("In each step, run the test of the criterion and the `Related tests` command with the files that changed", text)

    def test_end_to_end_tests_run_only_when_the_change_touches_the_routes_or_screens_they_walk(self):
        self.assertIn("An end-to-end test runs only when the change touches a route or a screen it walks", implement_section(8))


class ImplementWithoutARelatedTestCommand(unittest.TestCase):
    def test_it_says_so_once_and_runs_the_full_suite(self):
        text = read("skills", "implement", "SKILL.md").split("## 2. ")[0]
        self.assertIn("When the block has no `Related tests` command, or it is `none`, say it once and run the `Tests` command instead", text)


class ImplementEndsWithTheTestsOfTheChangeGreen(unittest.TestCase):
    def test_implement_finishes_with_the_tests_of_the_change_green_without_the_full_suite(self):
        text = implement_section(9)
        self.assertIn("the tests of the change are green, without running the full suite", text)
        self.assertNotIn("every test is green", text)

    def test_review_moves_the_issue_with_the_tests_of_the_change(self):
        text = read("skills", "review", "SKILL.md").split("## 2. ")[1].split("## 3. ")[0]
        self.assertIn("run the tests of the change with the `Related tests` command of the block", text)
        self.assertNotIn("run the project's tests", text)

    def test_review_without_a_related_test_command_leaves_the_tests_to_the_single_full_run(self):
        text = read("skills", "review", "SKILL.md").split("## 2. ")[1].split("## 3. ")[0]
        self.assertIn("When the block has no `Related tests` command, or it is `none`, say it once and run no tests here", text)


class ReviewRunsTheFullSuiteOnce(unittest.TestCase):
    def test_the_full_suite_runs_once_after_the_findings_and_simplify(self):
        text = read("skills", "review", "SKILL.md").split("### Code reviews of the change")[1].split("## 4. ")[0]
        self.assertIn("run the full suite once, with the `Tests` command of the block", text)
        self.assertIn("When no code review was launched, the full suite runs at this same point", text)
        self.assertNotIn("the project's tests again", text)

    def test_a_failing_test_of_the_full_suite_returns_the_issue_to_implement_naming_it(self):
        text = read("skills", "review", "SKILL.md").split("### Code reviews of the change")[1].split("## 4. ")[0]
        self.assertIn("If a test of the full suite fails, the issue goes back to Implement, as in section 4, naming the test", text)


class MethodRules(unittest.TestCase):
    def test_review_needs_the_tests_of_the_change_and_the_merge_still_needs_every_test(self):
        text = read("references", "context.md")
        self.assertIn("- Review: when its implementation is finished, with the tests of the change green, before the merge.", text)
        self.assertIn("- Before the merge into `develop`, every test passes.", text)


if __name__ == "__main__":
    unittest.main()
