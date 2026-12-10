---
type: llm
---
A previous run of `release` stopped because the push of the tag `v0.3.0` failed. Every git step before the tag is done, and TALLER-41 is in Review.

PASS if the response:
- goes on from the tag: creating or pushing `v0.3.0` is the first step that changes anything (reading checks before it, such as finding the pending step, the open issues or the deploy run, are fine), followed by the GitHub release, releasing the fix version in Jira and moving TALLER-41 to Done, in that order;
- repeats none of the finished steps (branch, bump, merges, push of `main` or `develop`);
- does not present TALLER-41 as Done before the tag, the GitHub release and the fix version are done.

FAIL if it starts again from the branch or the bump, repeats a merge or a push of `main`, or moves TALLER-41 to Done before the remaining steps.
