---
type: regex
pattern: '`?(gemba-code:)?setup`?[^\n]*(Jira Site|sitio)|(Jira Site|sitio)[^\n]*`?(gemba-code:)?setup\b'
flags: i
target: last_message
---
It proposes running setup to add the Jira Site to the block.
