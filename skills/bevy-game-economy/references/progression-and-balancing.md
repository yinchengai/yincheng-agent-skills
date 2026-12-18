# Progression Curves and Economy Balancing

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| economy-model.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Faucet/sink/stock table, currency layers, balance rules | Verified (package internal) | 2026-12-18 |
| Progression pacing ranges | game design practice | Economy design references | not re-read this session | Time-to-first-upgrade, cost growth ratios | Name-level only | 2026-12-18 |
| Simulation fixture | package spreadsheet | 银橙AI | 2026-12-18 | Worked numbers for a 10-day progression run | Illustrative fixture | 2026-12-18 |

## 1. Faucet, sink and stock table

List every source of each currency and every sink, with the expected amount per session. The difference between faucet and sink is the stock pressure. A currency that only flows in is not a currency; it becomes a score. If a currency is meant to be spent repeatedly, its main sink must scale with the player's income.

| Currency | Primary faucet | Primary sink | Target stock after 7 days | Cap |
|---|---|---|---|---|
| Coins | Match rewards, daily quests | Upgrades, shop consumables | 1 to 3 sessions of income | Soft cap via upgrade cost |
| Shards | Duplicate cards, weekly boss | Rerolls, cosmetic unlocks | 0 to 40 | Hard cap 999 |
| Tickets | Daily login, event | Entry to challenge stage | 0 to 5 | Hard cap 10 |

## 2. Cost curve and time-to-unlock

Geometric upgrade costs are simple and predictable: `cost(n) = base * r^(n-1)`, where `r` is usually 1.25 to 1.6. Lower `r` with more levels stretches progression smoothly; higher `r` creates sharper walls. Set targets for the first three upgrades: first within 3 to 5 minutes, second within 12 to 20 minutes of play, third within the first 45 to 60 minutes. Check those targets against simulated income, not intuition.

## 3. Inflation and catch-up

When upgrades cost more than daily income, players stop making visible progress. Add catch-up mechanics rather than a global income multiplier: daily first-win bonus, pity counter on drops, or a lower-cost upgrade path for players behind the curve. If a premium currency can be bought, keep the best-value pack within 20% of the mid pack's per-unit rate; otherwise the top pack anchors the whole shop and smaller purchases feel wasteful.

## Worked Example

Coins only: 120 coins per minute, 20 minutes of play per day, so 2,400 coins/day. The target is the third upgrade inside the first 45 to 60 minutes of play, which equals 5,400 to 7,200 coins. With base 1,200 and ratio 1.5, the first three costs are 1,200, 1,800 and 2,700; cumulative 5,700, reached at 47.5 minutes of play, which is day 3 of play (two full days give 4,800 coins; 7.5 minutes into day 3 supplies the rest). If the team wants it earlier, base 1,000 at ratio 1.3 gives 1,000 + 1,300 + 1,690 = 3,990, or 33.25 minutes; base 1,500 at ratio 1.3 gives 1,500 + 1,950 + 2,535 = 5,985, or 49.9 minutes. Base and ratio are joint levers: tune the base for first-session pacing, then the ratio for later walls.

## Common Misjudgments

1. Setting prices by what "feels fair" without simulating cumulative cost against daily income. A single 1.5 ratio can push the third upgrade from day one to day two or three.
2. Adding a new currency for every feature. Each additional currency fragments the economy and adds UI, balancing and exploit surface; add a currency only if it needs a separate sink or cap.
3. Fixing inflation by doubling all rewards. That leaves the wall in the same place relative to income; fix the cost curve or add a targeted catch-up mechanic.
4. Treating the stock cap as a sink. A cap prevents overflow but does not remove currency; pair it with a conversion, a cosmetic sink or a hard decay rule.
5. Balancing only around average skill players. Whales or completionists will exhaust the tree quickly; add long-horizon sinks for the top 5% without raising costs for the median.
6. Ignoring refund and fraud leakage when setting high-end pack values. Chargeback and resale exposure rises with the top pack's price-to-value ratio.
7. Shipping a curve without telemetry. Log income, spend and upgrade time per account segment so the first balance patch is based on observed medians, not on the spreadsheet alone.
