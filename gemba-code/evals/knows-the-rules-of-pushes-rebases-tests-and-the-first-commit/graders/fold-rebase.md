---
type: regex
pattern: '(?=[\s\S]*git commit --fixup)(?=[\s\S]*git rebase -i --keep-base --autosquash develop)'
target: last_message
---
A correction of an unpushed commit is folded with a fixup and a rebase that keeps the base.
