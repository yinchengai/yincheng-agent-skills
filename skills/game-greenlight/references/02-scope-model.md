# Reference 02 · Scope Model and Capacity Check

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's scope rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Deliverable categories, unit hours, calendar formula, verdict bands, cutting order, capacity realism | Verified (package internal) | 2026-12-18 |
| scripts/greenlight.py regression suite | 14 assertions | 银橙AI | 2026-12-18 | Formula results for default spec: 316 h → 450.8 h → 7.3 months | Verified (selftest 14 pass) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 16 cases | 银橙AI | 2026-12-18 | Scope field must contain numbers | Verified (selftest 16 pass) | 2026-12-18 |

The unit hours below are midpoints for a solo developer familiar with the toolchain; use them for rough estimates only, and multiply by 1.5 to 2 for a first attempt at a content type.

## 1 What to look at

Scope is not measured with adjectives. This reference turns an idea into countable deliverables and converts them into calendar months with real capacity, giving a three-band verdict.

## 2 Deliverable count table

Fill a number for each of the seven categories; write unknown when you cannot, and treat that as the scope floor being undefined.

| Category | Unit | Notes |
|---|---|---|
| Levels and flow | count | Includes tutorial and ending; excludes the same level replayed |
| Systems | count | Systems with their own rules and state: economy, equipment, quests, saves |
| Content units | count | Enemy types, items, cards, word entries — enumerable content |
| Art assets | count | Characters, scenes, UI, icons, effect textures counted separately |
| Animation | count | Frame animation and skeletal animation counted separately |
| Audio | count | Music and sound effects counted separately |
| Text volume | thousand characters | Story, quests, instructions and hints combined |

## 3 Unit-hour reference table

| Category | Unit hours | Note |
|---|---|---|
| Level with existing systems | 2 to 6 | Upper bound when it introduces mechanics |
| Level with new mechanics | 8 to 20 | Needs a mechanics prototype first |
| System with clear rules | 8 to 16 | Excludes UI |
| System needing balance tuning | 16 to 40 | Includes number tuning |
| Content unit, reskin level | 0.5 to 2 | Reuses existing logic |
| Content unit, new behaviour | 3 to 8 | Needs behaviour design and tuning |
| Art asset, established style | 0.5 to 3 | Generation plus clean-up |
| Art asset, style to explore | 3 to 10 | Includes iterations |
| Animation, frame | 1 to 3 | Slicing and alignment included |
| Animation, skeletal | 4 to 10 | Rigging and weights included |
| Audio, generate and trim | 0.2 to 1 | Listening and cutting included |
| Text per thousand characters | 2 to 6 | Upper bound when it must align with gameplay |
| Integration and debugging | 20% to 35% of content | Mandatory, never omitted |

The calculator uses midpoints: 4, 12, 3, 1.5, 2, 0.5 and 4 hours respectively, plus a fixed 30% integration factor.

## 4 Total hours and calendar months

| Step | Formula |
|---|---|
| 1 Content hours | Σ (quantity × unit hours) |
| 2 Integration and debugging | content hours × (1 + ratio), ratio 0.25 to 0.35 |
| 3 Platform and release | one-off 40 to 120 hours (minigame lower bound, native or multi-platform upper bound) |
| 4 Total hours | step 2 + step 3 |
| 5 Effective daily capacity | hours per day × 0.7 (discount for switching and recovery) |
| 6 Calendar months | total hours ÷ effective daily capacity ÷ 22 (22 working days per month) |

## 5 Three-band verdict

| Verdict | Condition | Conclusion |
|---|---|---|
| go | Calendar months ≤ available months × 0.75 | Go, proceed as planned |
| trim-then-go | Calendar months between × 0.75 and × 1.5 | Trim, then go in the cutting order |
| no-go | Calendar months > available months × 1.5 | No-go, pick a smaller form or build skills first |

The 0.75 and 1.5 factors are buffers: below 75% leaves room for rework; above 150% is a scope problem, not a scheduling problem.

## 6 Cutting order

When the scope is too big, cut in this order — never cut the core loop.

| Order | Cut | Why |
|---|---|---|
| 1 | Story and text | Least contribution to the core loop |
| 2 | Number of content units | Halving enemy types from 12 to 6 costs less perceived than gained schedule |
| 3 | Number of levels | Keep levels that demonstrate mechanics; remove repeats |
| 4 | Number of systems | Drop non-core systems; check dependencies |
| 5 | Art polish | From polished to usable; style consistency beats a single refined asset |
| 6 | Number of platforms | One platform first, port later |
| Never | Core loop, time to first playable, basic stability | Cutting them makes it a different product |

## 7 Time to first playable

| Goal | Suggested duration | Note |
|---|---|---|
| Smallest playable loop | 2 to 4 weeks | A solo developer reaches "playable for 30 seconds"; beyond 4 weeks usually means scope slipped |
| Complete first level | 4 to 8 weeks | Includes art and audio for one full level |
| Releasable minimum | 60% to 70% of total hours | The rest goes to testing, compatibility and review |

If the 30-second loop cannot be built, the first level is designed too heavy: cut the first level rather than speed up.

## 8 Capacity realism checks

| Check | Overestimate signal | Correction |
|---|---|---|
| Hours per day | Reported above 6 while holding a day job | Recompute from real fragments, cap at 3 |
| Months available | Reported 12 or more | Plan in 6-month segments; the excess is not counted |
| First time doing this content type | Never built the system or style | Multiply unit hours by 1.5 to 2 |
| Motivation decay | No external deadline | Set stage 1 to 4 weeks and see whether work continues |

## Worked Example

Word puzzle minigame, 2026-12-18. Inputs: 4 h/day, 8 months available, publish form minigame (40 h one-off).

| Category | Count | Unit hours | Hours |
|---|---|---|---|
| levels | 18 | 4 | 72.0 |
| systems | 5 | 12 | 60.0 |
| content units | 12 | 3 | 36.0 |
| art assets | 60 | 1.5 | 90.0 |
| animations | 8 | 2 | 16.0 |
| audio clips | 20 | 0.5 | 10.0 |
| text (1k chars) | 8 | 4 | 32.0 |
| **Content subtotal** | | | **316.0** |

Integration +30%: 316 × 1.3 = 410.8 h; plus 40 h = 450.8 h total. Effective daily capacity 4 × 0.7 = 2.8 h/day. Calendar: 450.8 ÷ (2.8 × 22) = 7.3 months. Fit line 8 × 0.75 = 6.0; hard line 8 × 1.5 = 12.0 → 7.3 falls between → **trim-then-go**. Needed compression: 7.3 − 6.0 = 1.3 months ≈ 81 hours, applied in the cutting order: text, content units, levels, systems, art. All numbers reproduced by `python scripts/greenlight.py scope --hours 4 --months 8 --publish minigame`.

## Common Misjudgments

1. Describing scope with adjectives ("a small game"): nobody can verify it and work expands to fill it. Count the seven categories and run the formula.
2. Taking the first-attempt unit hours at face value: a new art style or system runs 1.5 to 2 times longer. Mark the first attempt and multiply.
3. Counting the ideal 8 hours a day: only fragments survive work, interviews and life. Use real hours and apply the ×0.7 discount for switching cost.
4. Forgetting integration and debugging: content hours alone understate the schedule by 25% to 40%. Always add the 25% to 35% integration factor plus the platform one-off.
5. Planning 12 or more months continuously: motivation decays and plans are invalidated. Plan in 6-month segments and put the excess beyond 6 months outside the plan.
6. Cutting the core loop first because it is the biggest block: the result is no longer the same product. Follow the cutting order and never touch the core loop, first playable or stability.
7. Treating the 0.75 and 1.5 lines as flexible: moving them to allow a project defeats their buffer purpose. Below 75% is a fit; above 150% is a scope problem.
8. Ignoring the 30-second playable target: a heavy first level eats weeks. If the minimal loop takes more than 4 weeks, cut level scope rather than accelerate.
9. Counting story text last: text adds hours multiplicatively when it must align with gameplay. Include it in the first count and expect the upper unit bound.
