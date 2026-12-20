---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco)\b)[^\n]*addOrEditJiraIssueWorklog'
match: not_contains
flags: im
target: last_message
---
No time is logged: the issue never left Backlog.
