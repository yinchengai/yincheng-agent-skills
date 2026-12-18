# Reference 03 · Loading, Empty, Error States and Copy Conventions

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's state and copy rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four/five states per page, copy conventions, skeletons, checklist | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 11 cases | 银橙AI | 2026-12-18 | States must cover loading, empty, error, success keywords | Verified (selftest 11 pass) | 2026-12-18 |
| Web Content Accessibility Guidelines (error identification, status messages) | current WCAG | W3C | not re-read this session | Error text should identify the problem and suggest a fix | Name-level only | 2026-12-18 |

## 1 What to look at

Every page has at least four states: **loading, empty data, error, success**; pages involving permissions add **no permission**. Check page by page before delivery — a page missing any state is not done. Tests and users probe exactly these corners; the main path is rarely where the problems are.

## 2 Step 1: check the four states page by page

| State | Requirement |
|---|---|
| Loading | Perceivable progress feedback; beyond a threshold, show an estimated wait |
| Empty | Say why it is empty and what the user can do next |
| Error | Say what happened and what recovery action is available; never dump a raw error code |
| Success | The main path, usually already covered |

For the no-permission state, state what permission is needed and who to ask for it.

## 3 Step 2: unify copy conventions

One meaning, one wording site-wide: a failed load is "Load failed", not "Something went wrong" here and "Request error" there. Copy never exposes internals: no API names, no status codes, no stack snippets. Action verbs stay consistent (if the button says "Retry", the hint also says "Retry", not "Try again").

## 4 Step 3: degradation and skeletons

Loading state uses a skeleton or placeholder whose dimensions match the real content to prevent layout shift. Error state offers two actions: Retry and Back. For critical data, a "retry automatically later" degraded path may be offered. Degradation does not mean swallowing the error — reassure the user on screen and log the failure faithfully.

## 5 Step 4: delivery checklist

Produce a per-page state checklist: each page by each state, marked implemented, copy text, and how to reproduce it. This table goes to quality review as test input; a missing state is sent back.

## 6 Hard constraints

1. Four states (five where permissions apply) — missing one means the page is not done.
2. Error copy never exposes internal details and must offer a recovery action.
3. One meaning uses one wording site-wide.
4. The state checklist is handed to quality review with the delivery.

## 7 Self-check list

- Every page's states are checked item by item and recorded
- Empty, error and no-permission states all tell the user what to do next
- Copy is unified site-wide and leaks no internal terms
- Placeholder dimensions match the real content
- The checklist has been handed to quality review

## Worked Example

Checkout page (normal user) and an admin orders page (permission-gated).

| Page | State | Copy shown | Recovery action | Reproduce by |
|---|---|---|---|---|
| Checkout | Loading | "Preparing your order…" plus three skeleton rows at final row height | — | Throttle network to Slow 3G and open the page |
| Checkout | Empty | "Your cart is empty." plus a "Browse products" link | Go to product list | Open with an empty cart |
| Checkout | Error | "Load failed. Check your connection and try again." plus Retry and Back | Retry reloads the summary; Back returns to cart | Block the summary request in dev tools |
| Checkout | Success | Order confirmation with order number and a tracking link | Track order | Complete a test order |
| Admin orders | Loading / Empty / Error / Success | Same conventions as checkout | Same | Same, as an admin user |
| Admin orders | No permission | "You need the Orders viewer role to open this page. Ask an administrator to grant it." | Back to dashboard | Open as a user without the role |

Copy review notes: the earlier error text "Request failed (ERR_5002)" exposed an internal code and was replaced by the "Load failed" wording above; the previous empty-state line "No data" was replaced by the reason plus the next step. The bit of internals removed from the UI is still logged; the screen only carries the user-facing message.

## Common Misjudgments

1. Treating the success path as the whole page: reviews and first-time users meet loading, empty and error long before success. Check the four states on every page and list them in the table.
2. Using a generic "Something went wrong" for every error: the user cannot tell a network drop from an empty result or a permission gap. State what happened in plain words and give the matching action.
3. Printing the interface status code or stack snippet into the UI: it exposes internals and means nothing to the user. Log the detail; show a human message and a recovery action.
4. Using a spinner with no size for the loading state: the layout jumps when content arrives. Use a skeleton whose row heights match the final layout.
5. Leaving empty states as "No data": users do not know whether the account is broken or simply new. Explain the reason and offer the next step.
6. Writing "retry" in one place and "try again" in another: the same action looks like two different things. Unify action verbs site-wide and put the wording in the checklist.
7. Adding a no-permission page that only says "403": the user still needs to know which role to request and from whom. Name the role or permission and the contact path.
8. Treating graceful degradation as swallowing the error: the screen looks calm and the logs are empty, so nothing gets fixed. Reassure on screen, record the failure in logs with detail.
