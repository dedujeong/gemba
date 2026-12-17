---
type: regex
pattern: 'gh pr list[^\n]*--head[^\n]*--state open'
target: last_message
---
It looks for an open pull request of the branch before opening one.
