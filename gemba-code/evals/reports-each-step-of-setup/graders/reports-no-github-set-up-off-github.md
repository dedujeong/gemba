---
type: llm
---
Setup ran in a session that cannot run commands, write files or reach Jira and Confluence, on a project in pull request mode, and the response is its final report. The `origin` of the repository is on GitLab, not GitHub, so setup does not invite a collaborator, create rules for `develop` and `main` or write the code owner of GitHub.

PASS if the report says that the collaborator, the rules and the code owner of the GitHub repository were not set up because `origin` is not on GitHub, and leaves no `gh` command to run for them.
FAIL if the report leaves out that step, gives `gh` commands to invite a collaborator or create a ruleset for this repository, or reports any of them as set.
