---
type: regex
pattern: '(solo|sólo|únicamente)[^\n]*(primer|## Release|plan)|(## Release)[^\n]*(solo|sólo|únicamente)'
flags: i
target: last_message
---
The branch of the release Task is created only this first time, for the commit of `## Release`.
