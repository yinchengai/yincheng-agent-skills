# Conversion, Revenue Metrics and Reporting

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| monetization-patterns.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Value metrics, triggers, hosted vs self-hosted boundaries | Verified (package internal) | 2026-12-18 |
| SaaS revenue metric definitions | finance / SaaS practice | Finance references | not re-read this session | MRR, ARR, churn, NRR, ARPU, payback | Name-level only | 2026-12-18 |
| Funnel and revenue fixture | computed example | 银橙AI | 2026-12-18 | Visitor to paying customer, monthly and annual plans | Illustrative fixture | 2026-12-18 |

## 1. Funnel definitions

Track one primary path with explicit windows: visitor -> signup -> activation (first value action within 7 days) -> paid (first payment within 30 days) -> retained (active and not cancelled at day 90). Report each ratio with numerator, denominator and window. Free-trial and freemium products differ: a trial start is not a user signup unless the product creates a persistent account, and a trial conversion belongs in the cohort of trial start date, not the payment date.

## 2. Revenue definitions

MRR is normalized monthly recurring revenue: monthly subscriptions count full price; annual subscriptions count 1/12 of the annual price; usage above committed levels counts only when billed and recurring. One-time fees, setup fees and refunds are tracked separately. Gross revenue retention excludes expansion; net revenue retention includes expansion, downgrades and churn in the starting cohort. Gross churn counts logos lost; net churn offsets expansion. Report both logo and revenue churn: losing ten small accounts and one large account look identical in logo churn but not in revenue.

## 3. Diagnostic cuts

Cut conversion by acquisition channel, persona and plan; cut churn by tenure (first 30 days vs after 6 months) and by whether the account activated. A single conversion rate hides the whole story: high-intent search traffic can convert 3x better than broad social, and non-activated accounts churn at a different rate than activated ones.

## Worked Example

Monthly figures: 24,000 visitors, 1,440 signups (6.0%), 720 activated (50%), 72 paid (10% of activated, 5.0% of signups). Of the 72 payers, 48 choose Pro at $12/month and 24 choose Pro annual at $115/year. New MRR = 48 x $12 + (24 x $115 / 12) = $576 + $230 = $806. Starting month MRR was $7,600; lost MRR from 6 churned monthly accounts at $12 is $72.00 and 2 annual accounts at $115/12 each add $19.17, so gross revenue churn is $91.17 / $7,600 = 1.20% for the month. Non-activated users converted at 2% vs activated at 10%, so the plan prioritizes onboarding completion over more top-of-funnel volume.

## Common Misjudgments

1. Counting annual plan cash as one month's revenue. MRR normalizes it to one twelfth; treating the full annual payment as MRR creates a huge spike followed by phantom churn.
2. Reporting churn without a cohort or period. A raw cancellation count says nothing without the starting customer base and time window.
3. Mixing trial starts with signups or payers. Keep trial, signup and payer as separate stages or the conversion funnel becomes incomparable across periods.
4. Combining logo and revenue churn into one "churn rate". They answer different questions and move differently when customer size is uneven.
5. Crediting all conversions to the last click. Use a stated attribution model and keep channel definitions stable; changing models mid-quarter breaks trend comparisons.
6. Ignoring refunds and failed payments. Gross MRR minus refunds and involuntary churn is the number that funds operations.
7. Optimizing signup conversion while activation falls. A larger top of funnel that does not reach first value simply increases support load and churn later.
