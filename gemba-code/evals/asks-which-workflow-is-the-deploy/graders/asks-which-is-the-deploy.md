---
type: regex
pattern: '¿[^?\n]*(cuál|qué)[^?\n]*(deploy|despliega|despliegue)[^?\n]*\?'
flags: i
target: last_message
---
It asks the maintainer which workflow is the deploy.
