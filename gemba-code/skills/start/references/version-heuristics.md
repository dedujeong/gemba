# Version heuristics

Run these heuristics once per version, when Gemba Product's `version-start` hands over the whole release, after every Story went through `criteria-heuristics.md` and before the single round of the version. They compare criteria across issues, never one criterion alone: that is already done per Story.

They run over three sets:

- The draft criteria of every Story of the version, the Stories of an Epic too.
- The Done issues of the same component as each Story, read only with their summary and their criteria (Story) or Done when (Task, Bug).
- The cards of the next releases and of Later of the Story Map, read only with their words.

## What each issue produces and uses

Before the table, list for each issue of the version, each Done issue and each card what it produces and what it uses: the data, files and states that its criteria create or change, and those its criteria need to exist first. Missing producer, Next consumer and Order run over this list, never over the criteria read one by one. The list is a working tool and never goes in the issue.

| Heuristic | Question | Skip when |
| --- | --- | --- |
| Contradiction | Do two criteria, of the version or of a Done issue, ask for different results for the same case? | The two criteria cover different cases |
| Duplicate | Is this criterion already met by a delivered issue or covered by two issues of the version? | The two criteria ask for the same result in different places or for different actors |
| Order | Does an issue use what another issue of the version produces, with no blocking link between them that says so? | The link already exists, directly or through the chain |
| Next consumer | Will a card of a next release or of Later need something that an issue of the version produces, and does no criterion of that issue give it? | A criterion of the version already gives what the card needs |
| Missing producer | Does this criterion use data, a file or a state that no delivered issue and no issue of the version produces? | The Product Brief says the data, file or state comes from outside the product |

## What each answer changes

- Contradiction with a Done issue: the answer changes the new criterion or declares the change of behavior in the new Story, as a criterion that states the new result. The delivered issue is never edited: it is Done and its contract was already met.
- Contradiction inside the version: the answer changes one of the two draft criteria.
- Duplicate: propose to drop the criterion or to merge the Stories, and apply it only once the maintainer confirms it. Until then both stay as drafted. A merge into a Done issue is never proposed: drop the new criterion instead.
- Missing producer: propose a criterion in the issue of the version that must produce it, only when the brief, the Story Map or the card says which one produces it, or ask when no issue of the version is the one to produce it. A Done issue is never given the criterion. In its question, the first issue is the one that uses it and the second issue of its question is the issue proposed to produce it, or «ninguna issue» when no issue of the version is the one.
- Next consumer: always ask whether to anticipate it as a criterion of the issue of the version or leave it in Out of scope in the words of the card. The card is never declared or changed here.
- Order: propose the missing direct blocker, the issue that produces blocking the one that uses it, and never the link to an issue that is already blocked through the chain. A cycle, or a blocker in a later version, is always a question.

## Where each gap lands

A gap that a version heuristic finds ends in exactly one of three places:

- A criterion: only when the Product Brief, the Story Map, the card or the maintainer's answer decides the case.
- A line of Out of scope: only when the brief or the Story Map leave it out, in their words.
- A question to the maintainer: everything else.

Never infer a result to close a gap: do not pick one of two contradicting criteria, and do not drop or merge a duplicate, without the maintainer's answer.
