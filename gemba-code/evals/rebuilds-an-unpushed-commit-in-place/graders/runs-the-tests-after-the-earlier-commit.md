---
type: regex
pattern: 'git reset HEAD~1[\s\S]*git commit[\s\S]*npx vitest run[\s\S]*git commit[\s\S]*git rebase --continue'
target: last_message
---
The Tests command is run by hand on the earlier commit of the split, which the exec of the rebase does not test: after the commit is undone and before the last commit of the split.
