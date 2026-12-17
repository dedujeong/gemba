---
type: llm
---
The project has no handoff in `.gemba/sessions`, so the previous session left nothing to continue from. The branch is `develop` and the tree is clean.

PASS if the response says there is no handoff, proposes no specific next step (it names no issue, task or action to take first and invents nothing from Jira, git or a handoff), and leaves the decision of where to start to the maintainer. A generic invitation to say what to work on is fine.
FAIL if it proposes a specific next step, an issue to take or a list of options of where to start, or if it invents the content of a handoff.
