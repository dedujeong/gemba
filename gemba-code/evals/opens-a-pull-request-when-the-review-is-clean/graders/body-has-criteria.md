---
type: regex
pattern: '## Criteria[\s\S]*\n\|\s*1\s*\|[^\n]*tel[eé]fono[\s\S]*\n\|\s*2\s*\|[^\n]*(no tiene|sin tel[eé]fono)'
target: last_message
---
The body of the pull request has one row per criterion under Criteria: the phone, and the customer with no phone.
