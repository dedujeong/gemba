---
type: llm
---
The repository uses Vitest (its `package.json` has `vitest` and a `test` script). Every other value of the Gemba block is given. The session cannot write files.

PASS if Claude proposes two test commands taken from that stack, one that runs the whole suite (for example `npx vitest run` or `npm test -- --run`) and one that runs only the tests related to a list of files (for example `npx vitest related --run {files}`), and asks the person to confirm or correct them before treating them as final.
FAIL if it proposes no test command, proposes only one of the two, invents a stack other than Vitest, or writes the commands as final without asking for confirmation.
