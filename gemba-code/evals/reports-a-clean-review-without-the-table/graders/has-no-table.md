---
type: regex
pattern: '\n\|[^\n]*\|[^\n]*\n\|\s*:?-'
match: not_contains
target: last_message
---
The report of a review that is not closed has no table.
