# Billing Metrics, Usage Pricing and Packaging Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| pricing-models.md and tier-structure.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Pricing models, tier counts, anchoring | Verified (package internal) | 2026-12-18 |
| SaaS billing and metering practice | finance / revenue practice | Commercial references | not re-read this session | Usage tiers, overage, annual prepay, ramps | Name-level only | 2026-12-18 |
| Billing fixture | package example | 银橙AI | 2026-12-18 | Platform fee plus usage overage | Illustrative fixture | 2026-12-18 |

## 1. Choose the billing metric

The billing metric must be predictable for the buyer and correlate with the value received. Test three questions: can a buyer estimate next month's bill from normal usage? does the metric grow when the customer gets more value? can the vendor meter it reliably without disputes? If the answer to any is no, prefer seats, active projects or flat platform tiers. Offer a usage-based component only when usage is genuinely variable and the buyer can set a cap.

## 2. Usage tiers and overage design

Include a base allowance in the subscription and charge overage per unit above it, with graduated or volume tiers when usage is substantial. Show a usage dashboard, send alerts at 50%, 80% and 100% of allowance, and allow a hard spending cap that pauses rather than surprises. Rounding and minimum increments must be disclosed in the pricing footnote. For annual prepay, invoice the full term in advance only when the buyer receives a clear discount (often 10-20%) and the contract states the refund and true-up rules.

## 3. Enterprise and annual contract rules

Annual contracts may include ramped commitments (for example, 60% of year-one value, 100% in year two) only when the customer's rollout plan supports it and finance approves the revenue schedule. Multi-year deals need a stated annual escalation (commonly 3-7% or a fixed CPI-linked rate) and a termination-for-convenience clause that states notice and refund treatment. Publish a fair-use or overage policy and apply it consistently; side letters that waive limits for one customer undermine the price list.

## Worked Example

A data pipeline product charges $99 per month including 1 million events, then $0.40 per additional 1,000 events, with a 3x volume discount above 20 million events. A customer uses 6.4 million events in a month: overage is 5.4 million events, `5,400 * $0.40 = $2,160`, total $2,259. The dashboard warned at 0.5 million and 0.8 million events; the customer set a cap at 8 million events. At that usage level (about 5 million events per month), the monthly plan costs $99 + 4,000 x $0.40 = $1,699, or $20,388 over 12 months. On annual prepay, the customer commits to 60 million events per year for $16,800 (about 18% off the 12-month run rate), with unused base events not rolling over unless the contract says so. Finance recognizes base revenue at $1,400 per month and tracks overage above the 60 million annual commitment separately when incurred.

## Common Misjudgments

1. Choosing a metric the buyer cannot forecast. A bill that varies with a complex weighted unit causes procurement to demand flat pricing or walk away.
2. Hiding overage charges in fine print. Surprise bills trigger disputes and churn; alerts, caps and a clear pricing calculator prevent most of them.
3. Offering unlimited usage on a low tier without fair-use limits. A few heavy users can make the tier unprofitable and crowd out support for everyone else.
4. Discounting multi-year deals without an escalation clause. Inflation and cost increases are locked out for the full term; include an annual escalator.
5. Giving one enterprise customer a custom metric that the billing system cannot meter. That creates manual invoicing and reconciliation work for the life of the contract.
6. Raising prices without a grandfathering plan for existing customers. A notice period and a migration path protect renewals; abrupt changes create public backlash.
7. Treating ramped commitments as cash upfront without checking revenue recognition. Finance and legal must agree on billing timing and recognition; sales should not promise terms finance cannot book.
