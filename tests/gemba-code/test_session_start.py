import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
COMMAND = "python3 ${CLAUDE_PLUGIN_ROOT}/skills/session-start/scripts/latest_handoff.py --context"


def skill():
    with open(os.path.join(ROOT, "skills", "session-start", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class SessionStartGetsItsContextInjected(unittest.TestCase):
    """The handoff, the branch and the working tree arrive with the skill, without commands of its own."""

    def test_it_injects_the_context_of_the_session(self):
        self.assertIn("!`" + COMMAND + "`", skill().split("---", 2)[2])

    def test_the_injected_command_is_approved_exactly_as_it_runs(self):
        frontmatter = skill().split("---", 2)[1]
        self.assertIn("allowed-tools:\n  - Bash(" + COMMAND + ")\n", frontmatter)
        self.assertNotIn(":*)", frontmatter)

    def test_it_runs_no_command_of_its_own_to_read_the_state(self):
        body = skill().split("---", 2)[2]
        for command in ("git branch --show-current", "`git status --short`", "Read that file with Read"):
            with self.subTest(command=command):
                self.assertNotIn(command, body)

    def test_it_runs_the_same_command_when_the_injection_did_not_load(self):
        body = skill().split("---", 2)[2]
        self.assertIn("If the block above is missing or is an error message, run `" + COMMAND + "` yourself", body)


if __name__ == "__main__":
    unittest.main()
