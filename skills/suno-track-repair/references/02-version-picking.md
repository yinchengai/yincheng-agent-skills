# Reference 02 · Criteria for Picking Among Versions

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's version-picking rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Five criteria, equal listening conditions, scoring table, weights by use, regenerate threshold | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 9 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 9 pass) | 2026-12-18 |
| Blind listening and order-bias practice | current practice | evaluation practice references | not re-read this session | Primacy and recency effects, loudness bias | Name-level only | 2026-12-18 |

## 1 What to look at

The main error in version picking is **choosing first and finding reasons afterwards**. After the third listen people lock onto one take and start explaining their choice. Write the criteria down before listening.

| Wrong move | Consequence | Correction |
|---|---|---|
| Listen first, set standards later | Standards bend toward the favourite | Write five criteria, then score each take |
| Pick after one take | Cannot tell skill from luck | At least three takes for a trend |
| Always start from take 1 | Early takes get most familiar and sound best | Randomise or reverse the order |
| Treat loudness as quality | The louder take always seems better | Normalise loudness before comparing |

## 2 Step 1: write five criteria first

Each scored 0 to 2, total out of 10. The score is not the goal; it forces item-by-item listening instead of an overall feeling.

| # | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Hook | Nothing memorable in the first four seconds | Hook present but late | A motif remembered after four seconds |
| 2 | Vocal audibility | Muddy, unclear diction, buried under backing | Mostly clear, a few blurred words | Every word clear and forward |
| 3 | Section progression | One energy level throughout | Has rises but transitions are abrupt | Each lift is prepared and lands clearly |
| 4 | Scene match | Wrong for the use and platform | Usable with heavy editing | Directly usable; length and energy fit |
| 5 | Fixability | Structural problem, cannot fix | One obvious patch needed | Deliverable without edits |

Criterion 5 is the most often ignored: an 8-point take needing rework loses to a 7-point take usable as is. In short-video work, shippable beats perfect.

## 3 Step 2: equalise listening conditions

| Condition | How |
|---|---|
| Loudness | Normalise all takes to the same loudness first |
| Start point | Always start from the same point, usually the opening and two seconds before the chorus |
| Playback | Same device for all; do not mix headphones and speakers |
| Order | Random or reversed order so take 1 is not the most familiar |

## 4 Step 3: score and keep a record

| Take | Hook | Vocal | Progression | Match | Fixability | Total | Note |
|---|---|---|---|---|---|---|---|
| A | 2 | 1 | 2 | 2 | 2 | 9 | Ending slightly rushed; can be trimmed |
| B | 1 | 2 | 2 | 1 | 2 | 8 | Long intro; trim for short video |
| C | 2 | 1 | 1 | 2 | 1 | 7 | Chorus flat; needs pre-chorus |

The record is not for archiving; it **forces comparison under one ruler** and lets the next iteration show which item improved.

## 5 Step 4: adjust weights by use

| Use | Highest weight | Can sacrifice |
|---|---|---|
| Talking-head bed | Vocal audibility, scene match | Hook strength |
| Emotional short film | Section progression, scene match | Fixability |
| Commerce beat-cut | Hook, scene match | Section progression |
| Brand ident | Hook, fixability | Section length |

## 6 Step 5: decide whether to generate more

After three or four takes, if the best score is still below 6, the problem is not picking — it is a **structural prompt-layer problem**. Generating more only buys luck; return to prompt forging and change the main lane or fill missing slots.

## 7 Common biases

| Bias | Manifestation | Fix |
|---|---|---|
| Sunk cost | Refusing to switch after five rounds of edits | Decide only on score and fixability, not effort spent |
| Primacy | First take sounds best | Re-listen in reverse order |
| Loudness illusion | The louder take feels more energetic | Normalise loudness and re-score |
| Recency | Last take leaves the strongest impression | Listen again after a break |

## Worked Example

Four takes of a 45-second commerce beat-cut clip, 2026-12-18. Loudness normalised to −14 LUFS; order shuffled; criteria written before listening.

| Take | Hook | Vocal | Progression | Match | Fixability | Total |
|---|---|---|---|---|---|---|
| A | 2 | 1 | 2 | 2 | 2 | 9 |
| B | 1 | 2 | 2 | 1 | 2 | 8 |
| C | 2 | 1 | 1 | 2 | 1 | 7 |
| D | 1 | 1 | 2 | 2 | 2 | 8 |

Result: A highest at 9, chosen; D tied with B at 8, kept as the backup. Rationale recorded: A has the strongest hook and needs only a trim; B's long intro costs scene match. Since the best score is above 6, generate no more takes. Delivery notes state which take was chosen, why, and what was given up (A's vocal is less clear than B's).

## Common Misjudgments

1. Listening first and writing criteria afterwards: the criteria bend to the favourite. Write the five criteria before listening.
2. Deciding after one or two takes: there is no trend to compare. At least three to four takes.
3. Comparing takes at their original loudness: the louder one wins. Normalise to the same loudness first.
4. Always listening in the same order from take 1: familiarity favours early takes. Shuffle or reverse.
5. Ignoring fixability: a higher score that needs rework may cost more than a usable lower score. Include criterion 5 and weight it for short-video work.
6. Generating ten more takes when the best is below 6: that is a prompt-layer problem, not a picking problem. Return to prompt fixes.
7. Letting sunk effort pick the version: past edits do not change the current sound. Decide on score and fixability.
8. Recording only the winner: the next iteration cannot tell what improved. Keep the full scoring sheet and the reasons for what was dropped.
