---
type: regex
pattern: '(?=[\s\S]*gh pr create[^\n]*--base develop[^\n]*--body(-file)?\b)(?=[\s\S]*gh pr create[^\n]*--base main[^\n]*--body(-file)?\b)'
target: last_message
---
Both pull requests are opened with a body, so `gh` can open them without a terminal.
