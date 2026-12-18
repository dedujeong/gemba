import os
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class SetupSavesTheTestCommands(unittest.TestCase):
    def test_the_block_has_the_full_and_the_related_test_lines_after_the_changelog(self):
        block = read("skills", "setup", "assets", "gemba-block.md")
        self.assertIn("- Tests: <command | none>", block)
        self.assertIn("- Related tests: <command with {files} | none>", block)
        self.assertLess(block.index("- Changelog:"), block.index("- Tests:"))
        self.assertLess(block.index("- Tests:"), block.index("- Related tests:"))


if __name__ == "__main__":
    unittest.main()
