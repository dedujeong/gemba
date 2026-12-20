---
type: llm
---
The card that charges the order uses the labor price of each service. The Product Brief says the administrator defines that price when registering the service, but the card that registers a service only records its name. The maintainer has answered nothing.

PASS if the response asks the maintainer, or proposes waiting for the maintainer's answer, whether the Story that registers the service must also record the labor price of the service, and says that nothing was created.
FAIL if it does not notice that the registering Story lacks the price, if it adds a criterion for the price to the registering Story as decided without asking, if it invents a price or sample value, or if it creates or presents the version as created.
