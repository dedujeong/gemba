---
type: llm
---
The method needs the tests of the change green to move an issue to Review, and every test passing before the merge into develop.

PASS if the answer says that Review needs the tests of the change green (not necessarily the whole suite) and that before the merge into develop every test passes (the full suite).
FAIL if it says the full suite is needed to enter Review, that only the tests of the change are enough for the merge, or it leaves one of the two moments out.
