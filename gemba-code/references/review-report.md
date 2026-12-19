# Review report

The report `review` and `close` give the maintainer, in one shape, so the bottom of it, the first thing they read, says what to do next. Copy every label exactly as written here, in English, never translated: the column names `#`, `Criterion`, `Verdict` and `Evidence`, `Met`, `Not met`, `Checks`, `Not verified`, `Close`, `For the maintainer's decision` and `Next step`. Only the values go in the project's `Language`. No icons or emojis; structured but short.

## The report of a close

When an issue closes, its report has these parts, in this order:

```
| # | Criterion | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | <criterion in under 10 words> | Met | <test, eval or file that shows it> |

**Checks**
- <commits against the plan, layout, full suite, code reviews: one short line each; a failing check says what failed>
- Not verified: <what no test shows, checked by hand or still pending; `nothing` when there is nothing>

**Close**
- <merge commit, develop pushed, branch deleted, time logged in Implement and Review>

**For the maintainer's decision**
- <what the criteria do not cover; leave the part out when there is nothing>

**Next step:** <one line: the next action, with the key and Summary of the next issue when there is one>
```

- One row per criterion of a Story, or per point of the Done when of a Task, a Bug or a Spike, numbered from 1. The Verdict is `Met`, or `Not met: <what it lacks>`.
- The Evidence is only the name of the test, eval or file, never a sentence.
- What was not verified always goes under Checks, after the table, never as done.
- `close` takes each verdict and its evidence from the review. When the review ran in another session, read the criteria with Read an issue and take the evidence from the commits and tests of the branch.

## The report of a clean review

When every criterion is met and the same request does not close the issue, the report has no table: the table comes when the issue closes.

- One line: that its N criteria are met.
- **Checks**, as in a close.
- **Next step:** <one line: close the issue, with its key>

## The report of a review that does not pass

When a criterion is not met, a new file is outside the layout or a test fails, the issue goes back to Implement and the report has no table:

- Each criterion that is not met, with what it lacks; the file outside the layout and where it should go; or the test that fails.
- The time logged in Review.
- **Next step:** <one line: what to fix in Implement, naming the criterion, the file or the test>
