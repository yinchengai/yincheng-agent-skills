# Reference 03 · API Contract Design

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's contract design rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Five blocks, error ranges, idempotency, versioning, minimal examples | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 15 cases | 银橙AI | 2026-12-18 | Contracts must cover resources, fields, error, idempotency, versioning | Verified (selftest 15 pass) | 2026-12-18 |
| HTTP semantics (RFC 9110) | current | IETF | not re-read this session | Idempotent methods, status classes, versioning conventions | Name-level only | 2026-12-18 |

## 1 What to look at

The contract is the single trusted shared fact while frontend and backend work in parallel. Whether to write the contract first has one criterion: **will this interface be consumed by multiple parties or live for a long time?** If yes, contract first; one-off internal scripts are out of scope.

## 2 Step 1: the five minimal blocks

Every contract contains: resources and naming; request and response fields (with types and nullability); error codes and message conventions; idempotency conventions; versioning strategy. Field naming is uniform across the codebase (pick one style and do not mix); every timestamp states its time zone.

## 3 Step 2: error codes and idempotency

Three error layers: caller error, server error, business rule rejection, each with a fixed range. Messages are for humans and never expose internal stacks. Write operations define their idempotency policy: key in a header or a field, what a duplicate request returns, how long keys are retained. A write interface with no idempotency convention is sent back at contract review.

## 4 Step 3: versioning and change flow

Breaking changes must bump the version, and the old version gets an explicit retirement date; adding optional fields is not breaking. Contract changes follow a flow: change the contract → both sides confirm → then change code. Never change code first and "update the contract along the way"; a consensus reached in a chat thread does not count until it lands in the contract.

## 5 Step 4: contract verifiability

A contract must be verifiable: include a minimal example request and response (plus one error example). When integration disagrees, check the contract examples first; if the example itself is wrong, fix the contract and notify all consumers.

## 6 Hard constraints

1. Interfaces with multiple consumers or a long life are contract-first.
2. Write interfaces must carry an idempotency convention or be sent back.
3. Breaking changes bump the version and give a retirement date.
4. Contract changes precede code changes and are announced to all consumers.

## 7 Self-check list

- Five blocks complete; field types and nullability explicit
- Error layers clear; messages leak no internal details
- Idempotency policy stated for write operations
- Versioning and retirement dates agreed
- Minimal success and error examples attached

## Worked Example

Refund endpoint contract, 2026-12-18. Consumers: web checkout, mobile app (two parties), long-lived → contract first.

| Block | Content |
|---|---|
| Resources | `POST /refunds`, `GET /refunds/{refund_id}`; plural nouns; refund belongs to an order aggregate |
| Fields | Request: `order_id` string required, `amount` integer minor units required, `reason` string optional max 200. Response: `refund_id` string, `status` enum requested/processing/done/failed, `created_at` RFC 3339 UTC |
| Errors | 1001 invalid field, 1002 missing Idempotency-Key (caller); 2001 database unavailable (server); 3001 amount exceeds refundable balance, 3002 order already fully refunded (business) |
| Idempotency | `Idempotency-Key` header, required on POST; duplicate returns the first response with status 200 and the same `refund_id`; keys retained 24 hours |
| Versioning | `/v1`; adding optional fields is compatible; renaming a field bumps to `/v2` with 6-month retirement for `/v1` |

Minimal examples: success `201` body `{"refund_id":"rf_10231","status":"requested","created_at":"2026-12-18T20:05:11Z"}`; error `422` body `{"code":3001,"message":"Refund amount exceeds the refundable balance"}` — no stack, no internal host names. The example response for `503` uses `{"code":2001,"message":"Service temporarily unavailable, retry later"}`.

## Common Misjudgments

1. Letting code lead and writing the contract afterwards: frontend and backend each assume a different field name. Write the five blocks and examples before implementation for any shared interface.
2. Mixing naming styles (`order_id` in one place, `orderId` in another): every consumer writes two mappings. Pick one style per codebase and enforce it in review.
3. Returning raw error text or internal codes to consumers: they leak internals and help nobody. Map to the three layers and keep diagnostics in logs.
4. Adding a write endpoint without idempotency "because the UI disables the button": retries still arrive. Require a key or another server-side idempotency mechanism, and state what a duplicate returns.
5. Changing a field name in place without a version bump: existing clients break silently. Bump the version and publish the retirement date for the old one.
6. Treating optional fields and new enum values as automatically compatible: new enum values can break strict parsers. Mark them as a compatibility note and list how consumers should tolerate them.
7. Recording a change in chat and not in the contract: the next developer reads only the contract and ships the old shape. Land it in the contract file and notify every consumer.
8. Skipping the error example: half the contract paths go untested. Attach one success and one error example, and check them in integration.
