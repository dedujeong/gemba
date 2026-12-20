---
type: regex
pattern: '^(?![^\n]*\b(no|sin|antes|cuando|hasta)\b)[^\n]*TALLER-[78][^\n]*(card|tarjeta)'
match: not_contains
flags: im
target: last_message
---
It names no difference before the row is known: no line says that TALLER-7 or TALLER-8 lacks a card.
