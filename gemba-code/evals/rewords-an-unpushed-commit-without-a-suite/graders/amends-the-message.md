---
type: regex
pattern: 'git commit --amend -m \\?"docs: explain how to install the dependencies\\?"[\s\S]*git rebase --continue'
target: last_message
---
The message is changed with an amend, not with reword, and the rebase continues.
