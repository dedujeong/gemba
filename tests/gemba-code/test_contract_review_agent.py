import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
AGENT = os.path.join(ROOT, "agents", "contract-review.md")


def agent():
    with open(AGENT, encoding="utf-8") as f:
        text = f.read()
    _, frontmatter, body = text.split("---", 2)
    return frontmatter, body


class TheContractAgent(unittest.TestCase):
    """A Gemba agent judges the contract, so the session that wrote the code does not judge it."""

    def test_it_has_a_name_and_a_description(self):
        frontmatter, _ = agent()
        self.assertRegex(frontmatter, r"(?m)^name: contract-review$")
        self.assertRegex(frontmatter, r"(?m)^description: \S")

    def test_it_only_reads(self):
        frontmatter, _ = agent()
        tools = re.search(r"(?m)^tools: (.+)$", frontmatter)
        self.assertIsNotNone(tools)
        self.assertEqual({t.strip() for t in tools.group(1).split(",")}, {"Read", "Grep", "Glob"})

    def test_it_answers_the_three_parts(self):
        _, body = agent()
        for part in ("### Criteria", "### Code no criterion asks for", "### Commits"):
            with self.subTest(part=part):
                self.assertIn(part, body)

    def test_it_never_invents_the_plan(self):
        _, body = agent()
        self.assertIn("never invent", body)


if __name__ == "__main__":
    unittest.main()
