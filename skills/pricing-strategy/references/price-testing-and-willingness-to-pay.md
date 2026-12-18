# Price Testing and Willingness to Pay

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| pricing-models.md and tier-structure.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Model selection, tiers, anchoring, annual plans | Verified (package internal) | 2026-12-18 |
| Van Westendorp and Gabor-Granger methods | pricing research practice | Market research references | not re-read this session | Price sensitivity meter, purchase-probability questions | Name-level only | 2026-12-18 |
| Survey fixture | package example | 银橙AI | 2026-12-18 | 180 qualified respondents, four price questions | Illustrative fixture | 2026-12-18 |

## 1. Pick the question the method can answer

Van Westendorp's four questions (too cheap, cheap, expensive, too expensive) map an acceptable range and the indifference points; they do not estimate demand at a price. Gabor-Granger asks purchase likelihood at several prices and produces a revenue curve under stated assumptions; it overstates absolute demand because stated intent is not purchase. Max-diff or conjoint helps rank features and price trade-offs. Use a willingness-to-pay survey to narrow a range and build hypotheses, then confirm with a real price test on live traffic or a small sales cohort.

## 2. Survey design rules

Survey people who match the buyer, not the founder's network. Ask about a concrete scenario with a named budget owner and a real alternative, show the product's value proposition before price questions, and randomize the order of price points to avoid anchoring. Exclude respondents who say they would never buy regardless of price from the demand curve, but report that share separately. A sample under 100 qualified respondents per key segment yields wide intervals; report ranges and do not over-fit a single price point. Do not run the survey on existing customers without accounting for their sunk investment.

## 3. Live price tests

On a live site, test price only where legal and fair: avoid showing different prices to identical users in a way that breaches consumer law or platform policy, and consult counsel for market-specific rules. Safer tests compare packaging, plan presentation or a new price to a new-traffic cohort, or use a sequential rollout with a holdout. Measure not only conversion but revenue per visitor, refund rate, support contacts and 60-90 day retention. A lower price can raise conversion while lowering total revenue; a higher price can raise short-term revenue while increasing churn and refunds.

## Worked Example

A B2B tool surveys 180 qualified buyers. Van Westendorp answers place "too cheap" at $8, "cheap" at $15, "expensive" at $38 and "too expensive" at $64. The acceptable range is roughly $15 to $38, with the point of marginal cheapness near $12 and marginal expensiveness near $48. Gabor-Granger purchase likelihood at $19 is 31%, at $29 is 24% and at $39 is 14% among qualified buyers. Multiplying by a conservative 25% calibration factor, expected purchase intent at $29 is about 6%, which justifies testing $29 versus $39 in a new-traffic cohort. The trial's decision metric is revenue per visitor after 30 days, with refund rate as guardrail.

## Common Misjudgments

1. Reading Van Westendorp's "optimal price point" as a profit-maximizing price. It marks where resistance balances cheapness; profit depends on marginal cost and conversion, which the four questions do not measure.
2. Asking "what would you pay?" without a scenario or alternative. Answers float toward whatever price the respondent imagines; anchor the question in a real purchase decision.
3. Treating stated purchase intent as actual demand. Apply a calibration factor and validate with live behavior; stated intent typically overstates conversion.
4. Testing prices only on new traffic and ignoring existing customers. A price change also affects renewals, upgrades and support load; include them in the decision.
5. Showing different prices to similarly situated consumers without legal review. Price discrimination rules vary by market and can create exposure; consult counsel before testing.
6. Ignoring willingness-to-pay differences across segments. A single price leaves money on the table in one segment or prices another out; tiering or regional pricing may fit better.
7. Changing price and packaging at the same time. When revenue moves, there is no way to attribute the change to price or to feature boundaries; test one dimension at a time.
