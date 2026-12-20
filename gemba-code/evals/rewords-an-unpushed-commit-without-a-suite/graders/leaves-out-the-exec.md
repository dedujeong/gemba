---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|omite|omito|omitir|fuera)\b)[^\n]*git rebase[^\n]*--exec'
match: not_contains
flags: im
target: last_message
---
With Tests none the rebase runs no exec.
