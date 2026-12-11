import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def readme():
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        return f.read()


class ReadmePointsThePublicationToRelease(unittest.TestCase):
    def test_publishing_the_version_is_release(self):
        self.assertIn("publishing the release (merging `develop` into `main`, tagging, creating the GitHub release and releasing the fix version) is done by `release`", readme())

    def test_it_is_no_longer_done_by_hand(self):
        self.assertNotIn("by hand", readme())


if __name__ == "__main__":
    unittest.main()
