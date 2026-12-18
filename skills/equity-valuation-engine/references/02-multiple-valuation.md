# Comparable Multiples and Valuation Pricing

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Multiple valuation rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Peer selection, multiple range, cross-check, output | Verified (package internal) | 2026-12-18 |
| 01-input-and-forecast.md, 03-sensitivity-and-range.md, 04-dcf-and-cap-table-bridge.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Inputs, range, DCF bridge | Verified (package internal) | 2026-12-18 |
| Peer fixture | package example | 银橙AI | 2026-12-18 | Five-company peer set, EV/EBITDA median | Illustrative fixture | 2026-12-18 |

## 1. Peer set selection

Choose 4-8 comparables on business model, customer type, size, growth, geography and margin profile. Document why each peer is in and why near-matches were excluded. A peer with a different business model (for example a marketplace vs a software licence vendor) needs a discount or exclusion; "same sector" alone is not enough. Use the same date for all market prices and the same fiscal period for metrics; lagged peers distort medians.

## 2. Choosing the multiple

Match the multiple to the metric: EV/EBITDA for capital-structure-neutral operating businesses; EV/Revenue for high-growth or loss-making companies; P/E for mature financials or when the capital structure is simple; EV/EBIT when D&A differs sharply across peers. Compute median and quartiles; the median is the base anchor, the 25th-75th interquartile range is the starting value range. Growth-adjusted multiples (for example EV/EBITDA divided by growth) help compare peers with different growth. Do not use a mean alone when one outlier skews it.

## 3. Apply and cross-check

Apply the selected multiple to normalized forward metric: use next-twelve-month or forward-year EBITDA, consistently across peers and target. State whether the target deserves a premium or discount for growth, margin, size or risk, and quantify it with reason. Cross-check with a second multiple (for example P/S vs EV/EBITDA) and with the DCF range; if the results diverge by more than 20%, explain why before choosing the point.

## Worked Example

Five peers for a B2B software company: EV/EBITDA multiples 11.0x, 12.5x, 14.0x, 16.0x, 19.0x; median 14.0x, Q1 12.5x, Q3 16.0x. Target FY2027 EBITDA 30.0; implied EV range 375.0-480.0, midpoint EV 420.0. EV/Revenue check: peers median 3.2x, target revenue 140.0 gives EV 448.0, inside range. Target growth 15% is below peer median 18% and margin is 2 pp lower, so the multiple is positioned at 13.5x-15.0x rather than the upper quartile. If P/E-based cross-check after debt adjustment implies a value outside 375-480, review assumptions before publishing.

## Common Misjudgments

1. Picking peers by sector label only. A bank, a SaaS company and an ad agency are all "technology" in some taxonomies; business model differences dominate multiples.
2. Comparing EBITDA from different periods. LTM for peers and FY2027 for the target cannot be compared; align periods or label the mismatch.
3. Using the mean of a small peer set. One distressed or high-growth outlier pulls the mean; median and quartiles are more robust.
4. Applying an EV/EBITDA multiple without adjusting for leases, one-off items or definition. EBITDA definitions differ across companies; normalize before comparing.
5. Skipping the cross-check. A single multiple can look precise while contradicting cash-flow economics; test with a second multiple and DCF.
6. Adding a "control premium" by habit. Control premiums and marketability discounts must be supported by transaction evidence and deal context, not applied by default.
7. Hiding the peer table. Show each peer's multiple, period, and why included; an unexplained number cannot be defended in review.
