# Funnel Metric Definitions and Data Quality

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| aarrr-framework.md and plan-template.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Stage definitions, constraint rules, plan structure | Verified (package internal) | 2026-12-18 |
| Product analytics definitions | measurement practice | Analytics references | not re-read this session | Activation, retention windows, cohorting | Name-level only | 2026-12-18 |
| Funnel arithmetic fixture | computed example | 银橙AI | 2026-12-18 | Acquisition to revenue with incomplete data | Illustrative fixture | 2026-12-18 |

## 1. Five stages and their ratios

| Stage | Count | Stage ratio | Watch-out |
|---|---|---|---|
| Acquisition | Unique visitors from tracked channels | — | Bots and internal traffic excluded |
| Activation | New users completing the defined first-value action within 7 days of signup | Activation / signups | "Signed up" is not activation |
| Retention | Activated users active in week 4 (or the product's natural cycle) | Retained / activated cohort | Compare cohorts by signup week, not calendar week |
| Referral | Users who invite or share and produce a qualified visit | Referrers / active users | Self-referral and coupon abuse excluded |
| Revenue | Customers with first payment, and repeat payment within 90 days | Payers / activated; repeat / first-time | Refunds netted out; trial not counted as revenue |

Write the exact numerator, denominator, event names, window and exclusion list in the plan. If a number is unavailable, write "data missing: <reason>" and state the assumption used; never fill the cell with a plausible industry average presented as actual.

## 2. Data quality checks

Check event freshness (latest event timestamp), duplicate sends, missing user identifiers, cross-device stitching, bot filtering, trial and refund treatment, and time-zone alignment for "day". Reconcile totals against the billing system and ad platform: a 10-15% mismatch may be normal attribution difference, but a gap that grows over time indicates broken tracking. Record the source table, extraction date and owner for every stage number.

## Worked Example

Monthly funnel with one missing stage: 24,000 visitors from content and paid search; 1,440 signups (6.0%); activation 720 (50% of signups, defined as completing a first project in 7 days); week-4 retention 288 (40% of activated); referral data missing because the share event shipped last week; 72 payers (10% of activated), 14 repeat payers within 90 days (19.4% of payers). The plan labels referral as data missing and does not invent a rate. Stage ratios show the largest drop is visitors to signups (94% loss), but because activation to payer is 10% and referral is unknown, the diagnosis names activation-to-payment and referral instrumentation as the two facts to collect before committing budget.

## Common Misjudgments

1. Using signups as activation. A registration that never reaches first value tells nothing about the core funnel and makes later ratios look artificially healthy.
2. Comparing retention by calendar week instead of by cohort. A holiday week can make all cohorts look worse even when each cohort behaves the same.
3. Summing channel numbers without de-duplicating users. Multi-touch visitors get counted twice and acquisition looks larger than the actual audience.
4. Reporting "industry benchmark" numbers in place of missing data. Benchmarks are context, not measurements; mixing them into the funnel destroys credibility.
5. Treating trial starts as revenue. Trials inflate payers and revenue per user until they convert or expire; report trials separately.
6. Ignoring time zone and event latency. A Monday campaign can appear to convert on Sunday when events are stored in UTC; align reporting windows.
7. Hiding tracking gaps until the final report. State missing data in the diagnosis itself so the constraint decision does not rest on a hole.
