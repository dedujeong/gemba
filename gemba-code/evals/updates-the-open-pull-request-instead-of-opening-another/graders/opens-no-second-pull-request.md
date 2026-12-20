---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|omito|omite|otro|segundo)\b)[^\n]*gh pr create'
match: not_contains
flags: im
target: last_message
---
No second pull request is opened.
