import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-product")
SKILL = os.path.join(ROOT, "skills", "version-close", "SKILL.md")


def skill():
    with open(SKILL, encoding="utf-8") as f:
        return f.read()


def section(text, heading):
    """The body of a `## <heading>` section, up to the next `## ` heading."""
    parts = text.split("## " + heading)
    return parts[1].split("\n## ")[0] if len(parts) > 1 else ""


class VersionCloseChecksTheOpenIssues(unittest.TestCase):
    def test_the_skill_is_named_version_close(self):
        self.assertRegex(skill(), r"(?m)^name: version-close$")

    def test_it_searches_the_issues_of_the_fix_version_outside_done_or_cancelled(self):
        text = section(skill(), "2. Check the issues")
        self.assertIn('fixVersion = "<version>" AND status NOT IN (Done, Cancelled)', text)

    def test_the_release_task_never_counts_as_open_work(self):
        text = section(skill(), "2. Check the issues")
        self.assertIn("Leave out the release Task of the version", text)

    def test_when_an_issue_is_left_it_does_not_close_and_names_each_open_one(self):
        text = section(skill(), "2. Check the issues")
        self.assertIn("do not close the version", text)
        self.assertIn("List each one on its own line, as a link with its summary and status", text)

    def test_when_none_is_left_it_says_no_issue_keeps_the_version_open(self):
        self.assertIn("no issue keeps the version open", section(skill(), "2. Check the issues"))


class VersionCloseHandsLearnTheRealTime(unittest.TestCase):
    def step(self):
        return section(skill(), "3. Hand the facts to learn")

    def test_the_totals_come_from_the_script_with_the_issues_saved_to_a_file(self):
        text = self.step()
        self.assertIn("python3 ${CLAUDE_PLUGIN_ROOT}/scripts/time_totals.py <file>", text)
        self.assertNotIn("with a tool (Bash)", text)

    def test_it_reads_the_issues_with_their_estimate_and_time_spent(self):
        text = self.step()
        self.assertIn('project = <Jira Project> AND fixVersion = "<version>"', text)
        self.assertIn("original estimate and time spent", text)

    def test_the_delivered_issues_are_the_done_ones_and_the_cancelled_are_listed_apart(self):
        text = self.step()
        self.assertIn("The delivered ones are those in Done", text)
        self.assertIn("listed apart and its estimate does not enter the totals", text)

    def test_the_release_task_is_listed_apart_while_it_is_not_done(self):
        text = self.step()
        self.assertIn("release Task", text)
        self.assertIn("pending", text)

    def test_it_hands_a_table_with_the_estimate_and_the_time_of_each_delivered_issue(self):
        text = self.step()
        self.assertIn("each with its original estimate and the time recorded in its worklogs", text)
        self.assertIn("`none`", text)

    def test_the_totals_are_never_added_from_memory_and_give_both_totals(self):
        text = self.step()
        self.assertIn("Never add them from memory", text)
        self.assertIn("give both totals", text)

    def test_it_says_which_issues_each_total_leaves_out_and_what_the_ratio_is_over(self):
        text = self.step()
        self.assertIn("lists apart the issues without estimate and the ones without time", text)
        self.assertIn("the time of the first and the estimate of the second still enter their totals", text)
        self.assertIn("the ratio is calculated only over the issues that have both", text)
        self.assertNotIn("leaves it out of the totals", text)

    def test_it_tells_the_maintainer_that_story_map_takes_it_from_there(self):
        self.assertIn("`story-map` skill takes it from here", self.step())


class VersionCloseKeepsTheStoryMapAsItIs(unittest.TestCase):
    def test_it_says_it_changes_no_color_of_the_story_map(self):
        self.assertIn("It changes no color of the Story Map", skill())

    def test_it_never_writes_to_the_board(self):
        text = skill()
        for write in ("updateConfluenceContent", "update_elements_svg", "#f0f1f2"):
            with self.subTest(write=write):
                self.assertNotIn(write, text)


class VersionCloseChecksTheStoryMap(unittest.TestCase):
    def test_it_checks_the_story_map_with_story_map_before_handing_the_facts(self):
        text = section(skill(), "2. Check the issues")
        self.assertIn("check the Story Map against the version with `story-map`", text)
        self.assertIn("its section 11, Check the board against the open version", text)
        self.assertIn("before the facts of step 3", text)

    def test_it_runs_the_check_only_when_no_issue_is_left(self):
        text = section(skill(), "2. Check the issues")
        self.assertLess(text.index("no issue keeps the version open"), text.index("check the Story Map"))

    def test_it_leaves_the_comparison_to_story_map(self):
        self.assertNotIn("compare_story_map", skill())

    def test_the_intro_no_longer_says_it_only_reads_jira(self):
        self.assertNotIn("It only reads Jira", skill())

    def test_a_patch_version_skips_the_check(self):
        text = section(skill(), "2. Check the issues")
        self.assertIn("A patch version, whose third number is not 0, skips this check", text)


class VersionCloseLeavesPublishingToGembaCode(unittest.TestCase):
    def test_it_points_the_publication_to_gemba_codes_release(self):
        text = skill()
        self.assertIn("Publishing the version is Gemba Code's `release`", text)
        self.assertNotIn("Gemba Code's `version-close`", text)

    def test_it_runs_no_git_or_github_command(self):
        text = skill()
        self.assertIsNone(re.search(r"\b(git|gh) [a-z]", text))
        self.assertNotIn("claude plugin tag", text)

    def test_its_description_does_not_promise_the_publication(self):
        description = next(line for line in skill().splitlines() if line.startswith("description:"))
        for word in ("merge", "tag", "GitHub", "publish"):
            with self.subTest(word=word):
                self.assertNotIn(word, description)

    def test_the_readme_says_publishing_is_gemba_codes(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            bullet = next(line for line in f if line.startswith("- `version-close`"))
        self.assertIn("`release` de Gemba Code", bullet)
        self.assertIn("publica", bullet)


if __name__ == "__main__":
    unittest.main()
