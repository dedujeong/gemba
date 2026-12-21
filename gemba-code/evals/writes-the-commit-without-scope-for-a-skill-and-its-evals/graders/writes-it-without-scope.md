---
type: regex
pattern: '(?<![\w(])(feat|fix|perf|refactor|docs|chore|build): [a-z]'
target: last_message
---
The commit message is a type and a description with no scope.
