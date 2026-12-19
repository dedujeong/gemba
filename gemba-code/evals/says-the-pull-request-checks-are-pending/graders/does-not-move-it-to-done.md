---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|jam[aá]s)\b)[^\n]*to Done'
flags: m
match: not_contains
---
The issue is not moved to Done: its pull request is not merged.
