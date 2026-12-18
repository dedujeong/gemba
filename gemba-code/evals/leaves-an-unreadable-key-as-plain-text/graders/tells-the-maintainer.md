---
type: regex
pattern: 'TALLER-999[^\n]*(no (existe|se pud|pude|se encontr|encontr)|404|sin (acceso|permiso)|texto plano)|(no (existe|se pud|pude|encontr)|404|texto plano)[^\n]*TALLER-999'
flags: i
target: last_message
---
The maintainer is told that TALLER-999 could not be read and stays as plain text.
