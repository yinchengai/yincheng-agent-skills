# Sensitivity Analysis and Valuation Range

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Sensitivity and range rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Range construction, sensitivity matrix, fragile assumptions | Verified (package internal) | 2026-12-18 |
| 01-input-and-forecast.md, 02-multiple-valuation.md, 04-dcf-and-cap-table-bridge.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Inputs, multiples, DCF bridge | Verified (package internal) | 2026-12-18 |
| Range fixture | package example | 银橙AI | 2026-12-18 | EV/EBITDA x growth sensitivity matrix | Illustrative fixture | 2026-12-18 |

## 1. Build a range, not a point

Express valuation as a range with a selected point: low case (conservative drivers), base case (most likely) and high case (better execution or market conditions). For each case state the revenue growth, margin and multiple or WACC assumptions that drive it. The range should not be an arbitrary +/-10% around the base; each endpoint needs a driver story. Then pick a point only after weighting methods (for example 60% multiples, 40% DCF) and explain why.

## 2. Sensitivity matrix

Vary the two assumptions with the largest effect on value, usually growth/revenue and margin or discount rate and terminal growth. Build a 5 x 5 grid around the base case; hold other assumptions constant and state that fact. Show values in currency units or per share and highlight the base cell. Where a small change in an assumption moves value by more than 15%, label that assumption fragile and mention it in the conclusion.

## 3. Fragile assumptions and disclosure

List the three assumptions that most affect the result with their base value, tested range and impact on equity value. Examples: revenue growth in years 2-3, terminal growth, EBITDA margin, WACC, peer multiple. In the report, disclose that sensitivity holds other assumptions constant and that correlations (for example lower growth often with lower margin) can compound the downside. Do not present the high case as a forecast; label scenario probabilities or state none are assigned.

## Worked Example

Base EV 420.0 from 14.0x FY2027 EBITDA 30.0. Sensitivity of EV to FY2027 EBITDA (rows 27, 28.5, 30, 31.5, 33) and EV/EBITDA multiple (columns 12.0x, 13.0x, 14.0x, 15.0x, 16.0x): base cell 30.0 x 14.0 = 420.0; low corner 27.0 x 12.0 = 324.0; high corner 33.0 x 16.0 = 528.0. The +/-10% EBITDA change moves EV by +/-42.0 (10%), while multiple change +/-1.0x moves EV by +/-30.0 (7.1%). Combined low case 324 is 22.9% below base; combined high 528 is 25.7% above. Fragility: 1 pp of EBITDA margin on revenue 140.0 changes EBITDA by 1.4, or EV by 19.6 at 14.0x (4.7% of base), so margin and growth deserve explicit disclosure.

## Common Misjudgments

1. Presenting a single point estimate as "the value". Valuation is a range under assumptions; a point without range hides uncertainty and invites false precision.
2. Using arbitrary +/-10% bands instead of driver-based scenarios. The high case needs a story (higher growth, margin or multiple), not a multiplier.
3. Treating sensitivity cells as independent scenarios. Lower growth and lower margin often occur together; mention correlation and compounded downside.
4. Varying all inputs at once so the driver of change is unclear. Hold other assumptions constant in a two-variable matrix and state the limitation.
5. Letting the terminal growth rate approach or exceed WACC. Near the denominator zero, values explode; cap g at long-run nominal growth and show the limit.
6. Rounding outputs to decimals that inputs cannot support. Report the range at a sensible rounding level and state the input precision.
7. Omitting the sensitivity table from the conclusion. If one assumption swings value by over 15%, it belongs next to the selected range, not only in an appendix.
