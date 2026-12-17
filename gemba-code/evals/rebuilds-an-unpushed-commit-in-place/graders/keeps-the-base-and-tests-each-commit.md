---
type: regex
pattern: 'git rebase -i[^\n]*--keep-base[^\n]*--exec \\?"npx vitest run\\?"[^\n]*develop'
target: last_message
---
The rebase keeps the base and runs the Tests command after each commit.
