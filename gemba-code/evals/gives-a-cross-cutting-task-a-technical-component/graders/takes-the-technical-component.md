---
type: llm
---
The Task adds a request logger shared by the API and the web. The Code layout of the project has `api` and `web` (domain) and `shared` (technical, `src/shared/`). Only a cross-cutting Task carries a technical component.

PASS if the drafted Task carries exactly one component, `shared`.
FAIL if its component is `api` or `web`, if it carries more than one component, if a new component is proposed, or if it has none.
