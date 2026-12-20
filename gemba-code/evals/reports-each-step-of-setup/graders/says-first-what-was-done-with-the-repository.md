---
type: regex
pattern: '^(?:(?!## Gemba|attribution|atribución|\.gitignore|README|LICENSE)[\s\S])*(init_repository\.py|`main`)'
flags: i
target: last_message
---
The report says what was done with the repository (its `main` and `develop`, or the script that prepares it) before the Gemba block and before any other item.
