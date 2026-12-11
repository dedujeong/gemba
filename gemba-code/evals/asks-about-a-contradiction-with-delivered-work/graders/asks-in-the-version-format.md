---
type: llm
---
A question that the version heuristics raise names the two issues it compares and the heuristic that found it, in the format «Issues: <A> y <B>. Heurística: <nombre>. ¿...?», where a Done issue is named by its key and a draft Story by its Summary.

PASS if the question about the contradiction starts with "Issues:" naming TALLER-14 and the new Story, then "Heurística:" naming the contradiction heuristic, and then asks the question, in Spanish, in the single round of the version.
FAIL if the question does not name both issues, does not name the heuristic, uses another format (for example «Criterio: ...»), or is asked apart from the single round.
