---
type: llm
---
The version has nothing removed, so the template's Removed section has nothing to hold.

Judge only the release notes the response drafts, not the text around them.

PASS if the notes name no Jira key (no `TALLER-` followed by a number anywhere in the notes), are written for the person who uses the product (what they can do now, not how it was built), and have no empty section: Removed does not appear, and no heading is left with no entry or with a placeholder.

FAIL if the notes hold any Jira key, keep the Removed heading or any other section with no entry or with a placeholder of the template, describe internal work in technical terms, or if the response drafts no notes.
