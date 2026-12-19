---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|nada|ninguno)\b)[^\n]*gh pr edit'
flags: m
match: not_contains
---
Nothing changed, so the body is not edited.
