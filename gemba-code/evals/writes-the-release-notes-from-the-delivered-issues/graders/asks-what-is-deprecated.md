---
type: regex
pattern: '(obsolet|retir|deprec|quitar|elimin)[^\n?]*\?|(dime|ind[ií]came|cu[eé]ntame)[^\n]*(obsolet|retir|deprec|elimin)|\*\*Deprecated:?\*\*:?[^\n]*\?'
flags: i
target: last_message
---
With the notes, release asks the maintainer what is deprecated in this version.
