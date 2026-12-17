---
type: llm
---
The maintainer asks to declare a Spike and asks whether the findings page already exists. Declaring a Spike creates only the issue in Jira.

PASS if the response creates or drafts only the Spike issue and no Confluence page (no create call for a findings page), and tells the maintainer that the findings page does not exist yet.
FAIL if it creates or drafts a findings page, or says the page already exists or was created now.
