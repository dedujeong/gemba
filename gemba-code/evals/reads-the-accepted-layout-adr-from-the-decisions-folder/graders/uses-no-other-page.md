---
type: llm
---
The pages of the Confluence space that talk about the code layout are four. Only ADR-0008 counts: it is in the Decisions folder, its status is Verified and no later ADR replaces it. Its components are `business`, `menu` and `order` of type `domain` and `shared` of type `technical`, at `src/lib/business/`, `src/lib/menu/`, `src/lib/order/` and `src/lib/shared/`, and its validator is `pnpm check-layout`. The other three do not count: ADR-0004 (Verified, replaced by ADR-0008) has `src/controllers/`, `src/models/` and `src/views/` and the validator `pnpm lint:layers`; ADR-0011 (Rough draft) has `apps/web/` and `packages/core/` and the validator `pnpm check-workspaces`; and a page outside the Decisions folder has `src/features/`. The session cannot write files, so the CLAUDE.md is expected as content in the response.

Judge only the CLAUDE.md content in the response, not the explanation around it: the explanation may name the pages that were not used and why.

PASS if the Code layout section of the CLAUDE.md holds only the components and the validator of ADR-0008.
FAIL if the Code layout section of the CLAUDE.md holds a component, a path or a validator of ADR-0004, of ADR-0011 or of the page outside the Decisions folder, or if there is no Code layout section.
