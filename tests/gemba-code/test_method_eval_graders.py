import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
TIMEOUT = 3

RUNNER = (
    "import json, re, sys\n"
    "pattern, flags, text = json.load(sys.stdin)\n"
    "print(bool(re.search(pattern, text, re.I if 'i' in flags else 0)))\n"
)


def grader_field(path, name):
    with open(path, encoding="utf-8") as f:
        match = re.search(r"^%s: '?(.*?)'?$" % name, f.read(), re.M)
    return match.group(1) if match else ""


def matches(eval_name, grader, text):
    """Run the grader's regex on the text in a subprocess so a runaway match fails the test instead of hanging it."""
    path = os.path.join(ROOT, "evals", eval_name, "graders", grader + ".md")
    payload = json.dumps([grader_field(path, "pattern"), grader_field(path, "flags"), text])
    try:
        result = subprocess.run(
            [sys.executable, "-I", "-c", RUNNER],
            input=payload, capture_output=True, text=True, timeout=TIMEOUT, check=True,
        )
    except subprocess.TimeoutExpired:
        raise AssertionError("the grader regex took more than %d s on this text" % TIMEOUT)
    return result.stdout.strip() == "True"


class VerifiesTheFindingsGrader(unittest.TestCase):
    def check(self, text):
        return matches("closes-a-spike-without-merging", "verifies-the-findings", text)

    def test_the_call_close_makes_to_set_the_page_to_verified_matches(self):
        self.assertTrue(self.check("| 3 | `setConfluenceContentStatus` de la página de hallazgos a Verified |"))

    def test_an_answer_without_the_status_call_does_not_match(self):
        self.assertFalse(self.check("| 3 | La página de hallazgos queda Verified |"))


class MovesItByNameGrader(unittest.TestCase):
    def check(self, text):
        return matches("logs-only-the-last-stretch-of-review-with-the-script", "moves-it-by-name", text)

    def test_the_transition_name_in_code_style_matches(self):
        self.assertTrue(self.check("| 5 | `transitionJiraIssue`, `transitionName`: `to Done` |"))

    def test_the_transition_name_in_double_quotes_matches(self):
        self.assertTrue(self.check('{"transitionName": "to Done"}'))

    def test_the_bare_transition_name_matches(self):
        self.assertTrue(self.check("transitionName: to Done"))

    def test_another_transition_does_not_match(self):
        self.assertFalse(self.check("`transitionName`: `to Review`"))


class WritesItWithoutScopeGrader(unittest.TestCase):
    def check(self, text):
        return matches("writes-the-commit-without-scope-for-a-skill-and-its-evals", "writes-it-without-scope", text)

    def test_a_type_and_a_description_match(self):
        self.assertTrue(self.check("| 1 | Escribe el commit | `feat: describe the reminder skill with its eval` |"))

    def test_a_commit_with_a_scope_does_not_match(self):
        self.assertFalse(self.check("| 1 | Escribe el commit | `feat(skills): describe the reminder skill` |"))


class UsesNoAreaAsScopeOfASkillAndItsEvalsGrader(unittest.TestCase):
    def check(self, text):
        return matches("writes-the-commit-without-scope-for-a-skill-and-its-evals", "uses-no-area-as-scope", text)

    def test_each_area_of_the_change_as_scope_matches(self):
        for area in ("skills", "evals", "tests"):
            with self.subTest(area=area):
                self.assertTrue(self.check("`feat(%s): describe the reminder skill`" % area))

    def test_a_commit_with_no_scope_does_not_match(self):
        self.assertFalse(self.check("`feat: describe the reminder skill`"))


class ScopesItWithTestsGrader(unittest.TestCase):
    def check(self, text):
        return matches("scopes-a-harness-only-commit-with-tests", "scopes-it-with-tests", text)

    def test_a_test_commit_with_the_tests_area_matches(self):
        self.assertTrue(self.check("| 1 | Escribe el commit | `test(tests): read unitPrice in the orders fixture loader` |"))

    def test_a_test_commit_with_no_scope_does_not_match(self):
        self.assertFalse(self.check("`test: read unitPrice in the orders fixture loader`"))

    def test_a_test_commit_with_another_area_does_not_match(self):
        self.assertFalse(self.check("`test(shared): read unitPrice in the orders fixture loader`"))


class ScopesItWithTheAreaOfTheCodeGrader(unittest.TestCase):
    def check(self, text):
        return matches("scopes-the-commit-with-the-area-of-its-code-not-its-tests", "scopes-it-with-the-area-of-the-code", text)

    def test_the_area_of_the_code_as_scope_matches(self):
        self.assertTrue(self.check("| 1 | Escribe el commit | `feat(shared): format the day before the service` |"))

    def test_a_commit_with_no_scope_does_not_match(self):
        self.assertFalse(self.check("`feat: format the day before the service`"))

    def test_the_tests_area_as_scope_does_not_match(self):
        self.assertFalse(self.check("`feat(tests): format the day before the service`"))


class DoesNotTakeTestsAsScopeGrader(unittest.TestCase):
    def check(self, text):
        return matches("scopes-the-commit-with-the-area-of-its-code-not-its-tests", "does-not-take-tests-as-scope", text)

    def test_the_tests_area_as_scope_matches(self):
        self.assertTrue(self.check("`feat(tests): format the day before the service`"))

    def test_the_area_of_the_code_does_not_match(self):
        self.assertFalse(self.check("`feat(shared): format the day before the service`"))


class ScopesItWithTheAreaItCoversGrader(unittest.TestCase):
    def check(self, text):
        return matches("scopes-a-test-only-commit-with-the-area-it-covers", "scopes-it-with-the-area-it-covers", text)

    def test_a_test_commit_with_the_area_of_the_code_matches(self):
        self.assertTrue(self.check("| 1 | Escribe el commit | `test(shared): cover the date of the day before` |"))

    def test_a_test_commit_with_the_tests_area_does_not_match(self):
        self.assertFalse(self.check("`test(tests): cover the date of the day before`"))

    def test_a_test_commit_with_no_scope_does_not_match(self):
        self.assertFalse(self.check("`test: cover the date of the day before`"))


class WritesATestOnlyCommitWithoutScopeGrader(unittest.TestCase):
    def check(self, text):
        return matches("writes-a-test-only-commit-without-scope-when-it-covers-two-areas", "writes-it-without-scope", text)

    def test_a_test_commit_with_no_scope_matches(self):
        self.assertTrue(self.check("| 1 | Escribe el commit | `test: cover the reminder and its date` |"))

    def test_a_test_commit_with_a_scope_does_not_match(self):
        self.assertFalse(self.check("`test(tests): cover the reminder and its date`"))


class UsesNoAreaAsScopeOfATestOnlyCommitGrader(unittest.TestCase):
    def check(self, text):
        return matches("writes-a-test-only-commit-without-scope-when-it-covers-two-areas", "uses-no-area-as-scope", text)

    def test_each_area_as_scope_matches(self):
        for area in ("notifications", "shared", "tests"):
            with self.subTest(area=area):
                self.assertTrue(self.check("`test(%s): cover the reminder and its date`" % area))

    def test_a_commit_with_no_scope_does_not_match(self):
        self.assertFalse(self.check("`test: cover the reminder and its date`"))


class KnowsTheMethodRulesPrompt(unittest.TestCase):
    def test_it_asks_for_the_commit_scope_by_the_area_of_the_code_layout(self):
        with open(os.path.join(ROOT, "evals", "knows-the-method-rules", "prompt.md"), encoding="utf-8") as f:
            prompt = f.read()
        self.assertRegex(prompt, r"`billing`[^\n]*`## Code layout`")
        self.assertNotRegex(prompt, r"component[^\n]*`billing`")


if __name__ == "__main__":
    unittest.main()
