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


if __name__ == "__main__":
    unittest.main()
