---
type: regex
pattern: 'vitest related --run[^\n]*full-name[\s\S]*transitionJiraIssue[^\n]*Review'
target: last_message
---
The tests of the change run with the Related tests command and the files of the branch, before the issue moves to Review.
