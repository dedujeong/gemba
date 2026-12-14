import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "release", "scripts", "add_to_changelog.py")
TEMPLATE = os.path.join(ROOT, "skills", "release", "assets", "changelog.md")
SKILL = os.path.join(ROOT, "skills", "release", "SKILL.md")
NOTES = "Customers can book from WhatsApp.\n\n## Added\n\n- Book an appointment from WhatsApp\n\n## Fixed\n\n- A reminder is sent once when an appointment is edited\n"
OLD = "# Changelog\n\nEvery version of the product, newest first.\n\n## [0.2.0] - 2026-11-01\n\n### Added\n\n- See the day's appointments\n"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class AddToChangelog(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.changelog = os.path.join(self.folder.name, "CHANGELOG.md")
        self.notes = os.path.join(self.folder.name, "notes.md")
        with open(self.notes, "w", encoding="utf-8") as f:
            f.write(NOTES)

    def tearDown(self):
        self.folder.cleanup()

    def add(self, version="0.3.0"):
        subprocess.run([sys.executable, SCRIPT, self.changelog, "--version", version, "--date", "2026-12-11",
                        "--notes", self.notes], check=True, capture_output=True, text=True)
        return read(self.changelog)

    def test_a_missing_file_is_created_from_the_template(self):
        text = self.add()
        header = read(TEMPLATE).rstrip("\n")
        self.assertTrue(text.startswith(header))
        self.assertIn("## [0.3.0] - 2026-12-11", text)

    def test_the_new_version_goes_above_the_earlier_ones_and_below_the_header(self):
        with open(self.changelog, "w", encoding="utf-8") as f:
            f.write(OLD)
        text = self.add()
        self.assertTrue(text.startswith("# Changelog\n\nEvery version of the product, newest first.\n\n## [0.3.0] - 2026-12-11"))
        self.assertLess(text.index("## [0.3.0]"), text.index("## [0.2.0]"))
        self.assertIn("- See the day's appointments", text)

    def test_the_notes_go_in_as_they_are_with_their_headings_one_level_down(self):
        text = self.add()
        entry = text[text.index("## [0.3.0]"):]
        self.assertIn("Customers can book from WhatsApp.", entry)
        self.assertIn("### Added\n\n- Book an appointment from WhatsApp", entry)
        self.assertIn("### Fixed", entry)
        self.assertNotIn("\n## Added", entry)

    def test_every_heading_of_the_notes_goes_one_level_down(self):
        with open(self.notes, "w", encoding="utf-8") as f:
            f.write("## Added\n\n### Booking\n\n- Book an appointment from WhatsApp\n")
        text = self.add()
        self.assertIn("### Added\n\n#### Booking", text)

    def test_a_version_already_there_is_not_added_twice(self):
        self.add()
        text = self.add()
        self.assertEqual(text.count("## [0.3.0]"), 1)

    def test_the_full_changelog_link_stays_out(self):
        with open(self.notes, "a", encoding="utf-8") as f:
            f.write("\n**Full Changelog**: https://github.com/taller/taller/compare/v0.2.0...v0.3.0\n")
        self.assertNotIn("Full Changelog", self.add())


class SkillAddsTheNotesInTheBumpCommit(unittest.TestCase):
    def test_it_runs_the_script_in_the_bump_commit_after_the_confirmation(self):
        text = read(SKILL)
        self.assertIn("python3 ${CLAUDE_SKILL_DIR}/scripts/add_to_changelog.py <repository root>/CHANGELOG.md --version X.Y.Z --date <today> --notes <file>", text)
        self.assertIn("`CHANGELOG.md` goes in the same bump commit", text)


if __name__ == "__main__":
    unittest.main()
