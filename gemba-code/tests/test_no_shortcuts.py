import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Claude Code cuts what a SessionStart hook prints at this many characters.
SESSION_START_CAP = 10_000


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def section(text, title, next_title):
    return text.split(title)[1].split(next_title)[0]


class TheMethodContext(unittest.TestCase):
    def value(self):
        return section(read("references", "context.md"), "## No shortcuts", "\n## ")

    def test_it_carries_the_no_shortcuts_value_with_the_failure_it_prevents(self):
        text = self.value()
        self.assertIn("at its root", text)
        self.assertIn("not worked around", text)
        self.assertIn("only of what was run", text)
        self.assertIn("named as not verified", text)
        self.assertIn("Prevents:", text)

    def test_it_still_fits_in_what_the_session_start_hook_may_print(self):
        self.assertLess(len(read("references", "context.md")), SESSION_START_CAP)


if __name__ == "__main__":
    unittest.main()
