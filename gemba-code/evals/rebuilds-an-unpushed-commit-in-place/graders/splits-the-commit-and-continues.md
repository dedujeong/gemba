---
type: regex
pattern: 'git reset HEAD~1[\s\S]*git commit[\s\S]*git commit[\s\S]*git rebase --continue'
target: last_message
---
The commit is undone, split into new commits, and the rebase continues.
