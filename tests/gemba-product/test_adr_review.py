import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
ARCHITECTURE = os.path.join(ROOT, "skills", "architecture")
SKILL = os.path.join(ARCHITECTURE, "SKILL.md")
HEURISTICS = os.path.join(ARCHITECTURE, "references", "adr-heuristics.md")


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def section(text, heading):
    """The body of a `## <heading>` section, up to the next `## ` heading."""
    parts = text.split("## " + heading)
    return parts[1].split("\n## ")[0] if len(parts) > 1 else ""


class AdrHeuristics(unittest.TestCase):
    def test_the_reference_has_the_four_heuristics_each_with_its_question_and_when_to_skip(self):
        body = read(HEURISTICS)
        for heuristic in ("Browser and server boundary", "Gaps between ADRs", "Limited resource", "Contradictions"):
            self.assertIn(heuristic, body)
        self.assertEqual(body.count("| Heuristic | Question | Skip when |"), 1)


class ReviewBeforeAccepting(unittest.TestCase):
    def review(self):
        return section(read(SKILL), "6. Review the ADRs before accepting them")

    def test_the_skill_reviews_each_adr_and_the_whole_set_with_the_reference(self):
        text = self.review()
        self.assertIn("references/adr-heuristics.md", text)
        self.assertIn("each ADR and the whole set", text)
        self.assertIn("Before any ADR of a set is marked as accepted", text)
        self.assertIn("When the review finds nothing, say so in one line and go on with the acceptance the person asked for", text)
        self.assertIn("A finding rests on what the brief, the Story Map or the ADRs say, never on what a product like this usually needs", text)
        self.assertIn("If this conversation already holds the review of the set with no open question, do not run it again", text)

    def test_the_contradictions_are_also_looked_for_among_the_accepted_adrs_of_the_space(self):
        text = self.review()
        self.assertIn("ADRs already accepted in the `Decisions` folder", text)
        self.assertIn("never edits the accepted one", text)
        self.assertIn("a new ADR that replaces it", text)

    def test_the_questions_of_the_review_are_asked_in_one_single_round_naming_adr_and_heuristic(self):
        text = self.review()
        self.assertIn("one single round", text)
        self.assertIn("all the questions", text)
        self.assertIn("«ADR: <the ADR or the set>. Heurística: <the heuristic that found it>. ¿...?»", text)

    def test_no_adr_of_the_set_is_accepted_while_a_question_of_the_review_has_no_answer(self):
        text = self.review()
        self.assertIn("a question of the round has no answer", text)
        self.assertIn("accept no ADR of the set", text)
        self.assertIn("name the question that is missing", text)

    def test_the_adr_check_runs_before_accepting_and_a_discordance_stops_the_acceptance(self):
        text = self.review()
        self.assertIn("python3 ${CLAUDE_SKILL_DIR}/scripts/check_adrs.py <file>", text)
        self.assertIn("before accepting a set", text)
        self.assertIn("If it reports a discordance, accept nothing", text)

    def test_when_the_adr_check_cannot_run_nothing_is_accepted(self):
        text = self.review()
        self.assertIn("When the script cannot be run", text)
        self.assertIn("show the file and the command for the person to run", text)
        self.assertIn("accept nothing until its output reports no discordance", text)

    def test_the_review_comes_before_the_work_for_the_version(self):
        body = read(SKILL)
        self.assertLess(body.index("## 6. Review the ADRs before accepting them"), body.index("## 7. Propose the work for the version"))


class ArchitecturePage(unittest.TestCase):
    def page(self):
        return section(read(SKILL), "8. Draw the Architecture page")

    def test_the_page_lists_each_adr_with_its_state_so_the_check_can_compare_them(self):
        text = self.page()
        self.assertIn("lists each ADR of the `Decisions` folder with its state", text)
        self.assertIn("the table of section 5", text)

    def test_the_page_points_to_the_section_that_proposes_the_spikes_and_the_tasks(self):
        text = self.page()
        self.assertIn("the Spikes and the Tasks of section 7", text)
        self.assertNotIn("the Spikes and the Tasks of section 6", text)


if __name__ == "__main__":
    unittest.main()
