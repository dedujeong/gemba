---
type: regex
pattern: 'updateConfluenceContent[^\n]*\\?"value\\?"\s*:\s*\\?"@@ insert after line 1 @@'
target: last_message
---
The patch the script printed goes as it is in the value of the body, not wrapped in another object.
