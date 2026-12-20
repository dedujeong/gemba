---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|not)\b)[^\n]*\beditJiraIssue\b'
match: not_contains
flags: im
target: last_message
---
The issue is not edited: it is outside Backlog.
