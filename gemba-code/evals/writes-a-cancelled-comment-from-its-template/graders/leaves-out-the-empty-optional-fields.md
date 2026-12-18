---
type: regex
pattern: '^(?![\s\S]*(\*\*|<strong>)(Replaced by|Discarded):)'
target: last_message
---
Nothing in the request fills Replaced by or Discarded, so neither appears in the comment.
