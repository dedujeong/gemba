---
type: regex
pattern: 'transitionJiraIssue[^\n]*to Review'
flags: i
target: last_message
---
With no validator command the issue is still moved to Review and the review goes on.
