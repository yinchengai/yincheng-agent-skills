# Reference 04 · One-Page Verdict and Stop-Loss Table

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's memo and stop-loss rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Eight-item memo, three verdict bands, stage gates, criteria wording, read-back, challenges | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 16 cases | 银橙AI | 2026-12-18 | Verdict in three bands; stop-loss threshold must contain a number | Verified (selftest 16 pass) | 2026-12-18 |
| scripts/greenlight.py regression suite | 14 assertions | 银橙AI | 2026-12-18 | Stage table has four stages with five fields each | Verified (selftest 14 pass) | 2026-12-18 |

## 1 What to look at

The verdict lands in exactly one band and carries executable stop-loss conditions. This reference defines the memo structure, the three bands, stage verification and the read-back.

## 2 Fixed structure of the one-page memo

Eight items; missing any one means the memo is not complete.

| # | Item | What to write | Criterion |
|---|---|---|---|
| 1 | Verdict | go / trim-then-go / no-go | One of three bands, no qualifiers |
| 2 | What it is | One sentence on gameplay and target group | A stranger can repeat it |
| 3 | How big | Countable deliverables total + total hours + calendar months | Numbers reproducible |
| 4 | Where | Primary platform and reasons for rejecting the others | Reasons tied to dimensions |
| 5 | How it earns | Primary model + revenue formula + monthly range | Range with assumptions |
| 6 | Biggest risk | One risk, not three | Points at the most likely cause of failure |
| 7 | When to stop | Stage stop-loss triple | Criteria plus action on failure |
| 8 | Unverified assumptions | List + verification method + due point | Each falsifiable |

## 3 Three verdict bands

| Verdict | Trigger | Next action |
|---|---|---|
| go | Four questions answered; scope fits; monetization formula consistent; no high-risk unverified assumption | Enter planning and prototype |
| trim-then-go | Four questions answered; scope in the trim band; core loop survives the cut | Execute cuts first, then planning; attach the cut list |
| no-go | Two or more questions unanswered; or scope impossible; or monetization formula inconsistent | Offer a smaller alternative; do not push ahead |

When the verdict is no-go and the user insists, convert to "conditional no-go": list three conditions that must be met first, then come back for greenlight; do not start development directly.

## 4 Stage stop-loss table

Split the project into three or four stages; each has pass criteria fixed before the stage starts and an action on failure.

| Stage | Goal | Pass criteria | On failure | Suggested duration |
|---|---|---|---|---|
| 1 Playable validation | A minimal loop playable in 30 seconds | Play three times without boredom; three strangers agree to a second play | Change the core loop; do not enter the next stage | 2 to 4 weeks |
| 2 Content production | Complete first level with basic art and audio | First level completable; consistent art style; bundle within platform limit | Cut content in the cutting order; add no new systems | 4 to 8 weeks |
| 3 Release preparation | All pre-submission checks pass | Privacy statement matches backend; device smoke test passes; crash rate acceptable | Do not submit; fix blocking items | 2 to 4 weeks |
| 4 Post-launch validation | Real data arrives | Day-1 retention and impressions meet the lower bounds set at greenlight | Stop promotion and content; keep only retention fixes or terminate | 4 weeks after launch |

## 5 How to write stop-loss criteria

Stop-loss points fail most often by being wishes rather than criteria. Rewrite them:

| Draft | Problem | Rewritten |
|---|---|---|
| Decide by player feedback | No threshold, can always wait | If day-1 retention is below X% and improves for two consecutive weeks is false, stop adding content |
| Continue if it is going well | No objective standard | If stage 2 exceeds 10 weeks without a finished first level, cut half in the cutting order |
| Adjust if the numbers are bad | Does not say what bad is | Four weeks after launch, if D1 is below Y%, stop promotion and keep only fixes |
| Continue if I feel it is fine | Subjective | At least two of three strangers agree to a second play |

Thresholds X and Y: take the median of public data for comparable titles at greenlight and record the basis in the memo; a threshold without a basis is marked "to be calibrated".

## 6 Read-back confirmation

After the verdict, read the three numbers back to the user; if not accepted, recompute.

| Item | What to read | If not accepted |
|---|---|---|
| Calendar months | "At your N hours a day, this needs M months" | Adjust scope or capacity assumption and recompute |
| Revenue floor | "In the most conservative case, about X per month" | Check whether assumptions are too pessimistic or change model |
| First stop-loss | "If by week K this has not happened, we stop" | Adjust the criterion or stage length |

The purpose is to turn "I calculated it for you" into "you confirmed these are the numbers you accept", preventing later reversals with "I never said that".

## 7 When the verdict is challenged

| Situation | Handling |
|---|---|
| User says capacity is underestimated | Ask for the concrete weekly schedule, recompute with the new numbers, do not argue |
| User says revenue is underestimated | Ask for comparable product data; if supplied, recompute; if not, keep the range and record the disagreement |
| User insists on an oversized project | Convert to conditional go: build the smallest playable version first, the rest becomes stage 2 |
| User changes requirements mid-way | Treat as a new greenlight: rerun the four questions and scope check, do not patch the old verdict |

## Worked Example

Word puzzle minigame one-page memo, 2026-12-18.

| # | Item | Content |
|---|---|---|
| 1 | Verdict | trim-then-go |
| 2 | What it is | One-hand word puzzle for parents of grade-school children, one-minute rounds on the bus |
| 3 | How big | 316 h content, 450.8 h total, 7.3 months at 4 h/day across 8 months available |
| 4 | Where | WeChat Mini Games; rejected Steam (no store/community capacity, phone audience) and overseas stores (localization and payment beyond capacity) |
| 5 | How it earns | IAA: DAU 3,000 × 4 impressions × eCPM 30 CNY ÷ 1000 × 30 = 10,800/month, range 6,480 to 17,280 |
| 6 | Biggest risk | eCPM 30 CNY unverified; if actual is 18, monthly mid drops to about 6,480 |
| 7 | When to stop | Stage 1 fails if by week 4 three strangers do not agree to a second play → change core loop, do not enter stage 2 |
| 8 | Unverified assumptions | eCPM midpoint (verify 5 public ad reports, 2 h, before stage 1 ends); 4 h/day persists for 8 months (check after 4 weeks) |

Read-back: "At 4 hours a day this is 7.3 months, so you need to trim about 1.3 months; the conservative revenue floor is about 6,480 CNY per month; if by week 4 three strangers do not want a second play, we stop and rework the loop." The user accepted the calendar number and asked to confirm the eCPM assumption within stage 1 — recorded.

## Common Misjudgments

1. Writing "depends on execution" as the verdict: it commits to nothing and gives no stop point. Pick go, trim-then-go or no-go and attach the cut list or conditions.
2. Listing three or more risks: the memo stops pointing at the one thing that matters. Choose the single most likely cause of failure and quantify its downside.
3. Writing stop-loss criteria as wishes ("watch feedback"): there is no threshold to trigger action. Use a measurable criterion with a number and a time window.
4. Setting a threshold without a basis: X and Y look arbitrary and get challenged later. Take the median of comparable public data and record the source; else mark "to be calibrated".
5. Changing stage criteria mid-stage: the gate loses meaning. Criteria are fixed before the stage starts; if the basis was wrong, that is a new greenlight.
6. Skipping the read-back: the numbers never become the user's own, and are later dismissed as "you assumed that". Read the three numbers and get explicit acceptance.
7. Starting development on a conditional no-go: the conditions were listed for a reason. Meet the three conditions first and return for a new greenlight.
8. Patching the old memo after the user changes requirements: the analysis no longer matches the project. Treat it as a new greenlight and rerun the four questions and scope check.
9. Delivering the memo without running the calculator: hand-computed totals drift from the script. Run `greenlight.py scope` and `revenue` and attach their outputs.
