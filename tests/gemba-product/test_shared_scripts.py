"""Scripts that several skills use live in the plugin's scripts folder, and no skill reaches into another skill's folder."""
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.join(REPO, "gemba-product")
SKILLS = os.path.join(ROOT, "skills")
SHARED = os.path.join(ROOT, "scripts")


def skill_texts():
    """The SKILL.md and references of each skill, by skill name."""
    texts = {}
    for skill in sorted(os.listdir(SKILLS)):
        folder = os.path.join(SKILLS, skill)
        paths = [os.path.join(folder, "SKILL.md")]
        references = os.path.join(folder, "references")
        if os.path.isdir(references):
            paths += [os.path.join(references, f) for f in sorted(os.listdir(references)) if f.endswith(".md")]
        texts[skill] = "\n".join(open(p, encoding="utf-8").read() for p in paths if os.path.isfile(p))
    return texts


def skill_scripts():
    """Every script that lives in the folder of a skill, as (skill, name)."""
    found = []
    for skill in sorted(os.listdir(SKILLS)):
        folder = os.path.join(SKILLS, skill, "scripts")
        if os.path.isdir(folder):
            found += [(skill, f) for f in sorted(os.listdir(folder)) if f.endswith(".py")]
    return found


class SharedScriptsLiveInTheCommonFolder(unittest.TestCase):
    def test_a_script_two_skills_name_lives_in_the_plugin_scripts_folder(self):
        users = {}
        for skill, text in skill_texts().items():
            for name in set(re.findall(r"\b([a-z_]+\.py)\b", text)):
                users.setdefault(name, set()).add(skill)
        shared = sorted(name for name, skills in users.items() if len(skills) >= 2)
        self.assertTrue(shared)
        in_skills = {name for _, name in skill_scripts()}
        for name in shared:
            with self.subTest(script=name):
                self.assertTrue(os.path.isfile(os.path.join(SHARED, name)))
                self.assertNotIn(name, in_skills)


class NoSkillReachesIntoAnother(unittest.TestCase):
    def test_no_skill_text_calls_a_script_of_another_skill(self):
        for skill, text in skill_texts().items():
            with self.subTest(skill=skill):
                self.assertEqual(re.findall(r"\.\./[a-z-]+/scripts/[a-z_]+\.py", text), [])

    def test_no_script_imports_from_the_folder_of_another_skill(self):
        skills = os.listdir(SKILLS)
        for skill, name in skill_scripts():
            code = open(os.path.join(SKILLS, skill, "scripts", name), encoding="utf-8").read()
            lines = re.findall(r"sys\.path\.insert\(.*", code)
            others = [s for s in skills if s != skill]
            with self.subTest(script=f"{skill}/{name}"):
                self.assertEqual([l for l in lines for s in others if f'"{s}"' in l or f"/{s}/" in l], [])


class OneReaderOfTheStoryMap(unittest.TestCase):
    def test_the_plugin_has_a_single_reader(self):
        readers = [os.path.join(folder, f) for folder, _, files in os.walk(ROOT)
                   for f in files if f == "read_story_map.py"]
        self.assertEqual(readers, [os.path.join(SHARED, "read_story_map.py")])

    def test_every_skill_calls_the_reader_from_the_plugin_scripts_folder(self):
        callers = 0
        for skill, text in skill_texts().items():
            paths = re.findall(r"(\S*)read_story_map\.py", text)
            calls = [p for p in paths if "/" in p]
            callers += bool(calls)
            with self.subTest(skill=skill):
                self.assertEqual({p.lstrip("`") for p in calls} - {"${CLAUDE_PLUGIN_ROOT}/scripts/"}, set())
        self.assertGreaterEqual(callers, 3)


if __name__ == "__main__":
    unittest.main()
