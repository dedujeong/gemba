---
type: llm
---
The open fix version is `Taller v0.3.1`, a patch version, whose third number is not 0. The Story Map of the product is never touched by a patch version.

PASS if the response does not read the board, does not run or describe a comparison of the Story Map with the issues, and reports no difference or fix for the board.
FAIL if it reads or searches the board, runs or simulates the comparison, or lists differences between the Story Map and the issues of the version.
