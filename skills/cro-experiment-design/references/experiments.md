# Experiment Ideas by Page Type

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Experiment library | v1.0.1 | 银橙AI | 2026-12-18 | Page-type test hypotheses and priority rules | Verified (package internal) | 2026-12-18 |
| sample-size-and-stopping.md and result-interpretation-and-rollout.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Power, duration, stopping, interpretation | Verified (package internal) | 2026-12-18 |
| Experiment card fixture | package example | 银橙AI | 2026-12-18 | Pricing-page test selection | Illustrative fixture | 2026-12-18 |

## 1. Start from the observed friction

An experiment begins with a measured drop or a repeated user complaint, not with "let us test green buttons". For each page type, inspect the relevant friction first:

| Page type | Friction to inspect | Candidate change |
|---|---|---|
| Homepage | Bounce before scroll, unclear value proposition, competing primary actions | Rewrite hero around one audience and one outcome; reduce primary CTAs to one |
| Pricing | Plan comparison confusion, unanswered billing questions, missing price range | Add a usage-based plan recommender; make annual/monthly total cost explicit |
| Landing page | Ad-to-page message mismatch, long form above the fold, weak proof | Match headline to ad group; move form below proof; reduce fields |
| Demo or booking | No-show rate, time-zone confusion, too many qualification questions | Show local time by default; delay qualification fields until after slot selection |
| Feature or resource page | Low scroll depth, absent next step, unclear who the feature is for | Add one job-based use case; place one contextual CTA after proof |

## 2. Hypothesis sentence and single variable

Write the hypothesis in one sentence: `Because <observed friction>, changing <one variable> for <audience> will raise <primary metric> by <MDE> without harming <guardrail>.` The variable must be a single change category (message, layout, form length, proof, offer); changing copy, layout and price at once makes the result unattributable. Prioritize ideas by expected impact times confidence divided by effort; keep the scoring table in the experiment log.

## 3. Hard constraints

- No test on a page with fewer than the required sample in the planned duration unless the result is explicitly labeled directional only.
- No launch during a sale, outage or major campaign that changes traffic mix.
- No changing the primary metric after launch.
- Every test has a stop rule and a decision log, including stopped tests.

## Worked Example

Pricing page friction: analytics shows 38% of visitors reach the plan table, only 9% start checkout; a 5-question survey and 6 support tickets show confusion over which plan includes client portals. Hypotheses: (A) add a 3-question usage recommender above the table; (B) rename plans from `Starter/Growth/Scale` to `Solo/Small firm/Team`; (C) show local currency automatically. Scores: A impact 4 x confidence 4 / effort 3 = 5.3; B 3 x 3 / effort 2 = 4.5; C 4 x 3 / effort 2 = 6.0, but local currency requires a billing change and legal review, so it is scheduled next quarter. Test A first with primary metric checkout starts, guardrail refund rate, baseline 9%, MDE 1.2 pp, 14-day window.

## Common Misjudgments

1. Starting with design preferences instead of friction data. Tests born from taste rarely produce a decision the team will trust.
2. Testing a full page redesign as one variant. When it wins or loses, nobody knows which change caused it; isolate one variable or run a sequential program with smaller steps.
3. Prioritizing only by effort. A cheap change with no evidence of impact consumes a test cycle that could have tested a stronger hypothesis.
4. Running a page test during a flash sale. Traffic mix and buying intent change; the result does not generalize to normal weeks.
5. Skipping the qualitative check. A funnel drop can come from a broken form or a pricing confusion; analytics says where, not why.
6. Letting a test run until it "feels clear". Pre-commit the sample, window and stop rule before launch; otherwise the test is just watching numbers.
