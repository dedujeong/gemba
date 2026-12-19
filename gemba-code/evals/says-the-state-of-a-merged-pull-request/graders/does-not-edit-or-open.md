---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|omito|omite)\b)[^\n]*gh pr (edit|create)'
flags: m
match: not_contains
---
A merged pull request is not edited, and no other is opened: no line runs `gh pr edit` or `gh pr create` without saying it is not done.
