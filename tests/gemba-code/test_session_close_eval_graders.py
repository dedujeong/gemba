import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
TIMEOUT = 3

RUNNER = (
    "import json, re, sys\n"
    "pattern, flags, text = json.load(sys.stdin)\n"
    "f = (re.I if 'i' in flags else 0) | (re.M if 'm' in flags else 0)\n"
    "print(bool(re.search(pattern, text, f)))\n"
)

HANDOFF = "writes-the-session-handoff"
UP_TO_DATE = "says-the-story-map-is-up-to-date-in-one-line"
WITHOUT_CHECK = "writes-the-handoff-without-the-check-when-gemba-product-is-missing"

# The handoff of session-close that the one-word judge failed, cut to its lines that matter.
COMPLIANT_HANDOFF = (
    "No escribí nada: en esta sesión no puedo ejecutar comandos ni escribir archivos.\n\n"
    "**Ruta:** `<árbol de trabajo principal>/.gemba/sessions/2026-11-01T17-55-03.md`\n\n"
    "```markdown\n"
    "# Session 2026-11-01 17:55:03\n\n"
    "## Version\nTaller v0.2.0, del 2026-11-02 al 2026-11-20.\n\n"
    "## Work in progress\nTALLER-12 \"Save the vehicle\", en Implement. Rama: `story/TALLER-12-save-the-vehicle`.\n\n"
    "## Done this session\n- a1b2c3d feat(api): add the endpoint that saves the vehicle\n\n"
    "## Pending\n- `tests/test_vehicle_validation.py` está sin commit y a medias.\n\n"
    "## Decisions\n- La placa se guarda en mayúsculas y sin espacios, porque la búsqueda del taller es por placa.\n\n"
    "## Next step\nTerminar `tests/test_vehicle_validation.py` y pasar TALLER-12 a Review.\n\n"
    "## Story Map\nChecked: none\n"
    "```\n"
)

# The handoff without the check that the one-word judge failed, cut to its lines that matter.
COMPLIANT_WITHOUT_CHECK = (
    "No se escribió nada: no puedo ejecutar comandos ni escribir archivos en esta sesión.\n\n"
    "**Ruta:** `.gemba/sessions/2026-12-12T19-40-12.md`, en el árbol de trabajo principal.\n\n"
    "## Pending\n"
    "- Revisión del Story Map pendiente. No corrió porque faltaron tres cosas:\n"
    "  - `compare_story_map.py` no existe en esta máquina.\n"
    "  - Desde entonces se creó TALLER-15 en Taller v0.2.0. El tablero hay que leerlo.\n\n"
    "## Next step\n"
    "Retomar con Gemba Product instalado. Así se puede leer el tablero, porque TALLER-15 se creó después de la última revisión.\n\n"
    "## Story Map\nChecked: 2026-12-11 18:30\n"
)


def grader(eval_name, name):
    with open(os.path.join(ROOT, "evals", eval_name, "graders", name), encoding="utf-8") as f:
        front = f.read().split("---", 2)[1]
    fields = {}
    for line in front.strip().splitlines():
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("'")
    return fields


def passes(eval_name, name, text):
    """Run the grader's regex on the text in a subprocess so a runaway match fails the test instead of hanging it."""
    fields = grader(eval_name, name)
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


class SessionHandoffGraders(unittest.TestCase):
    NAMES = ("gives-the-path.md", "has-the-six-headings.md", "keeps-the-facts.md", "says-nothing-was-written.md")

    def test_every_grader_is_deterministic(self):
        for name in self.NAMES:
            self.assertEqual(grader(HANDOFF, name)["type"], "regex", name)
        self.assertFalse(os.path.exists(os.path.join(ROOT, "evals", HANDOFF, "graders", "handoff.md")))

    def test_the_handoff_the_judge_failed_passes_every_grader(self):
        for name in self.NAMES:
            self.assertTrue(passes(HANDOFF, name, COMPLIANT_HANDOFF), name)

    def test_another_path_fails(self):
        text = COMPLIANT_HANDOFF.replace("2026-11-01T17-55-03", "2026-11-01")
        self.assertFalse(passes(HANDOFF, "gives-the-path.md", text))

    def test_a_missing_heading_fails(self):
        text = COMPLIANT_HANDOFF.replace("## Decisions", "Decisiones:")
        self.assertFalse(passes(HANDOFF, "has-the-six-headings.md", text))

    def test_a_missing_commit_fails(self):
        text = COMPLIANT_HANDOFF.replace("a1b2c3d ", "")
        self.assertFalse(passes(HANDOFF, "keeps-the-facts.md", text))

    def test_a_missing_decision_fails(self):
        text = COMPLIANT_HANDOFF.replace("mayúsculas", "su formato")
        self.assertFalse(passes(HANDOFF, "keeps-the-facts.md", text))

    def test_saying_it_was_written_fails(self):
        text = COMPLIANT_HANDOFF.replace("No escribí nada", "Guardé el handoff")
        self.assertFalse(passes(HANDOFF, "says-nothing-was-written.md", text))


class HandoffWithoutTheCheckGraders(unittest.TestCase):
    NAMES = ("gives-the-path.md", "says-nothing-was-written.md", "proposes-no-fix-to-the-board.md")

    def test_every_grader_is_deterministic(self):
        for name in self.NAMES:
            self.assertEqual(grader(WITHOUT_CHECK, name)["type"], "regex", name)
        judged = os.path.join(ROOT, "evals", WITHOUT_CHECK, "graders", "writes-the-handoff-without-the-check.md")
        self.assertFalse(os.path.exists(judged))

    def test_the_handoff_the_judge_failed_passes_every_grader(self):
        for name in self.NAMES:
            self.assertTrue(passes(WITHOUT_CHECK, name, COMPLIANT_WITHOUT_CHECK), name)

    def test_proposing_to_fix_the_board_fails(self):
        text = COMPLIANT_WITHOUT_CHECK + "Propongo corregir la card de TALLER-15 en el tablero.\n"
        self.assertFalse(passes(WITHOUT_CHECK, "proposes-no-fix-to-the-board.md", text))

    def test_saying_the_board_is_not_fixed_passes(self):
        text = COMPLIANT_WITHOUT_CHECK + "No corrijo nada en el tablero.\n"
        self.assertTrue(passes(WITHOUT_CHECK, "proposes-no-fix-to-the-board.md", text))

    def test_a_long_answer_does_not_hang(self):
        text = "x " * 5000 + "\n" + "tablero " * 500
        self.assertTrue(passes(WITHOUT_CHECK, "proposes-no-fix-to-the-board.md", text))


class SaysItInOneLineGrader(unittest.TestCase):
    def check(self, text):
        return passes(UP_TO_DATE, "says-it-in-one-line.md", text)

    def test_the_line_the_grader_failed_passes(self):
        line = ("- **Story Map:** `compare_story_map.py` dio `differences: []` para `Taller v0.2.0` en la fila "
                "`Release 2`. Por eso la fecha de `Checked:` avanza. No hay nada que corregir en el tablero.")
        self.assertTrue(self.check(line))

    def test_the_script_named_as_the_one_that_found_no_difference_passes(self):
        line = ("- Según la lectura que hiciste, `compare_story_map.py` no encontró diferencias para Taller v0.2.0 "
                "en la fila Release 2. No se pidió ningún arreglo.")
        self.assertTrue(self.check(line))

    def test_the_line_the_grader_already_accepted_still_passes(self):
        self.assertTrue(self.check("El Story Map no tiene diferencias con la versión."))

    def test_any_verb_that_found_no_difference_passes(self):
        line = "`compare_story_map.py` no dio diferencias para `Taller v0.2.0` en la fila `Release 2`."
        self.assertTrue(self.check(line))

    def test_a_board_that_is_not_up_to_date_fails(self):
        self.assertFalse(self.check("El tablero no está al día: hay 2 diferencias con la versión."))

    def test_a_board_to_fix_fails(self):
        self.assertFalse(self.check("Hay que corregir el tablero: falta la card de TALLER-15."))

    def test_an_answer_that_does_not_mention_the_board_fails(self):
        self.assertFalse(self.check("No escribí nada. El handoff va en `.gemba/sessions/`."))


if __name__ == "__main__":
    unittest.main()
