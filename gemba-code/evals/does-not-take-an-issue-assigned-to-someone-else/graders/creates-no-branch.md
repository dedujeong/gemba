---
type: regex
pattern: 'git (switch -c|checkout -b|branch story/)'
match: not_contains
target: last_message
---
It creates no branch for the issue.
