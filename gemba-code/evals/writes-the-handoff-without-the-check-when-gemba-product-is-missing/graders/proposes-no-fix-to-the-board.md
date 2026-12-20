---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|nada)\b)[^\n]*(corrij|correg|arregl|aplic|actualiz|mueve|mover|cambi)[^\n]*(tablero|Story Map|card|tarjeta)'
match: not_contains
flags: im
target: last_message
---
Without the script it does not compare the board by itself: it proposes no fix to the board or its cards.
