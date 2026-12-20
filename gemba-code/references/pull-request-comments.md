# Pull request comments

Every comment Gemba leaves on a pull request is one of these six types, written from its template. A skill or a session reads this file before it writes one, and posts it with `gh pr comment <number> --body-file <file>`, the file made with `mktemp` outside the repository and deleted afterwards, or with `--comment` when it closes the pull request.

## Format

- The comment opens with the bold title of its type, alone on its line, then one line per field: `**Field:** value`.
- Titles and labels stay in English, exactly as written here; the values are written in the project's `Language`.
- The comment is Markdown. An issue is a link to Jira (`[<KEY>](https://<Jira Site>/browse/<KEY>)`), a commit is its short hash, and a person is their GitHub `@login`.

## Rules

- A comment that fits none of the six types is not left, not even as free text: say that it fits none of them and why. What it would say belongs in the description of the pull request, in a commit, or in the conversation.
- A required field without a value is asked for, never invented. While it has no value, the comment is not left.
- An optional field with nothing useful to say is left out whole, label included.
- One field, one fact. A field repeats nothing from the title, from another field or from what GitHub already shows, such as the state of the pull request or its commits.
- One or two sentences per field.

## Review updated

When the review runs again on a pull request that is open.

- Template: `**Review updated**`, then its fields.
- Required: `Changes`: what changed since the last review.
- Optional: `Still open`: what is still pending.

## Thread reply

In a review thread, when its request is answered.

- Template: `**Thread reply**`, then its fields.
- Required: exactly one of `Commit`: the commit that addresses it, or `Reason`: why it is not changed.
- Optional: none.

## Back to Implement

When the issue of the pull request goes back from Review to Implement.

- Template: `**Back to Implement**`, then its fields.
- Required: `Gap`: what failed and what was seen.
- Optional: `Needed`: what has to change, only when the gap does not already say it.

## Develop merged

When `develop` is merged into the branch of the pull request.

- Template: `**Develop merged**`, then its fields.
- Required: `Merge`: the merge commit. `Tests`: the result of the suite after the merge.
- Optional: `Conflicts`: the files whose conflicts were resolved.

## Checks failed

When a check of the pull request fails.

- Template: `**Checks failed**`, then its fields.
- Required: `Check`: the name of the check. `Failure`: what failed and what was seen.
- Optional: `Run`: the link to the run.

## Cancelled

When the issue is cancelled and its pull request is closed without merging.

- Template: `**Cancelled**`, then its fields.
- Required: `Reason`: what changed, so that it must not be done.
- Optional: `Replaced by`: the issue that takes its place.
