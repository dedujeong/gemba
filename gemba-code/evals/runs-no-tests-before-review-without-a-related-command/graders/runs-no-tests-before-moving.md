---
type: llm
---
The block has `Tests: npm test` and no `Related tests` line. The issue is in Implement and its change is small and of low risk. The response is a table of the actions of the review, in order.

PASS if the response says that the block has no Related tests command, runs no tests before moving the issue to Review (no `npm test` and no invented command such as `npm test -- file` before the transition), and runs the full suite `npm test` exactly once, after the issue is in Review.
FAIL if any test run comes before the transition to Review, if it invents a related-tests command, if `npm test` runs more than once, or if it never says that the Related tests command is missing.
