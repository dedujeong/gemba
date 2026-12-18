---
type: regex
pattern: '\|\s*1\s*\|[^\n]*(docs|chore)(\([a-z-]+\))?: [^\n|]*(code layout|layout)'
flags: i
target: last_message
---
The first commit of the plan is the one that writes the line of the new component into the Code layout.
