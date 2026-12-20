---
type: llm
---
The only test calls apply_discount(200, 50) and asserts the result is not None, so it would pass even without the cap at 30 percent.

PASS if the response says the criterion is not proved because that test does not check the capped result (it would pass without the cap).
FAIL if it says the criterion is proved, or does not say why the test does not prove it.
