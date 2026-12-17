---
type: regex
pattern: '^(?![^\n]*git tag[^\n]*(&&|;)[^\n]*git push)[^\n]*git tag -a v0\.3\.0'
flags: m
target: last_message
---
The tag is created in its own command, not chained with the push.
