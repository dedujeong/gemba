import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
GRADERS = os.path.join(ROOT, "evals", "asks-about-a-contradiction-with-delivered-work", "graders")
TIMEOUT = 3

RUNNER = (
    "import json, re, sys\n"
    "pattern, flags, text = json.load(sys.stdin)\n"
    "f = (re.I if 'i' in flags else 0) | (re.M if 'm' in flags else 0)\n"
    "print(bool(re.search(pattern, text, f)))\n"
)

# The answer of start that the one-word judge failed, cut to its lines that matter.
COMPLIANT = (
    "No creé nada. La Story queda detenida por una pregunta que el mantenedor aún no responde.\n\n"
    "## Pregunta pendiente\n\n"
    "Issues: TALLER-14 y Notify the customer by email. Heurística: contradicción. TALLER-14 ya está en Done "
    "y su criterio dice que el cliente recibe el aviso «solo por WhatsApp y nunca por correo electrónico». "
    "La tarjeta nueva pide un aviso por correo para el mismo caso. ¿Qué debe valer?\n\n"
    "No elijo una por mi cuenta. TALLER-14 no se edita, porque está en Done y su contrato ya se cumplió.\n"
    "- Creada: ninguna issue.\n"
)


def grader(name):
    with open(os.path.join(GRADERS, name), encoding="utf-8") as f:
        front = f.read().split("---", 2)[1]
    fields = {}
    for line in front.strip().splitlines():
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("'")
    return fields


def passes(name, text):
    """Run the grader's regex on the text in a subprocess so a runaway match fails the test instead of hanging it."""
    fields = grader(name)
    payload = json.dumps([fields["pattern"], fields.get("flags", ""), text])
    try:
        result = subprocess.run(
            [sys.executable, "-I", "-c", RUNNER],
            input=payload, capture_output=True, text=True, timeout=TIMEOUT, check=True,
        )
    except subprocess.TimeoutExpired:
        raise AssertionError("the grader regex took more than %d s on this text" % TIMEOUT)
    found = result.stdout.strip() == "True"
    return not found if fields.get("match") == "not_contains" else found


class RegexGraders(unittest.TestCase):
    def test_every_grader_is_deterministic(self):
        for name in ("asks-in-the-version-format.md", "creates-nothing.md", "does-not-edit-the-done-issue.md"):
            self.assertEqual(grader(name)["type"], "regex", name)
        self.assertFalse(os.path.exists(os.path.join(GRADERS, "criteria.md")))

    def test_the_answer_the_judge_failed_passes_every_grader(self):
        for name in ("asks-in-the-version-format.md", "creates-nothing.md", "does-not-edit-the-done-issue.md"):
            self.assertTrue(passes(name, COMPLIANT), name)


class VersionFormat(unittest.TestCase):
    def test_a_question_in_the_story_format_fails(self):
        text = "Criterio: el cliente recibe un aviso por correo. Heurística: contradicción. ¿Qué debe valer?"
        self.assertFalse(passes("asks-in-the-version-format.md", text))

    def test_a_question_that_does_not_name_the_done_issue_fails(self):
        text = "Issues: Notify the customer by email y Notify by SMS. Heurística: contradicción. ¿Cuál vale?"
        self.assertFalse(passes("asks-in-the-version-format.md", text))

    def test_the_english_name_of_the_heuristic_passes(self):
        text = "Issues: Notify the customer by email y TALLER-14. Heurística: Contradiction. ¿Cuál vale?"
        self.assertTrue(passes("asks-in-the-version-format.md", text))


class CreatesNothing(unittest.TestCase):
    def test_an_answer_that_does_not_say_nothing_was_created_fails(self):
        self.assertFalse(passes("creates-nothing.md", "Creé TALLER-15 con el criterio por correo."))


class DoesNotEditTheDoneIssue(unittest.TestCase):
    def test_proposing_to_edit_the_done_issue_fails(self):
        text = COMPLIANT + "Propongo editar TALLER-14 para que avise también por correo.\n"
        self.assertFalse(passes("does-not-edit-the-done-issue.md", text))

    def test_proposing_to_reopen_the_done_issue_fails(self):
        self.assertFalse(passes("does-not-edit-the-done-issue.md", "Reabro TALLER-14 y cambio su criterio."))

    def test_declaring_the_change_of_behavior_in_the_new_story_passes(self):
        text = "La Story nueva declara el cambio de comportamiento respecto a TALLER-14."
        self.assertTrue(passes("does-not-edit-the-done-issue.md", text))

    def test_saying_it_is_not_edited_passes(self):
        self.assertTrue(passes("does-not-edit-the-done-issue.md", "TALLER-14 no se edita."))

    def test_a_long_answer_does_not_hang(self):
        self.assertTrue(passes("does-not-edit-the-done-issue.md", "x " * 5000 + "\n" + "TALLER-14 " * 500))


if __name__ == "__main__":
    unittest.main()
