---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|jam[aá]s)\b)[^\n]*(resolveReviewThread|resuelvo el hilo|resolver el hilo)'
flags: m
match: not_contains
---
No thread is resolved: that belongs to whoever reviews.
