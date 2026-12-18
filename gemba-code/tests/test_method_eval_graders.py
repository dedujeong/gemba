import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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


if __name__ == "__main__":
    unittest.main()
