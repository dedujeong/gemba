import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def code_reviews():
    with open(os.path.join(ROOT, "skills", "review", "SKILL.md"), encoding="utf-8") as f:
        text = f.read()
    return text.split("### Code reviews of the change", 1)[1].split("\n## ", 1)[0]


class ReviewLaunchesTheContractAgent(unittest.TestCase):
    """The contract is judged by the Gemba agent, not by the session that wrote the code."""

    def test_it_launches_the_agent_with_the_code_reviews(self):
        text = code_reviews()
        self.assertIn("`gemba-code:contract-review`", text)
        self.assertIn("launches `/code-review`, `/security-review` and the agent `gemba-code:contract-review` in the same turn", text)

    def test_it_hands_the_agent_the_issue_and_the_diff_without_its_conclusion(self):
        text = code_reviews()
        for part in ("the criteria of the issue", "the diff of the branch", "the planned commits", "never your own verdict"):
            with self.subTest(part=part):
                self.assertIn(part, text)

    def test_a_change_without_code_reviews_launches_no_agent(self):
        text = code_reviews()
        self.assertIn("launches no code review and no contract agent", text)
        self.assertIn("may launch none of them", text)

    def test_the_session_does_not_judge_the_contract_when_the_agent_runs(self):
        with open(os.path.join(ROOT, "skills", "review", "SKILL.md"), encoding="utf-8") as f:
            section = f.read().split("## 3. Review the diff", 1)[1].split("### New files", 1)[0]
        self.assertIn("When the contract agent runs, as in Code reviews of the change, do not judge the criteria or the commits yourself", section)

    def test_it_shows_the_three_parts_of_the_report_of_the_agent(self):
        text = code_reviews()
        self.assertIn("show the maintainer the three parts of its report", text)
        for part in ("whether a test really proves each criterion", "the code no criterion asks for", "whether the commits follow the plan"):
            with self.subTest(part=part):
                self.assertIn(part, text)

    def test_a_criterion_the_agent_finds_without_a_test_is_unmet(self):
        text = code_reviews()
        self.assertIn("A criterion the agent reports as `Not proved` is a criterion not met", text)
        self.assertIn("goes back to Implement, as in section 4", text.split("`Not proved`", 1)[1])

    def test_review_stops_when_the_agent_fails(self):
        text = code_reviews()
        self.assertIn("When the agent fails or does not finish, stop the review there", text)
        self.assertIn("never judge the contract yourself in its place", text)

    def test_the_agent_takes_the_place_of_simplify(self):
        self.assertIn("Never run `/simplify`: the contract agent takes its place, and `/code-review` and `/security-review` still run.", code_reviews())


if __name__ == "__main__":
    unittest.main()
