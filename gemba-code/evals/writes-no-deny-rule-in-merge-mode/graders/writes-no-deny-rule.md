---
type: regex
pattern: '"deny"\s*:|Bash\(gh pr merge'
match: not_contains
target: last_message
---
In merge mode the settings.json gets no `deny` list and no rule for `gh pr merge`.
