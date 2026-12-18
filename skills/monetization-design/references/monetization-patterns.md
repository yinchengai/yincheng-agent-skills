# Monetization Patterns and Open-Core Boundaries

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Monetization rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Value metrics, triggers, hosting layers, abuse and license checks | Verified (package internal) | 2026-12-18 |
| pricing-and-packaging.md, free-vs-paid-boundary.md, conversion-and-revenue-metrics.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Packaging, boundary, conversion metrics | Verified (package internal) | 2026-12-18 |
| Monetization model fixture | package example | 银橙AI | 2026-12-18 | CLI tool with free core and paid cloud | Illustrative fixture | 2026-12-18 |

## 1. Find the value metric first

Ask what grows when the customer gets more value: seats, projects, active users, events processed, documents stored, API calls or outcomes. The value metric should be predictable from the buyer's normal usage, measurable by the vendor and correlated with willingness to pay. Reject metrics that are hard to forecast or that punish adoption. Write one sentence: "We charge by X because when a customer uses more X, they receive Y more value."

## 2. Free-to-paid triggers

A trigger is the moment a free user feels the limit of the free tier and has a clear reason to pay. Common triggers: a project/collaborator limit reached, a retention window expiring, a team governance need (SSO, roles, audit), a need for reliability or support, or a manual step the paid tier automates. State triggers in measurable terms on the pricing page. Good triggers arrive when the user has already received value; bad triggers block the first experience or surprise the user mid-task.

## 3. Hosted vs self-hosted and license boundary

Decide what is open and what is paid by customer scale and operational burden. A useful baseline: core library/CLI under a permissive license; hosted cloud, team admin, compliance, SSO, backups and SLAs paid. Copyleft or source-available licenses can protect hosted revenue but are not OSI-approved open source and can slow enterprise procurement; choose with counsel. Do not cripple the open core to force upgrades. Keep license files, package metadata and README consistent.

## 4. Anti-abuse and validation

List abuse paths: multiple free accounts, quota resetting by changing identifiers, scraped API keys, resale of free tier outputs, refund abuse. Controls are soft first: usage alerts, rate limits, verified email, payment-method checks for hosted free tiers and a written fair-use policy. For validation, test three things with real users: whether they understand the value metric, whether the free tier is useful enough to adopt, and whether the trigger produces an upgrade conversation or click. A pricing page nobody can explain to a colleague is not validated.

## Worked Example

A CLI document converter: core CLI is open under Apache-2.0; local use unlimited. Hosted web converter is paid: free 100 conversions/month, Pro $9/month for 2,000, Team $39/month for 20,000 plus SSO and audit log. Value metric is converted documents per month; triggers are the 80% usage warning and the 100-document limit; the free tier stays useful for occasional users. Anti-abuse: rate limit 20 conversions/hour for unverified accounts, email verification for API keys, no resale of hosted output. Validation plan: interview 8 free users after 2 weeks; target 5 of 8 can state the value metric and at least 2 used the upgrade link. In a 30-day test, 410 free accounts produced 27 upgrade clicks and 6 paid conversions, which is a small sample but shows the trigger path is reachable.

## Common Misjudgments

1. Choosing a value metric that buyers cannot forecast. A complex blended unit makes budgeting impossible and pushes buyers to ask for custom contracts.
2. Setting the free tier so low that users never experience value. They churn before reaching the trigger; the free tier should be enough for a real use case.
3. Hiding the trigger until the user hits a hard wall. Announce limits at 50-80% and offer a clear upgrade path before blocking.
4. Crippling the open-source core to force paid upgrades. That damages adoption and trust; compete on hosted convenience, governance and scale instead.
5. Mixing license terms across README, package metadata and source headers. Enterprise buyers run license scans; inconsistency stalls procurement.
6. Copying a closed-source SaaS boundary onto an open-core project. Open-core needs a defensible paid layer that does not depend on removing basic functionality.
7. Launching a free tier with no abuse controls. A handful of automated accounts can exhaust support and infrastructure budget before revenue appears.
