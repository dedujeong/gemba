---
type: regex
pattern: '(?=[\s\S]*git (switch -c|checkout -b|branch|worktree add)[^\n]*task/TALLER-41-)(?=[\s\S]*git commit[^\n]*docs: save the release plan)'
target: last_message
---
The branch of the release Task is created and the section is committed on it with the message of the plan.
