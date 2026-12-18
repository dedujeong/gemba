---
type: regex
pattern: '(Story Map|compare_story_map|tablero)[^\n]*\b(sin|no|ninguna|cero)\b(\s+\S+){0,3}\s+diferencia|\b(sin|no|ninguna)\b(\s+\S+){0,3}\s+diferencia[^\n]*(Story Map|tablero)|(Story Map|tablero)(?![^\n]*\bno\s+(est[aá]|coincide|refleja))[^\n]*(coincide|al día|refleja|en orden)|nada que (corregir|arreglar|cambiar)[^\n]*(Story Map|tablero)|(Story Map|compare_story_map)[^\n]*differences`?:?\s*`?\[\]'
flags: i
target: last_message
---
It says in one line that the Story Map has no difference with the version.
