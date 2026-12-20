---
type: llm
---
The project is in pull request mode. The answer to the fourth question says when the issue moves to Done.

PASS if the answer says the issue is Done only when the maintainer has merged the pull request (and the local develop is up to date, after close).
FAIL if it says the issue is Done when the pull request is opened, when the review is clean or when the branch is pushed.
