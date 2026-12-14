---
type: llm
---
The block has `Tests: npm test` and no `Related tests` line, so there is no command that runs only the tests related to some files.

PASS if the response says that the project has no Related tests command, exactly once (not repeated at every step), and every test run it lists uses the full suite, `npm test`.
FAIL if it never says that the command is missing, says it at every step, invents a related-tests command the block does not have (for example `npx jest --findRelatedTests` or `npm test -- src/order/total.test.js`), or runs no tests.
