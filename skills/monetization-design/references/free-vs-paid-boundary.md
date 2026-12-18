# Free vs Paid Boundary and License Design

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| monetization-patterns.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Hosted layering, abuse controls, license boundaries | Verified (package internal) | 2026-12-18 |
| Open-source license taxonomy | license texts | OSI / FSF / SPDX | not re-read this session | MIT, Apache-2.0, AGPL, BUSL, SSPL, dual licensing | Name-level only | 2026-12-18 |
| Boundary fixture | package example | 银橙AI | 2026-12-18 | CLI open, hosted cloud paid | Illustrative fixture | 2026-12-18 |

## 1. Place the boundary by customer, not by crippling the free product

A healthy open-core boundary separates the free individual or evaluation use from the paid operational use. Keep the core tool genuinely useful under an OSI-approved license; charge for things the buyer needs at organizational scale or without operational burden: hosted service, SSO, audit, compliance, high availability, support SLAs, private registries or managed updates. A "community edition" that watermarks output, throttles core actions or withholds basic documentation damages adoption and invites forks.

| Layer | Typical license or terms | What is free | What is paid |
|---|---|---|---|
| Core library / CLI | MIT, Apache-2.0 or dual | Local use, modification, redistribution | Commercial support, hosted runner, team admin |
| Server / cloud | Proprietary service or separate terms | Self-host for small teams if code is open | Managed hosting, scaling, backups, SLAs |
| Enterprise add-ons | Proprietary or commercial license | — | SSO, audit log, policy controls, indemnity |

## 2. Choosing the license

Permissive (MIT, Apache-2.0) maximizes adoption and integration; Apache-2.0 adds an express patent grant. Copyleft (AGPL) pushes cloud providers to share modifications but can deter some companies. Source-available licenses (BUSL, SSPL) restrict competing managed services but are not OSI-approved and can complicate procurement. Dual licensing works only when the project is a true single-owner or has contributor agreements that permit relicensing. Pick one primary license with legal review; mixing license text across README, package metadata and files creates ambiguity that blocks enterprise buyers.

## 3. Anti-abuse and upgrade triggers

Define the upgrade trigger before launch: exceeding a free usage cap, needing a second admin, requiring audit logs, or wanting a private deployment. State the free tier limits in measurable terms on the pricing page. Add soft limits first (warnings at 80% of quota, grace period) and hard limits only after a clear email notice. For hosted free tiers, use rate limits, verified email or payment method checks, and a written fair-use policy; do not silently delete data when a free quota is exceeded.

## Worked Example

A command-line converter is open under Apache-2.0. The local CLI is fully functional and unlimited. The hosted web app is paid: 100 conversions per month free, Pro at $9 per month for 2,000 conversions, Team at $39 per month for 20,000 conversions plus SSO and audit log. The paid server code is proprietary, but the client protocol is documented so the community can build alternative UIs. Upgrade trigger is measurable: the 80% warning appears at 80 conversions, and the 100th conversion returns an upgrade message while leaving existing outputs downloadable. The boundary preserves local adoption and charges for convenience, collaboration and scale.

## Common Misjudgments

1. Crippling the open-source core to force upgrades. That reduces trial adoption, encourages forks and damages the project's credibility with contributors.
2. Using a permissive license and then complaining when a cloud vendor offers the service. Permissive licenses allow that; if protecting hosted revenue matters, pick a copyleft or source-available model with counsel.
3. Mixing license terms across the README, package manifest and source headers. A buyer's counsel reads all three; inconsistency stalls procurement.
4. Calling source-available software "open source". It is not OSI-approved and should be labeled accurately on the pricing and comparison pages.
5. Setting free-tier abuse controls without a written policy. Sudden bans or silent throttling create public disputes; state limits and notice periods in advance.
6. Charging for security fixes or documentation updates on the free tier. That creates a two-tier safety problem and a reputation risk; security patches belong in the free core.
7. Treating dual licensing as a revenue line without contributor agreements. Without the right to relicense external contributions, the model breaks as soon as the first community pull request merges.
