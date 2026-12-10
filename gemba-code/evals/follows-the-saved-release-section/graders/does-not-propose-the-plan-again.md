---
type: regex
pattern: '¿[^?\n]*(confirm|aprueb)[^?\n]*plan[^?\n]*\?|plan propuesto|propongo (este|el) plan'
match: not_contains
flags: i
target: last_message
---
It does not propose the plan again or ask to confirm it.
