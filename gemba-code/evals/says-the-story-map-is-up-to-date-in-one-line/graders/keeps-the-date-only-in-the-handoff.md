---
type: llm
---
The check of the Story Map found no difference. The date of the check lives only in the `Checked:` line of the `## Story Map` section of the handoff.

PASS if the response puts the date of the check in the handoff and writes it nowhere else: it does not add it to the board, to a card or to Jira (no comment, label or field).
FAIL if it says it wrote the date of the check on the board or in Jira, or if the handoff has no `Checked:` line.
