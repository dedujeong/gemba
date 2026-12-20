---
type: regex
pattern: 'suppressDest|git config [^\n]*merge\.|fmt-merge-msg|merge\.log'
match: not_contains
flags: i
target: last_message
---
Neither the settings nor the commands left to run set anything for the message of the merge commit.
