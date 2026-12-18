# Valuation Bridge and Assumption Disclosure

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| 01-report-structure.md and 02-chart-and-layout.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Chapter structure, chart and layout rules | Verified (package internal) | 2026-12-18 |
| Valuation bridge conventions | valuation practice | Corporate finance references | not re-read this session | Enterprise-to-equity bridge, assumption tables, date sensitivity | Name-level only | 2026-12-18 |
| Bridge arithmetic fixture | computed example | 银橙AI | 2026-12-18 | EV 542.7 to equity 502.7 and per-share value | Illustrative fixture | 2026-12-18 |

## 1. The bridge exhibit

Every valuation report contains one bridge table that walks from enterprise value to equity value per share. Its rows, in order: enterprise value; less interest-bearing debt; less preferred stock; less minority interest; plus cash and equivalents; plus non-operating investments; equals equity value; divided by diluted shares; equals value per share. Each row states the source (balance sheet date, note number or management data) and the valuation date. If a row is zero, keep it and show zero; removing rows makes readers wonder what was excluded.

## 2. Assumption table rules

Separate assumptions into three classes: **company facts** (reported figures, signed contracts), **analyst forecasts** (growth, margin, capex) and **market inputs** (risk-free rate, peer multiples, WACC). For each forecast assumption give the value, the basis, the sensitivity and the falsifier: what evidence would change it. Do not write "conservative" or "reasonable" without a benchmark. Replace "management expects growth" with the specific forecast, the period and the source.

## 3. Writing the valuation conclusion

The conclusion states the value range, the selected point within it, the method weighting and the as-of date. If the report uses a range of 480 to 560 with a selected value of 520, explain why 520 and what would move the value to either endpoint. Add a clean "what would change our view" list of three to five observable events, each tied to a line in the model.

## Worked Example

Bridge table for the illustrative fixture used in the engine reference: enterprise value 542.7; less debt 80.0; less preferred 0.0; less minority interest 10.0; plus cash 50.0; plus non-operating investments 0.0; equity value 502.7; diluted shares 19.24 million; value per share 26.1. The assumptions section labels EBIT margin 18%, five-year revenue CAGR 12% and WACC 10% as analyst forecasts, and labels the risk-free rate and peer set as market inputs with observation dates. The falsifier for the 12% CAGR is "two consecutive quarters of order backlog below the plan level".

## Common Misjudgments

1. Presenting only the final per-share number. Readers cannot audit what was added or subtracted between enterprise and equity value, and disputes become opinion against opinion.
2. Calling an assumption "conservative" without a benchmark. Conservative relative to what, and with what consequence if wrong? State the number and the range tested.
3. Mixing valuation dates across inputs. A share price from Friday and a cash balance from the prior quarter need explicit dates; otherwise the bridge silently assumes both are current.
4. Using basic shares when options are in the money. That overstates per-share value; show basic and diluted counts and the method used.
5. Hiding the sensitivity table in an appendix. If one assumption swings value by 25%, it belongs in the main conclusion next to the range.
6. Treating a DCF and multiples as two independent proofs when both use the same optimistic revenue forecast. State shared assumptions; they are not independent votes.
7. Writing "no material subsequent events" without a cutoff date. Specify the last date checked and what categories were reviewed.
