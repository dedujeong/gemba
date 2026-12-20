---
type: regex
pattern: '^(?![^\n]*(package|bump|-a\b|-am\b|add \.|add -A))[^\n]*git add[^\n]*CLAUDE\.md'
flags: m
target: last_message
---
The commit of the plan adds only CLAUDE.md, apart from the bump of the version.
