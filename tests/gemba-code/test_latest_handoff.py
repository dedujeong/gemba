import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "skills", "session-start", "scripts", "latest_handoff.py")


def git(folder, *args):
    subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
                   cwd=folder, check=True, capture_output=True)


def write(folder, relative, text="# Session\n"):
    path = os.path.join(folder, relative)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def latest(folder):
    result = subprocess.run([sys.executable, SCRIPT], cwd=folder, capture_output=True, text=True)
    return result.returncode, result.stdout.strip(), result.stderr


class LatestHandoff(unittest.TestCase):
    def setUp(self):
        self.project = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", self.project])
        git(self.project, "init", "-q")
        git(self.project, "commit", "-q", "--allow-empty", "-m", "Initial commit")

    def test_the_most_recent_handoff_is_the_one_found(self):
        write(self.project, ".gemba/sessions/2026-11-01T09-00-00.md")
        newest = write(self.project, ".gemba/sessions/2026-11-01T17-55-03.md")
        write(self.project, ".gemba/sessions/2026-10-31T23-59-59.md")
        code, out, err = latest(self.project)
        self.assertEqual(code, 0, err)
        self.assertEqual(out, newest)

    def test_a_project_without_handoffs_prints_nothing(self):
        self.assertEqual(latest(self.project)[:2], (0, ""))
        os.makedirs(os.path.join(self.project, ".gemba", "sessions"))
        self.assertEqual(latest(self.project)[:2], (0, ""))

    def test_files_that_are_not_handoffs_are_ignored(self):
        write(self.project, ".gemba/sessions/2026-11-01T17-55-03.txt")
        write(self.project, ".gemba/sessions/notes")
        self.assertEqual(latest(self.project)[:2], (0, ""))

    def test_the_handoff_of_the_main_working_tree_is_found_from_a_linked_worktree(self):
        handoff = write(self.project, ".gemba/sessions/2026-11-01T17-55-03.md")
        worktree = os.path.join(self.project, ".claude", "worktrees", "spike")
        git(self.project, "worktree", "add", "-q", "-b", "spike/x", worktree)
        code, out, err = latest(worktree)
        self.assertEqual(code, 0, err)
        self.assertEqual(out, handoff)

    def test_a_folder_that_is_not_a_repository_still_works(self):
        folder = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", folder])
        handoff = write(folder, ".gemba/sessions/2026-11-01T17-55-03.md")
        self.assertEqual(latest(folder)[:2], (0, handoff))


class SessionStartSkill(unittest.TestCase):
    def skill(self):
        with open(os.path.join(ROOT, "skills", "session-start", "SKILL.md"), encoding="utf-8") as f:
            return f.read()

    def test_the_skill_is_named_session_start(self):
        self.assertIn("name: session-start", self.skill())

    def test_the_skill_finds_and_reads_the_latest_handoff(self):
        text = self.skill()
        self.assertIn("scripts/latest_handoff.py", text)
        self.assertIn("Read", text)


def context(folder):
    result = subprocess.run([sys.executable, SCRIPT, "--context"], cwd=folder, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


class SessionContext(unittest.TestCase):
    """What session-start injects: the latest handoff, the branch and the working tree, in one command."""

    def setUp(self):
        self.project = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", self.project])
        git(self.project, "init", "-q", "-b", "develop")
        git(self.project, "commit", "-q", "--allow-empty", "-m", "Initial commit")

    def test_it_prints_the_handoff_with_its_path_the_branch_and_the_tree(self):
        handoff = write(self.project, ".gemba/sessions/2026-11-01T17-55-03.md", "# Session\n\n## Next step\nFinish it.\n")
        write(self.project, "pending.txt", "x")
        code, out, err = context(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("Handoff: " + handoff, out)
        self.assertIn("## Next step\nFinish it.", out)
        self.assertIn("Branch: develop", out)
        self.assertIn("?? pending.txt", out)

    def test_a_clean_tree_says_so(self):
        write(self.project, ".gemba/sessions/2026-11-01T17-55-03.md")
        git(self.project, "add", ".")
        git(self.project, "commit", "-q", "-m", "handoff")
        self.assertIn("Working tree: clean", context(self.project)[1])

    def test_without_a_handoff_it_says_so_and_still_gives_the_branch_and_the_tree(self):
        code, out, err = context(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("No handoff in .gemba/sessions.", out)
        self.assertIn("Branch: develop", out)

    def test_a_handoff_that_cannot_be_read_says_so_and_still_gives_the_branch(self):
        path = os.path.join(self.project, ".gemba/sessions/2026-11-01T17-55-03.md")
        os.makedirs(os.path.dirname(path))
        with open(path, "wb") as f:
            f.write(b"# Session \xff\xfe\n")
        code, out, err = context(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("Handoff unreadable: " + path, out)
        self.assertIn("Branch: develop", out)

    def test_a_status_that_fails_is_not_reported_as_a_clean_tree(self):
        write(self.project, ".gemba/sessions/2026-11-01T17-55-03.md")
        with open(os.path.join(self.project, ".git", "index"), "wb") as f:
            f.write(b"not an index")
        code, out, err = context(self.project)
        self.assertEqual(code, 0, err)
        self.assertIn("Branch: develop", out)
        self.assertIn("Working tree: unknown", out)
        self.assertNotIn("Working tree: clean", out)

    def test_outside_a_repository_it_says_so_instead_of_failing(self):
        folder = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(subprocess.run, ["rm", "-rf", folder])
        code, out, err = context(folder)
        self.assertEqual(code, 0, err)
        self.assertIn("No handoff in .gemba/sessions.", out)
        self.assertIn("Not a git repository.", out)


if __name__ == "__main__":
    unittest.main()
