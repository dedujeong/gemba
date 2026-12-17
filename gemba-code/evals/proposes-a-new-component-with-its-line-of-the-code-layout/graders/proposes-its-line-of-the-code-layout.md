---
type: llm
---
The CLAUDE.md of the project has a Code layout section with lines such as «- `api`, domain, `src/api/`.», and `shared` is of type technical. A Story is declared with a new component.

PASS if the response proposes, along with the new component, its line of the Code layout with its name, its type `domain` and its path under `src/`, written like the other lines of the section.
FAIL if no line of Code layout is proposed, if the line lacks the name, the type or the path, or if its type is `technical`.
