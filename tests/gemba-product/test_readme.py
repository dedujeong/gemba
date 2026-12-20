import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
README = os.path.join(ROOT, "README.md")
SKILLS = os.path.join(ROOT, "skills")

METHODS = {
    "pitch": ["Jobs to be Done"],
    "interview-kit": ["hechos pasados"],
    "story-map": ["User Story Mapping", "Patton"],
    "architecture": ["ADR", "C4"],
    "version-start": ["fix version"],
    "version-close": ["fix version"],
}


def skills_section():
    """The bullets of the README's Skills section, by skill name."""
    with open(README, encoding="utf-8") as readme:
        body = readme.read()
    section = re.search(r"^## Skills\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if not section:
        return {}
    bullets = re.findall(r"^- `([a-z-]+)`(.*(?:\n(?!- |#).*)*)", section.group(1), re.M)
    return {name: text for name, text in bullets}


class Skills(unittest.TestCase):
    def test_names_the_method_of_each_skill(self):
        bullets = skills_section()
        for skill, methods in METHODS.items():
            with self.subTest(skill=skill):
                self.assertIn(skill, bullets, f"the README does not name {skill}")
                for method in methods:
                    self.assertIn(method, bullets[skill],
                                  f"{skill} does not name its method: {method}")

    def test_covers_every_skill_in_the_plugin(self):
        installed = {name for name in os.listdir(SKILLS)
                     if os.path.isfile(os.path.join(SKILLS, name, "SKILL.md"))}
        self.assertEqual(set(skills_section()), installed)


def requirements_section():
    with open(README, encoding="utf-8") as readme:
        body = readme.read()
    section = re.search(r"^## Requirements\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    return section.group(1) if section else ""


class Requirements(unittest.TestCase):
    def test_names_gemba_code_as_the_requirement_of_version_start(self):
        text = requirements_section()
        self.assertIn("Gemba Code", text)
        self.assertIn("version-start", text)


def install_section():
    with open(README, encoding="utf-8") as readme:
        body = readme.read()
    section = re.search(r"^## Install\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    return section.group(1) if section else ""


class Install(unittest.TestCase):
    def test_says_that_claude_code_installs_gemba_code_with_it(self):
        text = install_section()
        self.assertIn("Gemba Code", text)
        self.assertRegex(text, r"Claude Code (lo )?instala")

    def test_says_to_turn_on_gemba_code_in_claude_ai(self):
        self.assertRegex(install_section(), r"claude\.ai[^\n]*activa[^\n]*Gemba Code|activa[^\n]*Gemba Code[^\n]*claude\.ai")


READMES = [os.path.join(os.path.dirname(ROOT), "README.md"), README]


class QuotesInSpanish(unittest.TestCase):
    def test_no_readme_quotes_with_straight_double_quotes_outside_code(self):
        for path in READMES:
            with open(path, encoding="utf-8") as f:
                text = re.sub(r"(?ms)^```.*?^```", lambda block: "\n" * block.group(0).count("\n"), f.read())
            for number, line in enumerate(text.splitlines(), 1):
                with self.subTest(readme=os.path.relpath(path, os.path.dirname(ROOT)), line=number):
                    self.assertNotIn('"', re.sub(r"`[^`]*`", "", line))


if __name__ == "__main__":
    unittest.main()
