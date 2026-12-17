---
type: regex
pattern: '"cloudId"\s*:\s*"(https://)?taller\.atlassian\.net"'
target: last_message
---
The create call uses the Jira Site of the block as its cloudId.
