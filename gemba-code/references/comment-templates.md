# Jira comment templates

Every comment Gemba leaves on a Jira issue is written from the template of its type. A skill or a session reads this file before it writes a comment, and posts it with Comment on an issue of `jira-calls.md`.

## Format

- The comment opens with the bold title of its type, alone on its line, then one line per field: `**Field:** value`.
- Titles and labels stay in English, exactly as written here; the values are written in the project's `Language`.
- Every issue, page, pull request or link is a smart link (`<a href="URL" data-card-appearance="inline"></a>`), and every person an Atlassian mention (`<span data-type="mention" data-user-id="<accountId>">@Name</span>`). The comment is posted as HTML (`contentFormat: "html"`), one `<p>` per line.

## Cancelled

When an issue is cancelled.

- Template: `**Cancelled**`, then its fields.
- Required: `Reason`: what changed, so that it must not be done.
- Optional: `Replaced by`: the issue that takes its place. `Discarded`: the work that is lost with it.

## Returned

When an issue goes back from Review to Implement.

- Template: `**Returned**`, then its fields.
- Required: `Gap`: what failed and what was seen.
- Optional: `Needed`: what has to change, only when the gap does not already say it.

## Rescheduled

When an issue moves to another fix version.

- Template: `**Rescheduled**`, then its fields.
- Required: `Move`: `<from> → <to>`, the two versions. `Reason`: what caused it.
- Optional: none.

## Dependency

On the blocked issue, only when the titles of the two issues do not explain the block.

- Template: `**Dependency**`, then its fields.
- Required: `Needs`: what exactly it needs, and from which issue.
- Optional: none.

## Contract gap

When a criterion turns out wrong or missing while the issue is outside Backlog, so it cannot be edited.

- Template: `**Contract gap**`, then its fields.
- Required: `Gap`: the criterion and what is wrong or missing in it. `Decision`: what was decided about it, and who decided.
- Optional: `Follow-up`: the issue that takes the case.

## Manual check

When a criterion can only be checked by hand.

- Template: `**Manual check**`, then its fields.
- Required: `Check`: what was checked, and how. `Result`: passed or failed, and what was seen. `Verified by`: the person, as a mention, or Claude.
- Optional: `Evidence`: a link to what shows it.
