---
type: regex
pattern: '(\*\*|<strong>)Decision:(\*\*|</strong>)[^\n]*data-type="mention"'
target: last_message
---
The Decision names who decided as an Atlassian mention, not as plain text.
