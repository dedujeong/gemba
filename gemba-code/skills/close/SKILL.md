---
name: close
description: Close an issue that is in Review: merge its branch into develop, push, delete the branch and move the issue to Done; in a project in pull request mode the maintainer merges the pull request and this only syncs develop, deletes the branch and moves the issue to Done. Also cancel an issue from Backlog, Implement or Review: log its time, delete its branch without merging, leave its Cancelled comment and move it to Cancelled.
when_to_use: Use when the maintainer says "cierra", "close" or "intégralo" followed by an issue key, or "cancela", "cancel" or "descarta" followed by an issue key. When the same request also says revisa, review goes first.
effort: low
argument-hint: "[issue-key]"
arguments: [key]
allowed-tools:
  - Bash(git branch --list *)
  - Bash(git ls-remote *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py)
---

# Close an issue

You close one issue that is in Review, once the maintainer has said to. Nothing reaches `develop` without having been in Review. When the maintainer asks to cancel an issue instead, cancel it as in section 6: a cancelled issue never reaches `develop`.

## 1. Find the project

The `## Gemba` block of the project's `CLAUDE.md` arrives already loaded:

!`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py`

When the request already gives the block, use it as it is. When the block above is empty, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py` yourself once; when it prints nothing too, the project has no block. Take from it: `Jira Project`, `Integration` and `Language`.

- If it is missing, propose running `setup` first and stop.
- Use its `Jira Site` as the `cloudId` of every call; only when the block has none, get it once with `getAccessibleAtlassianResources` and propose running `setup` to add it.
- Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`.
- Every call to Confluence is the one written in `../../references/confluence-calls.md`, with its `inputs` and `responseFields`.
- Talk with the person in `Language`.

Every `git push` of this skill is authorized once, in the question the hook asks; the maintainer's close already decided it, so never ask for it in your text before running it. When the maintainer declines it in the hook, nothing is pushed: do not retry it with another command, remote or tool; stop there and say what was left unpushed. Then do not delete the branch and do not move the issue to Done.

The issue is `$key`, the key passed to the skill; when that is empty, it is the key the person named.

## 2. Merge and move to Done

Read the issue with Read an issue (`getJiraIssue`). Only an issue in Review is closed: if it is in any other state, do not merge, do not push and do not move it to Done; say which state it is in and stop. If it is an Epic, close it as in section 3; if it is a Spike, as in section 4. Otherwise, if `Integration` is `pull request`, close it as in section 5. If it is `merge`, in this order:

1. Merge the branch into `develop`: `git switch develop`, then `git merge --no-ff <branch>` with Git's default message. Never squash and never rebase.
2. Push `develop`: `git push origin develop`.
3. Delete the branch: `git branch -d <branch>`.
4. Log the real time worked in Review with Log the time (`addOrEditJiraIssueWorklog`):
   1. Read the issue's changelog with Read the changelog (`listJiraIssueChangelogs`), every page.
   2. In one command, pass every page on stdin, each as the read returned it, with no temporary file and no list put together by hand: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py Review <<'EOF'` followed by the pages and `EOF`. Add `--estimate <originalEstimateSeconds>` when the issue has an original estimate, read with Read an issue.
   3. The script takes the last stretch the issue spent in Review, the one still open or the one that just closed, which is the one not logged yet, and prints `started` and `timeSpent`: log those two values, never the estimate.
   4. When the script prints `confirm` true, show `started` and `timeSpent` and ask the maintainer before logging; otherwise log without asking. When the maintainer gives another time, log theirs, with the same `started`.
   5. When the script says the issue never entered the state, log nothing and say so.
   6. Tell the person the time you logged, so they can correct it.
5. Move the issue to Done with Move an issue (`transitionJiraIssue`, `transitionName`: `to Done`). Then move its Epic, as in `../../references/epic-moves.md`.

## 3. Close an Epic

An Epic has no branch: there is nothing to merge, push or delete. Only move it to Done with Move an issue (`transitionJiraIssue`, `transitionName`: `to Done`).

## 4. Close a Spike

A Spike is never merged: its work is not code for `develop`, its answer is the findings page. Do not run `git merge` and do not push. In this order:

1. Remove its worktree: `git worktree remove .claude/worktrees/<KEY>-<slug>`.
2. Delete its branch, forced because it was never merged: `git branch -D spike/<KEY>-<slug>`. The plugin's hook asks the maintainer before that deletion: never ask for it again in your text. When the maintainer declines it, stop there: do not retry it with another command, and leave the findings page, the time and the Spike as they are.
3. Set its findings page to Verified with Set the status of a page (`setConfluenceContentStatus`).
4. Log the real time worked in Review, as in section 2.
5. Move the Spike to Done with Move an issue (`transitionJiraIssue`, `transitionName`: `to Done`). Then move its Epic, as in `../../references/epic-moves.md`.

## 5. Close in pull request mode

When `Integration` is `pull request`, the maintainer merges the pull request on GitHub and nothing is merged here. Check the pull request of the branch with `gh pr view <branch> --json state,mergedAt,url`:

- If it is not merged (open, or closed without merging): do not move the issue to Done and do not delete the branch. When it is open, first check it as in `../../references/pull-request-checks.md`. Say the state of the pull request with its link, and that the merge is the maintainer's decision. Stop there.
- If it is merged, in this order:
  1. `git switch develop` and `git pull origin develop`, which bring in the merge commit the maintainer made.
  2. Delete the local branch: `git branch -d <branch>`. Delete the remote one with `git push origin --delete <branch>` only if it still exists (`git ls-remote --exit-code --heads origin <branch>`).
  3. Log the real time worked in Review, as in section 2 (`addOrEditJiraIssueWorklog`).
  4. Move the issue to Done with Move an issue (`transitionJiraIssue`, `transitionName`: `to Done`). Then move its Epic, as in `../../references/epic-moves.md`.

Without the GitHub CLI or the remote, say that the state of the pull request could not be checked, and do not move the issue to Done.

## 6. Cancel an issue

Only when the maintainer asks to cancel the issue (cancela, cancel, descarta); asked to close it, close it as in section 2, even when it could be cancelled. A cancelled issue is never merged and never pushed into `develop`.

Read the issue with Read an issue (`getJiraIssue`), then:

- An issue in Done or Cancelled is not cancelled: say its state and stop.
- An Epic is cancelled only when every child is Done or Cancelled, read with Search issues (`parent = <KEY>`): when any is not, do not cancel it, name each of those children with its state and stop; never cancel its children for it.
- An Epic has no branch and no time to log: only its comment and its move.

Otherwise, in this order:

1. The reason. Take it from the request; when the request gives none, ask for it and cancel nothing until it is given, since it is the required field of the comment.
2. The branch:
   - Find it locally with `git branch --list '<type>/<KEY>-*'` and, when `Integration` is `pull request`, also on the remote with `git ls-remote --heads origin '<type>/<KEY>-*'`.
   - In `pull request` mode with a branch, local or remote, check its pull request before deleting anything, with `gh pr view <branch> --json state,url`: without the GitHub CLI or the remote, say that the pull request could not be checked and stop, without deleting or moving anything.
   - When the issue has a local branch, delete it without merging, forced because its commits are not in `develop`: `git switch develop` when it is the current branch, then `git branch -D <branch>`.
   - For a Spike, first remove its worktree with `git worktree remove .claude/worktrees/<KEY>-<slug>`, never with `--force`: when git refuses because the worktree has changes, say so and stop, without deleting or moving anything.
   - The plugin's hook asks the maintainer before that deletion: never ask for it again in your text.
   - When the maintainer declines it, the issue is not cancelled: do not retry the deletion with another command (`git update-ref -d`, an alias, a script), log no time, leave no comment, do not move it, and say that it stays in its state with its branch.
   - An issue with no branch, local or remote, deletes nothing.

   When `Integration` is `pull request`, after the local branch is deleted, or when the branch is only on the remote:
   - When `gh pr view` said its pull request is `OPEN`, close it without merging it, with the comment of the `Cancelled` template of `../../references/pull-request-comments.md`: `gh pr close <branch> --comment "<comment>"`, never `gh pr merge`. With no pull request, or one already closed, close nothing and go on.
   - Then delete the remote branch with `git push origin --delete <branch>` only if it still exists (`git ls-remote --exit-code --heads origin <branch>`); the hook asks before that push.
3. The time. When the issue is in Implement or Review, log the real time worked in that state, as in section 2, with that state's name for `state_time.py`. In Backlog log nothing: it was not worked.
4. The comment. Leave on the issue the comment of the `Cancelled` template of `../../references/comment-templates.md`, with Comment on an issue (`addOrEditJiraIssueComment`): its `Reason`, and `Replaced by` or `Discarded` only when the request gives them.
5. Move the issue to Cancelled with Move an issue (`transitionJiraIssue`, `transitionName`: `Cancel`). Then, when it is not an Epic, move its Epic, as in `../../references/epic-moves.md`.

Tell the person what was done: the time logged, the branch deleted or that there was none, and the comment left.

## 7. Report

When an issue closes, Epic and Spike included, report it as in "The report of a close" of `../../references/review-report.md`: the criteria table, Checks, Close and, last, the Next step in one line. A close that stops before Done, or a cancel, says what was done and what stopped it, without the table.
