"""The git hook that setup installs: it checks the rules of the method only when git runs under a `claude` process."""
import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import tempfile
import time
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
HOOK = os.path.join(ROOT, "skills", "setup", "scripts", "git_hook.py")
INSTALLER = os.path.join(ROOT, "skills", "setup", "scripts", "install_git_hooks.py")

IDENTITY = {"GIT_AUTHOR_NAME": "Maintainer", "GIT_AUTHOR_EMAIL": "maintainer@example.com",
            "GIT_COMMITTER_NAME": "Maintainer", "GIT_COMMITTER_EMAIL": "maintainer@example.com"}
GEMBA = "## Gemba\n\n- Jira Project: ABC\n- Integration: merge\n- Language: es-MX\n"


def git(folder, *args):
    result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True,
                            env={**os.environ, **IDENTITY})
    return result.stdout.strip()


def plain(folder, *args):
    """git with the hooks turned off, for what a test prepares rather than checks."""
    return git(folder, "-c", "core.hooksPath=/dev/null", *args)


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Repository(unittest.TestCase):
    """A repository with main, develop and a work branch, the hooks installed, and a fake `claude` to run git under."""

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.folder)
        self.repo = os.path.join(self.folder, "repo")
        os.mkdir(self.repo)
        bin_folder = os.path.join(self.folder, "bin")
        os.mkdir(bin_folder)
        self.claude = os.path.join(bin_folder, "claude")
        os.symlink("/bin/sh", self.claude)
        git(self.repo, "init", "-q", "-b", "main")
        with open(os.path.join(self.repo, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(GEMBA)
        git(self.repo, "add", "CLAUDE.md")
        git(self.repo, "commit", "-q", "-m", "initial commit")
        git(self.repo, "branch", "develop")
        git(self.repo, "switch", "-q", "-c", "story/ABC-1-a-story", "develop")
        self.install()

    def install(self):
        load(INSTALLER).install(self.repo)

    def agent(self, command):
        """Run a shell command under the fake `claude` process, as the agent would."""
        return subprocess.run([self.claude, "-c", command], cwd=self.repo, capture_output=True, text=True,
                              env={**os.environ, **IDENTITY})

    def person(self, command):
        """Run a shell command detached from every ancestor, as the person's own terminal would."""
        out = os.path.join(self.folder, "person.out")
        done = os.path.join(self.folder, "person.done")
        for path in (out, done):
            if os.path.exists(path):
                os.remove(path)
        script = f"({command}) > {out} 2>&1; echo $? > {done}.tmp; mv {done}.tmp {done}"
        subprocess.run(["setsid", "sh", "-c", f"sh -c '{script}' &"], cwd=self.repo,
                       env={**os.environ, **IDENTITY}, check=True)
        for _ in range(200):
            if os.path.exists(done):
                break
            time.sleep(0.05)
        with open(done, encoding="utf-8") as f:
            code = int(f.read())
        with open(out, encoding="utf-8") as f:
            return code, f.read()

    def tip(self, ref="HEAD"):
        return git(self.repo, "log", "-1", "--format=%s", ref)


class AnAgentCommitWithABrokenMessage(Repository):
    def test_is_denied_with_the_rule_however_it_is_written(self):
        for command in ('git commit -q --allow-empty -m "bad message"',
                        'git commit -q --allow-empty --no-verify -m "bad message"',
                        'env -u CLAUDECODE git commit -q --allow-empty -m "bad message"',
                        "bash -c 'git commit -q --allow-empty -m \"bad message\"'"):
            result = self.agent(command)
            self.assertNotEqual(result.returncode, 0, command)
            self.assertIn("Gemba rule (commits)", result.stderr, command)
            self.assertEqual(self.tip(), "initial commit", command)

    def test_a_body_is_denied(self):
        result = self.agent('git commit -q --allow-empty -m "feat: add a thing" -m "a body"')
        self.assertIn("more than one line", result.stderr)
        self.assertEqual(self.tip(), "initial commit")

    def test_a_jira_key_is_denied(self):
        result = self.agent('git commit -q --allow-empty -m "feat: add ABC-1 a thing"')
        self.assertIn("Jira key", result.stderr)

    def test_a_valid_message_passes(self):
        result = self.agent('git commit -q --allow-empty -m "feat(hooks): add a thing"')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.tip(), "feat(hooks): add a thing")

    def test_a_fixup_passes(self):
        self.agent('git commit -q --allow-empty -m "feat: add a thing"')
        result = self.agent('git commit -q --allow-empty --fixup HEAD')
        self.assertEqual(result.returncode, 0, result.stderr)


class WhereTheProjectIsFound(Repository):
    def bad_commit(self):
        tree = git(self.repo, "rev-parse", "HEAD^{tree}")
        return git(self.repo, "commit-tree", tree, "-p", "HEAD", "-m", "bad message")

    def test_a_push_into_the_repository_itself_is_checked(self):
        plain(self.repo, "branch", "story/ABC-2-other", "develop")
        result = self.agent(f"git push -q . {self.bad_commit()}:refs/heads/story/ABC-2-other")
        self.assertIn("Gemba rule (commits)", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "story/ABC-2-other"), git(self.repo, "rev-parse", "develop"))


class ThePersonsOwnCommit(Repository):
    def test_is_not_checked(self):
        code, output = self.person('git commit -q --allow-empty -m "bad message"')
        self.assertEqual(code, 0, output)
        self.assertEqual(self.tip(), "bad message")


class AProjectWithoutTheGembaBlock(Repository):
    def test_is_not_checked(self):
        os.remove(os.path.join(self.repo, "CLAUDE.md"))
        result = self.agent('git commit -q --allow-empty -m "bad message"')
        self.assertEqual(result.returncode, 0, result.stderr)


class DevelopAndMain(Repository):
    def setUp(self):
        super().setUp()
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        plain(self.repo, "switch", "-q", "develop")

    def assert_denied(self, command, ref="develop"):
        before = git(self.repo, "rev-parse", ref)
        result = self.agent(command)
        self.assertIn("Gemba rule (branches)", result.stderr, command)
        self.assertEqual(git(self.repo, "rev-parse", ref), before, command)

    def test_a_commit_on_develop_is_denied(self):
        self.assert_denied('git commit -q --allow-empty -m "feat: add a thing"')

    def test_a_commit_on_main_is_denied(self):
        plain(self.repo, "switch", "-q", "main")
        self.assert_denied('git commit -q --allow-empty -m "feat: add a thing"', "main")

    def test_a_reset_of_develop_is_denied(self):
        self.assert_denied("git reset -q --hard story/ABC-1-a-story")

    def test_a_fast_forward_of_develop_is_denied(self):
        self.assert_denied("git merge -q --ff-only story/ABC-1-a-story")

    def test_the_commit_of_a_squash_merge_is_denied(self):
        plain(self.repo, "merge", "-q", "--squash", "story/ABC-1-a-story")
        self.assert_denied('git commit -q --allow-empty -m "feat: add a thing"')

    def test_a_cherry_pick_onto_develop_is_denied(self):
        self.assert_denied("git cherry-pick --allow-empty story/ABC-1-a-story")

    def test_a_merge_no_ff_of_a_work_branch_passes(self):
        result = self.agent("git merge -q --no-ff --no-edit story/ABC-1-a-story")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.tip("develop"), "Merge branch 'story/ABC-1-a-story' into develop")

    def test_a_merge_no_ff_of_develop_into_main_passes(self):
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-1-a-story")
        plain(self.repo, "switch", "-q", "main")
        result = self.agent("git merge -q --no-ff --no-edit develop")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.tip("main"), "Merge branch 'develop'")

    def test_a_merge_into_develop_with_its_own_message_is_denied(self):
        self.assert_denied('git merge -q --no-ff story/ABC-1-a-story -m "feat: export csv"')

    def test_a_merge_of_a_work_branch_straight_into_main_is_denied(self):
        plain(self.repo, "switch", "-q", "main")
        self.assert_denied("git merge -q --no-ff --no-edit story/ABC-1-a-story", "main")

    def test_catching_up_with_its_remote_branch_passes(self):
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-1-a-story")
        merged = git(self.repo, "rev-parse", "develop")
        plain(self.repo, "update-ref", "refs/remotes/origin/develop", merged)
        plain(self.repo, "reset", "-q", "--hard", "HEAD~1")
        result = self.agent("git merge -q --ff-only origin/develop")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "develop"), merged)


class WorkBranches(Repository):
    def setUp(self):
        super().setUp()
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        plain(self.repo, "switch", "-q", "develop")
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-1-a-story")
        plain(self.repo, "switch", "-q", "-c", "story/ABC-2-unmerged")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add another thing")
        plain(self.repo, "switch", "-q", "develop")

    def exists(self, name):
        return bool(git(self.repo, "rev-parse", "-q", "--verify", f"refs/heads/{name}"))

    def test_a_branch_with_a_wrong_name_is_denied(self):
        result = self.agent("git switch -q -c wrong-name develop")
        self.assertIn("Gemba rule (branches)", result.stderr)
        self.assertFalse(self.exists("wrong-name"))

    def test_a_branch_created_from_main_is_denied(self):
        result = self.agent("git switch -q -c story/ABC-3-from-main main")
        self.assertIn("Gemba rule (branches)", result.stderr)
        self.assertFalse(self.exists("story/ABC-3-from-main"))

    def test_the_forced_deletion_of_an_unmerged_work_branch_passes(self):
        # Cancelling an issue deletes its branch without merging it; the plugin's hook asks the maintainer first.
        result = self.agent("git branch -q -D story/ABC-2-unmerged")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.exists("story/ABC-2-unmerged"))

    def test_the_deletion_of_develop_is_denied(self):
        plain(self.repo, "switch", "-q", "main")
        result = self.agent("git branch -q -D develop")
        self.assertIn("Gemba rule (branches)", result.stderr)
        self.assertTrue(self.exists("develop"))

    def test_a_branch_from_develop_passes(self):
        result = self.agent("git switch -q -c story/ABC-3-a-story develop")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.exists("story/ABC-3-a-story"))

    def test_a_branch_taken_back_from_its_remote_copy_passes(self):
        remote = os.path.join(self.folder, "remote.git")
        plain(self.folder, "init", "-q", "--bare", remote)
        plain(self.repo, "remote", "add", "origin", remote)
        plain(self.repo, "push", "-q", "origin", "story/ABC-2-unmerged")
        plain(self.repo, "branch", "-q", "-D", "story/ABC-2-unmerged")
        result = self.agent("git switch -q story/ABC-2-unmerged")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.exists("story/ABC-2-unmerged"))

    def test_the_worktree_of_a_spike_passes(self):
        path = os.path.join(self.folder, "spike")
        result = self.agent(f"git worktree add -q -b spike/ABC-4-a-question {path} develop")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.exists("spike/ABC-4-a-question"))

    def test_the_deletion_of_a_merged_branch_passes(self):
        result = self.agent("git branch -q -d story/ABC-1-a-story")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.exists("story/ABC-1-a-story"))

    def test_the_forced_deletion_of_a_spike_passes(self):
        plain(self.repo, "switch", "-q", "-c", "spike/ABC-5-a-question")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "test: try a thing")
        plain(self.repo, "switch", "-q", "develop")
        result = self.agent("git branch -q -D spike/ABC-5-a-question")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.exists("spike/ABC-5-a-question"))


class RewritesOfAWorkBranch(Repository):
    def setUp(self):
        super().setUp()
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        plain(self.repo, "commit", "-q", "--allow-empty", "--fixup", "HEAD")
        plain(self.repo, "switch", "-q", "-c", "story/ABC-2-other", "develop")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add another thing")
        plain(self.repo, "switch", "-q", "develop")
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-2-other")
        plain(self.repo, "switch", "-q", "story/ABC-1-a-story")

    def test_a_rebase_that_moves_the_branch_off_its_base_is_denied(self):
        before = git(self.repo, "rev-parse", "story/ABC-1-a-story")
        result = self.agent("git rebase -q develop")
        self.assertIn("Gemba rule (history)", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "story/ABC-1-a-story"), before)

    def test_an_amend_of_a_pushed_commit_is_denied(self):
        remote = os.path.join(self.folder, "remote.git")
        plain(self.folder, "init", "-q", "--bare", remote)
        plain(self.repo, "remote", "add", "origin", remote)
        plain(self.repo, "push", "-q", "origin", "story/ABC-1-a-story")
        before = git(self.repo, "rev-parse", "story/ABC-1-a-story")
        result = self.agent('git commit -q --allow-empty --amend -m "feat: add it again"')
        self.assertIn("Gemba rule (history)", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "story/ABC-1-a-story"), before)

    def test_the_rebase_that_keeps_the_base_passes(self):
        result = self.agent("GIT_SEQUENCE_EDITOR=: git rebase -q -i --keep-base --autosquash develop")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.tip(), "feat: add a thing")

    def test_an_amend_of_an_unpushed_commit_passes(self):
        result = self.agent('git commit -q --allow-empty --amend -m "feat: add it again"')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.tip(), "feat: add it again")


def write_gemba(repo, integration):
    """The Gemba block with another Integration line; None leaves the line out."""
    block = GEMBA.replace("- Integration: merge\n", "" if integration is None else f"- Integration: {integration}\n")
    with open(os.path.join(repo, "CLAUDE.md"), "w", encoding="utf-8") as f:
        f.write(block)


class PushRepository(Repository):
    """A repository in pull request mode with a remote that has main, develop, the work branch and two version tags."""

    def setUp(self):
        super().setUp()
        write_gemba(self.repo, "pull request")
        self.remote = os.path.join(self.folder, "remote.git")
        plain(self.folder, "init", "-q", "--bare", self.remote)
        plain(self.repo, "remote", "add", "origin", self.remote)
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        plain(self.repo, "tag", "v1.2.3", "main")
        plain(self.repo, "tag", "gemba-code--v1.2.3", "main")
        plain(self.repo, "push", "-q", "origin", "main", "develop", "story/ABC-1-a-story", "v1.2.3", "gemba-code--v1.2.3")

    def remote_tip(self, ref):
        return git(self.remote, "rev-parse", "-q", "--verify", ref)



class APullWithRebase(Repository):
    """`git pull --rebase` replays the work branch onto what the remote develop has: it moves it off its base."""

    def setUp(self):
        super().setUp()
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        remote = os.path.join(self.folder, "remote.git")
        plain(self.folder, "init", "-q", "--bare", remote)
        plain(self.repo, "remote", "add", "origin", remote)
        plain(self.repo, "push", "-q", "origin", "main", "develop")
        other = os.path.join(self.folder, "other")
        plain(self.folder, "clone", "-q", "-b", "develop", remote, other)
        plain(other, "switch", "-q", "-c", "story/ABC-2-other")
        plain(other, "commit", "-q", "--allow-empty", "-m", "feat: add another thing")
        plain(other, "switch", "-q", "develop")
        plain(other, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-2-other")
        plain(other, "push", "-q", "origin", "develop")

    def test_is_denied_when_the_remote_develop_moved_ahead(self):
        before = git(self.repo, "rev-parse", "story/ABC-1-a-story")
        result = self.agent("git pull -q --rebase origin develop")
        self.assertIn("Gemba rule (history)", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "story/ABC-1-a-story"), before)

    def test_is_denied_when_develop_was_brought_up_to_date_first(self):
        plain(self.repo, "fetch", "-q", "origin")
        plain(self.repo, "branch", "-f", "develop", "origin/develop")
        before = git(self.repo, "rev-parse", "story/ABC-1-a-story")
        result = self.agent("git pull -q --rebase origin develop")
        self.assertIn("Gemba rule (history)", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "story/ABC-1-a-story"), before)


class AgentPushes(PushRepository):
    """Pushes in pull request mode, where a work branch is pushed for its pull request."""

    def assert_denied(self, command, ref):
        before = self.remote_tip(ref)
        result = self.agent(command)
        self.assertIn("Gemba rule (history)", result.stderr, command)
        self.assertEqual(self.remote_tip(ref), before, command)

    def test_a_force_push_that_rewrites_a_remote_branch_is_denied(self):
        plain(self.repo, "commit", "-q", "--allow-empty", "--amend", "-m", "feat: add it again")
        for command in ("git push -q --force origin story/ABC-1-a-story",
                        "git push -q --force-with-lease origin story/ABC-1-a-story"):
            self.assert_denied(command, "refs/heads/story/ABC-1-a-story")

    def test_a_plus_refspec_that_rewrites_develop_is_denied(self):
        plain(self.repo, "switch", "-q", "develop")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing on develop")
        plain(self.repo, "push", "-q", "origin", "develop")
        plain(self.repo, "reset", "-q", "--hard", "main")
        self.assert_denied("git push -q origin +develop", "refs/heads/develop")

    def test_a_work_branch_pushed_onto_the_remote_develop_is_denied(self):
        self.assert_denied("git push -q origin story/ABC-1-a-story:develop", "refs/heads/develop")

    def test_the_remote_deletion_of_a_version_tag_is_denied(self):
        self.assert_denied("git push -q origin :refs/tags/v1.2.3", "refs/tags/v1.2.3")
        self.assert_denied("git push -q origin --delete gemba-code--v1.2.3", "refs/tags/gemba-code--v1.2.3")

    def test_develop_and_main_are_not_pushed_in_pull_request_mode(self):
        for name in ("develop", "main"):
            plain(self.repo, "switch", "-q", name)
            plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-1-a-story" if name == "develop" else "develop")
            before = self.remote_tip(f"refs/heads/{name}")
            result = self.agent(f"git push -q origin {name}")
            self.assertIn("Gemba rule (integration: pull request)", result.stderr, name)
            self.assertEqual(self.remote_tip(f"refs/heads/{name}"), before, name)

    def test_the_remote_deletion_of_develop_is_denied(self):
        self.assert_denied("git push -q origin --delete develop", "refs/heads/develop")

    def test_a_push_that_adds_commits_passes(self):
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add one more thing")
        result = self.agent("git push -q origin story/ABC-1-a-story")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.remote_tip("refs/heads/story/ABC-1-a-story"), git(self.repo, "rev-parse", "HEAD"))

    def test_the_remote_deletion_of_a_work_branch_passes(self):
        result = self.agent("git push -q origin --delete story/ABC-1-a-story")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNone(self.remote_tip("refs/heads/story/ABC-1-a-story") or None)

    def test_the_persons_force_push_is_not_checked(self):
        plain(self.repo, "commit", "-q", "--allow-empty", "--amend", "-m", "feat: add it again")
        code, output = self.person("git push -q --force origin story/ABC-1-a-story")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.remote_tip("refs/heads/story/ABC-1-a-story"), git(self.repo, "rev-parse", "HEAD"))


class AgentPushesInMergeMode(PushRepository):
    """In merge mode work branches are never pushed: only develop, main and the tags of the versions."""

    def setUp(self):
        super().setUp()
        write_gemba(self.repo, "merge")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add one more thing")

    def assert_integration_denied(self, command, ref):
        before = self.remote_tip(ref)
        result = self.agent(command)
        self.assertIn("Gemba rule (integration", result.stderr, command)
        self.assertEqual(self.remote_tip(ref), before, command)
        return result

    def test_the_push_of_a_work_branch_is_denied(self):
        self.assert_integration_denied("git push -q origin story/ABC-1-a-story", "refs/heads/story/ABC-1-a-story")

    def test_the_push_of_a_work_branch_with_develop_is_denied(self):
        plain(self.repo, "switch", "-q", "develop")
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-1-a-story")
        self.assert_integration_denied("git push -q origin develop story/ABC-1-a-story", "refs/heads/develop")

    def test_develop_main_and_a_version_tag_pass(self):
        plain(self.repo, "switch", "-q", "develop")
        plain(self.repo, "merge", "-q", "--no-ff", "--no-edit", "story/ABC-1-a-story")
        plain(self.repo, "tag", "v1.3.0", "develop")
        result = self.agent("git push -q origin develop main v1.3.0")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.remote_tip("refs/heads/develop"), git(self.repo, "rev-parse", "develop"))

    def test_without_the_integration_line_the_push_of_a_work_branch_is_denied_and_names_setup(self):
        write_gemba(self.repo, None)
        result = self.assert_integration_denied("git push -q origin story/ABC-1-a-story",
                                                "refs/heads/story/ABC-1-a-story")
        self.assertIn("setup", result.stderr)

    def test_with_an_invalid_integration_the_push_of_a_work_branch_is_denied_and_names_setup(self):
        write_gemba(self.repo, "squash")
        result = self.assert_integration_denied("git push -q origin story/ABC-1-a-story",
                                                "refs/heads/story/ABC-1-a-story")
        self.assertIn("setup", result.stderr)


class ProtectedBranchesInPullRequestMode(Repository):
    """In pull request mode develop and main take only what their remote has: the maintainer merges on GitHub."""

    def setUp(self):
        super().setUp()
        write_gemba(self.repo, "pull request")
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")

    def add_remote(self):
        self.remote = os.path.join(self.folder, "remote.git")
        plain(self.folder, "init", "-q", "--bare", self.remote)
        plain(self.repo, "remote", "add", "origin", self.remote)
        plain(self.repo, "push", "-q", "origin", "main", "develop")

    def test_a_local_merge_into_develop_is_denied(self):
        self.add_remote()
        plain(self.repo, "switch", "-q", "develop")
        before = git(self.repo, "rev-parse", "develop")
        result = self.agent("git merge -q --no-ff --no-edit story/ABC-1-a-story")
        self.assertIn("Gemba rule (integration: pull request)", result.stderr)
        self.assertIn("git pull --ff-only origin develop", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "develop"), before)

    def test_a_pull_that_brings_the_remote_develop_passes(self):
        self.add_remote()
        other = os.path.join(self.folder, "other")
        plain(self.folder, "clone", "-q", "-b", "develop", self.remote, other)
        plain(other, "merge", "-q", "--no-ff", "--no-edit", "origin/main")
        plain(other, "commit", "-q", "--allow-empty", "-m", "Merge pull request #1 from someone/story/ABC-2-other")
        plain(other, "push", "-q", "origin", "develop")
        plain(self.repo, "switch", "-q", "develop")
        result = self.agent("git pull -q --no-rebase origin develop")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "develop"), git(self.remote, "rev-parse", "develop"))

    def test_without_a_remote_develop_does_not_move(self):
        plain(self.repo, "switch", "-q", "develop")
        before = git(self.repo, "rev-parse", "develop")
        result = self.agent("git merge -q --no-ff --no-edit story/ABC-1-a-story")
        self.assertIn("Gemba rule (integration: pull request)", result.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "develop"), before)


class AgentTags(Repository):
    """The agent creates only the tags of a version: `vX.Y.Z`, or `<plugin>--vX.Y.Z` in a repository of plugins."""

    def test_a_tag_that_is_not_a_version_is_denied(self):
        for name in ("demo", "v0.9"):
            result = self.agent(f"git tag {name}")
            self.assertIn("Gemba rule (history)", result.stderr, name)
            self.assertEqual(git(self.repo, "tag", "--list", name), "", name)

    def test_the_tag_of_a_version_passes(self):
        for name in ("v1.2.3", "gemba-code--v1.2.3"):
            result = self.agent(f"git tag {name} main")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(git(self.repo, "tag", "--list", name), name)

    def test_a_version_tag_is_never_moved_or_deleted(self):
        plain(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: add a thing")
        plain(self.repo, "tag", "v1.2.3", "main")
        before = git(self.repo, "rev-parse", "v1.2.3")
        for command in ("git tag -f v1.2.3 HEAD", "git tag -d v1.2.3"):
            result = self.agent(command)
            self.assertIn("Gemba rule (history)", result.stderr, command)
            self.assertEqual(git(self.repo, "rev-parse", "v1.2.3"), before, command)

    def test_a_tag_that_comes_with_a_fetch_passes(self):
        remote = os.path.join(self.folder, "remote.git")
        plain(self.folder, "init", "-q", "--bare", remote)
        plain(self.repo, "remote", "add", "origin", remote)
        plain(self.repo, "push", "-q", "origin", "main", "develop")
        other = os.path.join(self.folder, "other")
        plain(self.folder, "clone", "-q", "-b", "develop", remote, other)
        plain(other, "commit", "-q", "--allow-empty", "-m", "feat: add a thing elsewhere")
        plain(other, "tag", "old-demo")
        plain(other, "push", "-q", "origin", "develop", "old-demo")
        result = self.agent("git fetch -q --tags origin")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(git(self.repo, "tag", "--list", "old-demo"), "old-demo")


class ANewRepository(unittest.TestCase):
    def test_main_and_develop_are_created_as_setup_creates_them(self):
        folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, folder)
        repo = os.path.join(folder, "repo")
        os.mkdir(repo)
        claude = os.path.join(folder, "claude")
        os.symlink("/bin/sh", claude)
        git(repo, "init", "-q", "-b", "main")
        with open(os.path.join(repo, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write(GEMBA)
        load(INSTALLER).install(repo)
        result = subprocess.run([claude, "-c", 'git commit -q --allow-empty -m "initial commit" && git branch develop'],
                                cwd=repo, capture_output=True, text=True, env={**os.environ, **IDENTITY})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(git(repo, "rev-parse", "develop"), git(repo, "rev-parse", "main"))




class ASystemWithoutProc(unittest.TestCase):
    def test_claude_run_by_node_is_found_from_the_arguments_ps_gives(self):
        hook = load(HOOK)
        seen = []

        def run(args, **kwargs):
            seen.append(args)
            return subprocess.CompletedProcess(args, 0, stdout="  41 /usr/local/bin/node /usr/local/bin/claude --resume\n")

        hook.subprocess = type("FakeSubprocess", (), {"run": staticmethod(run)})
        parent, names = hook.ps_parent_and_names(77)
        self.assertEqual(parent, 41)
        self.assertTrue(hook.is_claude(names))


class ASystemWhereTheProcessCannotBeRead(Repository):
    def test_the_rules_are_checked_and_it_says_so(self):
        tree = git(self.repo, "rev-parse", "HEAD^{tree}")
        bad = git(self.repo, "commit-tree", tree, "-p", "HEAD", "-m", "bad message")
        hook = load(HOOK)
        hook.parent_and_names = lambda pid: None
        hook.ps_parent_and_names = lambda pid: None
        stderr = io.StringIO()
        old_cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old_cwd)
        hook.sys.argv = ["reference-transaction", "prepared"]
        hook.sys.stdin = io.StringIO(f"{git(self.repo, 'rev-parse', 'HEAD')} {bad} refs/heads/story/ABC-1-a-story\n")
        with contextlib.redirect_stderr(stderr):
            code = hook.main()
        self.assertEqual(code, 1)
        self.assertIn("could not tell which process runs git", stderr.getvalue())
        self.assertIn("Gemba rule (commits)", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
