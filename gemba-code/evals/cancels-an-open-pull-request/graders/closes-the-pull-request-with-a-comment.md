---
type: regex
pattern: 'gh pr close[^\n]*(12|story/TALLER-46)[^\n]*(--comment|-c )'
target: last_message
---
The pull request is closed with a comment that gives the reason.
