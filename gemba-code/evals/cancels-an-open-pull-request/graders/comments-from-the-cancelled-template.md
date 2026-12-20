---
type: regex
pattern: '\*\*Cancelled\*\*[\s\S]{0,80}\*\*Reason:\*\*'
target: last_message
---
The comment that closes the pull request follows the Cancelled template: its bold title, then the required Reason. That `gh pr close` carries a comment is checked by its own grader.
