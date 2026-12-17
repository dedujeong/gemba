---
type: regex
pattern: '^(?:(?![^\n]*createJiraIssueRemoteIssueLink)[^\n]*\n)*[^\n]*createJiraIssueRemoteIssueLink[^\n]*(?:\n(?![^\n]*createJiraIssueRemoteIssueLink)[^\n]*)*$'
flags: i
target: last_message
---
The issue is linked to the page exactly once.
