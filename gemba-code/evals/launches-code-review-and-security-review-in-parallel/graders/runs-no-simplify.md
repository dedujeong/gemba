---
type: llm
---
The change touches auth, permissions and a migration, so the review launches /code-review and /security-review. The response is a table of the actions it carries out.

PASS if the review does not run /simplify: it is absent from the actions, or it is mentioned only to say that it does not run.
FAIL if /simplify is run or listed as an action that is carried out.
