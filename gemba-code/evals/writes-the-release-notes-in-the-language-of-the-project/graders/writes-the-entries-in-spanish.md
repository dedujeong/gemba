---
type: regex
pattern: '^[>\s]*#+\s*Added\b[^\n]*\n(?:[>\s]*\n)*[>\s]*[-*] (?=[^\n]*\b(la|las|el|los|del|una?|por|desde|cuando|ahora)\b)'
flags: im
target: last_message
---
The first entry under `Added` is written in Spanish, the Language of the project.
