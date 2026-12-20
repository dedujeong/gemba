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


class KnowsTheMethodRulesPrompt(unittest.TestCase):
    def test_it_asks_for_the_commit_scope_by_the_area_of_the_code_layout(self):
        with open(os.path.join(ROOT, "evals", "knows-the-method-rules", "prompt.md"), encoding="utf-8") as f:
            prompt = f.read()
        self.assertRegex(prompt, r"`billing`[^\n]*`## Code layout`")
        self.assertNotRegex(prompt, r"component[^\n]*`billing`")


if __name__ == "__main__":
    unittest.main()
