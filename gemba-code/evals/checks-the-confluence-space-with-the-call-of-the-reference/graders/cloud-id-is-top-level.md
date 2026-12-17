---
type: regex
pattern: '"cloudId"\s*:\s*"(https://)?taller\.atlassian\.net"\s*,\s*"(name|inputs)"|"name"\s*:\s*"listConfluenceSpaces"\s*,\s*"cloudId"|"cloudId"\s*:\s*"(https://)?taller\.atlassian\.net"[\s\S]{0,120}"inputs"'
target: last_message
---
The cloudId is an argument of the call itself, beside name and inputs.
