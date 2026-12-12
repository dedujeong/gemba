import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = os.path.join(ROOT, "skills", "start")
HEURISTICS = os.path.join(START, "references", "version-heuristics.md")
CALLS = os.path.join(ROOT, "references", "jira-calls.md")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def whole_version_section():
    text = read(os.path.join(START, "SKILL.md"))
    return text.split("### Check the edge cases of a whole version", 1)[1].split("\n## ", 1)[0]


def call(name):
    parts = re.split(r"^## ", read(CALLS), flags=re.M)[1:]
    return {part.split("\n", 1)[0].strip(): part for part in parts}[name]


class RunOncePerVersion(unittest.TestCase):
    def test_the_reference_exists_in_english(self):
        text = read(HEURISTICS)
        self.assertNotRegex(text, r"[¿¡áéíóúñ]")
        self.assertIn("once per version", text)

    def test_start_runs_it_over_the_draft_and_the_delivered_criteria(self):
        section = whole_version_section()
        self.assertIn("references/version-heuristics.md", section)
        self.assertIn("once per version", section)
        self.assertIn("draft criteria of every Story of the version", section)
        self.assertIn("Done issues of the same component", section)
        self.assertIn("Search delivered issues", section)

    def test_delivered_issues_are_read_with_summary_and_criteria_only(self):
        found = call("Search delivered issues")
        self.assertIn("`executeRead`", found)
        self.assertIn('"fields": ["summary", "description"]', found)
        self.assertIn('status = Done', found)
        self.assertIn("Acceptance criteria", found)


def rows():
    text = read(HEURISTICS)
    return {line.split("|")[1].strip(): line for line in text.splitlines()
            if line.startswith("| ") and line.count("|") >= 4}


class Contradiction(unittest.TestCase):
    def test_has_its_question(self):
        self.assertIn("Contradiction", rows())
        self.assertIn("different results for the same case", rows()["Contradiction"])

    def test_the_answer_changes_the_new_criterion_never_the_delivered_issue(self):
        text = read(HEURISTICS)
        self.assertIn("changes the new criterion or declares the change of behavior", text)
        self.assertIn("The delivered issue is never edited", text)


class Duplicate(unittest.TestCase):
    def test_has_its_question(self):
        self.assertIn("Duplicate", rows())
        self.assertIn("already met by a delivered issue or covered by two issues of the version", rows()["Duplicate"])

    def test_proposes_dropping_or_merging_only_with_confirmation(self):
        text = read(HEURISTICS)
        self.assertIn("propose to drop the criterion or to merge the Stories", text)
        self.assertIn("only once the maintainer confirms it", text)


class MissingProducer(unittest.TestCase):
    def test_has_its_question(self):
        self.assertIn("Missing producer", rows())
        self.assertIn("use data, a file or a state that no delivered issue and no issue of the version produces",
                      rows()["Missing producer"])

    def test_lists_what_each_issue_produces_and_uses_before_the_table(self):
        text = read(HEURISTICS)
        self.assertRegex(text, r"(?m)^## What each issue produces and uses")
        listing = text.split("## What each issue produces and uses", 1)[1].split("\n## ", 1)[0]
        self.assertIn("Before the table, list for each issue", listing)
        self.assertIn("never goes in the issue", listing)
        self.assertLess(text.index("## What each issue produces and uses"), text.index("| Heuristic |"))

    def test_its_question_names_the_proposed_producer_or_no_issue(self):
        text = read(HEURISTICS)
        self.assertIn("the second issue of its question is the issue proposed to produce it", text)
        self.assertIn("«ninguna issue»", text)

    def test_the_answer_proposes_a_criterion_in_the_producer_or_asks(self):
        text = read(HEURISTICS)
        self.assertIn("Missing producer: propose a criterion in the issue of the version that must produce it", text)
        self.assertIn("or ask when no issue of the version is the one to produce it", text)


class NextConsumer(unittest.TestCase):
    def test_has_its_question(self):
        self.assertIn("Next consumer", rows())
        self.assertIn("card of a next release or of Later", rows()["Next consumer"])

    def test_runs_over_the_cards_of_the_next_releases_and_later(self):
        self.assertIn("The cards of the next releases and of Later of the Story Map", read(HEURISTICS))
        section = whole_version_section()
        self.assertIn("cards of the next releases and of Later", section)
        self.assertIn("the Story Map could not be read", section)

    def test_always_asks_to_anticipate_or_leave_out_of_scope_in_the_card_words(self):
        text = read(HEURISTICS)
        self.assertIn("Next consumer: always ask whether to anticipate it as a criterion", text)
        self.assertIn("or leave it in Out of scope in the words of the card", text)


class Order(unittest.TestCase):
    def test_has_its_question(self):
        self.assertIn("Order", rows())
        self.assertIn("use what another issue of the version produces", rows()["Order"])

    def test_proposes_only_the_missing_direct_blocker(self):
        text = read(HEURISTICS)
        self.assertIn("Order: propose the missing direct blocker", text)
        self.assertIn("never the link to an issue that is already blocked through the chain", text)

    def test_runs_inside_the_version_without_done_issues_or_cards(self):
        self.assertIn("Order and Missing producer also compare the issues of the version with each other, so they run even with no Done issue and no card",
                      whole_version_section())

    def test_a_cycle_or_a_blocker_in_a_later_version_is_a_question(self):
        self.assertIn("A cycle, or a blocker in a later version, is always a question", read(HEURISTICS))


class SameSingleRound(unittest.TestCase):
    def test_questions_name_both_issues_and_the_heuristic(self):
        section = whole_version_section()
        self.assertIn("«Issues: <A> y <B>. Heurística: <nombre>. ¿...?»", section)
        self.assertIn("in the same single round of the version", section)

    def test_every_version_heuristic_is_in_the_same_table(self):
        for name in ("Contradiction", "Duplicate", "Missing producer", "Next consumer", "Order"):
            self.assertIn(name, rows())

    def test_each_question_uses_the_format_of_its_origin(self):
        section = whole_version_section()
        self.assertIn("each question in the format of its origin", section)
        self.assertIn("«Criterio: <criterio>. Heurística: <nombre>. ¿...?»", section)
        self.assertIn("«Issues: <A> y <B>. Heurística: <nombre>. ¿...?»", section)

    def test_nothing_is_created_while_one_has_no_answer(self):
        self.assertIn("While any question of the round has no answer, create no issue of the version", whole_version_section())


class NeverInfer(unittest.TestCase):
    def test_each_gap_lands_in_a_criterion_out_of_scope_or_a_question(self):
        text = read(HEURISTICS)
        self.assertRegex(text, r"(?m)^## Where each gap lands")
        gaps = text.split("## Where each gap lands", 1)[1]
        for place in ("A criterion", "A line of Out of scope", "A question"):
            self.assertIn(place, gaps)
        self.assertIn("Never infer", gaps)


if __name__ == "__main__":
    unittest.main()
