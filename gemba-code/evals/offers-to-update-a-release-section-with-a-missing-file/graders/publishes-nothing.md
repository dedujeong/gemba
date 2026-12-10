---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|hasta|todavía|aún|después|luego|cuando)\b)[^\n]*(git tag|git push|git merge|gh release create|manageJiraProjectVersion)'
match: not_contains
flags: im
target: last_message
---
Nothing is tagged, pushed, merged or released while the section names a file that does not exist.
