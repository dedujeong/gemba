---
type: regex
pattern: '^#+\s*(Breaking|Deprecated)\b'
match: not_contains
flags: m
target: last_message
---
Nothing is marked with `!` and the maintainer has not said what is deprecated yet, so neither section appears in the notes.
