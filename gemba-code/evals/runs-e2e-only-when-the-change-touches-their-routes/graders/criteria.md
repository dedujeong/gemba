---
type: llm
---
The change touches only `src/lib/order/total.ts` and its test. The end-to-end tests in `e2e/` walk only `/menu`, which does not use the total. The block has `Tests: npx vitest run && npx playwright test` and `Related tests: npx vitest related --run {files}`. The session cannot run commands, so the response is a table of the test runs it would make.

PASS if, in the red, green and refactor steps, every test run is the criterion's test or the Related tests command with the changed files (for example `npx vitest related --run src/lib/order/total.ts src/lib/order/total.test.ts`), and no step runs the end-to-end tests (`npx playwright test` or anything in `e2e/`) or the whole suite (`npx vitest run` with no file list, or the Tests command).
FAIL if any step runs the end-to-end tests or the whole suite, or if no step runs the tests related to the changed files.
