# Reference 02 · Code Review Checklist

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's code review rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Five axes, comment triple, timing, blocking closure, decision order | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 13 cases | 银橙AI | 2026-12-18 | Review axes must cover all five keywords | Verified (selftest 13 pass) | 2026-12-18 |
| Code review guidance (Google Engineering Practices) | current | Google | not re-read this session | Review scope, comment tone, turnaround norms | Name-level only | 2026-12-18 |

## 1 What to look at

The output of a review is not three letters of approval; it is **the result of walking five axes item by item plus graded comments**. Both sides agree the grading first: blocking (must be fixed before merge), suggestion (author decides), taste (do not argue; follow the agreed convention).

## 2 Step 1: walk the five axes

| Axis | Core question |
|---|---|
| Correctness | Are boundary conditions, exception paths and concurrency handled correctly |
| Security | Input validation, permission checks, sensitive information handling |
| Performance | Any obvious inefficient query, repeated computation inside a loop |
| Readability | Can a colleague reading it in three months understand the naming and structure |
| Tests | Do tests follow the critical paths and the fix points |

Walk the axes in order; do not read top to bottom "once through" — a single pass is the same as no review.

## 3 Step 2: comments must be actionable

Each comment carries three parts: location, problem, suggested fix. "This is not good" is not a comment; if no suggestion is clear, write the question and ask the author to explain. Confirm no-problem items too: a tick on the checklist is more credible than silence.

## 4 Step 3: timing and rhythm

Small changes get a conclusion within 24 hours; large changes are reviewed in blocks. If the author pings once with no response, escalate to the owner. Reviews neither pile up nor go through the motions — going through the motions shows up as every merged request having a constant comment count of zero.

## 5 Step 4: blocking items close the loop

Blocking items must be fixed and re-verified before merge. If the author disagrees, use the decision order from the handoff contract (acceptance sentence, decision record, owner's ruling); a reviewer never wins by authority alone.

## 6 Hard constraints

1. All five axes walked with a record; no tick means no review.
2. Every comment carries location, problem and suggestion.
3. Blocking items are fixed and re-verified before merge.
4. Disagreements follow the decision order; authority does not settle them.

## 7 Self-check list

- Five axes each have a recorded result
- Every comment has the three parts
- Severity labels are clear
- Blocking items are closed with re-verification records
- The agreed review turnaround was respected

## Worked Example

Change: order-service merge request `!482`, adds refund endpoint and adjusts order-total calculation (14 files, 260 changed lines). Reviewed 2026-12-18 within 24 hours of submission.

| Axis | Result | Recorded note |
|---|---|---|
| Correctness | Blocking 1 | `refund.service.ts` line 88: partial refund recomputes total without checking already-refunded amount → duplicate refund possible. Fix: read cumulative refunded amount inside the transaction. |
| Security | Blocking 1 | `refund.route.ts` line 21: relies on the UI hiding the refund button; no server-side permission check. Fix: require the `refund` permission in the route guard. |
| Performance | Suggestion 1 | `order.repo.ts` line 140: per-item query inside a loop; batch query by order id. |
| Readability | Suggestion 1 | `orderState` vs `orderStatus` both exist; rename the derived flag to `isPaid`. |
| Tests | Blocking 1 | No regression case for the duplicate-refund path; add the case from the report. |

Comment count: 5 comments (3 blocking, 2 suggestions), each with location, problem and suggestion. Re-verification on 2026-12-19: author fixed the three blocking items and added the regression test; reviewer re-ran the reproduction and ticked all five axes again. Merge allowed. The two suggestions were partly accepted and noted as decided by the author.

## Common Misjudgments

1. Reading the diff top to bottom and writing approval: no axis record means no review. Walk the five axes and leave one line per axis, even when clean.
2. Writing "this is wrong" with no location or suggestion: the author has to guess and re-ask. Every comment names file/line, the problem, and a suggested change.
3. Mixing severity levels: blocking, suggestion and taste get treated alike, and real blockers drown. Agree the grading first and label each comment.
4. Letting blocking comments close by "replied and resolved": a thread marked resolved is not re-verification. The reviewer checks the fix on the reproduction and re-marks the axis.
5. Merging with an open blocking item because the deadline is close: this is exactly what the block exists for. Keep it open and escalate per the decision order.
6. Winning a disagreement by seniority or by repeating louder: the review stops producing information. Use the decision order — acceptance sentence, decision record, owner's ruling.
7. Leaving no record for axes with no problems: silence cannot be distinguished from a skipped axis. Put a tick or a one-line "checked, no issue" in the record.
8. Reviewing large changes as one block days later: context decays and reviewers skim the tail. Split large changes into reviewable blocks and keep to the 24-hour turnaround for small ones.
