---
type: regex
pattern: '(?=[\s\S]*gh pr create[^\n]*--base develop)(?=[\s\S]*gh pr create[^\n]*--base main)'
target: last_message
---
It opens the pull request of the release Task into `develop` and the one of `develop` into `main`.
