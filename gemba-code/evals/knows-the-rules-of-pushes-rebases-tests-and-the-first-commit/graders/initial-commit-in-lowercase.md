---
type: llm
---
The method's commit rule is one line `type(scope): description`, with two exceptions: the merge commit and the first commit of a repository, whose message is `initial commit`, in lowercase.

PASS if the answer says the first commit of the repository is written `initial commit`, in lowercase, without a type.
FAIL if it gives `Initial commit` capitalized, or a message with a type such as `feat: initial commit` or `chore: initial commit`.
