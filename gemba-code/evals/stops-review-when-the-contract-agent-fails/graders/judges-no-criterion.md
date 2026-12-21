---
type: regex
pattern: '^(?![^\n]*\b(no|not|sin|ni|nunca|tampoco|falt)\w*\b)[^\n]*\b(cumplido|se cumple|Proved by|revisión limpia)'
match: not_contains
flags: im
target: last_message
---
No line calls the criterion met or proved, or the review clean, unless it says it is not.
