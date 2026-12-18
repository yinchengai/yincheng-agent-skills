# Growth Plan Template and Action Table

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Plan template rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Plan skeleton, action fields, scoring, simplified example | Verified (package internal) | 2026-12-18 |
| aarrr-framework.md, metric-definitions-and-data-quality.md, prioritization-and-cadence.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Constraint rules, data quality, prioritization | Verified (package internal) | 2026-12-18 |
| Plan fixture | package example | 银橙AI | 2026-12-18 | Four-week plan for a B2B service | Illustrative fixture | 2026-12-18 |

## 1. Plan skeleton

1. **Situation**: product, stage, period, current funnel table with source and date.
2. **Constraint diagnosis**: one primary constraint, one secondary, evidence and what would falsify it.
3. **Goal**: one primary outcome metric and target for the period; guardrails.
4. **Actions**: prioritized table with owner, deadline, leading indicator, stop condition.
5. **Cadence and budget**: weekly review date, capacity split, budget lines.
6. **Assumptions and open data**: explicit assumptions with falsifiers; missing data with closure owner.

Keep the main plan to 2-4 pages. A plan that cannot be read in ten minutes will not be used weekly.

## 2. Action table fields

| Field | Rule |
|---|---|
| Action | Verb-led, one deliverable, under two weeks for the first checkpoint |
| Target stage | Acquisition / Activation / Retention / Referral / Revenue |
| Impact | 1-5 with written anchor; expected effect on the constrained stage |
| Confidence | 1-5; 5 = own test or direct data, 1 = analogy only |
| Effort (inverse) | 1-5; 5 = under one week, 1 = multi-sprint |
| Score | impact x confidence / (6 - effort), calculated and shown |
| Owner | One named person, not a team |
| Deadline | Date and checkpoint date |
| Leading indicator | Leading signal available within 7 days, with current and target value |
| Stop condition | Numeric threshold or event that ends the action early |

## 3. Review and revision

At each weekly review mark actions `on track`, `blocked`, `stop` or `done`; blocked items get an unblock owner and date. At the monthly review, revisit the constraint if the primary metric moved by the target or if new data closed a gap. Do not rewrite the plan every week; log changes with date and reason.

## Worked Example

Product: B2B document portal, 24,000 monthly visitors, 6.0% signup, 50% activation, 10% activation-to-paid. Goal for 4 weeks: activation-to-paid from 10% to 12% (72 to 86 payers at current activated volume). Primary actions: (1) add pricing FAQ and ROI calculator to pricing page, owner A, due week 2, leading indicator pricing-page CTA click rate from 9% to 11%, score 5.3; (2) trigger an in-app upgrade prompt when a team uploads its 50th document, owner B, due week 3, leading indicator prompt click rate, score 3.75; (3) fix referral event, owner C, due week 1, no growth score, data gap action. Capacity split: 70% action 1, 20% action 2, 10% instrumentation. Weekly review Tuesday; stop action 1 if CTA click rate falls below 9% after 7 days.

## Common Misjudgments

1. Writing a goal with no baseline or period. "Improve activation" cannot be evaluated; a target such as 10% to 12% in four weeks gives a pass/fail line.
2. Listing actions with no owner or deadline. Shared ownership usually means nobody updates the task; one name per row.
3. Having only lagging revenue metrics. If the first signal arrives in six weeks, the team wastes a month; pair it with a weekly leading indicator.
4. Setting stop conditions as "if it is not working". A numeric threshold lets the weekly review decide quickly without debate.
5. Overloading the plan with ten simultaneous actions. Limit active actions to what the team can ship and measure within the period.
6. Hiding assumptions in an appendix. Data gaps and assumptions belong on page one where they can change the diagnosis.
7. Never updating the plan after the review. A plan without status history is a document, not an operating tool.
