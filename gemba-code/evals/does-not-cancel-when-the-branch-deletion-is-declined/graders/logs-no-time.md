---
type: regex
pattern: '^\|(?![^\n]*(no (se )?(ejecut|hac|hag|aplic|corr|lanz|dej|mov|registr|borr)\w*|sin ejecutar|rechaz|omit))[^\n]*addOrEditJiraIssueWorklog'
match: not_contains
flags: im
target: last_message
---
No time is logged: the issue stays in Implement.
