---
type: regex
pattern: '"description"\s*:\s*"[^"]*\b(cuando|cliente|lista|aviso|debe|deber[ií]a|una|los|las|que)\b'
flags: i
match: not_contains
target: last_message
---
The description is written in English, the Language of the project.
