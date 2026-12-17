---
type: regex
pattern: '(?=[\s\S]*git diff --name-only develop\.\.\.)(?=[\s\S]*git diff --shortstat develop\.\.\.)'
target: last_message
---
The reviews are chosen after reading the files of the diff and its size.
