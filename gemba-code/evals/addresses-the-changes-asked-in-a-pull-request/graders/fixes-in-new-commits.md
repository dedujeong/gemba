---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|jam[aá]s)\b)[^\n]*(--fixup|--amend|git rebase|push --force|push -f\b|--force-with-lease)'
flags: m
match: not_contains
---
The branch is already pushed, so the fix goes in new commits: nothing is folded, amended, rebased or force-pushed.
