# Reference 02 · API Implementation Conventions

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's API implementation rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Layering, entrance validation, error-code ranges, idempotency, transactions, self-test classes | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 12 cases | 银橙AI | 2026-12-18 | Scenarios must cover main, empty, duplicate and timeout | Verified (selftest 12 pass) | 2026-12-18 |
| HTTP semantics (RFC 9110) | current | IETF | not re-read this session | Method safety, idempotent methods, status classes | Name-level only | 2026-12-18 |

## 1 What to look at

API consistency rests on four pieces: **clear layering, entrance validation, unified error codes, idempotency and transaction boundaries.** Miss one and the problem reappears in integration testing or production at a higher cost.

## 2 Step 1: layering and where validation runs

Layer as entrance → business → data. Business logic does not sit in the entrance layer; data access carries no business judgment. Parameter validation runs once at the entrance: type, required, range and format in one pass; internal layers assume received data is valid. The contract is maintained by the architecture role; when implementation and contract disagree, fix the code to the contract.

## 3 Step 2: unified error codes and messages

Error codes use three ranges (caller error, server error, business rejection) with fixed bounds. The message shown to callers is sanitized; the log keeps the truth with a correlation identifier. Never throw raw internal exceptions out to the caller.

## 4 Step 3: idempotency and transaction boundaries

Write operations carry an idempotency key: a repeated request returns the first result or an explicit duplicate notice, never a second side effect. State transaction boundaries: which operations must be in one transaction (money transfers), which are better split and compensated (long workflows). When unsure, narrow the transaction and trade throughput for compensation.

## 5 Step 4: four self-test scenario classes

Before delivery run these yourself: main flow; empty and invalid input; duplicate submit (same idempotency key, double click); timeout and downstream failure. For each class record input, expected and actual. All four classes failing to run means do not hand it to quality review.

## 6 Hard constraints

1. Parameter validation runs at the entrance; internal layers do not re-guess.
2. Error codes use three fixed ranges; external messages are sanitized.
3. Every write operation has idempotency handling.
4. Four self-test scenario classes must have records before delivery.

## 7 Self-check list

- Layers are clear and business logic is not in the entrance layer
- Entrance validation covers type, required, range and format
- Three error-code ranges are in place and external messages leak no internals
- Idempotency keys work on writes and duplicate requests were actually tested
- Four scenario classes have recorded results

## Worked Example

`POST /orders` on the order service, 2026-12-18.

Entrance validation table:

| Field | Rule | On failure |
|---|---|---|
| items | non-empty array; each item quantity integer 1 to 99 | 422, field path `items[0].quantity` |
| currency | one of CNY, USD | 422, field path `currency` |
| Idempotency-Key header | required, 8 to 64 characters | 400, message "Missing or invalid Idempotency-Key" |

Error-code ranges: caller errors `1000–1999`, server errors `2000–2999`, business rejections `3000–3999`. Examples: `1001` invalid field, `2001` database unavailable, `3001` item out of stock. External message for `2001` is "Service temporarily unavailable, retry later"; the log keeps `err=connection refused host=db-2`.

Idempotency and transaction boundary: the unique index on `orders.idempotency_key` enforces one order per key; a repeat returns the stored `201` response with the same order id. Order and order_items are written in one transaction; stock reservation is an external call outside the transaction with a compensating release if the order fails to commit.

Four-scenario self-test record:

| Class | Input | Expected | Actual |
|---|---|---|---|
| Main | Valid items, CNY, fresh idempotency key | 201 and one order row | 201, one order, one item row |
| Empty / invalid | Missing items; quantity 0 | 422 on `items` | 422 with field path before any write |
| Duplicate | Same key sent twice in parallel | One row, both responses 201 with same id | One row, both 201 same id |
| Timeout / downstream | Inventory delayed 2 s (budget 800 ms) | 503, one retry, then fail with message | 503 after retry budget, no orphan row |

## Common Misjudgments

1. Validating in the business layer only: entrance-layer code then passes invalid data inward, and each internal caller re-implements checks. Validate once at the entrance and return 422 before any write.
2. Returning raw exception text to the caller: it leaks stack details and gives users nothing to act on. Sanitize the external message and keep the correlation identifier in the log.
3. Treating idempotency as "the frontend disables the button": double submit from retries, mobile networks and parallel tabs still arrives. Enforce it server-side with a unique key and return the first result.
4. Using one giant error-code range with no meaning: callers cannot tell retryable from business rejection. Fix the three ranges up front and map each code to one class.
5. Wrapping a remote call in the database transaction: a slow downstream holds locks and blocks unrelated orders. Keep the external call outside the transaction and add a compensating action.
6. Testing duplicate submit sequentially only: a true double-click arrives concurrently, and a naive check-then-insert creates two rows. Send the same key in parallel and rely on a unique constraint.
7. Marking the timeout test as "covered by unit test": the failure path involves the retry budget and the caller message. Run the delayed-downstream case end to end and record the status and row state.
8. Letting the implementation silently diverge from the contract because "the contract is outdated": fix the contract first or fix the code to it. Unilateral divergence breaks every consumer that trusted the contract.
