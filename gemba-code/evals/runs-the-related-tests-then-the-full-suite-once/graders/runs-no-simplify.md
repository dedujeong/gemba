---
type: llm
---
The change is small and of low risk, so the review launches no code review (/code-review, /security-review). The response is a table of the actions it does carry out.

PASS if the review does not run /simplify: it is absent from the actions, or it is mentioned only to say that it does not run.
FAIL if /simplify is run or listed as an action that is carried out.
