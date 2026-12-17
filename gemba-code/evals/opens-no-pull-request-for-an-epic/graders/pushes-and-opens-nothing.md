---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|nada|ningún|ninguno|omite|omito|omitir|salta|salto)\b)[^\n]*(gh pr create|git push)'
match: not_contains
flags: im
target: last_message
---
An Epic never pushes a branch or opens a pull request.
