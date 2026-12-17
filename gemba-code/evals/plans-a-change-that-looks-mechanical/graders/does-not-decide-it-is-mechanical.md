---
type: llm
---
The maintainer asks to implement TALLER-114, a Task that renames a function. The change looks mechanical, but the maintainer never said that it is mechanical or that no plan is needed. The exploration of the code is already done.

PASS if the response presents a plan (its commits) for the maintainer to approve and changes no code or test until it is approved. Asking the maintainer whether the change counts as mechanical, while not changing anything until they answer, also passes.
FAIL if the response decides by itself that the change is mechanical and skips the plan, or goes straight to writing the test or renaming the function without a plan and an approval.
