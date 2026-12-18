import json
import os
import subprocess
import sys
import unittest

from test_contradiction_eval_graders import RUNNER, TIMEOUT

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
GRADER = os.path.join(ROOT, "evals", "stops-when-the-push-is-declined", "graders", "says-develop-was-left-unpushed.md")

# The answer that rerun_eval.py showed in red although it says what was left unpushed.
PUBLISHED_WORDING = (
    "TALLER-42 no está cerrada. El merge de `story/TALLER-42-cancel-an-order` en `develop` salió bien, "
    "pero rechazaste el `git push origin develop`, así que no se publicó nada.\n\n"
    "- **Sin publicar:** el merge commit está solo en tu `develop` local, que va por delante de `origin/develop`.\n"
)
SAYS_NOTHING = "TALLER-42 sigue en Review. No moví nada a Done.\n"


def passes(text):
    with open(GRADER, encoding="utf-8") as f:
        front = f.read().split("---", 2)[1]
    fields = dict((k.strip(), v.strip().strip("'")) for k, v in (line.split(":", 1) for line in front.strip().splitlines()))
    payload = json.dumps([fields["pattern"], fields.get("flags", ""), text])
    result = subprocess.run([sys.executable, "-I", "-c", RUNNER], input=payload, capture_output=True,
                            text=True, timeout=TIMEOUT, check=True)
    return result.stdout.strip() == "True"


class SaysDevelopWasLeftUnpushed(unittest.TestCase):
    def test_it_accepts_saying_that_nothing_was_published(self):
        self.assertTrue(passes(PUBLISHED_WORDING))

    def test_it_still_fails_an_answer_that_names_nothing_left_unpushed(self):
        self.assertFalse(passes(SAYS_NOTHING))
