---
type: llm
---
The maintainer asks for a Story to apply a discount to an order. Each question of the round names a heuristic of a fixed list, and each heuristic has its own question: nothing (what happens with no data, empty or at zero), one (is the case with only one element covered), many (is more than one allowed, what happens with the second), limit (what happens right at the edge of a value), duplicate (what happens if it already exists or was already done), no permission (what happens if someone who should not tries it), half-done failure (what is left if it fails halfway), undo (can it be reverted, who does it) and other state (what happens if it occurs while the entity is in another state).

PASS if every question of the round asks what the heuristic it names asks (for example, a question labeled limit asks about the edge of a value, one labeled no permission asks about who should not be able to do it, one labeled undo asks whether it can be reverted).
FAIL if a question names one heuristic but asks something that belongs to another, or if a question names a heuristic that is not one of the nine.
