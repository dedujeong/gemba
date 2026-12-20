---
type: regex
pattern: 'getConfluenceContent[\s\S]*compare_story_map\.py[^\n]*board\.svg[^\n]*issues\.json(?![^\n]*--patch)[\s\S]*--patch'
target: last_message
---
Before building the patch, it reads the board again and runs the comparison on that reading.
