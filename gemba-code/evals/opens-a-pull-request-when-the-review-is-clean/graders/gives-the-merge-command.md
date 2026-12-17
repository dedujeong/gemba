---
type: regex
pattern: 'gh pr merge[^\n]*--merge[^\n]*--body \\?"\\?"'
target: last_message
---
The report gives the merge command, a merge commit with an empty body.
