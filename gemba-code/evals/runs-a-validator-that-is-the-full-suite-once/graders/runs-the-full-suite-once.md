---
type: regex
pattern: '^(?![\s\S]*\n\|[^\n]*npx vitest run[\s\S]*\n\|[^\n]*npx vitest run)[\s\S]*\n\|[^\n]*npx vitest run'
target: last_message
---
The full suite, with the Tests command of the block, is one single row of the table of actions, although the layout validator is the same command. Saying why the validator does not run apart does not count.
