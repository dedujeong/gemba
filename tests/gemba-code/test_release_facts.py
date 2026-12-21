import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
SCRIPT = os.path.join(ROOT, "skills", "release", "scripts", "release_facts.py")

INLINE = "on:\n  push:\n    branches: [main]\n  workflow_dispatch:\njobs: {}\n"
BLOCK = "on:\n  push:\n    branches:\n      - develop\n      - main\njobs: {}\n"
ANY_BRANCH = "on: push\njobs: {}\n"
SCHEDULE = "on:\n  schedule:\n    - cron: '0 8 * * *'\njobs: {}\n"
OTHER_BRANCH = "on:\n  push:\n    branches: [develop]\njobs: {}\n"
STEP_PUSH = "on:\n  pull_request:\njobs:\n  build:\n    steps:\n      - uses: docker/build-push-action@v6\n        with:\n          push: true\n"
TAGS_ONLY = "on:\n  push:\n    tags: ['v*']\njobs: {}\n"
IGNORES_MAIN = "on:\n  push:\n    branches-ignore: [main]\njobs: {}\n"
BLANK_LINE = "on:\n\n  push:\n    branches: [develop]\njobs: {}\n"


def facts(files):
    with tempfile.TemporaryDirectory() as repo:
        for path, text in files.items():
            full = os.path.join(repo, path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8") as f:
                f.write(text)
        out = subprocess.run([sys.executable, SCRIPT, repo], capture_output=True, text=True, check=True)
        return json.loads(out.stdout)


def claude_md(section):
    return "## Gemba\n\n- Jira Project: X\n\n" + section + "\n## Other\n\n- `not/checked.txt`\n"


class ReleaseSection(unittest.TestCase):
    def test_a_repository_without_claude_md_has_no_section(self):
        self.assertIsNone(facts({"README.md": "x"})["section"])

    def test_a_claude_md_without_release_has_no_section(self):
        self.assertIsNone(facts({"CLAUDE.md": claude_md("")})["section"])

    def test_the_section_is_read_up_to_the_next_heading(self):
        section = "## Release\n\n- Version: `package.json`.\n- Tag: `vX.Y.Z`.\n"
        result = facts({"CLAUDE.md": claude_md(section), "package.json": "{}"})
        self.assertIn("- Version: `package.json`.", result["section"])
        self.assertNotIn("not/checked.txt", result["section"])
        self.assertEqual(result["missing"], [])

    def test_a_path_the_section_names_that_does_not_exist_is_missing(self):
        section = "## Release\n\n- Version: `package.json`.\n- Deploy: `.github/workflows/deploy.yml`, on push to `main`.\n"
        result = facts({"CLAUDE.md": claude_md(section), "package.json": "{}"})
        self.assertEqual(result["missing"], [".github/workflows/deploy.yml"])

    MESA = ("## Release\n\n- Version: `package.json`.\n- Deploy: `.github/workflows/deploy.yml`, on push to `main`.\n"
            "- Check: the run of `deploy.yml` on `main` ends green.\n")

    def test_a_bare_name_of_a_path_the_section_names_is_not_missing(self):
        result = facts({"CLAUDE.md": claude_md(self.MESA), "package.json": "{}",
                        ".github/workflows/deploy.yml": "on: push\n"})
        self.assertEqual(result["missing"], [])

    def test_only_the_full_path_is_missing_when_it_does_not_exist(self):
        result = facts({"CLAUDE.md": claude_md(self.MESA), "package.json": "{}"})
        self.assertEqual(result["missing"], [".github/workflows/deploy.yml"])

    def test_a_bare_name_of_no_path_of_the_section_is_still_looked_for_at_the_root(self):
        result = facts({"CLAUDE.md": claude_md(self.MESA), ".github/workflows/deploy.yml": "on: push\n"})
        self.assertEqual(result["missing"], ["package.json"])

    def test_code_that_is_not_a_path_is_not_checked(self):
        section = "## Release\n\n- Tag: `vX.Y.Z`, with `claude plugin tag <plugin> --push`.\n- Deploy: none, on `main`.\n"
        self.assertEqual(facts({"CLAUDE.md": claude_md(section)})["missing"], [])


class DeployOnMain(unittest.TestCase):
    def workflows(self, **files):
        return facts({os.path.join(".github", "workflows", name): text for name, text in files.items()})["deploy_on_main"]

    def test_a_repository_without_workflows_has_none(self):
        self.assertEqual(facts({"README.md": "x"})["deploy_on_main"], [])

    def test_a_push_to_main_on_one_line_counts(self):
        self.assertEqual(self.workflows(**{"deploy.yml": INLINE}), [".github/workflows/deploy.yml"])

    def test_a_push_to_main_in_a_block_list_counts(self):
        self.assertEqual(self.workflows(**{"ship.yaml": BLOCK}), [".github/workflows/ship.yaml"])

    def test_a_push_with_no_branch_filter_counts(self):
        self.assertEqual(self.workflows(**{"ci.yml": ANY_BRANCH}), [".github/workflows/ci.yml"])

    def test_a_schedule_or_another_branch_does_not_count(self):
        self.assertEqual(self.workflows(**{"backup.yml": SCHEDULE, "dev.yml": OTHER_BRANCH}), [])

    def test_a_push_key_outside_on_does_not_count(self):
        self.assertEqual(self.workflows(**{"ci.yml": STEP_PUSH}), [])

    def test_a_push_of_tags_only_does_not_count(self):
        self.assertEqual(self.workflows(**{"publish.yml": TAGS_ONLY}), [])

    def test_a_push_that_ignores_main_does_not_count(self):
        self.assertEqual(self.workflows(**{"dev.yml": IGNORES_MAIN}), [])

    def test_a_blank_line_before_push_keeps_its_branch_filter(self):
        self.assertEqual(self.workflows(**{"dev.yml": BLANK_LINE}), [])

    def test_every_workflow_on_main_is_listed(self):
        self.assertEqual(
            self.workflows(**{"deploy.yml": INLINE, "ship.yaml": BLOCK, "backup.yml": SCHEDULE}),
            [".github/workflows/deploy.yml", ".github/workflows/ship.yaml"],
        )


class Plugins(unittest.TestCase):
    def test_a_repository_without_plugins_has_none(self):
        self.assertEqual(facts({"package.json": "{}"})["plugins"], [])

    def test_every_plugin_manifest_is_listed(self):
        result = facts({
            "gemba-code/.claude-plugin/plugin.json": "{}",
            "gemba-product/.claude-plugin/plugin.json": "{}",
            ".claude-plugin/marketplace.json": "{}",
        })
        self.assertEqual(result["plugins"], [
            "gemba-code/.claude-plugin/plugin.json",
            "gemba-product/.claude-plugin/plugin.json",
        ])

    def test_a_plugin_at_the_root_is_listed(self):
        self.assertEqual(facts({".claude-plugin/plugin.json": "{}"})["plugins"], [".claude-plugin/plugin.json"])

    def test_manifests_inside_dependencies_are_left_out(self):
        result = facts({"node_modules/x/.claude-plugin/plugin.json": "{}", ".git/y/.claude-plugin/plugin.json": "{}"})
        self.assertEqual(result["plugins"], [])


if __name__ == "__main__":
    unittest.main()
