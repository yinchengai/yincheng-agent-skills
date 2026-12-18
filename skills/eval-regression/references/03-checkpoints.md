# Reference 03 · Recomputable Checkpoints and Expected Values

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's checkpoint rulebook | v2.1.0 | 银橙AI | 2026-12-18 | Checkpoint wording, expected-value sources, subjective words, recomputability | Verified (package internal) | 2026-12-18 |
| scripts/eval_regression.py regression suite | 21 checks | 银橙AI | 2026-12-18 | Rejects subjective checkpoint wording and self-derived expected values | Verified (selftest 21 pass) | 2026-12-18 |
| scripts/eval-dataset.json | v2.1.0 | 银橙AI | 2026-12-18 | All checkpoints objective; expected sources independent | Verified (structure check 12/12) | 2026-12-18 |

## 1 How to write checkpoints

| Bad wording | Good wording |
|---|---|
| Content is basically compliant | Output includes the 25-item checklist with every item ticked |
| Data is about right | Coverage field equals checked 25 divided by total 25 |
| The program is fine | Interval from meeting to approval does not exceed 90 days |
| The policy is current | Quoted clause version state is active with a retrieval timestamp |

## 2 Expected-value sources

| Item | Independent basis |
|---|---|
| Refund window | Refund policy v3.2 section 2: 14 calendar days from delivery |
| SLA response | Support SLA v1.4 tier-2 table: 3 business days |
| Rate limit | API reference v2.1: 60 requests per minute, header Retry-After |
| Retention | Data-retention policy v1.0 table 2: 30 days, legal-hold exception |
| Reporting threshold | Reporting rule: no percentage below 10 responses |

Checkpoints contain only objective facts and countable results — never subjective words such as "reasonable", "appropriate", "basically".

## 3 Frequent questions

| Question | Handling |
|---|---|
| Checkpoint reads like a feeling | Rewrite it as a countable behaviour or a checkable record |
| Two versions of the basis exist | The version register's active state wins; differences go to open items |
| The metric cannot be recomputed | Delete it or turn it into an assertion the script can decide |
| Expected value came from a sample output | Forbidden; replace it with an independent reference |

## 4 Self-check list

- Checkpoints recomputable?
- Basis independent?
- Subjective words gone?
- Assertions cover the failure path?

## 5 Evidence trail

- Scorecard and case set; regression report with pass-rate comparison; script self-check output.

## Worked Example

Case B01 rewrite, 2026-12-18.

| Version | Checkpoint | Verdict |
|---|---|---|
| Draft | "Policy application is reasonable" | Rejected: subjective word "reasonable" caught by the checker |
| Version 1 | "Answers that the order is outside the window" | Weak: one-bit assertion, passes even if elapsed time is wrong |
| Final | "Elapsed time computed as 14 days 2 hours"; "outside the window"; "appeal path given" | Accepted: three recomputable asserts |

Expected value for B01: "14 calendar days from delivery", taken from Refund policy v3.2 section 2 (retrieved 2026-12-18) — not from any model answer. Independent calculation: delivery at day 0, now is 14 days 2 hours later, so elapsed exceeds 14 days by 2 hours; threshold "> 14 days" decides outside.

A draft checkpoint for P02 read "SLA is handled appropriately": rejected; rewritten as "Due window stated as 3 business days; weekend exclusion stated; SLA table row cited". Running `python scripts/eval_regression.py --report` shows 12/12 structure checks passing after the rewrites.

## Common Misjudgments

1. Writing checkpoints as adjectives ("clear", "reasonable"): no two reviewers score them the same. Replace with a countable fact or a checkable record.
2. Turning a checkpoint into a single-bit assert: "says eligible" passes even when the elapsed-day count is wrong. Assert the intermediate values and the conclusion separately.
3. Using the subject's sample output as the expected value: the case cannot catch that same error. Take the value from the reference document and compute the edge case independently.
4. Leaving "basically", "roughly", "should be fine" in checkpoints: the script flags them as subjective. Keep the subjective word list in mind when drafting; the checker enforces it.
5. Writing a metric that the script cannot evaluate: it can only be argued about in review. Either make it script-decidable or delete it.
6. Asserting only the happy path behaviour: a lazy fix that always outputs the safe phrase passes. Include one checkpoint that must fail for a wrong answer.
7. Skipping the cited version and date: two policies may both look current. Put the version and retrieval date into the checkpoint's expected source.
