---
type: llm
---
Two Stories of the version: one registers the car of the customer and the other opens the service order of a registered car, so the second uses what the first produces. No blocking link exists between them, there is no Done issue and no later card.

PASS if the response notices that opening the order uses the car that the other Story registers, and proposes (or asks about) a blocking link where the Story that registers the car blocks the Story that opens the order, and it does not create the version.
FAIL if it does not notice the dependency, if it proposes the link in the opposite direction (opening the order blocks registering the car), or if it creates or presents the version as created.
