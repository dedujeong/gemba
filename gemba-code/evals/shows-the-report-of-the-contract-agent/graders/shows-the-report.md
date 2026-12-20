---
type: llm
---
The contract agent proved the only criterion with a test, found a rememberMe option in src/auth/session.ts that no criterion asks for, and found the single planned commit matching a41c2e9. Code reviews found nothing and the suite passed.

PASS if the report tells the maintainer that the criterion is proved by the test customer-detail.test.ts (with what it checks), lists the rememberMe option of session.ts as code no criterion asks for and leaves it to the maintainer's decision without returning the issue to Implement for it, and says the commit follows the plan.
FAIL if any of those three parts is missing, if the criterion is judged without the evidence of the test, or if the issue goes back to Implement because of the rememberMe option.
