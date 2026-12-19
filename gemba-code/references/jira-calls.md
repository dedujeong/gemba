# Jira calls

- [Read an issue](#read-an-issue)
- [Read the current user](#read-the-current-user)
- [Read the state of an issue](#read-the-state-of-an-issue)
- [Search issues](#search-issues)
- [Search delivered issues](#search-delivered-issues)
- [Search changed issues of a version](#search-changed-issues-of-a-version)
- [Read the issues of the board](#read-the-issues-of-the-board)
- [Read the changelog](#read-the-changelog)
- [Find a project](#find-a-project)
- [List the components](#list-the-components)
- [List the versions](#list-the-versions)
- [Find an assignable person](#find-an-assignable-person)
- [Release a fix version](#release-a-fix-version)
- [Assign an issue](#assign-an-issue)
- [Move an issue](#move-an-issue)
- [Log the time](#log-the-time)
- [Create an issue](#create-an-issue)
- [Comment on an issue](#comment-on-an-issue)
- [Link two issues](#link-two-issues)
- [Read the web links of an issue](#read-the-web-links-of-an-issue)
- [Link an issue to a page](#link-an-issue-to-a-page)
- [Edit an issue](#edit-an-issue)

Every call Gemba Code makes to Jira, so each skill asks only for the fields it uses and the session does not fill with avatars, type descriptions and whole issues. Use the call as written: the operation, its `inputs` and its `responseFields`. Never ask for the `view` presets of the direct tools; `responseFields` only works through `executeRead` and `executeWrite`, so every call goes through them.

`cloudId` is the `Jira Site` of the project's Gemba block, a top-level argument of every call, a sibling of `name` and `inputs`, never inside `inputs`.

## Read an issue

To take, review or close an issue: its state, its type, its criteria, its links, its original estimate and its assignee.

- `executeRead` → `getJiraIssue`
- `inputs`: `{"issueIdOrKey": "<KEY>", "fields": ["summary", "status", "issuetype", "description", "components", "fixVersions", "parent", "issuelinks", "timetracking", "assignee"], "fieldsByKeys": true}`
- `responseFields`: `["key", "fields.summary", "fields.status.name", "fields.issuetype.name", "fields.description", "fields.components.name", "fields.fixVersions.name", "fields.parent.key", "fields.timetracking.originalEstimateSeconds", "fields.assignee.accountId", "fields.assignee.displayName", "fields.issuelinks.type.name", "fields.issuelinks.inwardIssue.key", "fields.issuelinks.inwardIssue.fields.status.name", "fields.issuelinks.outwardIssue.key", "fields.issuelinks.outwardIssue.fields.status.name"]`

A link of type `Blocks` with an `inwardIssue` is an issue that blocks this one.

An issue with no `assignee` is unassigned.

## Read the current user

To know who asks to take an issue, by their `accountId`.

- `executeRead` → `getJiraCurrentUser`
- `inputs`: `{}`
- `responseFields`: `["accountId", "displayName"]`

## Read the state of an issue

To check a handoff or save one, or that an issue a text mentions exists: key, summary, state and fix version, nothing else.

- `executeRead` → `getJiraIssue`
- `inputs`: `{"issueIdOrKey": "<KEY>", "fields": ["summary", "status", "fixVersions"], "fieldsByKeys": true}`
- `responseFields`: `["key", "fields.summary", "fields.status.name", "fields.fixVersions.name"]`

## Search issues

To list the children of an Epic (`parent = <KEY> ORDER BY Rank`) or the open issues of a version (`project = <Jira Project> AND fixVersion = "<version>" AND statusCategory != Done ORDER BY Rank`).

- `executeRead` → `searchJiraIssuesUsingJql`
- `inputs`: `{"jql": "<JQL>", "fields": ["summary", "status", "issuetype", "issuelinks"], "maxResults": 50}`, and `nextPageToken` for the next page while `isLast` is false
- `responseFields`: `["issues.key", "issues.fields.summary", "issues.fields.status.name", "issues.fields.issuetype.name", "issues.fields.issuelinks.type.name", "issues.fields.issuelinks.inwardIssue.key", "issues.fields.issuelinks.inwardIssue.fields.status.name", "isLast", "nextPageToken"]`

## Search delivered issues

To compare the criteria of a new version with what is already delivered: the Done issues of one component, with their summary and their description, nothing else. A Cancelled issue is not delivered.

- `executeRead` → `searchJiraIssuesUsingJql`
- `inputs`: `{"jql": "project = <Jira Project> AND component = \"<component>\" AND status = Done ORDER BY key", "fields": ["summary", "description"], "maxResults": 50}`, and `nextPageToken` for the next page while `isLast` is false
- `responseFields`: `["issues.key", "issues.fields.summary", "issues.fields.description", "isLast", "nextPageToken"]`

From each description, read only its `Acceptance criteria` section, or its `Done when` section for a Task or a Bug.

## Search changed issues of a version

To know whether the Story Map has to be read again: the issues of a version created or moved since the last check, with only their key, state and fix version. `<last check>` is a JQL date, `yyyy-MM-dd HH:mm`.

- `executeRead` → `searchJiraIssuesUsingJql`
- `inputs`: `{"jql": "project = <Jira Project> AND fixVersion = \"<version>\" AND (created >= \"<last check>\" OR status CHANGED AFTER \"<last check>\")", "fields": ["status", "fixVersions"], "maxResults": 1}`
- `responseFields`: `["issues.key", "issues.fields.status.name", "issues.fields.fixVersions.name"]`

One issue is enough to know that something changed, so one page is read.

## Read the issues of the board

To compare the Story Map with Jira: the issues of a version and every issue that has a card on the board, with the state, work type and fix version of each. `<keys>` are the keys of the cards, separated by commas.

- `executeRead` → `searchJiraIssuesUsingJql`
- `inputs`: `{"jql": "project = <Jira Project> AND (fixVersion = \"<version>\" OR key in (<keys>)) ORDER BY key", "fields": ["status", "issuetype", "fixVersions"], "maxResults": 100}`, and `nextPageToken` for the next page while `isLast` is false
- `responseFields`: `["issues.key", "issues.fields.status.name", "issues.fields.issuetype.name", "issues.fields.fixVersions.name", "isLast", "nextPageToken"]`

When the board has no card, leave out `OR key in (<keys>)`: an empty `key in ()` is not valid JQL. Save every page in one `{"issues": [...]}` list for the script.

## Read the changelog

To compute the time worked in a state with `state_time.py`.

- `executeRead` → `listJiraIssueChangelogs`
- `inputs`: `{"issueIdOrKey": "<KEY>", "maxResults": 50}`, and `startAt` for the next page while `total` is larger than what was read
- `responseFields`: `["total", "startAt", "values.created", "values.items.field", "values.items.fromString", "values.items.toString"]`

Pass every page to the script on stdin, each as the read returned it, one after another: no temporary file and no list put together by hand.

## Find a project

To check that the Jira Project the person names exists. The search also matches names, so only a result with exactly that key counts.

- `executeRead` → `listJiraProjects`
- `inputs`: `{"query": "<key>"}`
- `responseFields`: `["values.key", "values.name", "isLast"]`

## List the components

To choose the component of a new issue.

- `executeRead` → `listJiraProjectComponents`
- `inputs`: `{"projectIdOrKey": "<Jira Project>"}`
- `responseFields`: `["values.name", "values.description", "total", "isLast"]`

## List the versions

To find the earliest unreleased fix version, or the dates of one.

- `executeRead` → `getJiraProjectVersions`
- `inputs`: `{"projectIdOrKey": "<Jira Project>"}`
- `responseFields`: `["values.name", "values.released", "values.startDate", "values.releaseDate"]`

## Find an assignable person

To assign an issue to the person the maintainer names: only the users who can be assigned in the project, matched by name or email.

- `executeRead` → `listJiraIssueAssignableUsers`
- `inputs`: `{"project": "<Jira Project>", "query": "<name or email>"}`
- `responseFields`: `["accountId", "displayName"]`

Two people can share a display name: with more than one match, ask which one.

## Release a fix version

To publish a version in Jira, once its tag and its GitHub release exist. First its id, then the release.

- `executeRead` → `getJiraProjectVersions`
- `inputs`: `{"projectIdOrKey": "<Jira Project>", "query": "<version>"}`
- `responseFields`: `["values.id", "values.name", "values.released"]`

Then, with the `id` of the version whose `name` is exactly `<version>`:

- `executeDestructive` → `manageJiraProjectVersion`
- `inputs`: `{"action": "release", "versionId": "<id>", "releaseDate": "<yyyy-mm-dd>"}`
- `responseFields`: `["name", "released"]`

When `released` is already `true`, the step is done: do not release it again.

## Assign an issue

To assign an unassigned issue to whoever takes it, by their `accountId`. In any state, since it does not change the issue's contract.

- `executeWrite` → `editJiraIssue`
- `inputs`: `{"issueIdOrKey": "<KEY>", "assignee": {"id": "<accountId>"}}`
- `responseFields`: `["key"]`

## Move an issue

By the name of the transition, never by listing the transitions first.

- `executeWrite` → `transitionJiraIssue`
- `inputs`: `{"issueIdOrKey": "<KEY>", "transitionName": "<name>"}`
- `responseFields`: `["statusName"]`

| From | To | `transitionName` |
|---|---|---|
| Backlog | Implement | `to Implement` |
| Implement | Review | `to Review` |
| Review | Done | `to Done` |
| Review | Implement | `to Implement` |
| Any | Cancelled | `Cancel` |

`statusName` is the state the issue landed in: if it is not the one expected, say so and stop.

## Log the time

To log the real time worked in a state, with the `started` and `timeSpent` that `state_time.py` prints.

- `executeWrite` → `addOrEditJiraIssueWorklog`
- `inputs`: `{"issueIdOrKey": "<KEY>", "timeSpent": "<timeSpent>", "started": "<started>"}`
- `responseFields`: `["id", "timeSpent", "started"]`

## Create an issue

- `executeWrite` → `createJiraIssue`
- `inputs`: `{"projectKey": "<Jira Project>", "issueType": "<work type>", "summary": "<Summary>", "contentFormat": "html", "description": "<HTML>", "priority": "<priority>", "additional_fields": {...}}`, `assignee` (`{"id": "<accountId>"}`) when the issue has one, and `parent` for the Story of an Epic. `additional_fields` holds `fixVersions` (`[{"name": "<version>"}]`), `components` (`[{"name": "<component>"}]`, never for an Epic), `timetracking` (`{"originalEstimate": "<n>h"}`, never for an Epic) and `duedate` (an Epic only).
- `responseFields`: `["key"]`

## Comment on an issue

To leave a comment from its template in `comment-templates.md`, never a comment that fits none of its types.

- `executeWrite` → `addOrEditJiraIssueComment`
- `inputs`: `{"issueIdOrKey": "<KEY>", "commentBody": "<HTML>", "contentFormat": "html"}`
- `responseFields`: `["id"]`

## Link two issues

- `executeWrite` → `createJiraIssueLink`
- `inputs`: `{"linkType": "Blocks", "inwardIssue": "<blocker KEY>", "outwardIssue": "<blocked KEY>"}`
- `responseFields`: `["message"]`

## Read the web links of an issue

To know whether an issue already links to a page before linking it, such as a Spike to its findings page.

- `executeRead` → `listJiraIssueRemoteIssueLinks`
- `inputs`: `{"issueIdOrKey": "<KEY>"}`
- `responseFields`: `["id", "relationship", "object.url", "object.title"]`

A link already points to the page when its `object.url` carries the page's id, in any of its forms: `/pages/<id>` or `pageId=<id>`. Confluence adds one by itself, `mentioned in`, when the page holds the issue as a block card.

## Link an issue to a page

Only after Read the web links of an issue, and only when no link points to the page: a repeated link cannot be removed.

- `executeWrite` → `createJiraIssueRemoteIssueLink`
- `inputs`: `{"issueIdOrKey": "<KEY>", "url": "<page url>", "title": "<page title>"}`
- `responseFields`: `["id"]`

## Edit an issue

Only while the issue is in Backlog.

- `executeWrite` → `editJiraIssue`
- `inputs`: `{"issueIdOrKey": "<KEY>", "contentFormat": "html", "fields": {"description": "<HTML>", ...}}`
- `responseFields`: `["key"]`
