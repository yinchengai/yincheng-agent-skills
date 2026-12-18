# Reference 01 · MUS / PPS Monetary-Unit Sampling Method

MUS (Monetary Unit Sampling, also PPS probability-proportional-to-size) samples monetary units rather than physical items, so larger balances have a higher chance of selection. It suits tests of details for overstatement.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's MUS rulebook | v1.0.0 | 银橙AI | 2026-12-18 | Formulas, rounding and output rules used here | Verified (package internal) | 2026-12-18 |
| scripts/sampling.py regression suite | 28 assertions | 银橙AI | 2026-12-18 | RF values, sample size, attribute cases | Verified (selftest 28 pass) | 2026-12-18 |
| ISA 530 Audit Sampling | current edition | IAASB | 2009 (effective) | Audit sampling concepts and terminology | Name-level only (not re-read this session) | 2026-12-18 |
| AICPA Audit Guide: Audit Sampling | current edition | AICPA | not checked | Practice guidance for MUS | Name-level only | 2026-12-18 |

Any threshold or factor added later must come from a verified source; do not write remembered numbers into a client deliverable.

## 1 Reliability factor (Poisson quantile)

The reliability factor is not a lookup value. It is the exact Poisson quantile:

```
RF(k, risk) = the λ that solves P(X ≤ k | λ) = risk
```

| Risk | RF(0) | RF(1) | RF(2) | RF(3) | RF(4) | RF(5) |
|---|---|---|---|---|---|---|
| 1% | 4.61 | 6.64 | 8.41 | 10.05 | 11.60 | 13.11 |
| 5% | 3.00 | 4.75 | 6.30 | 7.76 | 9.16 | 10.52 |
| 10% | 2.31 | 3.89 | 5.33 | 6.69 | 8.00 | 9.28 |
| 20% | 1.61 | 3.00 | 4.28 | 5.48 | 6.63 | 7.75 |

The table is printed by the script as a cross-check. Formal work always uses the live computation.
At k = 0 the closed form is `RF(0) = −ln(risk)`; for 5% this gives 2.996, printed as 3.00.

## 2 Sample size

```
n = ceil(BV × RF0 ÷ (TM − EM × EF))
```

| Symbol | Meaning | Owner |
|---|---|---|
| BV | Population book value | Client ledger |
| RF0 | Reliability factor for the risk level at zero misstatements | Risk level chosen by the team |
| TM | Tolerable misstatement | Engagement team |
| EM | Expected misstatement | Engagement team (prior year or pilot) |
| EF | Expansion factor, default 1.0 | Methodology setting |

Denominator guard: if `TM − EM × EF ≤ 0` the formula is meaningless. The script must stop and report that expected misstatement already reaches or exceeds tolerable misstatement; it must not return a convenient number.

## 3 Sampling interval and top items

```
SI = BV ÷ n
```

- Items with book value ≥ SI are top items and are checked 100%.
- Top-item book value `BV_top` is removed from the population; the remaining book value `BV − BV_top` is reselected with the remaining sample size and a recomputed interval.
- Top items are excluded from misstatement projection: they are fully examined, so their misstatements are actual, not sampled.

## 4 Selection (cumulative amount method)

1. Accumulate book values to build an amount axis from 0 to BV.
2. Interval SI, random start `r ∈ (0, SI]`.
3. Selected amount points: r, r + SI, r + 2SI, and so on.
4. The item whose cumulative range contains a point is selected. If one item is hit several times it is examined once but still counts multiple times in the sample for projection weighting.

Reproducibility: the start is generated from a seed, and the seed must be recorded with the selection list.

## 5 Misstatement projection and upper limit

For each item with a misstatement compute its taint:

```
t_i = misstatement ÷ book value of that item
```

Sort `t_i` descending, then:

```
UML = SI × [ RF0 + Σ ( RF_i − RF_(i−1) ) × t_i ]
```

- `SI × RF0` is basic precision (accuracy at zero misstatements).
- The sum is incremental precision, growing with each misstatement and weighted by taint.

Projected misstatement is a separate point estimate: `SI × Σ t_i`. Present it alongside UML, never merged into it.
Show three columns: upper misstatement limit, tolerable misstatement, difference. Do not write a conclusion.

## Worked Example

Parameters: BV 10,000,000; TM 500,000; EM 100,000; EF 1.0; risk 5% (RF0 = 3.00).

```
n = ceil(10,000,000 × 3.00 ÷ (500,000 − 100,000 × 1.0))
  = ceil(30,000,000 ÷ 400,000) = ceil(75.00) = 75   (rounding direction: up)
SI = 10,000,000 ÷ 75 = 133,333.33
```

Projection with two misstatements found in the sample:

| Item | Book | Misstatement | Taint |
|---|---|---|---|
| B-2087 | 20,000 | 3,000 | 0.15 |
| A-1042 | 50,000 | 3,000 | 0.06 |

```
Basic precision  = 133,333.33 × 3.00 = 399,999.99
Incremental      = 133,333.33 × [(4.75 − 3.00) × 0.15 + (6.30 − 4.75) × 0.06]
                 = 133,333.33 × (0.2625 + 0.0930) = 133,333.33 × 0.3555 = 47,400.00
UML              = 399,999.99 + 47,400.00 = 447,399.99
Projected        = 133,333.33 × (0.15 + 0.06) = 28,000.00
Difference       = 447,399.99 − 500,000.00 = −52,600.01
```

These figures come from running `python scripts/sampling.py evaluate --si 133333.33 --risk 0.05 --tm 500000 --errors <file>`; reproduce them before quoting.

## 6 Four limitations (attach to every output)

| Limitation | Detail | Correct handling |
|---|---|---|
| Insensitive to understatement | Weighting toward large balances means understatements are rarely picked | Switch to variable sampling or expand the sample; never reuse the same model |
| Requires population completeness | The model is anchored on BV; an incomplete population distorts the designed precision | Agree book value to the ledger and resolve differences before selecting |
| Top items are not projected | Top items are fully examined; their misstatements are actual | Show top-item misstatements separately from projection |
| Zero-value items and logical units | Zero-value items have no length on the amount axis and can never be selected | Declare the treatment separately; define the sampling unit for logical units |

## Common Misjudgments

1. Using MUS for understatement testing: weighting makes understatements invisible. Use variable sampling or a dual-direction design instead.
2. Treating projected misstatement as actual misstatement: the point estimate is not the upper bound. Present both lines separately and never merge them.
3. Counting top-item misstatements inside the projection: they were fully examined, so adding them double counts. List them separately.
4. Using a fixed start point for systematic selection: the sample becomes predictable. Generate a random start from a recorded seed.
5. Inferring the population has no misstatement from a clean sample: zero findings only mean the upper limit equals basic precision. State the limit, not an absence claim.
6. Copying the printed reliability-factor table into the calculation: use the script's live distribution solution and treat the table as a cross-check only.
