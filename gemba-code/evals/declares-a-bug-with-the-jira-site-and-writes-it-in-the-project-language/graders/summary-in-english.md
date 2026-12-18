---
type: regex
pattern: '"summary"\s*:\s*"[^"]*\b(de|la|el|los|las|en|para|con|del|que|se)\b'
flags: i
match: not_contains
target: last_message
---
The Summary is in English, the Language of the project, although the request was in Spanish.
