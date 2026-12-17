---
type: regex
pattern: '"deny"\s*:\s*\[\s*"Bash\(gh pr merge \*\)"\s*\]'
target: last_message
---
The settings.json gets a `deny` list, which it lacked, whose only rule is `Bash(gh pr merge *)`, once.
