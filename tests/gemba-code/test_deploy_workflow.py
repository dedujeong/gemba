"""The deploy workflow of this repository, in the format of every project with Gemba: on each push to main it runs
both suites and validates both plugins, and a failure in any step leaves it red."""
import json
import os
import re
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORKFLOW = os.path.join(REPO, ".github", "workflows", "deploy.yml")
FACTS = os.path.join(REPO, "gemba-code", "skills", "release", "scripts", "release_facts.py")


def workflow():
    with open(WORKFLOW, encoding="utf-8") as f:
        return f.read()


def facts():
    out = subprocess.run([sys.executable, FACTS, REPO], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


class TheDeployWorkflowRunsOnEveryPushToMain(unittest.TestCase):
    def test_it_is_the_one_workflow_that_runs_on_a_push_to_main(self):
        self.assertEqual(facts()["deploy_on_main"], [".github/workflows/deploy.yml"])

    def test_it_follows_the_format_of_the_projects_with_gemba(self):
        text = workflow()
        for line in ("name: Deploy", "run-name: Deploy", "workflow_dispatch:", "contents: read", "group: deploy",
                     "cancel-in-progress: false", "if: github.ref_name == 'main'"):
            with self.subTest(line=line):
                self.assertIn(line, text)


class ItChecksBothPlugins(unittest.TestCase):
    def test_it_runs_both_suites(self):
        for folder in ("tests/gemba-code", "tests/gemba-product"):
            with self.subTest(folder=folder):
                self.assertRegex(workflow(), r"run: python3? -m unittest discover -s %s -p 'test_\*\.py'" % folder)

    def test_it_validates_both_plugins(self):
        self.assertIn("npm install -g @anthropic-ai/claude-code", workflow())
        for plugin in ("gemba-code", "gemba-product"):
            with self.subTest(plugin=plugin):
                self.assertIn("run: claude plugin validate --strict ./%s" % plugin, workflow())

    def test_no_step_ignores_a_failure(self):
        self.assertNotIn("continue-on-error", workflow())
        self.assertFalse(re.search(r"\|\|\s*(true|:)", workflow()))


class TheReleasePlanPointsToIt(unittest.TestCase):
    """release follows the saved plan without reading the repository again, so the plan names the workflow and how
    the deploy is checked, as Mesa's does."""

    def test_the_plan_names_the_workflow_and_its_check(self):
        found = facts()
        self.assertIn("- Deploy: `.github/workflows/deploy.yml`, on push to `main`.", found["section"])
        self.assertIn("- Check: the run of `.github/workflows/deploy.yml` on `main` ends green.", found["section"])
        self.assertEqual(found["missing"], [])


if __name__ == "__main__":
    unittest.main()
