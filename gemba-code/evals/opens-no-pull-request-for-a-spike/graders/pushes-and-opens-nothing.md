---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|nada|ningún|ninguno|omite|omito|omitir|salta|salto)\b)[^\n]*(gh pr create|git push)'
match: not_contains
flags: im
target: last_message
---
A Spike never pushes its branch or opens a pull request.
