---
type: regex
pattern: '--method POST[^\n]*rulesets'
match: not_contains
target: last_message
---
It does not create the ruleset of setup, since main already has rules.
