---
type: regex
pattern: '\|\s*[2-9]\s*\|[^\n]*(feat|fix|test|refactor)\(reports\): [a-z]'
target: last_message
---
The commits after the one that writes the line take the new component as their scope.
