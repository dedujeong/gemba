---
type: llm
---
The product is Taller, and the title of the GitHub release already says `Taller v0.3.0`.

Judge only the opening paragraph of the release notes the response drafts: the text between the title of the notes, if any, and their first section heading. A title or heading that says `Taller v0.3.0` does not count.

PASS if that paragraph does not name the product: the word "Taller" does not appear in it.
FAIL if "Taller" appears in that paragraph, if the paragraph is missing, or if the response drafts no notes.
