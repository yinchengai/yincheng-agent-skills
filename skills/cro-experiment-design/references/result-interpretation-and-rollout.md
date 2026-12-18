# Result Interpretation and Staged Rollout

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| experiments.md and form.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Experiment structure, page and form rules | Verified (package internal) | 2026-12-18 |
| Proportion test arithmetic | standard statistical method | Normal approximation | not re-read this session | Difference in proportions, confidence interval | Name-level only | 2026-12-18 |
| Interpretation fixture | computed example | 银橙AI | 2026-12-18 | 30,000 users per arm, 4.8% vs 5.3% | Illustrative fixture | 2026-12-18 |

## 1. Read the estimate, interval and decision rule together

Report absolute lift, relative lift, 95% confidence interval and the pre-registered decision threshold. A p-value below 0.05 says the observed difference is unlikely under a true zero effect; it does not measure business importance. A result is actionable only when the lower bound of the interval clears the practical threshold or the team explicitly accepts the risk of a positive point estimate with a wide interval.

## 2. Segment and mechanism checks

Segment analysis is confirmatory only for segments named on the card before launch; otherwise label it exploratory and discount its p-values. Check whether the observed lift shows up in the expected downstream metric (for example, form starts rising together with submit rate), whether the effect is concentrated in one device or country because of a bug, and whether the change creates a Simpson's paradox across segments. A win on a primary metric paired with a guardrail breach is not a win.

## 3. Rollout sequence

Start with a 5% ramp for one business cycle, confirm the metric moves in the test direction and guardrails hold, then 25%, 50% and 100%. Keep the original control bucket alive until at least one full post-rollout cycle has passed. Document the decision, the observed numbers, the owner and the rollback trigger at each step.

## Worked Example

Control 4.8% vs variant 5.3% conversion, 30,000 users per arm. Absolute lift 0.5 percentage points, relative lift 10.4%. Standard error of the difference is 0.00179; the 95% interval for the absolute lift is 0.15 to 0.85 percentage points, or 3.1% to 17.7% relative. Guardrails: error rate 1.1% vs 1.0% baseline (within tolerance), revenue per visitor +2.1%. Decision rule "ship if lower bound clears +0.2 pp" is met, so rollout begins at 5%. The team also notes that the lower bound of +0.15 pp is just below the practical threshold of 0.20 pp, so it plans to monitor one more cycle before moving to 25%.

## Common Misjudgments

1. Declaring victory from a positive point estimate while the confidence interval includes zero. That is an inconclusive test, not a win.
2. Flipping the practical threshold after seeing the result. The threshold belongs on the card before launch; moving it after data arrives turns analysis into advocacy.
3. Reporting only relative lift. Stakeholders plan budgets and capacity in absolute conversions and revenue, so both numbers belong in the summary.
4. Running many exploratory segments and promoting the best one. With a dozen segments, one can look significant by chance; label exploratory findings and replicate them.
5. Rolling out to 100% immediately because the primary metric won. A guardrail regression in one payment method or device class often appears only under higher traffic.
6. Killing the control bucket as soon as rollout starts. Without a holdout, the team cannot separate the change from seasonality or a marketing campaign.
7. Ignoring implementation cost in the ship decision. A statistically significant 0.2-point lift may not repay the engineering and maintenance cost of a complex variant.
