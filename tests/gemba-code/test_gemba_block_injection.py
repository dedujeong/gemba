import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
COMMAND = "python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py"
SKILLS = ("close", "implement", "release", "review", "session-close", "session-start", "start")


def parts(name):
    """The frontmatter and the first step of a skill."""
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        _, frontmatter, body = f.read().split("---", 2)
    step = body.split("## 1. ", 1)[1].split("\n## 2. ", 1)[0]
    return frontmatter, step


class EachSkillGetsTheGembaBlockInjected(unittest.TestCase):
    """The block arrives with the skill, so no skill opens the whole CLAUDE.md to find it."""

    def test_the_first_step_injects_the_block(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertIn("\n!`" + COMMAND + "`\n", parts(name)[1])

    def test_the_injected_command_is_approved_exactly_as_it_runs(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertIn("\n  - Bash(" + COMMAND + ")\n", parts(name)[0])

    def test_no_skill_reads_the_claude_md_to_find_the_block(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertNotIn("Read the `## Gemba` section", parts(name)[1])

    def test_a_block_that_comes_in_the_request_is_used_as_it_is(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertIn("When the request already gives the block, use it as it is.", parts(name)[1])

    def test_an_empty_injection_runs_the_command_once_before_saying_there_is_no_block(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                step = parts(name)[1]
                self.assertIn("When the block above is empty, run `" + COMMAND + "` yourself once", step)
                self.assertIn("propose running `setup` first and stop", step)


if __name__ == "__main__":
    unittest.main()
