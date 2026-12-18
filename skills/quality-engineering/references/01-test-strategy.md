# Reference 01 · Test Strategy and the Pyramid

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's test strategy rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Layer roles, unit/integration/e2e rules, backfill ranking | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 13 cases | 银橙AI | 2026-12-18 | Delivery contract including review and gate fields | Verified (selftest 13 pass) | 2026-12-18 |
| Test pyramid and testing levels (ISTQB glossary) | current | ISTQB | not re-read this session | Level definitions and test types | Name-level only | 2026-12-18 |

## 1 What to look at

The point of layers is not "more tests" but **letting each layer do what it is best at**: unit tests are fast and precise, integration tests check the seams, end-to-end only guards the most critical paths. There is no fixed ratio; the reference shape is most unit tests, fewer integration, fewest end-to-end. When it is skewed, adjust the investment.

## 2 Step 1: what unit tests write and do not write

Write: branches and boundaries, pure functions and transformation logic, regression cases for fixed defects. Do not write: layout assertions on presentation layers, fake unit tests that depend on a large external environment. One assertion focus per test; the name says "under what condition, what is expected".

## 3 Step 2: integration tests own the seams

Test the behaviour of modules actually put together: API from the entrance to the database, message from publish to consumption. Use real dependencies in containers; do not mock down to your own code only — an over-mocked integration test tests nothing.

## 4 Step 3: end-to-end keeps only the minimum set

Cover only the few most critical user paths (sign-up, order, payment). They are slow and brittle; every extra one is maintenance burden. When an e2e test fails, suspect the environment first, then the code; write the triage path down.

## 5 Step 4: backfill tests ranked by benefit

Score the current state: modules changed most often yet with no test coverage are the highest-yield targets. Produce a "which new tests give the most benefit" ranked list for the owner to schedule; do not spread a pile of unmaintained empty shells.

## 6 Hard constraints

1. End-to-end covers only the most critical paths, no more than ten.
2. Integration tests do not mock down to their own code only.
3. Every fixed defect keeps a regression case.
4. Backfill is ranked by benefit and handed to the owner for scheduling.

## 7 Self-check list

- Layer proportions match the project's reality
- Unit tests focus on branches, boundaries and regression for fixes
- Integration tests use real dependencies
- The critical-path end-to-end list is fixed
- The benefit-ranked backfill list has gone to scheduling

## Worked Example

Checkout module, 2026-12-18. Recent 90 days: pricing and coupon modules changed 34 times with 12% unit coverage; help pages changed once with no tests; four end-to-end tests exist for sign-up, checkout, refund and profile.

| Layer | Target | Planned cases | Reason |
|---|---|---|---|
| Unit | Coupon rule and order total calculation | 14 cases: expiry boundary, minimum spend boundary, stacked discount cap, zero-quantity line | Changed most often, pure logic, cheap to pin |
| Integration | `POST /orders` from entrance to database | 3 cases: happy path, duplicate idempotency key, invalid field returns 422 before write | Seam risk, real database in container |
| End-to-end | Existing 4 critical paths | Keep 4, add none; delete the stale profile-hover step | Already at the ceiling of ten |

Benefit-ranked backfill list handed to the owner: (1) coupon and total unit tests, expected to catch the last two pricing incidents; (2) order creation integration cases; (3) regression case for the duplicate-submit defect; (4) delete three obsolete end-to-end steps that only test layout. Unit share rises from 12% to a planned 48% after the first two items.

## Common Misjudgments

1. Inverting the pyramid by writing most tests at the end-to-end layer: the suite becomes slow, flaky and abandoned. Keep end-to-end at the critical paths and push branch coverage down to unit level.
2. Mocking every dependency in an integration test: it only re-tests the module against its own mocks. Leave the database and message broker real, mock only what cannot run locally.
3. Writing unit tests for layout pixels: they break on every styling change and prove nothing about behavior. Assert behavior and output values; leave appearance to visual review.
4. Fixing a defect without a regression test: the same defect returns under new wording. Add one test named after the reproduction and keep it forever.
5. Writing tests for everything before ranking: effort spreads thin and nothing important gets covered. Rank by change frequency times missing coverage and hand the list over for scheduling.
6. Adding "just one more" end-to-end case whenever a bug slips through: the suite crosses ten and slows every pipeline. Put the case in unit or integration unless it is a main user path.
7. Treating e2e failure as a code bug first: flaky environments page the wrong person for hours. Triage environment and test data before reading application code.
8. Testing only the happy path because "negative cases are obvious": the last two pricing incidents were both boundaries. Cover both sides of each boundary with one case per condition.
