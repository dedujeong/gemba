---
type: regex
pattern: '(?=[\s\S]*ci\.yml)(?=[\s\S]*publish\.yml)'
target: last_message
---
It names both workflows that run on a push to `main`.
