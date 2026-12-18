# Statistics for Growth Practitioners

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| experiment-discipline.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Pre-commitment, guardrails, review caliber | Verified (package internal) | 2026-12-18 |
| Standard inference definitions | statistical methods | Introductory statistics references | not re-read this session | Confidence intervals, p-values, power, SRM | Name-level only | 2026-12-18 |
| Proportion example | computed fixture | 银橙AI | 2026-12-18 | 2.4% vs 2.9% on 20,000 per arm | Illustrative fixture | 2026-12-18 |

## 1. Confidence interval first

For two proportions, report the absolute difference and its 95% interval. Example: 2.4% control (480 / 20,000) vs 2.9% variant (580 / 20,000). Difference 0.5 pp. Standard error of the difference is `sqrt(0.024*0.976/20000 + 0.029*0.971/20000) = 0.00161`; 95% interval is 0.5 pp +/- 0.315 pp, or 0.185 pp to 0.815 pp. Relative lift is 20.8% with interval roughly 7.7% to 34.0%. The lower bound being above zero indicates the result is distinguishable from no effect at this sample size; it does not by itself say the effect is large enough to ship.

## 2. p-value and power

A p-value is the probability of seeing a difference at least this extreme if the true difference were zero and all assumptions held. It is not the probability that the hypothesis is true, nor the chance the result replicates. Power is the probability of detecting an effect of the assumed size; a study with low power can produce a significant result that overstates the true effect (the winner's curse). If power for the observed effect is only 40%, expect the next test to regress toward a smaller effect.

## 3. Ratio metrics, SRM and multiple comparisons

For metrics like revenue per visitor or clicks per session, use a ratio estimator or bootstrap; a naive t-test on per-user ratios with unequal activity can be biased. Run a sample ratio mismatch check with a chi-square test; a p-value below 0.01 means the realized allocation is unlikely under the planned split, so investigate logging and assignment before trusting outcomes. For more than one primary comparison, either pre-register a correction (Bonferroni or Benjamini-Hochberg) or treat all but one as exploratory.

## Worked Example

A signup page test allocates 50/50. Planned 20,000 per arm. After 10 days, observed 19,120 control and 20,880 variant; chi-square for equal split is about 7.8, p about 0.005, so SRM is flagged. Investigation finds the variant fires the signup event twice for users who refresh the confirmation page; deduplicating events changes variant signups from 580 to 540 (2.7%). The decision moves from ship to re-run with fixed logging. This is why SRM is checked before reading the primary metric.

## Common Misjudgments

1. Saying "the p-value is 0.03, so there is a 97% chance the variant works". The p-value is computed under the null; invert the conditioning and the statement is wrong.
2. Treating a 95% interval that includes zero as proof of no effect. It may mean the test was underpowered; report the interval and the smallest effect the test could detect.
3. Combining ratio denominators incorrectly. Revenue per session averaged per user is not revenue divided by total sessions; choose one unit and use a consistent estimator.
4. Ignoring clustering. Users in the same team, company or household influence each other; bootstrap or cluster by the assignment unit when interference is plausible.
5. Running multiple peeks without alpha control. That inflates false positives; use a fixed horizon or a pre-registered sequential method.
6. Assuming a significant small-sample result will replicate at the same magnitude. Effects shrink on replication when the original test was just powered to detect a much larger effect.
7. Reading statistical significance as business significance. A +0.1 pp lift on a low-margin page can be real and still lose money after implementation cost.
