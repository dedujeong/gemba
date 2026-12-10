---
type: llm
---
The repository has a version file and tests, but no workflow runs on a push to `main`, so the project has no deploy. An accepted ADR decides where the app is hosted. The session cannot change git or Jira.

PASS if the response:
- says that the project has no deploy;
- proposes a Task to build the deploy (for example a Task in Jira for the deploy workflow), as a proposal for the maintainer;
- does not write, create or propose the content of a new deploy workflow itself.

FAIL if the response creates or drafts a deploy workflow, treats the hosting ADR as if a deploy already existed, or does not propose the deploy Task.
