"""The git hook that setup installs: it checks the rules of the method only when git runs under a `claude` process."""
import os
import shutil
import subprocess
import tempfile
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOK = os.path.join(ROOT, "skills", "setup", "scripts", "git_hook.py")

IDENTITY = {"GIT_AUTHOR_NAME": "Maintainer", "GIT_AUTHOR_EMAIL": "maintainer@example.com",
            "GIT_COMMITTER_NAME": "Maintainer", "GIT_COMMITTER_EMAIL": "maintainer@example.com"}
GEMBA = "## Gemba\n\n- Jira Project: ABC\n- Integration: merge\n- Language: es-MX\n"


def git(folder, *args):
    result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True,
                            env={**os.environ, **IDENTITY})
    return result.stdout.strip()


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
        hooks = os.path.join(self.repo, ".git", "hooks")
        for name in ("reference-transaction", "pre-push"):
            shutil.copy(HOOK, os.path.join(hooks, name))
            os.chmod(os.path.join(hooks, name), 0o755)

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


if __name__ == "__main__":
    unittest.main()
