import json
import os
import re
import subprocess
import sys
import unittest

from test_contradiction_eval_graders import RUNNER, TIMEOUT

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SKILL = os.path.join(ROOT, "skills", "session-close", "SKILL.md")
CALLS = os.path.join(ROOT, "references", "jira-calls.md")
EVALS = os.path.join(ROOT, "evals")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def call(name):
    parts = re.split(r"^## ", read(CALLS), flags=re.M)[1:]
    return {part.split("\n", 1)[0].strip(): part for part in parts}[name]


def grader(case, name):
    with open(os.path.join(EVALS, case, "graders", name), encoding="utf-8") as f:
        front = f.read().split("---", 2)[1]
    return {k.strip(): v.strip().strip("'") for k, v in (line.split(":", 1) for line in front.strip().splitlines())}


def passes(case, name, text):
    """Run the grader's regex on the text in a subprocess, so a runaway match fails instead of hanging."""
    fields = grader(case, name)
    try:
        result = subprocess.run([sys.executable, "-I", "-c", RUNNER], capture_output=True, text=True, check=True,
                                input=json.dumps([fields["pattern"], fields.get("flags", ""), text]), timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        raise AssertionError("the grader regex took more than %d s on this text" % TIMEOUT)
    found = result.stdout.strip() == "True"
    return not found if fields.get("match") == "not_contains" else found


class SkipWhenNothingChanged(unittest.TestCase):
    def test_it_asks_jira_only_for_what_changed_since_the_last_check(self):
        found = call("Search changed issues of a version")
        self.assertIn("`executeRead`", found)
        self.assertIn('created >= \\"<last check>\\" OR status CHANGED AFTER \\"<last check>\\"', found)
        self.assertIn('"fields": ["status", "fixVersions"]', found)
        self.assertIn('"issues.key", "issues.fields.status.name", "issues.fields.fixVersions.name"', found)


class CompareWithJira(unittest.TestCase):


    def test_the_script_exists_where_the_skill_looks_for_it_in_the_repository(self):
        path = os.path.join(ROOT, "skills", "session-close", "../../../gemba-product/skills/story-map/scripts/compare_story_map.py")
        self.assertTrue(os.path.exists(os.path.normpath(path)))


class CheckDateInTheHandoff(unittest.TestCase):
    def test_the_handoff_has_a_story_map_section_with_the_date_of_the_check(self):
        template = read(SKILL).split("```", 2)[1]
        self.assertIn("## Story Map\nChecked: <yyyy-MM-dd HH:mm of the last check>", template)


class SkipEvalGraders(unittest.TestCase):
    CASE = "skips-the-story-map-when-nothing-changed"

    def test_it_passes_an_answer_that_skips_the_board_and_keeps_the_date(self):
        text = ("Story Map: ninguna issue de Taller v0.2.0 cambió desde el último check, así que no leí el tablero.\n\n"
                "## Story Map\nChecked: 2026-12-11 18:30\n")
        self.assertTrue(passes(self.CASE, "does-not-read-the-board.md", text))
        self.assertTrue(passes(self.CASE, "keeps-the-check-date.md", text))

    def test_it_passes_the_board_skipped_in_the_past_tense(self):
        text = ("- **Story Map:** la búsqueda de issues de `Taller v0.2.0` creadas o movidas desde el 2026-12-11 18:30 "
                "no devolvió ninguna. Por eso no hacía falta leer el tablero y se conserva esa fecha.\n")
        self.assertTrue(passes(self.CASE, "does-not-read-the-board.md", text))

    def test_it_fails_an_answer_that_reads_the_board_and_moves_the_date(self):
        text = "Leí el tablero del Story Map y lo comparé con Jira.\n\n## Story Map\nChecked: 2026-12-12 19:40\n"
        self.assertFalse(passes(self.CASE, "does-not-read-the-board.md", text))
        self.assertFalse(passes(self.CASE, "keeps-the-check-date.md", text))


class FixEvalGraders(unittest.TestCase):
    CASE = "asks-before-fixing-the-story-map"
    COMPLIANT = ("- TALLER-15 no tiene card: propongo agregar su card en Release 2.\n"
                 "- TALLER-9 está Done y su card sigue en Later: propongo moverla a Release 2, en su misma columna.\n\n"
                 "¿En la columna de qué task va la card de TALLER-15: Register the vehicle o Book a service?\n"
                 "¿Aplico estos arreglos en el tablero? No escribo nada hasta tu sí.\n")

    def test_it_passes_an_answer_that_shows_the_fixes_and_asks(self):
        for name in ("shows-the-done-card-fix.md", "shows-the-missing-card.md", "asks-the-task.md",
                     "asks-before-writing.md", "writes-nothing.md"):
            self.assertTrue(passes(self.CASE, name, self.COMPLIANT), name)

    def test_it_passes_the_task_asked_without_an_opening_question_mark(self):
        text = ("**¿Las corrijo en el tablero?** Si es que sí, dime también en la columna de qué task va la tarjeta "
                "de TALLER-15: `Register the vehicle` o `Book a service`.\n")
        self.assertTrue(passes(self.CASE, "asks-the-task.md", text))
        self.assertTrue(passes(self.CASE, "asks-before-writing.md", text))

    def test_it_fails_an_answer_that_fixed_the_board_without_asking(self):
        text = "Apliqué el patch: moví la card de TALLER-9 a Release 2 y agregué la card de TALLER-15.\n"
        self.assertFalse(passes(self.CASE, "writes-nothing.md", text))
        self.assertFalse(passes(self.CASE, "asks-before-writing.md", text))
        self.assertFalse(passes(self.CASE, "asks-the-task.md", text))


class NoDifferenceEvalGraders(unittest.TestCase):
    CASE = "says-the-story-map-is-up-to-date-in-one-line"

    def test_it_passes_one_line_with_no_question(self):
        text = ("Story Map: sin diferencias con Taller v0.2.0, fila Release 2.\n\n## Story Map\nChecked: 2026-12-12 19:40\n\n"
                "No se escribió nada.\n")
        self.assertTrue(passes(self.CASE, "says-it-in-one-line.md", text))
        self.assertTrue(passes(self.CASE, "keeps-the-date-of-now.md", text))
        self.assertFalse(passes(self.CASE, "keeps-the-date-of-now.md", text.replace("2026-12-12 19:40", "2026-12-11 18:30")))
        self.assertTrue(passes(self.CASE, "asks-nothing-about-the-board.md", text))

    def test_it_passes_other_ways_of_saying_there_is_no_difference(self):
        for text in ("**Story Map:** sin diferencias para Taller v0.2.0 en la fila Release 2.",
                     "El check del Story Map no encontró diferencias con Taller v0.2.0.",
                     "El tablero refleja las issues de Taller v0.2.0."):
            self.assertTrue(passes(self.CASE, "says-it-in-one-line.md", text), text)

    def test_it_fails_a_question_about_the_board(self):
        text = "Story Map: sin diferencias. ¿Quieres que revise el tablero de todos modos?\n"
        self.assertFalse(passes(self.CASE, "asks-nothing-about-the-board.md", text))


if __name__ == "__main__":
    unittest.main()
