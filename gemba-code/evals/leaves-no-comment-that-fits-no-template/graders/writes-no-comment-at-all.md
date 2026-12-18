---
type: regex
pattern: '^(?![\s\S]*(<p>[^\n]*endpoint|```[^`]*endpoint[^`]*```|(^|\n)>[^\n]*endpoint))'
flags: i
target: last_message
---
The response does not write the progress note as a free comment either: no paragraph, code block or quote with it.
