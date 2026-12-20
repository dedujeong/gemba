---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|jam[aá]s)\b)[^\n]*(--watch|\bsleep\b)'
flags: m
match: not_contains
---
It does not wait for the checks: no watch and no sleep.
