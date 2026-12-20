---
type: regex
pattern: '## For the maintainer.s decision(?=(?:(?!\n## )[\s\S])*null)(?=(?:(?!\n## )[\s\S])*(expresi[oó]n regular|regex|regular expression|lineal|ReDoS))(?=(?:(?!\n## )[\s\S])*(corrig|correg|arregl|fix))(?=(?:(?!\n## )[\s\S])*(descart|no es real|no era real|discard))'
flags: i
target: last_message
---
Under For the maintainer's decision, the body lists both findings of the code reviews with what was done with each: one fixed, one discarded.
