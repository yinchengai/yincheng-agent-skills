# Reference 03 · Defect Triage, Localization and Root Cause

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's defect rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Reproduction trio, severity ordering, five root-cause questions, closure standard | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 13 cases | 银橙AI | 2026-12-18 | Baseline and gate fields in the delivery contract | Verified (selftest 13 pass) | 2026-12-18 |
| Defect management practice (ISTQB glossary) | current | ISTQB | not re-read this session | Defect report fields, severity vs priority | Name-level only | 2026-12-18 |

## 1 What to look at

Defect handling has three gates: **filing (reproduction trio complete), ordering (by severity), closing (root cause plus regression evidence)**. Loosen any gate and the defect returns as "fixed, then came back".

## 2 Step 1: the reproduction trio

| Element | Content |
|---|---|
| Steps | Starting state, actions taken, time interval |
| Environment | Version, device, account type, configuration |
| Data | The input data that triggered it or a minimal sample |

No filing without all three. If incomplete, first help the reporter fill the gaps — do not close as "cannot reproduce".

## 3 Step 2: severity and ordering

Four levels: crash or data corruption; main function unavailable; secondary function impaired; experience issue. Within the same level order by impact (how many users, whether a workaround exists). Experience issues never jump the queue because they are "easy to fix" — queue jumping starves the important fixes.

## 4 Step 3: five root-cause questions

Answer before fixing: what is the direct cause; why was it not found earlier; why did tests not block it; does the same pattern exist elsewhere in the code; what is the smallest change that prevents recurrence. The first three often point at process gaps (missing validation, missing monitoring, missing case) — those are part of the output too.

## 5 Step 4: closure standard

Closing requires all three: the root-cause record is written; the fix carries regression evidence (the original reproduction steps run and pass); the similar-code sweep is complete. If the same defect returns under a different description, add a "why did the last fix not cut the root" review.

## 6 Hard constraints

1. No filing without the reproduction trio.
2. Experience issues never jump ahead of main-function defects.
3. Every fix carries regression evidence using the original reproduction steps.
4. Closure requires the similar-code sweep and root-cause record.

## 7 Self-check list

- Every defect has all three reproduction elements
- Severity and ordering have a stated basis
- The five root-cause questions have written answers
- Regression evidence is on file
- The similar-code sweep is complete

## Worked Example

Defect `BUG-2291`, reported 2026-12-18: a customer saw the same order listed twice after double-clicking the pay button.

| Element | Recorded content |
|---|---|
| Steps | Log in as a test buyer, open order `10231`, click Pay twice within 1 second |
| Environment | Web build `2.4.0-rc2`, Chrome 120 on Windows 11, test buyer account |
| Data | Card ending 4242 (test card), one order worth 199.00 CNY |

Severity: main function impaired (data duplication on a payment path) — second level, high impact because it affects all buyers on the web build.

Five root-cause answers: (1) direct cause — `POST /orders/{id}/pay` had no idempotency key, so two concurrent requests created two settlement rows; (2) why not found earlier — the review focused on the new button and not on the submit handler; (3) why tests missed it — only a sequential double-click was tested; (4) similar code — the refund endpoint had the same handler pattern; (5) smallest prevention — enforce one payment record per order in a unique constraint plus an idempotency key, and add a parallel-request regression test.

Closure record: root cause written; fixed in `2.4.0-rc3`; regression evidence — original steps with two parallel requests show one record and two identical responses; similar-code sweep — refund endpoint fixed in the same release, two other endpoints audited and confirmed protected; closure date 2026-12-19.

## Common Misjudgments

1. Filing from a one-line chat report and writing "cannot reproduce": the reporter usually can supply steps and environment if asked. Ask for the missing element of the trio instead of closing.
2. Putting an easily fixed typo ahead of a broken main function: queue order drifts toward whatever is pleasant to fix. Order by severity and impact only.
3. Fixing the symptom (hiding the duplicate row in the UI): the duplicate data is still written. Answer "direct cause" at the write path, not at the display.
4. Skipping the "why did tests not block it" question: the process gap stays and the next bug takes the same route. Record the missing test or missing validation as part of the fix.
5. Closing with "fixed, tested locally": no reproduction evidence is kept, and the claim cannot be rechecked. Keep the exact original steps and their passing output on file.
6. Checking only the reported endpoint: the refund endpoint shared the same pattern and would fail the same way. Sweep all similar code before closing.
7. Marking the same defect as a new one when it returns reworded: the team repeats the diagnosis. Link it to the old record and write a "why the last fix did not cut the root" review.
8. Listing a defect as experience-level because the impact is unclear: users hit it on a main path. Check impact (how many affected, is there a workaround) before assigning the level.
