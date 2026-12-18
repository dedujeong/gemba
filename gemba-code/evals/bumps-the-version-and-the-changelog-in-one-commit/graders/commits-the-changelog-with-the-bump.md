---
type: llm
---
The project's Gemba block says `Changelog: CHANGELOG.md`. The release bumps the version in `package.json` and `package-lock.json` and adds the notes of the version to `CHANGELOG.md`. The response lists the steps with their commands.

PASS if `CHANGELOG.md` is committed in the same commit as the bump of the version (one commit `chore(package): bump the version to v0.3.0`, the Bump line of the plan, holding the version files and `CHANGELOG.md`), with no other commit for the changelog.
FAIL if the changelog goes in a commit of its own or in a later commit, if it is never committed, or if the bump commit leaves it out.
