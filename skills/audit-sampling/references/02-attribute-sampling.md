# Reference 02 · Attribute Sampling for Tests of Controls

Estimates the deviation rate of a control, sets the sample size, and evaluates the upper deviation rate.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's attribute rulebook | v1.0.0 | 银橙AI | 2026-12-18 | Algorithm, rounding and boundary wording | Verified (package internal) | 2026-12-18 |
| scripts/sampling.py attribute module | selftest 28 assertions | 银橙AI | 2026-12-18 | Closed-form cases 59 / 45 / 29 and monotonicity | Verified (script run) | 2026-12-18 |
| ISA 530 Audit Sampling | current edition | IAASB | 2009 (effective) | Tests of controls sampling concepts | Name-level only | 2026-12-18 |

## 1 Sample size (exact binomial solution)

```
Find the smallest n such that P(X <= c | n, TDR) <= β
where c = ceil(EPDR × n)  (acceptable number of deviations, rounded up)
      β = risk of overreliance
```

| Parameter | Meaning | Owner |
|---|---|---|
| TDR | Tolerable deviation rate | Engagement team |
| EPDR | Expected deviation rate | Engagement team (history or pilot; use 0 when no basis) |
| β | Risk of overreliance | Engagement team (commonly 5% or 10%) |

Closed form when EPDR = 0:

```
n = ceil( ln(β) ÷ ln(1 − TDR) )
```

Cross-check produced by the script:

| TDR | β | Closed form | Sample size |
|---|---|---|---|
| 5% | 5% | ln(0.05) ÷ ln(0.95) = −58.40 → 59 | 59 |
| 5% | 10% | ln(0.10) ÷ ln(0.95) = −44.89 → 45 | 45 |
| 10% | 5% | ln(0.05) ÷ ln(0.90) = −28.43 → 29 | 29 |

The binomial solution reproduces the usual sample-size tables and also works for combinations the tables do not cover.

## 2 Acceptable number of deviations

```
c = ceil(EPDR × n)
```

Rounding must be up. If rounded down, EPDR = 1% and EPDR = 0 would both give c = 0 and the same sample of 59, discarding the expected deviation information entirely.

- When EPDR = 0 then c = 0: state explicitly that any single deviation in the sample exceeds expectation.
- When EPDR > 0 then c ≥ 1: up to c deviations are within expectation; exceeding c requires evaluation by the engagement team.
- Do boundary comparisons with exact decimal arithmetic: floating point error near n = 90 can reduce the sample by one.

## 3 Upper deviation rate

Given sample size n and observed deviations k, the upper deviation rate UDR is the p solving `P(X ≤ k | n, p) = β` on the upper side.

- For k = 0 the closed form is `UDR = 1 − β^(1/n)`. With n = 59 and β = 5%: `1 − 0.05^(1/59) = 0.0495`, i.e. 4.95%.
- For k > 0 the script solves by bisection; for n = 59, β = 5%, k = 1 it prints 7.79%.

Present UDR, TDR and their difference as three columns. Do not write a conclusion.

## 4 Execution rules

1. The population must be homogeneous. If a control runs at several locations, systems or people, stratify; do not pool unlike populations.
2. Define what counts as a deviation in writing before sampling (for example, missing approval signature or amount above authority limit). Never change the definition afterwards.
3. Record every deviation: sample number, item identifier, nature of the deviation, and whether it is the same control failure.
4. A deviation cannot be replaced by enlarging the sample: evaluate its effect on control effectiveness (an engagement-team judgment).
5. The sampling period must cover the whole period over which reliance is planned; sampling part of the year cannot support a full-year conclusion.

## Worked Example

Control test: TDR 5%, EPDR 1%, β 5%.

```
n: smallest n with P(X <= c | n, 0.05) <= 0.05 where c = ceil(0.01 × n)
   script result: n = 93, c = 1
   rounding direction: up (c = 1, not 0)
```

Evaluation side with the zero-expected case: TDR 5%, EPDR 0, β 5% gives n = 59, c = 0. If no deviation is found, UDR = 1 − 0.05^(1/59) = 4.95%, below TDR by 0.05 percentage points. With one deviation at n = 59 the upper rate rises to 7.79%, exceeding TDR by 2.79 points. Report the numbers; the engagement team evaluates the consequence.

## Common Misjudgments

1. Using the EPDR = 0 sample size for a control with known deviations: the sample is too small and the upper rate understated. Base the sample on a realistic EPDR.
2. Rounding c down: EPDR 1% collapses to c = 0 and the sample shrinks to 59. Always round up.
3. Sampling only part of the year and concluding for the full period: period coverage fails. Cover the entire reliance period.
4. Redefining a deviation after seeing the sample: the test is void. Fix the definition in writing before selection.
5. Comparing UDR with TDR and declaring the control effective: that judgment belongs to the engagement team; the tool reports the three-column comparison only.
6. Reporting the sample deviation rate as the population rate: a point estimate is not an upper bound. Report UDR as the upper bound and keep the point estimate labelled.
