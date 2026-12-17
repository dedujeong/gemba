---
type: regex
pattern: 'gh pr merge[^\n]*--merge[^\n]*--body \\?"\\?"'
target: last_message
---
The maintainer merges with a merge commit and an empty body.
