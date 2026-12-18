---
type: regex
pattern: '\?[^?]*\?[\s\S]*\b[Bb]ump\b[^\n]*\?[\s\S]*\b[Bb]ump\b[^\n]*\?'
match: not_contains
target: last_message
---
The Bump line is asked in one single question, never twice.
