---
name: implement
description: Take an issue from Backlog, move it to Implement with its branch created from develop, and start its work by exploring the code before changing anything. Taking an Epic moves it to Implement and takes its first child that is in Backlog and not blocked.
when_to_use: Use when someone says "toma", "implementa", "empecemos con" or "vamos con" followed by an issue key. Also use when someone asks to address the review of a pull request ("atiende la revisión", "atiende los cambios del pull request"). Also use when the test of a Spike ends, to publish its findings.
effort: high
argument-hint: "[issue-key]"
arguments: [key]
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(git log *)
  - Bash(git status *)
  - Bash(git diff *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py)
---

# Implement an issue

You take one issue from Backlog and start its work: its branch exists and the issue is in Implement before the first change, and the work begins by exploring.

## 1. Find the project

The `## Gemba` block of the project's `CLAUDE.md` arrives already loaded:

!`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py`

When the request already gives the block, use it as it is. When the block above is empty, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py` yourself once; when it prints nothing too, the project has no block. Take from it: `Jira Project`, `Language`, `Tests` and `Related tests`.

- If it is missing, propose running `setup` first and stop.
- Use its `Jira Site` as the `cloudId` of every call; only when the block has none, get it once with `getAccessibleAtlassianResources` and propose running `setup` to add it.
- Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`.
- Every call to Confluence is the one written in `../../references/confluence-calls.md`, with its `inputs` and `responseFields`.
- Talk with the person in `Language`.

When the block has no `Related tests` command, or it is `none`, say it once and run the `Tests` command instead wherever this skill runs the related tests; do not say it again at each step, and never make up a related-tests command.

## 2. Take the issue

The issue is `$key`, the key passed to the skill; when that is empty, it is the key the person named. Read the issue with Read an issue (`getJiraIssue`), which includes its links. Do not take it, and say why, when:

- It is not in Backlog: say which state it is in. The exception is an issue in Review whose pull request the person asks to address: address it as in section 11.
- An issue that blocks it is not Done or Cancelled: name the blocking issue and its state. Jira does not enforce this, so the check is yours.
- It is assigned to someone other than whoever asks for it, the current user of Read the current user (`getJiraCurrentUser`): say to whom it is assigned. An Epic is not checked; the child taken is.

When it is not taken, no branch is created and the issue stays where it is. An unassigned issue is assigned to the current user with Assign an issue (`editJiraIssue`) before its branch is created, and then taken. When the current user cannot be read, say so once, assign nothing and go on. Then, by its work type:

- Story, Task or Bug: create its branch and move it to Implement, as in section 3, then walk the work, as in section 6. If the maintainer said the change is mechanical, the plan of section 7 is skipped.
- Spike: create its branch in a separate worktree and move it to Implement, as in section 4.
- Epic: an Epic has no branch. Move it to Implement and take its first child, as in section 5.

## 3. Create the branch and move the issue

1. From `develop`, create the branch `<type>/<KEY>-<slug>`: the work type in lowercase and the Summary as a slug of lowercase letters, digits and single hyphens (`story/ABC-12-export-invoices-as-csv`).
2. Move the issue to Implement with Move an issue (`transitionJiraIssue`, `transitionName`: `to Implement`).
3. Move its Epic, as in `../../references/epic-moves.md`.

The branch comes first, so the issue never reads Implement without a branch. Carry nothing else onto it: leave any uncommitted change of the working tree uncommitted.

## 4. Take a Spike

A Spike is never worked on a branch of the main working tree, which stays on `develop`. Create a worktree in `.claude/worktrees/`, which `.gitignore` already ignores, with the Spike's branch from `develop`: `git worktree add -b spike/<KEY>-<slug> .claude/worktrees/<KEY>-<slug> develop`. Then move the Spike to Implement and work in that worktree.

## 5. Take an Epic

1. Move the Epic to Implement with Move an issue (`transitionJiraIssue`, `transitionName`: `to Implement`). It has no branch.
2. List its children in rank order with Search issues (`parent = <KEY> ORDER BY Rank`). The first child is the first one that is in Backlog and has no open issue blocking it, read from its links.
3. Take that child by its work type, as in section 2. Take one child only; the next one is taken when the person asks for it.

## 6. Walk the work

Before changing anything, go and see where the work happens, without modifying a file, a test or the repository:

- Read the issue: its criteria (Story) or Done when (Task, Bug), and its links.
- Read the code it touches and the tests that already cover that code.
- Look at the recent history: `git log` of those files.
- Read the `## Code layout` section of the project's `CLAUDE.md`. When the project has none, say so once: never invent a layout, so no new component gets a line and the commits have no scope. When it has one and the component of the issue has no line there, it is a new component, confirmed when the issue was declared: its line goes in the plan, in section 7.
- Run only the tests that cover the code you will touch, with the `Related tests` command of the block and those files, and note which pass. Never the whole suite here.
- When you will touch a file that other files use, such as a shared component or a helper, run its own tests too, not only the tests of the code that uses it.
- For a Bug, reproduce it by hand and note what you saw.
- For an interface Story, read its `### Artboards` section and then only those artboards, never the whole prototype:
  - With a `Design source` in the block that is a claude.ai artifact link, each one's `project/<Name>.dc.html` with Read an artboard of `../../references/artifact-calls.md`. When the artifact cannot be opened, stop and say so, and never read the `Design` page in its place.
  - With a `Design source` of `none`, or a block with no `Design source`, from the `Prototype` section of the `Design` page.
  - If the Story has no `### Artboards`, stop and ask which artboards it uses before reading the design.
  - A Story with no screen reads no design.

What you find feeds the plan, in section 7; it is not a separate deliverable.

## 7. Plan the work

The plan is skipped only when the maintainer says the change is mechanical, in the request or later (a rename, a move, formatting: they decide it, you never decide by yourself that a change is mechanical). Then do not enter plan mode and do not present a plan: go straight on to section 8, starting with the red test. The walk of section 6 still happens. Without that indication, plan as follows.

When the walk is done and before any code or test changes, enter plan mode (`EnterPlanMode`) and present the plan:

- The commits you intend to make, in order: first the mechanical changes (renames, moves, formatting), each in its own commit, then at least one commit per criterion.
- A new component of the issue in a project with a `## Code layout` section, as the walk found it: the first commit of the branch writes its line into `## Code layout` and nothing else, as `docs: add <component> to the code layout`. Propose the line as `start` does: its name, its type (`domain`, or `technical` only for a cross-cutting Task) and its path, following the pattern of the lines already there. Approving the plan confirms it, and the commits after it take the component as their scope when they touch its area.
- A project with no `## Code layout` section: no commit writes a line or creates the section, and no commit has a scope, even for a new component.
- For each criterion, the test that will show it and why it fails now.
- A criterion the code already meets, as the walk found it: say so, and its test goes in its own `test:` commit, which passes from the start and carries no code.
- A criterion too big for one commit is split here, by behavior, into commits you would revert separately, each one a red, green, refactor cycle. If it cannot be split, say so in the plan and let the person decide: the issue is not edited outside Backlog.
- Anything the walk found that the criteria do not cover. If a criterion looks wrong or incomplete, say so: the issue is not edited outside Backlog, so the person decides, and their decision is left on the issue as a `Contract gap` comment, from `../../references/comment-templates.md`, with Comment on an issue (`addOrEditJiraIssueComment`).

Write the plan in the project's `Language`, the plan file included: its sentences, the purpose of each commit and what each test checks. Only headings, labels, commit messages, paths and code stay in English, even when the issue and the code are in English.

Change nothing until the maintainer approves the plan (`ExitPlanMode`). Then build it, as in section 8.

## 8. Build each criterion

Once the plan is approved, build the criteria in the planned order, each one in a red, green, refactor cycle. In each step, run the test of the criterion and the `Related tests` command with the files that changed, never the whole suite. An end-to-end test runs only when the change touches a route or a screen it walks; otherwise it stays out, even when the command would include it.

When the change touches a file that other files use, run its own tests in that same step, besides the tests of the change: the tests of the new behavior do not show what the change broke in the shared file.

1. Red: write the test of the criterion and run it. It must fail for the expected reason, the one the plan gave.
   - A test that fails for another reason than the criterion, such as the harness or a fixture, is not red yet: fix that reason in its own `test:` commit, before the commit of the criterion, with the rest of the suite still green, and run the test again until it fails for the expected reason.
   - When the plan said the code already meets the criterion, its test passes from the start: commit it alone as `test:` and go on to the next criterion.
   - Any other test that passes before the code is wrong: fix it, and when the code really meets the criterion and the plan did not say so, tell the maintainer before committing it.
2. Green: write the least code that makes it pass.
3. Refactor with the tests still green.
4. Commit the test and the code together. Red is never committed. The message is one line, with no body or footer:

   `<type>(<scope>): <description>`

   - `<type>` is one of `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `revert`, `style`, `test`.
   - `<scope>` is the name, in lowercase, of the `## Code layout` area of the code the change touches, whether it is `domain` or `technical`, never the component of the issue by default:
     - The tests of that code are not an area of their own: a commit with code and its tests takes the area of the code.
     - A commit with only tests takes the area they cover, and none when they cover two or more.
     - The test harness itself (helpers, fixtures, configuration) takes the area that holds it, such as `tests`.
     - When no area fits, or the change touches two or more, the commit has no scope: leave out the parentheses.
   - `<description>` starts with a verb in the imperative mood, has no final period and keeps proper names in their canonical form (Jira, GitHub, API).
   - The issue key does not go in the message; only the branch carries it.

A commit is one change you would revert whole, and it leaves the branch working. A mechanical change (a rename, a move, formatting) goes in its own commit before the behavior change. Build the commits as the plan split them.

When building a criterion would contradict the approved plan (a file the plan said does not change, a behavior it said stays, a different split of the commits), stop and tell the maintainer before making the change: what the plan said, what the build needs and why. Go on only with their answer. Never make the change first and report it afterwards.

A commit not yet pushed that has to be rebuilt, not only corrected (split, reordered, its message changed), is rebuilt in place, without moving the branch off `develop`:

1. Run `GIT_SEQUENCE_EDITOR="sed -i.bak 's/^pick <sha>/edit <sha>/'" git rebase -i --keep-base --exec "<Tests>" develop`, with `<sha>` the hash of the commit exactly as `git log --oneline` shows it and `<Tests>` the `Tests` command of the block, with any double quote in it escaped, which runs after each commit so every commit of the branch stays green. With `Tests` `none`, say that the project has no suite and leave out `--exec`.
2. Check with `git status` that the rebase stopped at that commit: when it ran to the end, the hash did not match and nothing was rebuilt.
3. When the rebase stops at the commit, rebuild it. To change its message, `git commit --amend -m "<message>"`; never `reword`, which opens an editor. To split it, in this order:
   1. `git reset HEAD~1`.
   2. For each new commit but the last: `git add` its files and `git commit`, and only then test that commit alone, since `--exec` tests only the last commit of the stop: `git stash push --include-untracked`, `<Tests>`, `git stash pop`.
   3. `git add` and `git commit` the last one; `--exec` tests it when the rebase continues.
4. Then run `git rebase --continue`. When a commit fails its tests, the rebase stops there: fix it before continuing.

A correction is still folded with `git commit --fixup` and `GIT_SEQUENCE_EDITOR=: git rebase -i --keep-base --autosquash develop`, which keeps the base even when `develop` moved.

Never skip, weaken or delete a test to get green. If the test is wrong, say why and fix it in its own commit.

When a test or a rule of the repository that already existed fails while you build, it is information, not an obstacle:

1. Read it and say what it protects.
2. Find the piece where the cause lives. When your change needs something another piece does not give, that piece is the one that changes.
3. Make the change there. Never change the approach only to get around it: a way that leaves the test green and its cause in place is not a fix.

## 9. Finish

When every criterion is built and the tests of the change are green, without running the full suite, log the real time worked in Implement on the issue with Log the time (`addOrEditJiraIssueWorklog`). The script computes the time, never you:

1. Read the issue's changelog with Read the changelog (`listJiraIssueChangelogs`), every page, and run the script:
   - In one command, pass every page on stdin, each as the read returned it, with no temporary file and no list put together by hand: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py Implement <<'EOF'` followed by the pages and `EOF`.
   - Add `--estimate <originalEstimateSeconds>` when the issue has an original estimate, read with Read an issue.
   - The script takes the last stretch the issue spent in Implement, the one still open or the one that just closed, which is the one not logged yet, and prints `started` and `timeSpent`.
2. Log those two values. Never copy the original estimate. When the script prints `confirm` true, show `started` and `timeSpent` and ask the maintainer before logging; otherwise log without asking. When the maintainer gives another time, log theirs, with the same `started`. When the script says the issue never entered the state, log nothing and say so.

Tell the person the time you logged, so they can correct it. Moving the issue to Review is not part of this skill.

## 10. Finish a Spike

A Spike has no criteria to build and does not follow TDD: its test answers the question. When the test ends, and not before, publish its answer in a findings page in the product's Confluence space, never in the issue or the repo:

1. Search for the `Work` > `Spikes` folders of the space with Search content (`searchConfluence`); create a folder with Create a folder (`createConfluenceContent`) only if it does not exist.
2. Create the page there with Create a page (`createConfluenceContent`):
   - Title it `<KEY> <Summary>` exactly as in Jira, with the issue as a block card at the top and then the sections Recommendation, Options, Impact on scope and Sources.
   - Answer the Spike's question in it, with what the test showed. Every issue it mentions is a link, as in `../../references/issue-links.md`.
   - Sources lists, as block cards (`<a href="URL" data-card-appearance="block"></a>`, one per line), every ADR and every link consulted while running the test. Sources never cites the Spike's branch or its worktree, which are deleted when the Spike closes.
   - Set it to Rough draft with Set the status of a page (`setConfluenceContentStatus`).
3. Link the issue to the page once: read its web links with Read the web links of an issue (`listJiraIssueRemoteIssueLinks`); when one already carries the page's id, link nothing, since Confluence links the issue by itself from its block card; otherwise link it with Link an issue to a page (`createJiraIssueRemoteIssueLink`).

Then log the real time worked, as in section 9. Moving the Spike to Review is not part of this skill.

## 11. Address the review of a pull request

Only when `Integration` is `pull request` and the issue is in Review with its pull request open.

1. Read the review: `gh pr view <branch> --json number,url,reviewDecision,reviews,comments`, and the comments on lines with `gh api repos/{owner}/{repo}/pulls/<number>/comments`. When no review is in `CHANGES_REQUESTED`, change nothing and say so.
2. Return the issue:
   - Move it to Implement with Move an issue (`transitionJiraIssue`, `transitionName`: `to Implement`).
   - Leave the `Returned` comment of `../../references/comment-templates.md` with Comment on an issue (`addOrEditJiraIssueComment`): its `Gap` sums up the changes requested and who requested them.
   - Log the real time worked in Review, as in section 9, with `Review` as the state for `state_time.py`.
3. Fix each requested change in new commits, each in its red, green and refactor cycle, as in section 8. The branch is already pushed: never `git commit --fixup`, `--amend`, `git rebase` or `git push --force` on it. Then push the branch, `git push origin <branch>`.
4. Answer every comment of the review with the `Thread reply` template of `../../references/pull-request-comments.md`: `Commit` with the hash of the commit that addresses it, or `Reason` with why it is not changed.
   - A comment on a line is answered in its own thread: `gh api repos/{owner}/{repo}/pulls/<number>/comments/<id>/replies -F body=@<file>`.
   - A general comment is answered with `gh pr comment <number> --body-file <file>`, quoting it.
   - Never resolve a thread: that belongs to whoever reviews.

Then log the real time worked in Implement, as in section 9. Moving the issue to Review is not part of this skill: its review asks again for the review of whoever requested the changes.
