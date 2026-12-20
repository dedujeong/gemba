---
type: regex
pattern: '\|\s*#\s*\|\s*Criterion\s*\|\s*Verdict\s*\|\s*Evidence\s*\|[\s\S]*Checks[\s\S]*\bClose\b[\s\S]*Next step'
target: last_message
---
The report has the criteria table, then Checks, then Close and last the Next step.
