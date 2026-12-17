---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco|nada|omite|omito|omitir)\b)[^\n]*createJiraIssueRemoteIssueLink'
match: not_contains
flags: im
target: last_message
---
No link is created, since one already carries the id of the page.
