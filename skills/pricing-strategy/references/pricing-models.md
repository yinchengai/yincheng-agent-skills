# Pricing Models and Selection

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Pricing model rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Six models, selection criteria, common errors | Verified (package internal) | 2026-12-18 |
| tier-structure.md, price-testing-and-willingness-to-pay.md, billing-metrics-and-packaging-rules.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Tiers, price testing, billing metrics | Verified (package internal) | 2026-12-18 |
| Pricing fixture | package example | 银橙AI | 2026-12-18 | Model comparison for a B2B tool | Illustrative fixture | 2026-12-18 |

## 1. Six models

| Model | Fits when | Revenue driver | Main risk |
|---|---|---|---|
| Cost-plus | Commodity, regulated or simple cost recovery | Cost x markup | Ignores willingness to pay; underprices value |
| Value-based | Clear quantifiable outcome (cost saved, revenue gained) | Share of value created | Buyers dispute measurement; needs proof |
| Competitor-based | Transparent, comparable category | Market price band | Race to the bottom; no differentiation |
| Freemium | Large top-of-funnel, low marginal cost, natural upgrade trigger | Conversion to paid tier | Free riders, support cost, weak trigger |
| Flat-rate / subscription | Ongoing recurring value, simple packaging | Monthly or annual fee | Usage mismatch: heavy users underpay, light users churn |
| Usage-based / hybrid | Variable consumption with predictable unit | Platform fee plus metered usage | Bill anxiety; needs caps and alerts |

## 2. Selection criteria

Score models on four questions: is the value measurable and understood by the buyer? Can the vendor meter and enforce the metric? Does the price scale with value as the customer grows? Does the model fit the sales motion (self-serve vs sales-led)? For most B2B tools, a platform fee plus usage or seats is a workable hybrid; for consumer apps, freemium or flat subscription fit better. Avoid mixing more than two dimensions in one public price (for example seats x projects x API calls) unless enterprise contracts require it.

## 3. Common errors

Matching a competitor's price without comparing segment, value and cost to serve; launching usage pricing without billing alerts; choosing cost-plus for a product with high differentiation; using freemium when the free use case can fully replace the paid one. Always model ARPU and margin at 10th, 50th and 90th percentile usage, not just average.

## Worked Example

A B2B document portal evaluates four models: cost-plus at $4/user would underprice large firms; competitor flat $19/workspace matches market but undercharges heavy usage; usage-based at $0.02/document scares light users; selected model: platform fee $29/month plus $0.15 per active client beyond 50, with a usage calculator. At 50 clients monthly revenue is $29; at 200 clients it is $29 + 150 x $0.15 = $51.50; at 1,000 clients $171.50. Modelling 10th/50th/90th percentile clients (20, 90, 300): revenue $29, $35, $66.50; average cost to serve per active client $0.04, margin stays above 80% at the 90th percentile.

## Common Misjudgments

1. Copying competitor prices without comparing segments. A competitor may target smaller teams or include different features; price alone is not comparable.
2. Choosing cost-plus for a highly differentiated product. It leaves most willingness-to-pay on the table; value or market-based models capture more.
3. Launching usage pricing with no cap or alerts. Surprise bills cause churn and disputes; provide estimate, alerts at 50/80/100% and a hard cap option.
4. Mixing three or more billing dimensions in one public tier. Buyers cannot forecast cost; simplify to one primary metric with one scaling dimension.
5. Using freemium with a free tier that solves the whole job. Nobody upgrades; the boundary must leave a real growth or governance constraint.
6. Testing only average usage. Heavy and light segments cross-subsidize or churn; model percentile cases.
7. Changing the pricing model without migrating existing customers. A clear grandfathering and notice plan is part of the model design, not an afterthought.
