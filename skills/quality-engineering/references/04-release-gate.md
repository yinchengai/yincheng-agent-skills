# Reference 04 · Regression Baseline and Release Gate

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's release gate rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Baseline, four gate blocks, rollback three questions, observation window | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 13 cases | 银橙AI | 2026-12-18 | Gate must cover regression, canary, monitoring, rollback | Verified (selftest 13 pass) | 2026-12-18 |
| Release readiness practice (SRE / DORA references) | current | SRE and DORA references | not re-read this session | Progressive rollout, canary, rollback readiness | Name-level only | 2026-12-18 |

## 1 What to look at

The regression baseline guards against breaking what worked during refactors and upgrades; the release gate guards against shipping what is broken. Both are checklist work: outside the checklist, nothing is improvised on the spot.

## 2 Step 1: regression baseline

Run the current state before touching anything and record it: the critical-path manual checklist or automated cases, input/output snapshots for key interfaces. Re-run with the same setting after the change; the conclusion states only "what increased, what decreased" — never "looks fine", problems are named. Say plainly where the baseline has blind spots instead of painting everything green.

## 3 Step 2: four release gate blocks

| Block | Minimum requirement |
|---|---|
| Regression scope | Main paths all pass; changed impact area covered |
| Canary ratio | First batch ratio and observation duration stated |
| Monitoring metrics | Latency, error volume and business key metrics wired |
| Rollback plan | All three rollback questions answered |

Tick item by item. Any item failing means saying plainly "do not ship" — no softening, no "ship first and see".

## 4 Step 3: the rollback three questions

Can it be reverted (is the old version still independently runnable), how is it reverted (steps, owner, estimated time), how long before reverting (how long to observe before deciding). If any answer is missing, the release waits. For data-migration changes add one more: after rollback, what happens to data written during the new version.

## 5 Step 4: post-release observation window

Release is not the end: watch metrics and alerts during the observation window, and produce a brief at its close — whether metrics are normal and whether a rollback discussion should be triggered. The window length and canary ratio are fixed in the gate, not improvised after release.

## 6 Hard constraints

1. Capture and record the baseline before acting; re-run with the same setting afterwards.
2. Tick all four gate blocks; any failing item means no release.
3. No release without all three rollback questions answered.
4. The post-release observation window and brief are never skipped.

## 7 Self-check list

- Baseline coverage and blind spots are stated
- The after-comparison states only what increased and what decreased
- Four gate blocks each have a tick record
- Rollback three questions answered; migrations have a data-rollback note
- Observation window and brief are scheduled

## Worked Example

Checkout release `2.4.0`, 2026-12-18.

Regression baseline: recorded before the change on build `2.3.9` — automated suite 48 passed / 0 failed, checkout manual checklist 9 of 9, payment interface snapshot 12 cases. Re-run after the change on `2.4.0-rc2`: 52 passed / 0 failed (4 tests added), manual checklist 9 of 9, interface snapshot 12 cases identical except the added `refund` endpoint. Statement: "more: 4 tests and one endpoint; less: nothing". Blind spots named: mobile Safari not covered by automation; manual check done once on iOS 17 only.

Gate checklist:

| Block | Entry | Status |
|---|---|---|
| Regression scope | Main flows and refund impact area passed | Pass |
| Canary ratio | First batch 5% of traffic for 60 minutes | Pass |
| Monitoring metrics | p95 latency, 5xx rate, order-creation count, refund-failure count wired | Pass |
| Rollback plan | Previous build independently runnable; revert steps 5 minutes; trigger after 5 continuous minutes over the error threshold | Pass |

Rollback three questions: can it be reverted — yes, `2.3.9` image still runs and database migrations are backward compatible; how — flip routing to `2.3.9` and run the documented revert job (owner: on-call, about 5 minutes); how long — trigger after 5 minutes of sustained errors. Data written by `2.4.0` during canary (new `refund` records) remain readable by `2.3.9`; new refund rows are not visible to the old build — recorded and accepted for the canary period.

Observation window: 60 minutes at 5% canary; brief at close: p95 unchanged, error rate 0.08%, one refund-failure alert that resolved in 2 minutes — metrics normal, no rollback discussion needed.

## Common Misjudgments

1. Skipping the pre-change baseline: afterwards there is nothing to compare and "looks fine" replaces evidence. Run the baseline first and record the numbers.
2. Comparing across different test settings: a changed environment makes the numbers meaningless. Use the same build configuration, data and checklist for both runs.
3. Painting everything green while the baseline has blind spots: uncovered platforms become surprises in production. Name the uncovered area in the release note.
4. Answering only "rollback is possible": the who, the steps and the time are what an incident needs. Answer all three questions and name the owner.
5. Having no data-rollback answer for a migration: rolling back the code leaves the new-version data orphaned or breaks the old version. State what happens to new writes after rollback.
6. Setting the canary ratio and observation window after release: "5% for a while" is not a gate. Fix the ratio and the duration in the gate checklist.
7. Ignoring the observation window because the deploy succeeded: failures often appear after minutes of traffic. Watch metrics until the window closes and write the brief.
8. Letting one failing gate item slide because the release date is fixed: the gate exists for exactly this moment. Keep it failed, state "do not ship", and escalate the decision.
