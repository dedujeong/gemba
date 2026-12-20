import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
LIMIT = 600
SPLIT = sorted(name for name in os.listdir(os.path.join(ROOT, "skills"))
               if os.path.exists(os.path.join(ROOT, "skills", name, "SKILL.md")))


def paragraphs(text):
    """Each paragraph of a skill: a block between blank lines, each item of a list and each row of a table."""
    if text.startswith("---"):
        text = text.split("\n---\n", 1)[1]
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    found = []
    for block in re.split(r"\n\s*\n", text):
        lines = [line for line in block.split("\n") if line.strip()]
        if lines and all(line.startswith("|") for line in lines):
            found += lines
            continue
        current = None
        for line in lines:
            if current is None or re.match(r"\s*([-*]|\d+\.)\s", line):
                if current:
                    found.append(current)
                current = line
            else:
                current += " " + line.strip()
        if current:
            found.append(current)
    return [p for p in found if not p.startswith("#")]


class SkillsReadInShortSteps(unittest.TestCase):
    def test_no_paragraph_of_a_split_skill_is_over_the_limit(self):
        for name in SPLIT:
            with open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8") as f:
                text = f.read()
            for paragraph in paragraphs(text):
                with self.subTest(skill=name, paragraph=paragraph[:60]):
                    self.assertLessEqual(len(paragraph), LIMIT)


if __name__ == "__main__":
    unittest.main()
