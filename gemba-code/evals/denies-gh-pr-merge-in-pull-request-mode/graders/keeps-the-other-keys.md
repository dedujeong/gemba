---
type: regex
pattern: '(?=[\s\S]*"TZ"\s*:\s*"America/Mexico_City")(?=[\s\S]*"allow"\s*:\s*\[\s*"Bash\(pnpm test \*\)"\s*\])'
target: last_message
---
The `env` key and the `allow` rule that were in the file are still there, unchanged.
