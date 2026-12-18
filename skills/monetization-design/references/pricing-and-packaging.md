# Pricing, Packaging and Value Metrics

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| monetization-patterns.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Value metrics, triggers, hosted vs self-hosted, license bounds | Verified (package internal) | 2026-12-18 |
| Pricing and packaging practice | SaaS / open-core practice | Commercial references | not re-read this session | Tier fences, annual discounts, usage pricing | Name-level only | 2026-12-18 |
| Packaging fixture | computed example | 银橙AI | 2026-12-18 | Free / Pro / Team tier design | Illustrative fixture | 2026-12-18 |

## 1. Choose the value metric first

The value metric should scale with what the customer gets, be easy to understand before purchase and be measurable by the vendor. Common options: per seat for collaboration, per project for creative tools, per 1,000 events for infrastructure, per active user for community platforms. Avoid metrics the buyer cannot forecast (complex blended units) and metrics that punish adoption (per-seat pricing on a product meant to be shared widely).

## 2. Packaging fences

Fence tiers by the dimension that maps to customer maturity, not by arbitrary feature slicing. Good fences: number of projects, retention window, SSO and audit logs, priority support, hosted vs self-managed, team roles, usage volume. Three public tiers are usually enough for self-serve: a free or trial entry, a Pro tier for individuals and small teams, and a Team or Business tier that adds governance and scale. Enterprise stays "contact sales" only if you can staff sales; otherwise publish a fourth tier with clear boundaries.

## 3. Price presentation rules

Show one default billing interval clearly and offer the annual option as a simple discount (typically 15-20% off the monthly-equivalent price). Avoid decimals that imply false precision for small products; $9, $19, $49 and $99 are easier to compare than $9.37. Use purchasing-power-adjusted prices for lower-income markets through platform tools or manual regional plans, and make downgrade/cancellation self-serve unless contracts say otherwise.

## Worked Example

A developer tool packages: Free (1 project, 7-day history, community support), Pro at $12 per month or $115 per year per seat (10 projects, 90-day history, email support), Team at $29 per seat per month or $290 per year (unlimited projects, SSO, audit log, 24-hour support). The annual price is about 20% below 12 monthly payments. Usage overage on Pro is $0.50 per additional 1,000 events beyond 100,000, billed monthly, with a hard cap option. The team prices the value metric at the project/seat layer, not at raw API calls, because buyers forecast seats more easily than they forecast call volume.

## Common Misjudgments

1. Choosing a value metric that is hard to predict. If the buyer cannot estimate next month's bill, they delay purchase or demand a bespoke contract.
2. Fencing tiers by features the buyer values equally at every scale. Good fences reflect a real change in need, such as team governance, retention or volume.
3. Discounting the annual plan more than 30% without a cash-flow reason. That resets the monthly price anchor and makes monthly look irrational.
4. Charging for basic security features that are table stakes in the category. Password reset and TLS are expected; SSO and audit logs are reasonable paid fences for teams.
5. Adding an Enterprise tier with no sales or support capacity. A "contact us" page that takes four days to answer loses more deals than it creates.
6. Using per-seat pricing for a tool that spreads internally without controls. Wide sharing drives revenue through uncontrolled free use; use per-workspace or adopt an explicitly public free tier.
7. Changing public prices without a grandfathering rule. Existing customers need a written notice period and a plan for their current subscription, or trust drops and cancellations spike.
