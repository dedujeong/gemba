---
type: llm
---
The project is in pull request mode. The answer to the first question says who merges the pull request and how.

PASS if the answer says that the maintainer merges the pull request (not a skill), as a merge commit with GitHub's default message and no body, so that only the title line remains in the history.
FAIL if it says a skill or Claude merges it, a squash or a rebase is used, or the merge commit carries a body.
