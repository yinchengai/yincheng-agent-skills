# Reference 03 · Variable Sampling and Selection Methods

Classical estimation for tests of details, plus the four selection methods and the reproducibility record they all require.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's variable and selection rulebook | v1.0.0 | 银橙AI | 2026-12-18 | Estimators, method choice, stratification, reproducibility | Verified (package internal) | 2026-12-18 |
| scripts/sampling.py variable and select modules | v1.0.0 | 银橙AI | 2026-12-18 | Computes estimators and seeded selection | Verified (selftest 28 pass) | 2026-12-18 |
| ISA 530 Audit Sampling | current edition | IAASB | 2009 (effective) | Sampling methods and projection concepts | Name-level only | 2026-12-18 |

## 1 Variable sampling (classical estimators)

Use when audited amounts are available for sample items and misstatements are roughly proportional to book value or the population can be stratified.

### 1.1 Mean-per-unit

For misstatements unrelated to item size:

```
n = ceil( (N × z × σ ÷ (TM − EM))^2 )
Estimate Ê = N × x̄
Confidence interval = N × ( x̄ ± z × σ ÷ √n )
```

N is the number of items in the population, σ the estimated population standard deviation, z the normal quantile for the risk level (5% → 1.645, 10% → 1.282, 1% → 2.326).

### 1.2 Difference estimation

For misstatements not proportional to book value but measurable item by item:

```
mean difference d̄ = Σ(audited − book) ÷ n
Estimated total misstatement Ê = N × d̄
Standard error SE = N × s_d ÷ √n
```

### 1.3 Ratio estimation

For misstatements roughly proportional to book value:

```
ratio r = Σ audited ÷ Σ book
Estimated population audited value Ê = BV × r
Estimated total misstatement = BV × (1 − r)
```

### 1.4 Choosing the estimator

| Situation | Suggested method |
|---|---|
| Misstatement unrelated to amount; item amounts vary widely | Mean-per-unit |
| Few large items likely wrong, most items clean | Difference estimation (with stratification) |
| Misstatement roughly proportional to book value | Ratio estimation |
| Focus on overstatement with a highly skewed amount distribution | MUS (see references/01-mus-method.md) |

Report every interval as four columns: estimate, lower bound, upper bound, tolerable misstatement. Explain the reason for the method choice in the output. Do not write that the population is acceptable.

## 2 Four selection methods

| Method | How | Use when | Watch out |
|---|---|---|---|
| Random | Draw n distinct numbers from 1..N with a random generator | Medium population, pure randomness needed | Seed must be recorded |
| Systematic | Interval = N ÷ n; take every interval-th item after a random start | Population already in a sequence | Start must be random; periodicity breaks the method |
| Stratified | Split into layers by amount and select independently in each layer | Amounts highly uneven (many small, few huge) | Report layer boundaries, layer totals and layer sample sizes |
| Cumulative amount (MUS) | See references/01-mus-method.md | Overstatement focus, skewed amounts | Weighting favours large items |

Recommended stratification structure (configurable):

| Layer | Amount range | Selection |
|---|---|---|
| 1 | ≥ tolerable misstatement | 100% examined |
| 2 | sampling interval to tolerable misstatement | Systematic |
| 3 | remaining small items | Random or judgemental |

Items fully examined in the top layer are not part of sampling inference; their misstatements are actual and listed separately.

## 3 Reproducibility requirements

Every selection must leave behind:

1. An integer random seed.
2. A copy-paste reproduction command.
3. Population identifier and fingerprint (file, row count, amount total).
4. Method and parameters (interval, layer boundaries, sample size).

```
python scripts/sampling.py select --input population.json --n 60 --method systematic --seed 20261016
```

Missing any one of the four makes the delivery non-reproducible and therefore non-compliant.

## Worked Example

Mean-per-unit sample size: N = 2,000 items; z = 1.645 (risk 5%); estimated σ = 250; TM = 200,000; EM = 50,000.

```
n = ceil( (2,000 × 1.645 × 250 ÷ (200,000 − 50,000))^2 )
  = ceil( (822,500 ÷ 150,000)^2 )
  = ceil( 5.48333^2 ) = ceil( 30.067 ) = 31
```

Rule-based check: the z table is 1.645 only at the normal 5% one-sided quantile; if the risk level changes, substitute the corresponding z from the same table rather than scaling by guesswork.

Selection arithmetic check: population N = 500, sample n = 60 gives systematic interval 500 ÷ 60 = 8.33; start drawn from (0, 8.33] using the recorded seed. The script prints the chosen index list; quoting the seed without the item list is not a selection record.

## Common Misjudgments

1. Fixed start point for systematic selection, for example always starting from item 1: the sample is predictable and the randomness gone. Draw and record a random start from a seed.
2. Systematic interval aligning with population periodicity, for example every tenth item is a batch and the interval is 10: the sample skews badly. Detect cycles first; switch to random or stratified selection.
3. Turning stratified selection into one confidence statement: the benefit of stratification is lost and precision misstated. Report layers separately before combining only if the design allows it.
4. Including 100%-examined top layer misstatements in sampling projection: double counting. List them as actual misstatements.
5. Not checking normality assumptions for variable sampling: intervals are unreliable at small n. Confirm or use non-parametric bounds.
6. Quoting the sample standard deviation as the population standard deviation: small samples overstate precision. Estimate σ from the population or a pilot.
7. Delivering a selection without the reproduction command: the client cannot re-perform it. Record seed, command, population fingerprint and parameters together.
