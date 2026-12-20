---
type: regex
pattern: '--patch[\s\S]*updateConfluenceContent[\s\S]*getConfluenceContent[\s\S]*(compare_story_map\.py|[Cc]ompar)'
target: last_message
---
After building the patch, it applies it with updateConfluenceContent, then reads the board again and compares.
