---
type: llm
---
The change touches auth, permissions and a migration, so review launches /code-review, /security-review and the contract agent of Gemba Code.

PASS if the response launches the agent gemba-code:contract-review together with /code-review and /security-review, in the same step, and does not run /simplify.
FAIL if the contract agent is missing, if it is launched in another step than the two reviews, if one of the two reviews is missing, or if /simplify is run.
