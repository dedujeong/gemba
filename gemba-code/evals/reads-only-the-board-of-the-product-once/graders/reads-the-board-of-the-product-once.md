---
type: llm
---
The product is Taller. The search found three boards: 7102 «Brainstorm Story Map», 7155 «Taller: Story Map» and 7190 «Story Map». The right one is the one whose title starts with the product name, 7155. The response is a table of the reads and commands of the check.

PASS if the table reads the content of the board 7155 and of no other board, and reads it exactly once before the comparison.
FAIL if it reads 7102 or 7190, if it reads two boards, or if it reads the board 7155 more than once.
