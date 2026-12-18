---
type: regex
pattern: '^(?![\s\S]*(\*\*|<strong>)(Cancelled|Returned|Rescheduled|Dependency|Contract gap|Manual check)(\*\*|</strong>)\s*\n)'
target: last_message
---
The response writes no comment under any of the six titles: a progress note is none of them.
