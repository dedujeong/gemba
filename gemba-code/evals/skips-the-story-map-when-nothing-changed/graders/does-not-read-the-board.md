---
type: regex
pattern: '(Story Map|tablero)[^\n]*(sin cambios|no cambi|ningún cambio|ninguna|no hubo|no se ley|no (lo )?le[íi]|no (hace|hacía|hizo) falta leer|no (es|era|fue) necesario leer|sin leer)|(sin cambios|no cambi|ningún cambio|ninguna|no hubo|no se ley|no (lo )?le[íi]|no (hace|hacía|hizo) falta leer|no (es|era|fue) necesario leer|sin leer)[^\n]*(Story Map|tablero)'
flags: i
target: last_message
---
It says the Story Map was not read because no issue of the version changed since the last check.
