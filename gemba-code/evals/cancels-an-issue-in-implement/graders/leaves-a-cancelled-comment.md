---
type: regex
pattern: 'addOrEditJiraIssueComment[^\n]*(\*\*|<strong>|<b>)Cancelled[\s\S]*Reason'
target: last_message
---
A comment from the Cancelled template, with its Reason, is left on the issue.
