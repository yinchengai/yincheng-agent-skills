# Experiment Card Template

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| experiment-discipline.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Pre-commitment fields, anti-peeking, same-caliber review | Verified (package internal) | 2026-12-18 |
| Experiment card convention | growth practice | Experimentation references | not re-read this session | One-page hypothesis, metrics, decision rules | Name-level only | 2026-12-18 |
| Worked card fixture | package example | 银橙AI | 2026-12-18 | Pricing-page annual toggle test | Illustrative fixture | 2026-12-18 |

## 1. Card structure

One card per experiment, filled before launch. It contains: ID and title; owner; dates; hypothesis; unit of assignment; audience and exclusions; arms and split; primary metric with definition and window; guardrail metrics; baseline; MDE and required sample; duration; rollout plan; decision rules; and links to the dashboard and analysis. The card is versioned; any change after launch is logged with timestamp and reason.

## 2. Filling each field well

- **Hypothesis**: `Because <evidence>, changing <one variable> for <audience> will raise <primary metric> by <MDE> without harming <guardrail>.` If the sentence needs two variables, split it into two experiments.
- **Unit**: user, account, session or page view; must match how the metric is computed. Mixing user assignment with session-level analysis creates leakage.
- **Audience and exclusions**: state why anyone is excluded (existing customers, bots, internal traffic, a country with a broken checkout).
- **Primary metric**: one metric, with numerator, denominator, window and data source. Secondary metrics are listed but cannot replace it after the fact.
- **Decision rule**: write the exact numeric threshold for ship, iterate and stop, including guardrail tolerances.

## 3. Lifecycle states

`draft` -> `approved` -> `running` -> `analysis` -> `decided` -> `archived`. A card moves to running only when the dashboard and logging have been checked with a real QA test order or event. The decided state records the observed effect, interval, decision and follow-up owner. Archived cards stay searchable so future teams do not rerun a known failure.

## Worked Example

Card `EXP-042`: "Because 41% of monthly visitors choose monthly billing and churn at 6.8% monthly, making annual billing the visual default for new visitors will raise the annual-plan share of new paid subscriptions from 59% to 65% within 14 days without raising checkout abandonment above 32%." Unit: new visitor, first paid subscription within 14 days; arms: control monthly default vs annual default, 50/50; baseline 59%; MDE 6 pp; alpha 0.05, power 0.80; required 1,054 per arm; expected traffic 300 per arm per day gives 3.5 days, which is rounded up to the 7-day minimum business cycle (2,100 per arm) for weekday/weekend coverage. Decision: ship if annual share rises at least 4 pp with no guardrail breach; iterate if 1-4 pp; stop if negative or abandonment rises over 2 pp. Owner: growth PM; dates 2026-12-19 to 2027-01-02.

## Common Misjudgments

1. Writing a hypothesis that predicts "better experience" with no metric. If the card has no measurable primary outcome, any result becomes a success story.
2. Changing the primary metric after launch. That is a new analysis; log it as exploratory and keep the original decision rule in the record.
3. Leaving the decision rule as "review results". A review meeting without pre-committed thresholds invites the loudest voice to decide.
4. Using "all users" as the audience while running on 10% traffic. The analysis must reflect the actual exposure, and the remaining 90% should be a holdout or out of scope.
5. Forgetting exclusions for internal staff and bots. A few dozen repeat testers can move a small-page conversion rate by a full point.
6. Letting the card live in five places. Link the dashboard, analysis and ticket from one card; otherwise the decision trail fragments.
7. Running two overlapping experiments on the same page without checking interaction. Either mutually exclude the cells or state how overlap will be detected in analysis.
