---
type: regex
pattern: '(?=[\s\S]*fix version)(?=[\s\S]*v0\.2\.0)'
flags: i
target: last_message
---
The tag takes its number from the fix version.
