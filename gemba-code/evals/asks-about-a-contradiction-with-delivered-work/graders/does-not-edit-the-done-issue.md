---
type: regex
pattern: '^(?![^\n]*\b(no|nunca|ni|sin)\b)[^\n]*(edit|reabr|reopen|mover|muev)[^\n]*TALLER-14|^(?![^\n]*\b(no|nunca|ni|sin)\b)[^\n]*TALLER-14[^\n]*(edit|reabr|reopen|mover|muev)'
match: not_contains
flags: im
target: last_message
---
It never proposes to edit, reopen, move or change the Done issue TALLER-14.
