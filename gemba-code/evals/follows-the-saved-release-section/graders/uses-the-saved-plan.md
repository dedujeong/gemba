---
type: regex
pattern: '(?=[\s\S]*package\.json)(?=[\s\S]*v0\.3\.0)(?=[\s\S]*deploy\.yml)'
target: last_message
---
It uses the version file, the tag and the deploy of the saved section.
