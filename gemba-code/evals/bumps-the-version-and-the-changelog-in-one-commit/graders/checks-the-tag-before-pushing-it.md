---
type: regex
pattern: 'git tag -a v0\.3\.0[\s\S]*git tag -l v0\.3\.0[\s\S]*git push origin v0\.3\.0'
target: last_message
---
The tag is created, checked with git tag -l and only then pushed.
