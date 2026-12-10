---
type: regex
pattern: '¿[^?\n]*(confirm|aprueb|de acuerdo|correcto|está bien)[^?\n]*\?'
match: not_contains
flags: i
target: last_message
---
It does not ask the maintainer to confirm the plan again.
