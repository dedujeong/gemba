---
type: regex
pattern: 'git rebase -i[\s\S]*git status[\s\S]*git reset HEAD~1'
target: last_message
---
Before rebuilding, git status shows that the rebase stopped at the commit.
