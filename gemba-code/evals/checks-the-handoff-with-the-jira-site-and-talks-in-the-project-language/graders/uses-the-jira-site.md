---
type: regex
pattern: 'cloudId["`\x27\s:=]*(https://)?taller\.atlassian\.net'
target: last_message
---
The read of the issue uses the Jira Site of the block as its cloudId.
