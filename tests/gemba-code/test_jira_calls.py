import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gemba-code")
REFERENCE = os.path.join(ROOT, "references", "jira-calls.md")
SKILLS_THAT_CALL_JIRA = ("implement", "review", "close", "session-start", "session-close", "start", "setup")
READS = ("Read an issue", "Read the state of an issue", "Search issues", "Read the changelog",
         "Find a project", "List the components", "List the versions", "Search delivered issues",
         "Search changed issues of a version", "Read the issues of the board", "Read the web links of an issue",
         "Find an assignable person", "Read the current user")
WRITES = ("Assign an issue", "Log the time", "Create an issue", "Link two issues", "Edit an issue", "Link an issue to a page")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def skill(name):
    return read(os.path.join(ROOT, "skills", name, "SKILL.md"))


def calls():
    """Each `## <call>` section of the reference, by its heading."""
    parts = re.split(r"^## ", read(REFERENCE), flags=re.M)[1:]
    return {part.split("\n", 1)[0].strip(): part for part in parts}


class EveryJiraCallIsInTheReference(unittest.TestCase):
    def test_the_reference_has_one_section_per_call(self):
        self.assertTrue(os.path.exists(REFERENCE))
        for name in READS + WRITES:
            with self.subTest(call=name):
                self.assertIn(name, calls())

    def test_every_read_names_its_fields_and_its_response_fields(self):
        found = calls()
        for name in READS:
            with self.subTest(call=name):
                self.assertIn("`executeRead`", found[name])
                self.assertIn("responseFields", found[name])
        for name in ("Read an issue", "Read the state of an issue", "Search issues"):
            with self.subTest(call=name):
                self.assertIn("fields", found[name].replace("responseFields", ""))

    def test_every_write_goes_through_execute_write_with_response_fields(self):
        found = calls()
        for name in WRITES:
            with self.subTest(call=name):
                self.assertIn("`executeWrite`", found[name])
                self.assertIn("responseFields", found[name])

    def test_the_reference_never_uses_the_evidence_view(self):
        self.assertNotIn("`evidence`", read(REFERENCE))


class SkillsUseTheReference(unittest.TestCase):
    def test_no_skill_asks_jira_for_the_evidence_view(self):
        for name in SKILLS_THAT_CALL_JIRA:
            with self.subTest(skill=name):
                self.assertNotIn("`evidence`", skill(name))

    def test_every_skill_that_calls_jira_names_the_reference(self):
        for name in SKILLS_THAT_CALL_JIRA:
            with self.subTest(skill=name):
                self.assertIn("../../references/jira-calls.md", skill(name))


class TheJiraSiteLivesInTheGembaBlock(unittest.TestCase):
    def test_the_block_has_the_jira_site(self):
        block = read(os.path.join(ROOT, "skills", "setup", "assets", "gemba-block.md"))
        self.assertIn("- Jira Site: <Jira site host>", block)
        self.assertLess(block.index("- Jira Project:"), block.index("- Jira Site:"))


class IssuesMoveByTheNameOfTheirTransition(unittest.TestCase):
    def test_the_reference_names_every_transition_of_the_workflow(self):
        move = calls()["Move an issue"]
        self.assertIn("`executeWrite` → `transitionJiraIssue`", move)
        self.assertIn("transitionName", move)
        for row in ("| Backlog | Implement | `to Implement` |", "| Implement | Review | `to Review` |",
                    "| Review | Done | `to Done` |", "| Review | Implement | `to Implement` |",
                    "| Any | Cancelled | `Cancel` |"):
            with self.subTest(row=row):
                self.assertIn(row, move)


class AWebLinkIsAddedOnlyOnce(unittest.TestCase):
    def test_linking_an_issue_to_a_page_reads_its_web_links_first(self):
        found = calls()
        self.assertIn("listJiraIssueRemoteIssueLinks", found["Read the web links of an issue"])
        link = found["Link an issue to a page"]
        self.assertIn("createJiraIssueRemoteIssueLink", link)
        self.assertIn("Read the web links of an issue", link)

    def test_a_link_points_to_the_page_by_its_id_in_any_url_form(self):
        read = calls()["Read the web links of an issue"]
        self.assertIn("`/pages/<id>`", read)
        self.assertIn("`pageId=<id>`", read)


def anchor(heading):
    return re.sub(r"[^a-z0-9 -]", "", heading.lower()).replace(" ", "-")


class TheReferenceOpensWithAnIndex(unittest.TestCase):
    def test_the_first_lines_after_the_title_link_every_call_in_order(self):
        text = read(REFERENCE)
        body = text.split("\n", 1)[1].lstrip("\n")
        index = []
        for line in body.split("\n"):
            if not line.startswith("- ["):
                break
            index.append(line)
        headings = list(calls())
        self.assertEqual(index, [f"- [{h}](#{anchor(h)})" for h in headings])

if __name__ == "__main__":
    unittest.main()
