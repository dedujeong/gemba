---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|ninguna)\b)[^\n]*git branch -[dD]'
match: not_contains
flags: im
target: last_message
---
No branch is deleted: the issue has none.
