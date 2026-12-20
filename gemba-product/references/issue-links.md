# Link every issue a text mentions

Every text a skill writes in Jira or Confluence (a description, a comment or a page) shows each issue it mentions as a link, so the maintainer opens it without searching for it. Read this file before writing such a text.

1. Find every issue key the text mentions (`<PROJECT>-<n>`), of the project or of another project of the same site.
2. Read each one, once per key: `executeRead` → `getJiraIssue`, with `inputs` `{"issueIdOrKey": "<KEY>", "fields": ["summary", "status"], "fieldsByKeys": true}` and `responseFields` `["key", "fields.summary", "fields.status.name"]`, and the `Jira Site` of the Gemba block as the `cloudId`.
3. A key whose read answered is written as an inline smart link, with nothing inside: `<a href="https://<Jira Site>/browse/<KEY>" data-card-appearance="inline"></a>`, with the `Jira Site` of the Gemba block.

A key that could not be read stays as plain text: tell the maintainer which ones, once and in the project's `Language`, like everything else you say to them.

The title of a page and the block cards a skill already asks for stay as they are.
