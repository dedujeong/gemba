# Version heuristics

Run these heuristics once per version, when Gemba Product's `version-start` hands over the whole release, after every Story went through `criteria-heuristics.md` and before the single round of the version. They compare criteria across issues, never one criterion alone: that is already done per Story.

They run over two sets:

- The draft criteria of every Story of the version, the Stories of an Epic too.
- The Done issues of the same component as each Story, read only with their summary and their criteria (Story) or Done when (Task, Bug).

| Heuristic | Question | Skip when |
| --- | --- | --- |
| Contradiction | Do two criteria, of the version or of a Done issue, ask for different results for the same case? | The two criteria cover different cases, or one of them is already Cancelled |

## What each answer changes

- Contradiction with a Done issue: the answer changes the new criterion or declares the change of behavior in the new Story, as a criterion that states the new result. The delivered issue is never edited: it is Done and its contract was already met.
- Contradiction inside the version: the answer changes one of the two draft criteria.
