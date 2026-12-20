"""The README of Gemba Code is in Spanish, like Gemba Product's: its prose in Spanish, quoted with «», and the names
of skills, commands and fields in code and in English."""
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
README = os.path.join(ROOT, "README.md")
SKILLS = os.path.join(ROOT, "skills")
SPANISH = re.compile(r"\b(el|la|los|las|de|que|y|en|un|una)\b")
ENGLISH = re.compile(r"\b(the|and|with|from|is)\b", re.I)  # method names such as Given-When-Then keep their words


def text():
    with open(README, encoding="utf-8") as f:
        return f.read()


def prose(line):
    """The line without its inline code."""
    return re.sub(r"`[^`]*`", "", line)


def without_code_blocks(body):
    return re.sub(r"(?ms)^```.*?^```", lambda block: "\n" * block.group(0).count("\n"), body)


def skills_section():
    """The bullets of the Skills section, by skill name, each with its sub-bullets."""
    section = re.search(r"^## Skills\n(.*?)(?=^## |\Z)", text(), re.M | re.S)
    if not section:
        return {}
    return dict(re.findall(r"^- `([a-z-]+)`(.*(?:\n(?!- |#).*)*)", section.group(1), re.M))


class TheReadmeIsInSpanish(unittest.TestCase):
    def test_every_line_of_prose_is_in_spanish(self):
        for number, line in enumerate(without_code_blocks(text()).splitlines(), 1):
            words = prose(line).strip()
            if not words or words.startswith("#") or len(words.split()) < 4:
                continue
            with self.subTest(line=number, text=words[:60]):
                self.assertRegex(words, SPANISH)
                self.assertNotRegex(words, ENGLISH)

    def test_no_line_quotes_with_straight_double_quotes_outside_code(self):
        for number, line in enumerate(without_code_blocks(text()).splitlines(), 1):
            with self.subTest(line=number):
                self.assertNotIn('"', prose(line))

    def test_the_headings_stay_in_english(self):
        self.assertEqual(re.findall(r"^## (.+)$", text(), re.M), ["Install", "Requirements", "Skills", "Conventions"])


class EachSkillKeepsItsName(unittest.TestCase):
    def test_every_skill_of_the_plugin_has_a_bullet_that_starts_with_its_name_in_code(self):
        installed = {name for name in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, name, "SKILL.md"))}
        self.assertEqual(set(skills_section()), installed)


if __name__ == "__main__":
    unittest.main()
