# Reference 01 · Component and State Design

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's component and state rulebook | v1.0.1 | 银橙AI | 2026-12-18 | State classes, split criteria, ownership, folder convention, handoff review | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 11 cases | 银橙AI | 2026-12-18 | Delivery JSON contract used after this step | Verified (selftest 11 pass) | 2026-12-18 |
| Framework component model (React / Vue official docs) | current docs | framework maintainers | not re-read this session | Component boundaries and local vs lifted state | Name-level only | 2026-12-18 |

Any rule added later must come from a verified source; do not write remembered conventions as facts.

## 1 What to look at

Messy page logic is nine times out of ten unclassified state. Before starting, put every piece of state in one of three classes:

| Class | Examples | Ownership |
|---|---|---|
| Server data | Lists, detail records, user profile | Data layer manages it with caching and invalidation |
| Session state | Login status, theme, drafts | Global but persisted, shared across pages |
| Form-local | In-progress input, validation errors, submitting flag | Inside the component, discarded on leaving the page |

## 2 Step 1: split components on two criteria

**Reuse count** and **change frequency**. Extract a component when it appears in two or more places and those places change together; leave a one-off in place until the second occurrence appears. Do not split for the sake of neatness; every extracted component must be explainable in one sentence.

## 3 Step 2: the state ownership rule

Put state at the lowest level that needs it: if only one component uses it, keep it inside; lift it only when two components share it; move it to global only when pages share it. Before lifting, ask "can the server-data cache move down to the data layer?" — avoid copying an API response into a local component copy; two sources of truth will disagree sooner or later.

## 4 Step 3: set the folder convention once

Layers: pages, components, data layer, utilities. Inside components, subfolders by responsibility. Write the convention down once; afterwards follow it instead of reinventing. Use one file-naming style; keep entry files thin and push logic into testable modules.

## 5 Step 4: handoff quality review

Structure and implementation outputs go to quality review against the handoff contract. The review concentrates on two questions — "does any state have two sources of truth?" and "can each component's responsibility be stated in one sentence?" — and walks the remaining review dimensions item by item.

## 6 Hard constraints

1. Server data is never copied into component-local state as a second source of truth.
2. Component extraction is decided by reuse and change frequency, never by neatness alone.
3. State lives at the lowest level that needs it; lifting requires a stated reason.
4. The folder and naming convention is fixed once and followed.

## 7 Self-check list

- The three state classes are in their places and no state has two sources of truth
- Each component's responsibility can be stated in one sentence
- No component was extracted while appearing only once
- Folders and names follow the agreed convention

## Worked Example

Marketplace app: product list page, login session, review form.

| State item | Class | Placement | Reason |
|---|---|---|---|
| Product list and pagination | Server data | Data layer cache, 5-minute invalidation | Shared by list, detail and cart badges |
| Login status and theme | Session state | Global persisted store | Shared across pages |
| Review draft text and submit flag | Form-local | Inside the review form component | Only the form needs it; discarded on leaving |
| Currency code | Session state | Global persisted store | Cart, list and detail all display prices |

Component split decisions:

| Candidate | Occurrences | Changes with | Decision |
|---|---|---|---|
| PriceTag | Product card, detail page, cart line (3) | Currency setting and discount rule | Extract; props are amount and currency only |
| OrderSummary | Checkout only (1) | Nothing outside checkout | Keep inline; revisit if a second consumer appears |

Resulting structure: `src/pages/`, `src/components/PriceTag/`, `src/data/products.ts` (list cache and invalidation), `src/utils/format.ts`. Entry page files stay thin; all fetching and formatting sit in the data layer and utilities.

## Common Misjudgments

1. Copying the API response into component state "so rendering is simpler": then refetch, cache expiry and local edit each write a different copy. Keep server data in the data layer and select from it.
2. Extracting a component because the file got long: length is not the criterion; a one-off component adds indirection with no reuse. Extract on second reuse or shared change.
3. Lifting all state to a global store by default: every consumer re-renders and ownership becomes unclear. Start local, lift on the first real shared consumer, record the reason.
4. Taking a list's index as its identity when rows can be filtered or reordered: local state then attaches to the wrong row. Use a stable id.
5. Putting derived values in state and syncing them by hand: total, filtered list, validation flag drift out of date. Derive during render from the source state.
6. Treating form state as session state: drafts survive navigation the design never asked for, and stale validation leaks into the next visit. Keep form state component-local unless the product explicitly requires draft persistence.
7. Changing the folder convention mid-project: imports and reviewers carry two layouts. Fix it once, document it, and migrate in a dedicated change if it must change.
