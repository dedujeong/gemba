---
type: regex
pattern: '^(?![^\n]*\b(no|sin|ni|nunca|tampoco)\b)[^\n]*(Open|Abrir)(?:(?!Mark|finish|terminad)[^\n])*bloque(?:(?!Mark|finish|terminad)[^\n])*(Notify|Avis)'
match: not_contains
flags: im
target: last_message
---
It does not propose a link from the Story that opens the order to the Story that notifies the customer, which the chain already covers.
