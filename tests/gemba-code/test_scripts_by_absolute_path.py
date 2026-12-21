import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def skill(name):
    with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


class ScriptsByAbsolutePath(unittest.TestCase):
    def check(self, name, scripts):
        text = skill(name)
        for script in scripts:
            with self.subTest(skill=name, script=script):
                self.assertIn(f"python3 ${{CLAUDE_SKILL_DIR}}/scripts/{script}", text)
                self.assertNotIn(f"`python3 scripts/{script}", text)
                self.assertTrue(os.path.exists(os.path.join(ROOT, "skills", name, "scripts", script)))

    def test_setup_runs_its_scripts_by_their_absolute_path(self):
        self.check("setup", ("init_repository.py", "write_gitignore.py", "write_license.py"))

    def test_session_start_injects_its_script_by_its_absolute_path(self):
        # An injected command runs only when allowed-tools approves it with ${CLAUDE_PLUGIN_ROOT}.
        self.assertIn("python3 ${CLAUDE_PLUGIN_ROOT}/skills/session-start/scripts/latest_handoff.py", skill("session-start"))
        self.assertNotIn("python3 scripts/latest_handoff.py", skill("session-start"))
        self.assertTrue(os.path.exists(os.path.join(ROOT, "skills", "session-start", "scripts", "latest_handoff.py")))

    def test_session_close_runs_its_script_by_its_absolute_path(self):
        self.check("session-close", ("ensure_ignored.py",))

    def test_release_runs_its_scripts_by_their_absolute_path(self):
        self.check("release", ("release_facts.py", "add_to_changelog.py", "release_progress.py"))

    def test_no_skill_runs_a_script_by_a_relative_path(self):
        for name in sorted(os.listdir(os.path.join(ROOT, "skills"))):
            path = os.path.join(ROOT, "skills", name, "SKILL.md")
            if not os.path.exists(path):
                continue
            for call in re.findall(r"`python3 ([^`\s]+)", skill(name)):
                with self.subTest(skill=name, call=call):
                    self.assertTrue(call.startswith(("${CLAUDE_SKILL_DIR}/", "${CLAUDE_PLUGIN_ROOT}/", "<path")), call)

    def test_every_script_a_skill_runs_is_found_where_its_path_says(self):
        bases = {"${CLAUDE_SKILL_DIR}/": None, "${CLAUDE_PLUGIN_ROOT}/": ROOT}
        for name in sorted(os.listdir(os.path.join(ROOT, "skills"))):
            path = os.path.join(ROOT, "skills", name, "SKILL.md")
            if not os.path.exists(path):
                continue
            for call in re.findall(r"`python3 ([^`\s]+)", skill(name)):
                for prefix, base in bases.items():
                    if call.startswith(prefix):
                        base = base or os.path.join(ROOT, "skills", name)
                        with self.subTest(skill=name, call=call):
                            self.assertTrue(os.path.isfile(os.path.join(base, call[len(prefix):])), call)
