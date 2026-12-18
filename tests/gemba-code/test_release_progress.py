import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "skills", "release", "scripts", "release_progress.py")
BRANCH = "task/TALLER-41-release-taller-v0-3-0"
BUMP = "chore: bump the version to v0.3.0"


def git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


class Repo:
    """A repository with `main` and `develop` pushed to a bare `origin`."""

    def __init__(self, folder):
        self.path = os.path.join(folder, "repo")
        remote = os.path.join(folder, "origin.git")
        subprocess.run(["git", "init", "-q", "--bare", remote], check=True)
        os.makedirs(self.path)
        git(self.path, "init", "-q", "-b", "main")
        git(self.path, "config", "user.email", "test@example.com")
        git(self.path, "config", "user.name", "test")
        git(self.path, "remote", "add", "origin", remote)
        self.commit("Initial commit")
        git(self.path, "branch", "develop")
        git(self.path, "push", "-q", "origin", "main", "develop")

    def commit(self, message):
        git(self.path, "commit", "-q", "--allow-empty", "-m", message)

    def branch(self):
        git(self.path, "switch", "-q", "-c", BRANCH, "develop")

    def bump(self, message=BUMP):
        self.commit(message)

    def integrate(self):
        git(self.path, "switch", "-q", "develop")
        git(self.path, "merge", "-q", "--no-ff", "--no-edit", BRANCH)
        git(self.path, "branch", "-q", "-d", BRANCH)

    def merge_main(self):
        git(self.path, "switch", "-q", "main")
        git(self.path, "merge", "-q", "--no-ff", "--no-edit", "develop")

    def push_main(self):
        git(self.path, "push", "-q", "origin", "main")

    def tag(self, name="v0.3.0"):
        git(self.path, "tag", "-a", name, "-m", name)
        git(self.path, "push", "-q", "origin", name)

    def progress(self, *flags):
        out = subprocess.run(
            [sys.executable, SCRIPT, self.path, "--branch", BRANCH, "--version", "0.3.0", "--tag", "v0.3.0", *flags],
            capture_output=True, text=True, check=True,
        )
        return json.loads(out.stdout)


def states(result):
    return {step["name"]: step["state"] for step in result["steps"]}


class ReleaseProgress(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.repo = Repo(self.folder.name)

    def tearDown(self):
        self.folder.cleanup()

    def test_nothing_done_starts_at_the_branch(self):
        result = self.repo.progress()
        self.assertEqual([s["name"] for s in result["steps"]], ["branch", "bump", "develop", "main", "main_pushed", "tag"])
        self.assertEqual(result["next"], "branch")

    def test_a_branch_without_the_bump_goes_on_with_the_bump(self):
        self.repo.branch()
        result = self.repo.progress()
        self.assertEqual(states(result)["branch"], "done")
        self.assertEqual(result["next"], "bump")

    def test_a_bump_not_integrated_goes_on_with_develop(self):
        self.repo.branch()
        self.repo.bump()
        self.assertEqual(self.repo.progress()["next"], "develop")

    def test_an_integrated_branch_goes_on_with_main_even_once_deleted(self):
        self.repo.branch()
        self.repo.bump()
        self.repo.integrate()
        result = self.repo.progress()
        self.assertEqual(states(result)["branch"], "done")
        self.assertEqual(result["next"], "main")

    def test_main_merged_but_not_pushed_goes_on_with_the_push(self):
        self.repo.branch()
        self.repo.bump()
        self.repo.integrate()
        self.repo.merge_main()
        self.assertEqual(self.repo.progress()["next"], "main_pushed")

    def test_main_pushed_goes_on_with_the_tag(self):
        self.repo.branch()
        self.repo.bump()
        self.repo.integrate()
        self.repo.merge_main()
        self.repo.push_main()
        self.assertEqual(self.repo.progress()["next"], "tag")

    def test_every_git_step_done_has_no_next(self):
        self.repo.branch()
        self.repo.bump()
        self.repo.integrate()
        self.repo.merge_main()
        self.repo.push_main()
        self.repo.tag()
        result = self.repo.progress()
        self.assertTrue(all(step["state"] == "done" for step in result["steps"]))
        self.assertIsNone(result["next"])

    def test_a_tag_only_local_is_pending(self):
        self.repo.branch()
        self.repo.bump()
        self.repo.integrate()
        self.repo.merge_main()
        self.repo.push_main()
        git(self.repo.path, "tag", "v0.3.0")
        self.assertEqual(self.repo.progress()["next"], "tag")

    def test_a_pull_request_merge_counts_as_integrated(self):
        self.repo.branch()
        self.repo.bump()
        git(self.repo.path, "switch", "-q", "develop")
        git(self.repo.path, "merge", "-q", "--no-ff", "-m", f"Merge pull request #7 from acme/{BRANCH}", BRANCH)
        self.assertEqual(self.repo.progress()["next"], "main")

    def test_the_bump_is_found_by_the_message_of_the_plan(self):
        self.repo.branch()
        self.repo.bump("chore(package): bump the version to v0.3.0")
        result = self.repo.progress("--bump-message", "chore(package): bump the version to v0.3.0")
        self.assertEqual(states(result)["bump"], "done")
        self.assertEqual(result["next"], "develop")

    def test_a_bump_with_another_message_is_not_the_bump_of_the_plan(self):
        self.repo.branch()
        self.repo.bump()
        result = self.repo.progress("--bump-message", "chore(manifest): bump shop-code to v0.3.0")
        self.assertEqual(result["next"], "bump")

    def test_without_a_bump_the_step_is_left_out(self):
        self.repo.branch()
        self.repo.commit("docs: save the release plan")
        self.repo.integrate()
        result = self.repo.progress("--no-bump")
        self.assertNotIn("bump", states(result))
        self.assertEqual(result["next"], "main")

    def test_without_a_branch_it_starts_at_main(self):
        git(self.repo.path, "switch", "-q", "develop")
        self.repo.commit("feat: something new")
        result = self.repo.progress("--no-branch")
        self.assertEqual([s["name"] for s in result["steps"]], ["main", "main_pushed", "tag"])
        self.assertEqual(result["next"], "main")


if __name__ == "__main__":
    unittest.main()
