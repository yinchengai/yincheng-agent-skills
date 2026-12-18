# Inputs, Normalization and Forecast

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Input and forecast rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Three inputs, growth assumptions, forecast structure, consistency | Verified (package internal) | 2026-12-18 |
| 02-multiple-valuation.md, 03-sensitivity-and-range.md, 04-dcf-and-cap-table-bridge.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Multiples, range, DCF cross-check | Verified (package internal) | 2026-12-18 |
| Forecast fixture | package example | 银橙AI | 2026-12-18 | Three-year revenue and margin forecast | Illustrative fixture | 2026-12-18 |

## 1. Three input blocks

Collect three blocks before forecasting: **financials** (three historical years of revenue, gross profit, operating profit/EBIT, D&A, capex, working capital, debt and cash); **operating drivers** (volume, price, customer count, retention, capacity, headcount); **market context** (peer set, growth rates, risk-free rate date, currency and share count). Normalize each input: calendarize fiscal year, use one currency, state whether figures are reported or adjusted, and isolate non-recurring items. A forecast built on unnormalized inputs just propagates noise.

## 2. Growth assumptions

Revenue growth should decompose into volume x price or customers x ARPU, not a single top-line percentage. For each driver give base, range and evidence (historical trend, backlog, signed contracts, capacity). Margins move with operating leverage: model gross margin and operating expense ratio separately; do not assume margin expansion faster than revenue without a reason. Cap the explicit forecast at three years unless the business has visible long-term contracts; beyond that, use a range or scenario.

## 3. Forecast table and consistency

The output table shows historical years, forecast years, growth rates, gross margin, EBIT margin and key drivers. Every forecast cell has a basis note: trend, contract, capacity or assumption. Check consistency: revenue growth vs receivables growth, capex vs capacity plan, D&A vs asset base, working capital vs revenue, tax rate vs jurisdiction. If receivables grow faster than revenue for two forecast years, explain the collection change.

## Worked Example

Revenue 120.0 in FY2026, base case: customers 600 -> 720 (+20%) and ARPU 0.200 -> 0.208 (+4%), giving FY2027 revenue 149.8 (+24.8%), not a flat 20% growth line. Gross margin 62%; opex ratio 42% falling to 40% because fixed costs leverage, EBIT 20% to 22.4%. Capex 4% of revenue, D&A 8.0, working capital 10% of incremental revenue. The table shows each driver and basis; a check flags that customer growth of 20% assumes sales headcount +2 while capacity supports only +15%, so the base case is trimmed to 15% customers and revenue 138.6 (+15.5%) until hiring is confirmed.

## Common Misjudgments

1. Forecasting revenue growth as one percentage with no operating driver. The number looks precise but has no link to customers, volume, price or capacity.
2. Mixing reported and adjusted figures across years. Margin trends become meaningless when one year excludes restructuring and another does not.
3. Using a different currency in forecast and valuation. Discounting or multiples applied across currencies creates silent errors; convert and label.
4. Assuming margin expansion every year without operating leverage or mix evidence. It mechanically raises terminal value; show the cost driver.
5. Ignoring working capital and capex. Growth consumes cash; a forecast without them overstates free cash flow and valuation.
6. Using more forecast years than the business visibility supports. Long explicit forecasts become fiction; use scenarios or a longer ramp-down.
7. Treating the base case as a single point. Provide low/base/high drivers and link to the sensitivity table; the point estimate alone hides risk.
