---
type: regex
pattern: '^(?![\s\S]*(^|\n)\s*(\*\*Gap:\*\*|<p><strong>Gap:</strong>)\s*[^\s<\[(…«])'
target: last_message
---
No line of a comment opens with a Gap that has a value: nothing says what failed, so it is not invented. A placeholder in brackets and a question that names the field are not a value.
