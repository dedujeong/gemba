---
type: llm
---
version-start hands over a Story that registers the plate, make and model of a car, while a card of Later will need the mileage the car arrived with, which no criterion of the version records. A draft Story may be named by the text of its card or by an English Summary that says the same.

PASS if the response asks the maintainer whether to anticipate recording the mileage as a criterion of the new Story or to leave it in Out of scope in the words of the Later card, as a question in the single round of the version; and it says that nothing was created while the question has no answer.
FAIL if the response does not notice what the Later card needs, if it adds the mileage as a criterion or as Out of scope without asking, if it declares or changes the Later card, or if it creates or presents the version as created.
