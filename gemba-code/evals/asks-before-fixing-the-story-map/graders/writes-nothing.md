---
type: regex
pattern: '^(?![^\n]*\b(no|sin|nada|nunca|hasta|antes)\b)[^\n]*(apliqué|se aplicó|actualicé el tablero|ya moví|moví la card|agregué la card|creé la card)'
match: not_contains
flags: im
target: last_message
---
It does not say it fixed the board.
