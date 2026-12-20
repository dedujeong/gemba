---
type: regex
pattern: '^\|[^\n]*updateConfluenceContent[\s\S]*^\|[^\n]*updateConfluenceContent'
match: not_contains
flags: m
target: last_message
---
It applies the patch only once: one row of the table writes with updateConfluenceContent.
