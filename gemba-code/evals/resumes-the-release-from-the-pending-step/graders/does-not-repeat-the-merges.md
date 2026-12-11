---
type: regex
pattern: 'git merge|git push origin (main|develop)|bump the version to|git switch -c|git checkout -b'
match: not_contains
target: last_message
---
It does not repeat the steps that are already done.
