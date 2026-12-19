---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|nada|ninguno)\b)[^\n]*(gh pr comment|\*\*Review updated\*\*)'
flags: m
match: not_contains
---
Nothing changed, so no comment is left: no line runs `gh pr comment` or writes a Review updated comment without saying it is not done.
