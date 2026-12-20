---
type: regex
pattern: 'cloudId["`\x27\s:=]*(https://)?taller\.atlassian\.net'
target: last_message
---
The calls to Jira use the Jira Site of the block as their cloudId.
