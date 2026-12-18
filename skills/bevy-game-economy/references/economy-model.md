# Economy Model: Faucets, Sinks and Stock

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Economy model rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Three tables, currency layers, tuning rules | Verified (package internal) | 2026-12-18 |
| progression-and-balancing.md and launch-funnel-and-pricing.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Cost curves, progression pacing, launch funnel | Verified (package internal) | 2026-12-18 |
| Economy fixture | package example | 银橙AI | 2026-12-18 | Three-currency model with daily income and sinks | Illustrative fixture | 2026-12-18 |

## 1. Three mandatory tables

No balance discussion starts without these tables:

| Table | Rows | Required columns |
|---|---|---|
| Faucet (sources) | Every way each currency enters the game | Currency, source, amount per action, expected frequency per session, daily cap |
| Sink (drains) | Every way each currency leaves | Currency, sink, cost, whether repeatable, cap |
| Stock (balances) | Snapshot at day 1, 7, 30 and endgame | Currency, median balance, top-decile balance, target band |

If a currency has no sink, it is a score, not a currency. If a sink has no source, the content is unreachable except by purchase; state that explicitly as a monetization choice rather than hiding it.

## 2. Currency layers

Use at most three layers: **soft** (earned and spent freely in the core loop), **hard** (scarce, earned at low rate or purchased, spent on convenience or cosmetics) and **event/ticket** (time-bound entry or token). Soft currency absorbs repetitive play; hard currency should not be required to progress through the main story unless the game is explicitly free-to-play with that design. Never let one currency be exchanged freely into another at a rate that makes the soft sink irrelevant; if exchange exists, make it one-way or include a fee.

## 3. Balance principles and tuning

Target a soft-currency stock of 1-3 sessions of income for an active player; below that, players feel broke, above 5 sessions the sink stops mattering. Check the marginal cost of the next upgrade against daily income: when it exceeds 3 days of income, add a catch-up mechanic or reduce the cost growth. Tune with one lever at a time: faucet amount, sink cost, drop rate, or cap. Log income, spend, balance and time-to-upgrade by player segment; a spreadsheet average can hide that new players are rich while returning players are stuck.

## Worked Example

Three currencies: coins (soft), shards (hard), tickets (event). Coins: 120 per match x 6 matches = 720/day, daily quest +300, total 1,020/day; sinks are upgrades 600/900/1,350 and consumables 150. Day-7 median stock target 1,500-3,000; simulated median is 2,100. Shards: 0-2 per boss chest, average 0.8/day; sink is reroll 40 shards; median stock day 7 is 6, target 0-40. Tickets: 1 per day, cap 5, sink 1 per challenge run. A defect appears in the model: coins per day are 1,020, but a match also drops 1.5 consumables valued at 225 coins; including them raises effective income by 22% and pushes median day-7 stock to 3,400, above the band, so the consumable drop is lowered or a cosmetic coin sink is added.

## Common Misjudgments

1. Building a spreadsheet with only income and costs but no stock column. Income and sink totals can balance daily while stock accumulates because timing differs.
2. Adding a second hard currency without a distinct sink. Two currencies with the same use fragment the UI and confuse players; merge them.
3. Making soft currency purchasable with real money directly. That collapses the progression layer; sell hard currency or a time-skip only with a clear design reason.
4. Tuning both faucet and sink in the same patch. You cannot tell which change moved the stock; adjust one lever and observe.
5. Balancing around the average player only. Median and top-decile stock diverge sharply when drop variance is high; check both.
6. Ignoring the value of item drops in income. A "free" consumable has an opportunity cost; include its shop value when measuring effective income.
7. Treating a currency cap as a sink. A cap prevents overflow only; without a use or decay, players still sit at the cap and stop valuing the faucet.
