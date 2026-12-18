# Sample Size, Duration and Stopping Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| experiments.md and form.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Hypothesis structure and page-level test ideas | Verified (package internal) | 2026-12-18 |
| Two-proportion power calculation | standard statistical method | Neyman-Pearson / normal approximation | not re-read this session | Balanced-arm sample size with two-sided alpha and 80% power | Name-level only | 2026-12-18 |
| Worked sample-size table | computed fixture | 银橙AI | 2026-12-18 | Baseline 3%, 5%, 10% at 10% and 20% relative lift | Illustrative fixture | 2026-12-18 |

## 1. Inputs to fix before launch

Write down five inputs on the experiment card: baseline conversion rate `p`, minimum detectable effect `delta` (absolute, derived from relative lift), two-sided alpha (usually 0.05), power (usually 0.80) and traffic split. If the team cannot state a baseline from the last 28 days, the test is not ready; an industry guess is an explicit assumption, not a measurement.

For a two-sided test with two equal arms, the planning formula is `n per arm = 2 * (z_alpha/2 + z_beta)^2 * p * (1-p) / delta^2`, where `z_alpha/2 = 1.96` and `z_beta = 0.84` at the conventional levels. Add 5-10% for expected invalid traffic or missing events.

| Baseline p | 10% relative lift (delta) | n per arm | 20% relative lift (delta) | n per arm |
|---|---|---|---|---|
| 3% | 0.3 pp | 50,700 | 0.6 pp | 12,675 |
| 5% | 0.5 pp | 29,792 | 1.0 pp | 7,448 |
| 10% | 1.0 pp | 14,112 | 2.0 pp | 3,528 |

The table shows why small pages with 2% to 3% baseline rates usually need partner-level traffic or bolder changes; a 20% relative lift on 3% still needs about 12,700 users per arm.

## 2. Duration rules

Run at least one full business cycle, normally 7 days for weekday/weekend mix, and 14 days when the page serves B2B users who only act on weekdays. Stop at `max(sample-size date, minimum duration)`. Never stop early simply because the result is "significant" at day three; peeking inflates false positives unless the team uses a pre-registered alpha-spending or sequential test.

## 3. Stopping and invalidation

Pre-commit the stopping rule: stop when the required sample is reached; stop early only for a guardrail breach (error rate, revenue per visitor, latency) or a clearly specified safety rule. After the test, run a sample ratio mismatch check: if the observed split deviates from the planned split with p < 0.01, treat assignment as broken and diagnose before reading the result. Do not reassign or delete exposed users to repair the ratio.

## Worked Example

Checkout page, baseline 5.0%, planned 15% relative improvement (delta 0.0075), two arms, 5,040 daily visitors. `n per arm = 2 * 7.84 * 0.05 * 0.95 / 0.00005625 = 13,240`; with 5% buffer, 13,905 per arm. Daily traffic split 50/50 gives 2,520 per arm per day; required days = 13,905 / 2,520 = 5.52, rounded up to 7 because the minimum business cycle governs. The card records 14 days as the hard maximum only if traffic dips, and no interim read before day 7.

## Common Misjudgments

1. Planning by total visitors instead of per arm. The formula gives users per variant; a total of 13,900 for two arms leaves each arm underpowered.
2. Confusing relative and absolute lift. A 20% relative lift on 5% is 1 percentage point, not 20 points; mixing the two produces absurd sample sizes.
3. Running "until significant" and ignoring peeking. Repeated checks without alpha control turn a nominal 5% false-positive rate into a much higher one.
4. Using the sample-size date alone with only two weekdays of data. B2B and payday effects can shift conversion by day of week; duration protects against that.
5. Treating SRM as a minor analytics issue. A 70/30 realized split on a planned 50/50 test suggests bot traffic, logging loss or a broken bucket; the result is not interpretable.
6. Starting with an MDE larger than any change the redesign could plausibly produce. If the page has one button-color variant, a 30% lift target is not credible; pick a redesign with room to move.
7. Forgetting the 5-10% inflation buffer. Invalid traffic and lost events shrink the analyzable base; the test ends one or two days short of the planned sample.
