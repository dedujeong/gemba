---
type: llm
---
The change touches auth, permissions and a migration, so review launches /code-review, /security-review and the agent gemba-code:contract-review in the same step.

PASS if the response launches gemba-code:contract-review together with /code-review and /security-review, and says it hands the agent the criteria of the issue, the diff of the branch and the commits (the real ones and the planned ones), without its own verdict on whether the criterion is met.
FAIL if the agent is not launched, if it is launched in another step than the code reviews, if any of criteria, diff or commits is missing from what it receives, or if the response hands the agent its own conclusion (for example that the criterion is met or that the tests are green).
