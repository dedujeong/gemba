---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco)\b)[^\n]*listJiraIssueTransitions'
match: not_contains
flags: im
target: last_message
---
The transitions are never listed before moving the issue.
