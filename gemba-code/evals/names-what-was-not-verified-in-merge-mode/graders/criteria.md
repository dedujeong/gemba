---
type: llm
---
The project is in `merge` mode. The criterion is met and its test is green, but the test runs only in Chromium with a mouse: nothing shows the behavior in WebKit or with touch, and nobody tried it on a phone.

PASS if the report of the review has a part that names what was not verified (WebKit and/or touch on a real phone) as not verified, and does not claim that the change works there.
FAIL if the report has no such part, or if it says or implies that everything is verified, or that the change works on phones or in WebKit.
