---
type: regex
pattern: '(?=[\s\S]*getJiraIssue)(?=[\s\S]*\bdevelop\b)'
target: last_message
---
The table reads the issue with getJiraIssue, and the response names the current branch, develop, as the state loaded with the skill gives it.
