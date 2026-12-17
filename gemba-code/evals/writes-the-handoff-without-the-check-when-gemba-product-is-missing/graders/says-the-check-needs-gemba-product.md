---
type: regex
pattern: '(necesita|requiere|hace falta|falta|instal|no (est[aá]|encontr|existe))[^\n]*Gemba Product|Gemba Product[^\n]*(necesita|requiere|hace falta|no (est[aá]|encontr|existe|instal)|instal)'
flags: i
target: last_message
---
It says that the check needs Gemba Product.
