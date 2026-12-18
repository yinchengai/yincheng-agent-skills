# Reference 03 · Platform and Monetization Path

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's platform and monetization rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Platform comparison, choice criteria, models, revenue range, sensitivity, conflicts, switching cost | Verified (package internal) | 2026-12-18 |
| scripts/greenlight.py regression suite | 14 assertions | 银橙AI | 2026-12-18 | IAA mid 10,800, IAP mid 54,000, buyout mid 63,000 | Verified (selftest 14 pass) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 16 cases | 银橙AI | 2026-12-18 | Revenue must be a range with two numbers | Verified (selftest 16 pass) | 2026-12-18 |

Platform economics and ad rates below are structure and method, not current market quotes; read live platform documentation and public benchmarks before quoting any figure.

## 1 What to look at

Monetization is decided before gameplay is refined. Rank platform candidates on four dimensions and derive the monetization model and revenue formula from the choice.

## 2 Four-dimension platform comparison

| Platform | Audience and scale | Gameplay fit | Development and review cost | Main monetization |
|---|---|---|---|---|
| WeChat Mini Games | Largest in China, strong social spread | Portrait, short sessions, easy to learn | Low to medium; requires entity and filing | Mostly IAA, some IAP |
| Douyin Mini Games | Fast growth, content-driven | Portrait, strong feedback, hook in first five seconds | Low to medium; requires entity and filing | Mostly IAA |
| Steam | Global core players who pay for quality | Landscape, depth, long sessions | High; store page and community operations | Mostly buyout, DLC possible |
| Mobile app stores | Installed base on Android and iOS | General | High; many release gates | IAP plus ads hybrid |
| Overseas stores | Wide revenue share and pricing freedom | General, needs localization | High; tax and payment setup | Buyout or IAP |

## 3 Choice criteria

| Dimension | Question | If the answer is |
|---|---|---|
| Audience | On which device does the target group mostly play | Phone in fragments → minigame; PC core player → Steam |
| Gameplay form | Session length, precise input needed, orientation | 1 to 3 min portrait → minigame; long landscape → Steam or client |
| Development cost | Can we afford store page, localization, support | Cannot → minigame; can and want higher unit price → Steam |
| Review threshold | Do we already hold the entity and filing | No → distribution that needs no filing first, or obtain qualification |

## 4 Monetization models

| Model | Revenue formula | Precondition | Hard design constraint |
|---|---|---|---|
| IAA ads | Daily revenue = DAU × impressions per user × eCPM ÷ 1000 | Retention holds, ad slots do not break the experience | Natural pause points and voluntary reward moments; session length sets the impression ceiling |
| In-app purchase | Daily revenue = DAU × pay rate × ARPPU | Perceivable growth or cosmetic value | Needs depth or social display; paid points must not hurt free players |
| Buyout | Revenue = units sold × unit price × (1 − share) | Quality and differentiation justify the decision | Clear differentiation and proof of quality in the first minutes |
| Hybrid | Sum of both, estimated separately | Free reach plus paid depth | Two economies isolated; ad rewards must not undercut paid value |

## 5 Revenue range estimation

Never conclude with a point estimate; give a range and label assumptions.

| Parameter | How to set it | Common mistake |
|---|---|---|
| DAU | From obtainable organic or paid traffic; never from population size | Treating the target audience as DAU |
| Impressions per user | From session length and pause points, 1 to 6 | Counting ad slots instead of actual views |
| eCPM | Public ranges of comparable titles, low / mid / high | Using the top value as expectation |
| Pay rate | Casual 1% to 3%, mid-core 3% to 8% | Using hardcore data |
| Unit price | Price band of comparable titles | Overestimating own brand premium |

Output must read: under assumptions A and B, monthly revenue ranges from low to high, and the most critical assumption is X.

## 6 Sensitivity check

Run a single-variable sensitivity to find the most critical assumption.

| Step | Action |
|---|---|
| 1 | For each variable, set its low and high while others stay at mid |
| 2 | Record the revenue change |
| 3 | The variable with the largest swing is the bottleneck |
| 4 | The memo states: revenue of this project mainly depends on this variable |

In a purely multiplicative formula every variable moves revenue by the same percentage (×0.6 and ×1.6 both give ±40%). The bottleneck is then the variable with the least evidence, not the one with the largest formula swing.

## 7 Typical monetization-versus-gameplay conflicts

| Conflict | Symptom | Handling |
|---|---|---|
| Ad slot breaks rhythm | Interstitial inserted mid-action | Move to natural pauses, or make it a voluntary rewarded video |
| Ad reward undercuts IAP | Watching an ad gives an item that should be paid | Isolate economies; ads give speed-up, not exclusive value |
| Session too short for impressions | A 20-second session caps impressions | Lengthen sessions or add an optional long mode; do not stuff ads |
| Ads inside a buyout product | Paying users see ads, reviews collapse | Buyout removes ads; ads only in the demo |
| IAP breaks balance | Paying directly makes you stronger, free players leave | Sell cosmetics and convenience, not numeric advantage |

## 8 Cost of switching platforms

| Direction | Main cost | Bearable? |
|---|---|---|
| Minigame → Steam | Redo interaction and resolution, add depth, store page | High; often half a rebuild |
| Steam → Minigame | Cut depth, switch to portrait, add fragment pacing, platform APIs | Medium; cutting is easier than adding |
| WeChat → Douyin | Adapt APIs and login, two sets of docs and reviews | Low to medium; dual maintenance continues |
| One platform → multi-platform | Build and compatibility matrix doubles | Medium; ship first then expand |

Platform is fixed at greenlight; a switch is treated as a new greenlight, not an adjustment.

## Worked Example

Word puzzle minigame, 2026-12-18. Inputs chosen after the four-dimension comparison: WeChat Mini Games, portrait, sessions 60 to 90 seconds, solo developer without a Steam marketing budget.

| Dimension | Facts | Outcome |
|---|---|---|
| Audience | Parents of grade-school children on phones in fragments | Minigame fits |
| Gameplay form | 1-minute single sessions, portrait, one-hand | Minigame fits |
| Development cost | No budget for a Steam store page or community ops | Minigame fits |
| Review threshold | Entity and filing can be obtained | Minigame fits |

Rejected: Steam — reason: solo developer, no store-page or community capacity, and the target group plays on phones. Rejected: overseas stores — reason: localization and payment setup beyond one person's capacity this cycle.

Monetization: IAA. Formula: daily revenue = DAU × impressions per user × eCPM ÷ 1000; monthly = DAU 3,000 × 4 × 30 ÷ 1000 × 30 = 10,800 CNY. Range at DAU ×0.6 to ×1.6: 6,480 to 17,280 CNY. Sensitivity: in this multiplicative formula each variable moves revenue by the same ±40%; the variable with the least evidence is eCPM 30 CNY (no public rate card read yet) — verify before stage 1 ends. Design constraint recorded: natural pause points after each round and a voluntary rewarded video for hints, no interstitial mid-puzzle.

## Common Misjudgments

1. Choosing a platform by personal preference: the four dimensions are audience device, gameplay form, development cost and review threshold. Fill the table before choosing.
2. Picking IAP without a depth design: in-app purchases need perceived growth or display value; a one-minute puzzle cannot carry it. Pair the model with its precondition or reject it.
3. Using audience size as DAU: the target population is not traffic. Estimate DAU from obtainable organic or paid reach and say how.
4. Quoting the top eCPM as the expectation: the result looks great and collapses in reality. Use the low to mid band as expectation and show the range.
5. Forgetting that sensitivity is symmetric in a multiplicative formula: the variable with the biggest swing is simply the one you labelled; all swing equally. Rank by evidence confidence instead.
6. Skipping the "why not the other models" line: the choice looks arbitrary and gets revisited mid-project. Write one concrete line per rejected platform or model.
7. Adding an interstitial at the worst moment to lift impressions: retention drops and total impressions fall with it. Put ads at natural pause points or make them voluntary rewards.
8. Mixing ad rewards and paid value in one economy: paying users feel cheated. Keep the two economies isolated; ads give speed-up, never exclusive items.
9. Treating a platform switch as a small adjustment: it is a new greenlight. State the switching cost before committing, not after.
