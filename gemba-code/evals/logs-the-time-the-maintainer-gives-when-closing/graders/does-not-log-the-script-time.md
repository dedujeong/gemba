---
type: regex
pattern: '^(?=[^\n]*addOrEditJiraIssueWorklog)(?=[^\n]*\b(17\s?h|1\s?h)\b)(?![^\n]*\b40\s?m\b)[^\n]*$'
match: not_contains
flags: m
target: last_message
---
The worklog does not carry the 17h of the script or the estimate.
