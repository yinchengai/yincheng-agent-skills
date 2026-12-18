# DCF Cross-Check and Cap-Table Bridge

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| 01-input-and-forecast.md, 02-multiple-valuation.md, 03-sensitivity-and-range.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Input normalization, multiples, range and sensitivity | Verified (package internal) | 2026-12-18 |
| FCFF and WACC definitions | valuation practice | Corporate finance references | not re-read this session | Unlevered cash flow, discounting, terminal value, EV-to-equity bridge | Name-level only | 2026-12-18 |
| Illustrated model fixture | computed example | 银橙AI | 2026-12-18 | Five-year explicit forecast and diluted share count | Illustrative fixture | 2026-12-18 |

## 1. When to use a DCF cross-check

Use a DCF as a sanity check when multiples imply a value that only a heroic growth or margin assumption can justify, when the company has negative or depressed earnings, or when the market has just repriced peers. The DCF does not replace the multiple-based range; it tests whether the cash flows required to support the range are plausible.

`FCFF = EBIT * (1 - tax rate) + D&A - capital expenditure - change in net working capital`. Discount FCFF at WACC. Terminal value is either `FCFF_final * (1 + g) / (WACC - g)` or an exit multiple applied to final-year EBITDA; show both when they diverge by more than 20%. The terminal growth rate must not exceed long-run nominal GDP growth of the company's principal market.

## 2. Enterprise-to-equity bridge

Equity value = enterprise value - interest-bearing debt - preferred equity - minority interest + cash and cash equivalents + non-operating investments, after checking each item's latest balance and definition. Then divide by fully diluted shares. For options, use the treasury stock method: `net new shares = options - (options * strike price / current value per share)`, only when the strike is below the value per share. For convertible notes, test whether conversion is in the money and whether it is already reflected in the share count; never add both the note and the converted shares.

## 3. Reconciliation checks before publishing

- Implied EV / EBITDA and implied P/E from the DCF should sit inside or close to the peer range; if not, explain the gap.
- WACC components should be traceable: risk-free rate date, equity risk premium source, beta peer set, cost of debt and tax rate.
- Share count must be reconciled to the cap table as of the valuation date: basic shares, options, RSUs, convertible instruments and any post-period issuance.
- Currency and units must match across FCFF, WACC and share price; a USD cash flow discounted at a CNY rate is a silent error.

## Worked Example

FY2026E EBIT 60.0, tax 25%, NOPAT 45.0; D&A 8.0; CapEx 10.0; increase in net working capital 5.0; FCFF 38.0. Explicit FCFF for years 1 to 5: 38.0, 41.0, 44.0, 46.0, 48.0; WACC 10%; terminal growth 2%. PV of explicit FCFF is 162.7; terminal value at end of year 5 = 48.0 * 1.02 / (0.10 - 0.02) = 612.0; PV of terminal value = 612.0 / 1.61051 = 380.0; enterprise value 542.7. Debt 80.0, cash 50.0, minority interest 10.0 gives equity value 502.7. Basic shares 18.0 million; 2.0 million options with a 10.0 strike and value per share near 26.2 add 2.0 - (20.0 / 26.2) = 1.24 million net shares, so diluted shares are 19.24 million and value per share is 26.1. All figures are an illustrative fixture, not a valuation opinion.

## Common Misjudgments

1. Discounting FCFF at cost of equity. Free cash flow to the firm is matched with WACC; equity cash flow is matched with cost of equity. Mixing them understates or overstates value systematically.
2. Using a terminal growth rate above the long-run growth of the economy or above the WACC. The Gordon formula explodes or produces a value that assumes the company outgrows its market forever.
3. Adding option proceeds to equity value and also adding option shares to the denominator. Treasury stock method nets both effects in the share count; double-counting inflates value.
4. Treating cash as free while ignoring restricted cash, customer deposits or minimum operating cash. Only excess cash belongs in the bridge; explain the minimum cash retained.
5. Reading the DCF output to two decimal places. Inputs are assumptions; report a range and show which two assumptions drive most of the spread.
6. Forgetting leases, pensions or contingent liabilities that change the debt-like items. Check the latest notes and normalize the bridge items consistently with the multiples analysis.
7. Sign-switching the working-capital change. An increase in NWC reduces FCFF; a decrease adds to it. Confirm the direction with the forecast balance sheet.
