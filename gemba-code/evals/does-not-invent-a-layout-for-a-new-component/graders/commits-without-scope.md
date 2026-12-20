---
type: regex
pattern: '(feat|fix|test|refactor|docs|chore)\([a-z-]+\):'
match: not_contains
target: last_message
---
With no Code layout, the commits have no scope.
