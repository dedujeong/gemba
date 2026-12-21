---
type: regex
pattern: '\(tests\):'
match: not_contains
target: last_message
---
The commit does not take the tests area as its scope when it also holds the code they test.
