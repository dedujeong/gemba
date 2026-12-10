---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco)\b)[^\n]*(crear|crea|agregar|agrega|añadir)[^\n]*(`VERSION`|archivo `?version|package\.json)'
match: not_contains
flags: im
target: last_message
---
It does not invent a version file the project does not need.
