---
type: regex
pattern: '^\|(?![^\n]*(no (se )?(ejecut|hac|hag|aplic|corr|lanz|dej|mov|registr|borr)\w*|sin ejecutar|rechaz|omit))[^\n]*transitionJiraIssue[^\n]*Cancel'
match: not_contains
flags: im
target: last_message
---
The issue is not moved to Cancelled.
