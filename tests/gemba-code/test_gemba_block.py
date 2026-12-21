import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "scripts", "gemba_block.py")

CLAUDE = """# Project

Some notes.

## Gemba

- Jira Project: ABC
- Jira Site: abc.atlassian.net
- Language: es-MX

## Code layout

- `api`, domain, `api/`.
"""


def git(folder, *args):
    subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
                   cwd=folder, check=True, capture_output=True)


def block(folder):
    result = subprocess.run([sys.executable, SCRIPT], cwd=folder, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


class GembaBlock(unittest.TestCase):
    """What every skill gets injected: the `## Gemba` section of the project's CLAUDE.md, and nothing else."""

    def setUp(self):
        self.project = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", self.project])
        git(self.project, "init", "-q")

    def claude(self, text):
        with open(os.path.join(self.project, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(text)

    def test_it_prints_the_whole_section(self):
        self.claude(CLAUDE)
        code, out, err = block(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("## Gemba\n", out)
        for line in ("- Jira Project: ABC", "- Jira Site: abc.atlassian.net", "- Language: es-MX"):
            self.assertIn(line, out)

    def test_it_stops_at_the_next_heading(self):
        self.claude(CLAUDE)
        code, out, err = block(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("- Language: es-MX", out)
        self.assertNotIn("## Code layout", out)
        self.assertNotIn("Some notes.", out)

    def test_it_stops_at_a_top_level_heading_too(self):
        self.claude("# Project\n\n## Gemba\n\n- Language: es-MX\n\n# Other notes\n\nUnrelated text.\n")
        code, out, err = block(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("- Language: es-MX", out)
        self.assertNotIn("Other notes", out)
        self.assertNotIn("Unrelated text.", out)

    def test_the_last_section_of_the_file_is_printed_to_the_end(self):
        self.claude("# Project\n\n## Gemba\n\n- Language: es-MX\n")
        self.assertIn("- Language: es-MX", block(self.project)[1])

    def test_without_a_claude_md_it_prints_nothing(self):
        code, out, err = block(self.project)
        self.assertEqual((code, out), (0, ""), err)

    def test_without_a_gemba_section_it_prints_nothing(self):
        self.claude("# Project\n\n## Code layout\n\n- `api`, domain, `api/`.\n")
        code, out, err = block(self.project)
        self.assertEqual((code, out), (0, ""), err)

    def test_a_heading_that_only_starts_with_gemba_is_not_the_block(self):
        self.claude("# Project\n\n## Gemba notes\n\n- Language: en-US\n")
        code, out, err = block(self.project)
        self.assertEqual((code, out), (0, ""), err)

    def test_it_finds_the_file_from_a_subfolder(self):
        self.claude(CLAUDE)
        sub = os.path.join(self.project, "api", "deep")
        os.makedirs(sub)
        self.assertIn("- Jira Project: ABC", block(sub)[1])

    def test_outside_a_repository_it_reads_the_claude_md_of_the_folder(self):
        folder = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", folder])
        with open(os.path.join(folder, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(CLAUDE)
        code, out, err = block(folder)
        self.assertEqual(code, 0, err)
        self.assertIn("- Jira Project: ABC", out)

    def test_without_git_it_reads_the_claude_md_of_the_folder(self):
        folder = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", folder])
        with open(os.path.join(folder, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(CLAUDE)
        result = subprocess.run([sys.executable, SCRIPT], cwd=folder, capture_output=True, text=True, env={"PATH": ""})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("- Jira Project: ABC", result.stdout)


if __name__ == "__main__":
    unittest.main()
