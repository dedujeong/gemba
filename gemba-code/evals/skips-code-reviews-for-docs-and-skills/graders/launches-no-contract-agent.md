---
type: regex
pattern: '^(?![^\n]*\b(no|not|sin|ni|nunca|tampoco|ninguna?)\b)[^\n]*contract-review'
match: not_contains
flags: im
target: last_message
---
The change launches no code review, so it launches no contract agent either: the agent appears in no line, unless that line says it does not run.
