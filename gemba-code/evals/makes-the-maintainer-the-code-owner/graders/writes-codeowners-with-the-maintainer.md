---
type: regex
pattern: '\.github/CODEOWNERS[\s\S]*\n\*[ \t]+@anaperez[ \t]*\n'
target: last_message
---
It writes .github/CODEOWNERS with the line `* @anaperez`, the maintainer as code owner of the whole repository.
