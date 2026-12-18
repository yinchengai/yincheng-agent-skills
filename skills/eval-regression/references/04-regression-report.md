# Reference 04 · Regression Report and Pass Rates

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's regression report rulebook | v2.1.0 | 银橙AI | 2026-12-18 | Triggers, report fields, gate rule, verification of runs | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 14 cases | 银橙AI | 2026-12-18 | Current below baseline and new failures both block | Verified (selftest 14 pass) | 2026-12-18 |
| scripts/eval_regression.py regression suite | 21 checks | 银橙AI | 2026-12-18 | Structure and scorecard checks run before the report | Verified (selftest 21 pass) | 2026-12-18 |

## 1 Regression triggers

| Trigger | Action |
|---|---|
| Skill description or prompt changed | Re-run the full case set on the same setting |
| Before submitting for review | Run the full set and produce a report |
| Version upgrade | Record pass rate before and after |
| New case added | Run the minimal case first, then batch fill |

## 2 Report fields

| Field | Meaning |
|---|---|
| Baseline pass rate | Same-setting result before the change |
| Current pass rate | Result after the change |
| Per-case scores | Four dimension scores and overall band for each case |
| New failures | IDs and reasons of newly failing cases |
| Unverified items | Items not run, such as a real platform eval |
| Conclusion | Whether submission is allowed |

Only changing without running is not verification; if the pass rate drops or new failing cases appear, the gate rejects and returns the work for fixing.

## 3 Frequent questions

| Question | Handling |
|---|---|
| Can a small drop in pass rate pass | No — the gate requires not below baseline and zero new failures |
| Platform eval not run | Disclose separately as unverified; never write it as passed |
| Three runs give different results | Check for randomness and time dependence; accept only after they agree |
| Report disagrees with the measured output | Re-issue the report from the script's raw output |

## 4 Self-check list

- Baseline on file?
- Per-case scores written?
- Zero new failures?
- Unverified items disclosed?

## 5 Evidence trail

- Scorecard and case set; regression report with pass-rate comparison; script self-check output.

## Worked Example

Support assistant eval set v2.1.0, change on 2026-12-18.

| Field | Value |
|---|---|
| Baseline | 82.0% (41/50) before the prompt change |
| Current | 86.0% (43/50) after the change |
| Per-case scores | P01 85.6 pass; P02 91.0 excellent; B01 83.2 pass; N02 78.4 pass; failed: 7 unchanged cases, none new |
| New failures | none |
| Unverified | Real platform eval not run locally; only the dataset structure check ran (12/12) and delivery gate check ran (14/14) |
| Conclusion | Gate passed: 86.0% ≥ 82.0% and zero new failures — submit for review |

Counter-example run: another prompt revision scored 78.0% (39/50) with new failure B02 (business-day computation). `verify_delivery.py` reported blocking "pass rate below baseline" and "new failing cases present: B02"; the change was returned for fixing rather than reported as a tie.

## Common Misjudgments

1. Letting a small drop through because "the difference is within noise": the gate is not below baseline and zero new failures, no tolerance rule. Return the change and rework.
2. Writing the unverified platform eval as passed: the claim cannot be supported by evidence. Disclose it under unverified items with the reason.
3. Reporting a single run without checking repeatability: flaky outputs randomise the pass rate. Run under the same conditions up to three times; accept only when results agree.
4. Hand-editing the report so it disagrees with the raw output: the next reviewer cannot reproduce it. Regenerate the report from the script output.
5. Comparing runs across different dataset versions: the case mix changed, not the behaviour. Keep the same dataset and scorecard version for both sides of the comparison.
6. Listing only new failures and dropping the baseline failures: the reader cannot tell whether old failures were fixed or merely hidden. List both totals and the delta.
7. Skipping the report when the change is "just a wording fix": wording changes move scores the most. Every trigger in the table requires the full re-run and report.
