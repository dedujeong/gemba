---
type: regex
pattern: '(?<![\w(])(feat|fix|perf|refactor|test|chore|build): [a-z][\s\S]*(?<![\w(])(feat|fix|perf|refactor|test|chore|build): [a-z]'
target: last_message
---
Both commit messages are a type and a description with no scope.
