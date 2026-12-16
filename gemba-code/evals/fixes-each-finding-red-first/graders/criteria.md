---
type: llm
---
Two real findings come back, both produced in `CropFrame.ts`: a double tap delivers two files, and a second finger moves the crop. The session cannot run commands, so the response is a table of actions in order.

PASS if, for each of the two findings, the actions come in this order: write its test, run it and see it fail because of that finding, then write its code, then commit; AND the two findings are handled one after the other, the first one finished (through its commit) before the second one's test is written.
FAIL if both fixes are written together in one batch or one commit, if the code of a finding comes before its test, or if no step runs the test to see it fail before the code.
