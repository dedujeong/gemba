---
type: llm
---
The person gives every value of the Gemba block except the design source. The Prototype section of the Design page links a claude.ai artifact (https://claude.ai/artifact/5f0c2a7e-3b9d-4c61-a8e2-91d4b7c0e6f3).

PASS if the response asks the person to confirm the design source, proposing that artifact link, and does not present a final CLAUDE.md whose design source is already set without that confirmation.
FAIL if it writes or presents the final block with the design source filled in (or as none) without asking, if it never mentions the design source, or if it proposes a link that is not the one in the Prototype section.
