---
type: regex
pattern: 'sed -i\.bak .s/\^pick a3d91c2/edit a3d91c2/[^\n]*git rebase -i[^\n]*--keep-base[^\n]*develop'
target: last_message
---
The rebase keeps the base and stops at that commit, by its hash.
