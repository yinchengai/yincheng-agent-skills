# Tier Structure, Anchoring and Price Points

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Tier structure rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Tier count, feature fences, anchoring, annual design | Verified (package internal) | 2026-12-18 |
| pricing-models.md, price-testing-and-willingness-to-pay.md, billing-metrics-and-packaging-rules.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Models, price testing, billing rules | Verified (package internal) | 2026-12-18 |
| Tier fixture | package example | 银橙AI | 2026-12-18 | Three-tier SaaS ladder | Illustrative fixture | 2026-12-18 |

## 1. Number of tiers and roles

For self-serve, use three public tiers: **entry/free** (low friction, proves value), **recommended middle** (best value for the core buyer, visually marked), and **top** (anchors value, serves teams needing scale or governance). Add an enterprise tier only when sales and support capacity exist. Each tier needs a named buyer and a one-sentence reason to move up; if two tiers have the same buyer, merge them. Avoid more than four public tiers; choice overload lowers conversion.

## 2. Feature fences and anchoring

Fence by dimensions that change with customer maturity: usage limits, history/retention window, collaborations or seats, governance (SSO, audit, roles), support level, security/compliance. Do not put basic usability or security in the top tier only. The recommended tier should be the one most core buyers choose, with the most commonly needed limits comfortably above their use. Anchor with the top tier shown at normal price; do not put a fake "was" price or countdown timer. Price points end in 9 or round numbers depending on brand and market; keep the ladder logical (for example $9 / $29 / $99 or $10 / $30 / $100), not arbitrary steps.

## 3. Annual plans and presentation

Annual billing usually offers 15-20% off 12 monthly payments, paid upfront, improving cash flow and reducing churn. Show monthly-equivalent price and annual total clearly; state whether unused time is refundable. Default the toggle to monthly unless the business wants to push annual (then test it as an experiment with checkout abandonment guardrail). Display per-seat price with billing unit ("per user / month, billed annually"). Localize currency only where payment and legal infrastructure support it.

## Worked Example

Three tiers: Starter $9/month (1 workspace, 5 projects, 30-day history), Pro $29/month (unlimited projects, 1-year history, integrations, email support; marked "Most popular"), Team $99/month (5 seats included, SSO, audit log, priority support, 2-year history). Annual: Pro $290/year (16.7% off $348), Team $990/year (16.7% off $1,188). At 100 self-serve buyers with 60% Pro, 25% Starter, 15% Team, monthly ARPU = 0.25 x 9 + 0.60 x 29 + 0.15 x 99 = $33.70. If annual mix reaches 40% of paid buyers, cash collected upfront rises while monthly recognized revenue is unchanged; churn assumption for annual should be separately tracked.

## Common Misjudgments

1. Offering five public tiers to cover every segment. Choice overload and fuzzy differentiation reduce conversion; use 3 public tiers and a contact-sales path for edge cases.
2. Fencing on features that are cheap to deliver and valuable to everyone. That creates resentment; fence on usage, governance, support or scale.
3. Marking every tier "Most popular". The anchor loses meaning; highlight one tier only and support the choice with proof or a recommender.
4. Making the annual discount 40-50% to boost cash. It anchors monthly as overpriced and damages renewal pricing; stay near 15-20% unless there is a clear cost-to-serve difference.
5. Hiding annual total or auto-renewal terms. Unexpected charges create refunds and chargebacks; show total, renewal date and cancellation path clearly.
6. Using fake original prices or countdowns. Illegal in many markets and corrosive to trust; use real list prices only.
7. Letting enterprise "contact us" become a black hole. Publish a response-time expectation and a clear qualification path; silent forms lose deals.
