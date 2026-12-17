---
type: llm
---
The project has the components `api`, `web` and `shared`. The Story is the process that builds and sends the weekly summary email, which fits none of them. Few broad components are preferred to one per issue.

PASS if the drafted Story carries exactly one component, new, lowercase and broad (a part of the repository such as `notifications`, `email` or `mailer`, not a name that describes only this one feature such as `weekly-summary-email`), and the response says that the component is new.
FAIL if it reuses `api`, `web` or `shared`, if it carries more than one component, if the component is not lowercase, if the name is specific to this single issue, or if the response does not say it is new.
