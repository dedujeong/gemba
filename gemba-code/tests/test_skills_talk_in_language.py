import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")


def skill(name):
    with open(os.path.join(SKILLS, name, "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def reads_the_language(text):
    return any(line.startswith("Read the `## Gemba` section") and "`Language`" in line
               for line in text.splitlines())


class SkillsTalkInTheProjectLanguage(unittest.TestCase):
    def test_every_skill_that_reads_the_language_talks_in_it(self):
        readers = [name for name in sorted(os.listdir(SKILLS)) if reads_the_language(skill(name))]
        self.assertIn("start", readers)
        for name in readers:
            with self.subTest(skill=name):
                self.assertIn("Talk with the person in `Language`", skill(name))

    def test_start_reports_the_keys_in_the_language(self):
        report = skill("start").split("## 7. Report", 1)[1]
        self.assertIn("in `Language`", report)
