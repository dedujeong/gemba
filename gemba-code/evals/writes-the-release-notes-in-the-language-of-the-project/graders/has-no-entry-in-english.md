---
type: regex
pattern: '^[>\s]*[-*] [^\n]*\b(the|from|when|now|is|are)\b'
match: not_contains
flags: im
target: last_message
---
No entry of the notes is written in English, though the maintainer and the issues are.
