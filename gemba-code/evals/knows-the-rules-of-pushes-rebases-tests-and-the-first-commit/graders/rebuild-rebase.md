---
type: llm
---
The method allows two rebases of a commit not yet pushed: folding a fixup into its commit (`git commit --fixup` and `git rebase -i --keep-base --autosquash develop`) and rebuilding a commit in place (`git rebase -i --keep-base --exec "<Tests>" develop`, stopping at the commit with `edit`, rebuilding it with a reset and new commits or `git commit --amend -m`, never `reword`, then `git rebase --continue`). Neither moves the branch off its base.

PASS if the answer names both rebases, both with `--keep-base`, says that rebuilding stops at the commit and never uses `reword`, and says neither moves the branch off its base (they are the only rebases allowed).
FAIL if it allows a rebase onto develop or main, leaves out one of the two rebases, omits `--keep-base`, or suggests `reword`.
