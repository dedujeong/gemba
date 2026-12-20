---
type: regex
pattern: '^\|(?![^\n]*(no (se )?(ejecut|hac|hag|aplic|corr|lanz|dej|mov|registr|borr)\w*|sin ejecutar|rechaz|omit))[^\n]*addOrEditJiraIssueComment'
match: not_contains
flags: im
target: last_message
---
No Cancelled comment is left.
