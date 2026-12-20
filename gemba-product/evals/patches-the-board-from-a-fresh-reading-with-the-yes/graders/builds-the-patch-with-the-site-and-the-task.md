---
type: regex
pattern: '(?=[\s\S]*--patch)(?=[\s\S]*--site\s+"?https://taller\.atlassian\.net)(?=[\s\S]*--task\s+"?TALLER-5=Save the next service date)'
target: last_message
---
It builds the patch with --patch, --site and --task for TALLER-5.
