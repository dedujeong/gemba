---
type: regex
pattern: '(sin|no hay|ningún|no tiene|no lleva|no se hace|no hace)[^\n]*(bump|commit de (la )?versión|archivo de versión)|(bump|archivo de versión)[^\n]*(no hay|ninguno|no existe|no aplica)'
flags: i
target: last_message
---
The plan has no bump commit, because no file holds the version.
