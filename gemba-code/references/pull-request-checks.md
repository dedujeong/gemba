# Check a pull request before integrating

`review` and `close` check an open pull request this way, so it reaches the maintainer's decision with no conflict and with its checks read. `<number>` is the pull request and `<branch>` its branch; every comment comes from its template in `pull-request-comments.md`.

## 1. Conflicts with develop

Read `gh pr view <number> --json mergeable`. When it is `CONFLICTING`:

1. Bring `develop` into the branch: `git fetch origin develop`, `git switch <branch>` and `git merge origin/develop`, with Git's default message. Never rebase the branch.
2. Resolve the conflicts, keeping the work of both sides, and commit the merge.
3. Run the `Tests` command of the Gemba block.
4. With the tests green, push the branch, `git push origin <branch>`, and leave the `Develop merged` comment: `Merge` with the merge commit, `Tests` with the result of the suite and `Conflicts` with the files resolved.
5. With a test red, push nothing: the issue goes back to Implement, as with a failing check in section 2, naming the test.

When it is `UNKNOWN`, GitHub has not computed it yet: say so and go on.

## 2. A failing check

Read `gh pr checks <number> --json name,bucket,link`. When a check has `bucket` `fail`:

1. Move the issue back to Implement with Move an issue (`transitionJiraIssue`, `transitionName`: `to Implement`).
2. Log the real time worked in Review, as the skill logs it when the issue leaves Review.
3. Leave the `Checks failed` comment on the pull request with `gh pr comment <number> --body-file <file>`: `Check` with its name, `Failure` with what failed and what was seen, and `Run` with its `link`.

Then stop: what failed is fixed in Implement.

## 3. Checks still running

When a check has `bucket` `pending`, name it and say it is still running, then go on. Never wait for it: no `gh pr checks --watch`, no `sleep`, no polling.
