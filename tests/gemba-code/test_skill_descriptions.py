import glob
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def descriptions():
    pattern = os.path.join(REPO, "*", "skills", "*", "SKILL.md")
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.startswith("description:"):
                    yield os.path.relpath(path, REPO), line
                    break


class SkillDescriptionsSyncWithClaudeAi(unittest.TestCase):
    def test_every_skill_has_a_description(self):
        self.assertGreater(len(list(descriptions())), 0)

    def test_no_description_contains_angle_brackets(self):
        for path, line in descriptions():
            with self.subTest(skill=path):
                self.assertNotRegex(line, r"[<>]", path + " has angle brackets in its description")


def frontmatter(name):
    with open(os.path.join(REPO, "gemba-code", "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read().split("---", 2)[1]


class TheSkillsThatTakeAnIssueShowItsKey(unittest.TestCase):
    def test_their_command_hint_names_the_issue_key(self):
        for name in ("implement", "review", "close", "start"):
            with self.subTest(skill=name):
                hints = [line for line in frontmatter(name).splitlines() if line.startswith("argument-hint:")]
                self.assertEqual(len(hints), 1)
                self.assertIn("issue-key", hints[0])
                self.assertNotRegex(hints[0], r"[<>]")


SKILLS = ("close", "implement", "release", "review", "session-close", "session-start", "setup", "start")


def field(name, key):
    for line in frontmatter(name).splitlines():
        if line.startswith(key + ":"):
            return line[len(key) + 1:].strip()
    return None


class EachSkillSaysWhenToUseIt(unittest.TestCase):
    """The trigger phrases live in when_to_use, so the description says the main case alone."""

    def test_the_skills_are_the_ones_of_the_plugin(self):
        found = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(REPO, "gemba-code", "skills", "*", "SKILL.md")))
        self.assertEqual(found, sorted(SKILLS))

    def test_each_skill_has_its_trigger_phrases_in_when_to_use(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                when = field(name, "when_to_use")
                self.assertIsNotNone(when)
                self.assertRegex(when, r'"[^"]+"')
                self.assertNotRegex(when, r"[<>]")

    def test_the_description_says_only_the_main_case(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertNotIn("Use when", field(name, "description"))

    def test_the_description_and_when_to_use_fit_the_listing(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertLessEqual(len(field(name, "description")) + len(field(name, "when_to_use") or ""), 1536)



class TheSkillsOnAnIssueTakeItsKeyAsAnArgument(unittest.TestCase):
    def test_they_declare_the_key_and_read_the_issue_by_it(self):
        for name in ("implement", "review", "close"):
            with self.subTest(skill=name):
                self.assertEqual(field(name, "arguments"), "[key]")
                with open(os.path.join(REPO, "gemba-code", "skills", name, "SKILL.md"), encoding="utf-8") as f:
                    body = f.read().split("---", 2)[2]
                self.assertIn("`$key`", body)



def body(name):
    with open(os.path.join(REPO, "gemba-code", "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read().split("---", 2)[2]


class TheSkillsOfFreeTextTakeItWhole(unittest.TestCase):
    """A named argument is cut at the first space, and a version (Gemba Code v0.10.0) or the work to declare has
    spaces, so these skills read the whole text passed to them."""

    def test_release_shows_the_version_and_reads_it_whole(self):
        self.assertEqual(field("release", "argument-hint"), '"[version]"')
        self.assertIsNone(field("release", "arguments"))
        self.assertIn("The version is `$ARGUMENTS`", body("release"))

    def test_start_reads_the_work_to_declare_whole(self):
        self.assertIsNone(field("start", "arguments"))
        self.assertIn("The request is `$ARGUMENTS`", body("start"))


READ = re.compile(r"^(Read|Grep|Glob)$"
                  r"|^Bash\(git (diff|log|status|rev-parse|ls-remote|rev-list|tag -l|remote get-url|branch --show-current|branch --list)( \*)?\)$")
SCRIPT = re.compile(r"^Bash\(python3 \$\{(CLAUDE_PLUGIN_ROOT|CLAUDE_SKILL_DIR)\}/((?:skills/[a-z-]+/)?scripts/[a-z_]+\.py)( \*| --[a-z-]+)?\)$")


def allowed_tools(name):
    lines = frontmatter(name).splitlines()
    if "allowed-tools:" not in lines:
        return None
    tools = []
    for line in lines[lines.index("allowed-tools:") + 1:]:
        if not line.startswith("  - "):
            break
        tools.append(line[4:])
    return tools


class EachSkillPreApprovesOnlyItsReads(unittest.TestCase):
    """allowed-tools spares a prompt only for reads and the scripts of the plugin, never for a write or a push."""

    def test_each_skill_pre_approves_its_tools(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertTrue(allowed_tools(name))

    def test_each_entry_is_a_read_or_a_script_of_the_plugin_that_exists(self):
        for name in SKILLS:
            for tool in allowed_tools(name) or []:
                with self.subTest(skill=name, tool=tool):
                    script = SCRIPT.match(tool)
                    self.assertTrue(READ.match(tool) or script, tool)
                    self.assertNotRegex(tool, r"push|merge|commit|reset|mcp__|branch -[dD]")
                    if script:
                        base = os.path.join(REPO, "gemba-code") if script.group(1) == "CLAUDE_PLUGIN_ROOT" else os.path.join(REPO, "gemba-code", "skills", name)
                        self.assertTrue(os.path.exists(os.path.join(base, script.group(2))), tool)



EFFORT = {"start": "high", "implement": "high", "review": "medium", "release": "medium", "setup": "medium",
          "close": "low", "session-start": "low", "session-close": "low"}


class EachSkillSetsTheEffortOfItsTurn(unittest.TestCase):
    """effort applies to the turn the skill is invoked in, so it follows the work of that turn; no skill fixes a model."""

    def test_each_skill_sets_the_effort_of_its_work(self):
        self.assertEqual(sorted(EFFORT), sorted(SKILLS))
        for name, effort in EFFORT.items():
            with self.subTest(skill=name):
                self.assertEqual(field(name, "effort"), effort)

    def test_no_skill_fixes_a_model(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertIsNone(field(name, "model"))


if __name__ == "__main__":
    unittest.main()
