# Decision Rules, Rollout and Experiment Memory

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| experiment-discipline.md and the other references in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Pre-commitment, template, statistical reading | Verified (package internal) | 2026-12-18 |
| Rollout gate practice | growth working convention | 银橙AI | 2026-12-18 | Ship / iterate / stop thresholds, ramp steps | Verified (package internal) | 2026-12-18 |
| Rollout fixture | package example | 银橙AI | 2026-12-18 | 5-25-50-100 ramp with guardrails | Illustrative fixture | 2026-12-18 |

## 1. Four outcomes, not two

At the end of a test, assign exactly one status: **ship**, **iterate**, **stop** or **inconclusive**. Ship requires the primary metric to clear the pre-registered threshold and all guardrails to hold. Iterate means the direction is promising but the estimate is too wide or below the shipping threshold; write the specific change for the next round. Stop means the effect is negative or a guardrail breached beyond tolerance. Inconclusive means the test ran as planned but the interval includes both meaningful harm and meaningful benefit; say what larger sample or bolder change would resolve it.

## 2. Ramp sequence

Replace the losing arm in one step only after the ship decision is recorded. For a ship, ramp 5% for one full business cycle, then 25%, 50% and 100%, checking primary and guardrail metrics at each step. Stop or roll back immediately if a guardrail crosses its stated limit; do not wait for the ramp to complete. Keep a holdout of 5-10% for one additional cycle after 100% when the page is high-traffic, so seasonality can be separated from the change.

## 3. Experiment memory

Every decided card gets a five-line summary: hypothesis, observed effect with interval, decision, what was learned and the next test it enables. Link the summary to the analysis notebook or dashboard snapshot. Archive stop decisions as carefully as wins; teams repeat failed tests when only successes are documented. Track the win rate and the share of tests that are decisive; a program with many inconclusive tests usually has sample-size or MDE problems upstream.

## Worked Example

Test `EXP-042` (annual billing default): observed annual-plan share 65.8% vs 59.2%, difference +6.6 pp, 95% interval +4.3 to +8.9 pp; checkout abandonment 31.4% vs 31.0% (guardrail limit 34.0%). Decision: ship. Ramp: 5% for 7 days shows no guardrail issue; 25% for 7 days holds; 50% for 7 days holds; 100% at day 28. A 5% holdout stays for another 14 days and confirms the lift at +5.9 pp, ruling out a one-week pricing-page seasonal spike. The card summary notes that annual-plan uptake rose but refund rate needs a 30-day check on the next card.

## Common Misjudgments

1. Shipping because the result is positive without checking guardrails. A local conversion gain that raises refunds or support load is a transfer, not a win.
2. Jumping from 10% to 100% in one deploy. A bug or payment-path issue that appears only at scale has no soft landing.
3. Treating "inconclusive" as a reason to rerun the same test unchanged. Record what made it inconclusive (sample, MDE, instrumentation) and change that factor.
4. Continuing a losing test to see if it turns around. That is post-hoc hope; the pre-registered stop rule exists to protect traffic and time.
5. Forgetting the 30-day downstream check for pricing or billing changes. Refund and churn effects often arrive after the 14-day primary window.
6. Keeping no holdout after full rollout. When a seasonal shift occurs, there is no clean comparison and the team debates attribution without data.
7. Letting only the growth team read the archive. Product, design and engineering decisions reuse the same learning; store summaries in a shared, searchable place.
