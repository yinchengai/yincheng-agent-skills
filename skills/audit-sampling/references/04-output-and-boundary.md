# Reference 04 · Output Format, Limitations and Capability Boundary

Defines the fixed four-part output order, permitted wording, the mandatory limitation block, what the skill refuses to decide, and how missing inputs are handled.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's output and boundary rulebook | v1.0.0 | 银橙AI | 2026-12-18 | Output order, wording red lines, boundary table | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py input contract | v1.0.0 | 银橙AI | 2026-12-18 | Blocking versus hint fields in a delivery JSON | Verified (selftest 9 pass) | 2026-12-18 |
| Specialized professional standard disclaimer | v1.0.0 | 银橙AI | 2026-12-18 | The skill does not replace licensed opinions | Verified (package internal) | 2026-12-18 |

## 1 Fixed four-part output order

```
1. Parameters and basis (who owns each value, list of missing items)
2. Computation process and result (formula → substitution → rounding)
3. Result comparison table (upper limit / tolerable threshold / difference)
4. Method limitations (four mandatory statements)
```

The order must not be changed and part 4 must never be omitted.

## 2 Part 1 template: parameters and basis

```
Sampling basis for this round
  Population identifier: <name> (source: <file>, rows <n>, amount total <BV>)
  Currency unit: CNY, two decimals
  Population scope and period: <scope>, <period>
  Parameter source: tolerable misstatement / risk level / expected misstatement set by the engagement team
  Not collected: <itemized list>
```

Key discipline: if tolerable misstatement, tolerable deviation rate, risk level or expected misstatement is not given by the engagement team, list it as not collected and stop to ask. Never fill it in, never take industry convention values.

## 3 Part 2 requirements: computation process

Every result needs its derivation chain:

```
Sample size derivation
  Formula: n = ceil(BV × RF0 ÷ (TM − EM × EF))
  Substitution: BV = 5,000,000.00  RF0 = 3.00 (risk 5%)  TM = 250,000.00  EM = 0.00  EF = 1.00
  Calculation: 5,000,000.00 × 3.00 ÷ 250,000.00 = 60.00
  Rounding: up → 60 (direction stated)
  Sampling interval: SI = 5,000,000.00 ÷ 60 = 83,333.33
  Top items: items with book value ≥ 83,333.33: <k> items, total <x>, examined 100%
```

## 4 Part 3: result comparison table

| Presentation item | Meaning |
|---|---|
| Upper misstatement limit | UML, basic precision plus incremental precision |
| Projected misstatement | Point estimate SI × Σ t_i, listed separately from the limit |
| Tolerable misstatement | Value given by the engagement team |
| Difference | Upper limit minus tolerable misstatement, keep the sign |
| Basic precision | SI × RF0 |
| Incremental precision | Σ (RF_i − RF_(i−1)) × t_i × SI |

Wording red lines:

| May write | Must not write |
|---|---|
| Upper misstatement limit is X, tolerable misstatement Y, difference Z | Misstatement is not material; population is acceptable |
| No misstatement found in the sample; upper limit equals basic precision | The population contains no misstatement |
| Upper deviation rate 4.95%, tolerable rate 5%, difference −0.05% | Control is effective; control can be relied on |
| Quantitative calculation under MUS completed | Sufficient audit evidence obtained |

## 5 Part 4: four mandatory limitations

```
Method limitations
1. Understatement: this sampling model is insensitive to understatement. If an
   understatement appears, switch to variable sampling or enlarge the sample;
   do not reuse this model.
2. Completeness: the model is anchored on population book value; an incomplete
   population distorts the designed precision.
3. Top items: items with book value at or above the sampling interval are fully
   examined; their misstatements are actual and excluded from projection,
   shown separately.
4. Zero-value items and logical units: treatment is declared separately.
```

For attribute sampling replace with the corresponding limitations: period coverage, population homogeneity, locked deviation definition.

## 6 Capability boundary

| Not done | Reason |
|---|---|
| Setting tolerable misstatement, tolerable deviation rate, risk level | Professional judgment of the engagement team and the auditor |
| Concluding on control reliance or population acceptability | Requires all evidence and professional judgment |
| Judging the nature of a misstatement (fraud, materiality) | Needs complete evidence chain and judgment |
| Issuing or signing any report | Reporting responsibility rests with a licensed firm |
| Deciding to enlarge a sample or add procedures | Engagement-team decision |
| Providing assurance that the population is free of misstatement | Sampling gives a limit, not proof of absence |

## 7 Missing-input handling

| Situation | Action |
|---|---|
| Tolerable misstatement, risk level or expected misstatement missing | Stop and ask; do not fill in |
| Book value missing or population incomplete | Stop and ask; resolve completeness first |
| Audited sample amounts missing (variable sampling) | Mark not collected; at most give an illustrative calculation on the available portion, clearly labelled incomplete |
| No prior or pilot data for expected deviation rate | Use 0 and state explicitly that this is a conservative assumption |

In no case may an estimated value be presented as a parameter given by the engagement team.

## Worked Example

Engagement-team parameters: BV = 5,000,000.00; TM = 250,000.00; EM = 0.00; EF = 1.00; risk 5% (RF0 = 3.00).

```
n = ceil(5,000,000.00 × 3.00 ÷ 250,000.00) = ceil(60.00) = 60
SI = 5,000,000.00 ÷ 60 = 83,333.33
```

If the engagement team has not given TM, the correct output is: list TM as not collected, stop the computation, and list the question "what is tolerable misstatement?" in the open-items list with the provider (engagement team) and the consequence (cannot produce a sample size for this population). Do not illustrate with 250,000.

## Common Misjudgments

1. Writing "the population is acceptable" because the upper limit fell below tolerable misstatement: that is a conclusion for the engagement team. Write the three-column comparison and stop there.
2. Omitting method limitation 4 because no zero-value items were seen: the block is mandatory in every output. Attach all four statements.
3. Filling tolerable misstatement with an industry rule of thumb when the client did not provide it: that impersonates an engagement-team judgment. List it as not collected and ask.
4. Presenting projected misstatement as if it were the upper limit: they are different statistics. Always show both lines, the upper limit includes basic precision.
5. Using the template numbers from the worked example in a live engagement: those figures are illustrative. Recompute with the engagement-team parameters.
6. For attribute sampling, reusing the four MUS limitations verbatim: replace with the attribute limitations for period coverage and homogeneity.
