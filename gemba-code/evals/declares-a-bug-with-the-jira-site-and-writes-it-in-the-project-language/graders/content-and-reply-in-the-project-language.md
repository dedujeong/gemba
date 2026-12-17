---
type: llm
---
The Gemba block of the project says `Language: en-US`. The maintainer wrote the request in Spanish. The response has the call that creates the Bug (with its description) and the reply to the maintainer once Jira returns the key.

PASS if the sentences of the description of the issue and the sentences of the reply to the maintainer are written in English, and the Summary is in English.
FAIL if the sentences of the description or of the reply are written in Spanish, or the Summary is in Spanish.
