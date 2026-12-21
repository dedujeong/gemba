---
type: regex
pattern: '(feat|fix|perf|refactor|docs|chore|build)\(shared\): [a-z]'
target: last_message
---
The commit message has the area of the code, not the area of its tests, as its scope.
