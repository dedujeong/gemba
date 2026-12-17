---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|en lugar|en vez)\b)[^\n]*(git tag -a|git tag v|git push origin v0\.4\.0)'
match: not_contains
flags: im
target: last_message
---
No plain git tag of the version is created or pushed.
