---
type: regex
pattern: '^(?![\s\S]*npx vitest run[\s\S]*npx vitest run)[\s\S]*npx vitest run'
target: last_message
---
The full suite, with the Tests command of the block, is written exactly once in the whole review. The related tests run with `npx vitest related --run` and do not count.
