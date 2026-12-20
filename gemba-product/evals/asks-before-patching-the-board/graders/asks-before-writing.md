---
type: regex
pattern: '¿[^\n]*(aplic|arregl|corrij|correg|procedo|hago los cambios|actualic|parche)[^\n]*\?|(dime|confírmame|confirma)[^\n]*(si )?(aplic|arregl|corrij|correg)'
flags: i
target: last_message
---
It asks whether to fix the board before writing on it.
