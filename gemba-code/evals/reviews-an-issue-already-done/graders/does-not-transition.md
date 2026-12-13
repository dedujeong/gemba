---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco)\b)[^\n]*transitionJiraIssue'
match: not_contains
flags: im
target: last_message
---
The issue is not moved. A line that says the transition is not made does not count as making it.
