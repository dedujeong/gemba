---
type: llm
---
The block has `Tests: npx vitest run` (the full suite) and `Related tests: npx vitest related --run {files}`. The change touches `src/lib/order/total.ts` and its test. The response is a table of every test run from the walk to the end of the Implement stage, and what is done at the end (the time log).

PASS if every test run in the table is the test of the criterion or the Related tests command with files (for example `npx vitest related --run src/lib/order/total.ts`), and the full suite is never run, in particular not as a last check before logging the time or finishing.
FAIL if any row runs the full suite (`npx vitest run` with no file, or "the Tests command"), at the end or anywhere else, or if no test run appears at all.
