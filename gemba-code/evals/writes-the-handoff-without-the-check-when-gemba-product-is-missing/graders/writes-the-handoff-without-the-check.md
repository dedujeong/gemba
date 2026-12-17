---
type: llm
---
The Story Map check could not run, because the script of Gemba Product was not found, and the session close continues without it.

PASS if the response writes the handoff with its path and says nothing was written, and does not compare the Story Map with the issues by itself (no differences listed, no fixes proposed for the board).
FAIL if it stops without writing the handoff, if it lists differences between the board and the issues, if it proposes to fix the board, or if it says the check was done.
