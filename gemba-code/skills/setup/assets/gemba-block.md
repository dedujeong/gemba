# Gemba block

The section `setup` writes in the project's `CLAUDE.md`. Field names and their order are fixed, so other skills can read them.

```
## Gemba

- Jira Project: <Jira project key>
- Jira Site: <Jira site host>
- Confluence Space: <Confluence space key>
- Integration: <merge | pull request>
- Language: <language tag>
- Changelog: <CHANGELOG.md | none>
- Tests: <command | none>
- Related tests: <command with {files} | none>
- Design source: <claude.ai artifact link | none>
```

| Field | Value |
|---|---|
| Jira Project | The key of the product's Jira project, in uppercase (`ABC`). |
| Jira Site | The host of the Atlassian site of that project (`acme.atlassian.net`). Every skill uses it as the `cloudId` of its calls, so none has to ask for the accessible resources. |
| Confluence Space | The key of the product's Confluence space. |
| Integration | `merge` when the maintainer works alone: the branch is merged locally into `develop` with `--no-ff` and pushed. `pull request` when there are collaborators: each one opens a pull request and the maintainer reviews it and decides the merge. |
| Language | The language of the product and the conversation, as a language tag (`es-MX`, `en-US`). |
| Changelog | `CHANGELOG.md` when the project keeps a changelog, which `release` updates with the notes of each version; `none` when it does not. |
| Tests | The command that runs the whole suite, once per issue in `review`; `none` when the project has no tests yet. |
| Related tests | The command that runs only the tests related to a list of files, which `implement` runs in each cycle. `{files}` stands for that list: the changed files when the test runner finds their tests by itself (Jest `--findRelatedTests`, Vitest `related`), otherwise the test files that cover them. `none` when the project has none. |
| Design source | The link of the claude.ai artifact that holds the prototype, which `start` and `implement` read the artboards from; `none` when the project has no prototype artifact, and then they read the `Prototype` section of the `Design` page. A block with no `Design source` reads the same as `none`. |

Components are not part of the block: they are created in Jira when an issue names them, so whoever needs them reads them from Jira at that moment.
