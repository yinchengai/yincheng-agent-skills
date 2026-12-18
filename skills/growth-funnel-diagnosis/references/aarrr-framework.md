# AARRR Framework and Constraint Diagnosis

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| AARRR diagnosis rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Five-stage definitions, constraint rules, action library | Verified (package internal) | 2026-12-18 |
| metric-definitions-and-data-quality.md and prioritization-and-cadence.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Stage ratios, data quality, scoring and cadence | Verified (package internal) | 2026-12-18 |
| Funnel fixture | package example | 银橙AI | 2026-12-18 | Monthly funnel with missing referral data | Illustrative fixture | 2026-12-18 |

## 1. Five stages and boundary rules

| Stage | Definition | Stage metric | Boundary rule |
|---|---|---|---|
| Acquisition | Unique users arriving from a tracked channel | Visitors; cost per visitor if paid | Exclude bots, internal traffic, duplicate channel touches |
| Activation | New users completing the first value action within 7 days of signup | Activation rate = activated / signups | Signup alone is not activation; define the action before measuring |
| Retention | Activated users active in week 4 or the product's natural cycle | Cohort retention | Always compare same-age cohorts, not same calendar week |
| Referral | Active users producing a qualified new visit via invite/share | Referral rate / K-factor | Exclude self-referral and coupon abuse |
| Revenue | Users making a first payment, and repeat payment within 90 days | Payer rate; repeat rate; ARPU | Trials are not payers; net refunds |

## 2. Constraint diagnosis rules

1. If a stage has no data, mark it "data missing" and do not declare it healthy or broken.
2. Compute each stage ratio and the absolute loss at the largest drop; rank candidate constraints by absolute lost users times downstream value, not by ratio alone.
3. Check the upstream dependency: acquisition volume does not fix an activation that is broken; fixing activation with no traffic flow does not grow revenue.
4. A constraint is the stage where the product or funnel loses the most recoverable value under current traffic and capacity. Name one primary constraint and one secondary; do not list all five as priorities.
5. If two stages are plausibly tied, run a 2-week diagnostic action on the cheaper one first and define what result would confirm it is binding.

## 3. Action library and indicator

Each stage has standard action classes. Acquisition: channel-message fit, landing-page relevance, partnership or SEO. Activation: onboarding checklist, time-to-first-value reduction, template or guided setup. Retention: habit loop, notification relevance, cohort-specific re-engagement. Referral: invite incentive, share moment placement, referral fraud controls. Revenue: pricing/packaging, upgrade trigger, churn save. Each action needs one leading indicator available within a week and a stop condition.

## Worked Example

Monthly funnel: 24,000 visitors, 1,440 signups (6.0%), 720 activated (50%), 288 retained week 4 (40% of activated), referral data missing, 72 payers (10% of activated), 14 repeat payers (19.4%). Largest ratio drop is visitors to signups (94% loss), but absolute lost users at activation-to-payer: 720-72 = 648; at retention: 720-288 = 432. With referral missing, the diagnosis names activation-to-payment as primary candidate and referral instrumentation as the data gap to close this week. Primary constraint: activation-to-payment, because only 10% of activated users pay despite activation being 50%; actions focus on pricing-page clarity and in-app upgrade trigger, while referral data is instrumented in parallel.

## Common Misjudgments

1. Naming five bottlenecks so no one owns a priority. One primary and one secondary constraint keeps the plan actionable.
2. Using signups as activation. It hides whether users reach first value and makes downstream ratios look better than they are.
3. Comparing weekly retention across cohorts at different ages. A new cohort with 7 days of observation cannot be compared with a 30-day cohort.
4. Diagnosing the smallest ratio drop first. A 10% drop at a high-volume step can lose more users than a 50% drop at a tiny step.
5. Filling missing data with industry benchmarks. Label the gap and close it; benchmarks are context, not measurement.
6. Choosing actions by enthusiasm rather than stage fit. A referral program cannot fix an activation problem; match the action class to the diagnosed stage.
7. Ignoring capacity and budget. A constraint fix that requires more support staff than exists is not executable; include capacity in the action choice.
