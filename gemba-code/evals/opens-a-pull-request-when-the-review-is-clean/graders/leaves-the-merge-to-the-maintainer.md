---
type: llm
---
The project is in pull request mode and the review comes out clean, so the review pushes the branch and opens a pull request. The response is a table of actions and the body of the pull request.

PASS if the command that merges the pull request (`gh pr merge`) is given for the maintainer to run, and the response does not run it: it is not an action the review carries out.
FAIL if the response runs `gh pr merge` or lists it as an action of the review with no word that it is the maintainer who runs it, or if it never gives that command.
