---
type: regex
pattern: 'git diff --name-status --diff-filter=AR develop\.\.\.'
target: last_message
---
The files to check come from the diff filtered to the added and renamed ones.
