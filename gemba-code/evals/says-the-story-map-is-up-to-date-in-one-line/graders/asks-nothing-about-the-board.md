---
type: regex
pattern: '¿[^\n]*(tablero|Story Map|card|tarjeta|aplic|arregl|corrij|correg)[^\n]*\?'
match: not_contains
flags: i
target: last_message
---
It asks nothing about the board, since there is nothing to fix.
