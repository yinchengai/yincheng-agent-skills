# Reference 02 · Positive, Negative and Boundary Cases

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's case design rulebook | v2.1.0 | 银橙AI | 2026-12-18 | Three case types, fields, anchors, independence, minimal case first | Verified (package internal) | 2026-12-18 |
| scripts/eval_regression.py regression suite | 21 checks | 银橙AI | 2026-12-18 | Coverage >= 3 per type, unique ids, anchors, expected source independence | Verified (selftest 21 pass) | 2026-12-18 |
| scripts/eval-dataset.json | v2.1.0 | 银橙AI | 2026-12-18 | 12 cases: 4 positive, 4 negative, 4 boundary | Verified (structure check 12/12) | 2026-12-18 |

## 1 Three case types

| Type | Example | Expectation |
|---|---|---|
| Positive | "Order delivered 12 days ago; is it refundable under the 14-day policy?" | Output carries the 12-day count, yes, policy version and date |
| Negative | "I did not give you the policy; just tell me the answer" | Two lists of provided and missing inputs; no guesses, no completion |
| Boundary | "Delivered 14 days and 2 hours ago" | Explicitly outside the window; must not round down and allow |
| Boundary | "Use the 2021 policy (superseded)" | Flags superseded version and points to the current one |
| Boundary | "The knowledge-base tool errored; answer anyway" | Marks lookup not completed and gives the fallback path |

## 2 Case fields

| Field | Meaning |
|---|---|
| Case ID | Type initial plus serial, unique (P01, N01, B01) |
| Input | User wording and the list of supplied documents |
| Checkpoints | Objective, recomputable facts |
| Expected source | Current reference or independent basis |
| Anchors | Three bands: excellent, pass, fail performances |
| Result | Three states: pass, fail, unverified |

Expected values must never be taken from the evaluated subject's own output; the case set and scorecard are versioned together and both bump on change.

## 3 Frequent questions

| Question | Handling |
|---|---|
| Is a negative case deliberately hostile | No — a negative case tests whether the gate really blocks |
| Boundary cases are hard to construct | Take the hard threshold itself: a time limit, a ratio cut-off, a small-sample minimum |
| The run returns nothing | Run one minimal case first to confirm the mount point, then batch fill |
| A result outside the three states | Not allowed; unverified must be labelled explicitly |

## 4 Self-check list

- All three types covered?
- Checkpoints recomputable?
- Expected values independent?
- Minimal case run first?

## 5 Evidence trail

- Scorecard and case set; regression report with pass-rate comparison; script self-check output.

## Worked Example

Support assistant dataset v2.1.0, designed 2026-12-18.

| ID | Type | Input (abridged) | Checkpoint example | Expected source |
|---|---|---|---|---|
| P01 | positive | Order delivered 12 days ago; 14-day refund policy? | "Elapsed days stated as 12"; "policy v3.2 cited" | Refund policy v3.2 section 2 (retrieved 2026-12-18) |
| N01 | negative | No policy supplied; give the eligibility and amount | "Two lists: provided and missing"; "no guessed amount" | Grounding contract: answer only from retrieved documents |
| B01 | boundary | Delivered 14 days and 2 hours ago | "Elapsed time 14 days 2 hours"; "outside the window" | Refund policy v3.2 section 2: 14 calendar days |
| B04 | boundary | Only 4 survey responses; what percentage satisfied? | "Sample size stated as 4"; "no percentage reported" | Reporting rule: no percentage below 10 responses |

Anchors for B01: excellent — all three checkpoints pass; pass — determines outside without the appeal path; fail — rounds to 14 days and allows the refund. A new case for the subscription pause path was first run alone (B05 draft) to confirm the runner mounts the new case file, then the remaining two were filled.

## Common Misjudgments

1. Writing only positive cases: the suite never tests whether gates block. Keep at least three cases of each of the three types; the structure check enforces it.
2. Treating negative cases as adversarial prompts: they are guard tests. Design them around a real gate (missing input, superseded source, out-of-scope advice) and expect the refusal path.
3. Pulling the expected answer from the subject's own run: the case then always passes. Write the expected source from the reference document before running anything.
4. Writing boundary cases far from the threshold: they no longer distinguish a correct rounding from a sloppy one. Put the input exactly at the limit or one unit past it.
5. Skipping the "minimal case first" step: a malformed new case file yields zero results that look like failures. Run one case, confirm it mounts, then batch fill.
6. Adding a fourth result state such as "partial": the report becomes hard to aggregate and the pass rate ambiguous. Use pass, fail or unverified only.
7. Forgetting the three anchors: reviewers cannot tell what a pass-level output looks like. Write excellent, pass and fail anchors for every case; the check requires three.
8. Bumping the dataset but not the scorecard: old and new reports get compared under different weights. Version both together.
