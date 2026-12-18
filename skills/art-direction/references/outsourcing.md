# Outsourcing Brief, Capacity Estimation and Acceptance

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's outsourcing rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Brief template, capacity and quote estimation, acceptance checklist, revision rounds, copyright terms | Verified (package internal) | 2026-12-18 |
| references/style-control.md | v1.0.1 | 银橙AI | 2026-12-18 | Style anchor copied verbatim into every brief | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 11 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 11 pass) | 2026-12-18 |

Outsourcing failures come from two causes more than from poor drawing: **the requirement was not written clearly** and **acceptance has no criteria**. This file turns both into a template and a checklist.

## 1 Outsourcing brief template (six parts; missing one means do not send)

```
# <Project> Art Outsourcing Request | Batch <N> | Version v1

## 1. Project background (3 lines max)
Gameplay genre, target platform, target age group, one-line style positioning.

## 2. Style anchor (copy verbatim, no rewriting)
<paste the whole anchor from the style proposal, including taboos>

## 3. Delivery list (table)
| # | asset name | category | size | format | alpha | orientation | copies | deadline |

## 4. Acceptance criteria (quantified)
- Size and format match item by item, zero tolerance
- At 10% thumbnail the subject is still recognisable
- Subject-background luminance gap ≥ 2 steps
- Line weight matches the reference base image (base image file attached)
- Naming follows the convention; version number correct

## 5. Collaboration rules
Revision rounds, feedback deadline per round, delivery method (source files + exported images), communication channel.

## 6. Copyright and licence
Ownership of copyright, whether assets may be reused, whether usable in portfolios, whether subcontracting is allowed.
```

**Forbidden**: sending one line such as "draw an ink-style cartoon monster". A brief without acceptance criteria hands the acceptance decision to the vendor.

## 2 Capacity estimation (give numbers, not "a few days")

| Asset type | Unit effort range (reference) | Note |
|---|---|---|
| Character base image (with 3 sketch options) | 2-4 person-days | First style setting, includes back-and-forth |
| Same-family monster variant | 0.5-1 person-day | Anchor fixed; only the subject changes |
| Scene background (single layer) | 1-2 person-days | Excludes layers and bleed |
| Scene background (three-layer parallax) | 3-5 person-days | Near / mid / far exported separately |
| UI control set (10 pieces) | 2-3 person-days | Includes three states and 9-patch slicing |
| Icon (single) | 0.2-0.4 person-day | Lower bound for batch family work |
| Frame animation (12 fps) | 1-2 person-days | Loops counted separately |
| VFX (one skill) | 1-3 person-days | Includes frame export and in-engine tuning |
| 3D character (low-poly + textures) | 5-10 person-days | Excludes rigging and animation |

**Quote rule**: `quote = effort × day rate × (1 + rework factor)`. The rework factor follows brief clarity: 0.2 when the brief is complete, 0.5 or more when the brief is vague. **Never quote outsourcing as a flat package price** — rework cost lands on you.

## 3 Acceptance checklist (tick item by item; "looks okay" is not allowed)

| # | Check | Criterion |
|---|---|---|
| 1 | Count and naming | Matches the delivery list item by item; naming follows the same convention |
| 2 | Size and format | Exactly as the spec sheet; "close enough" does not exist |
| 3 | Transparent background | No specks or semi-transparent fringes around edges |
| 4 | Thumbnail test | Subject still recognisable at 10% |
| 5 | Luminance hierarchy | Subject and background separable in grayscale |
| 6 | Style consistency | Compared on one screen with the base image: same line weight and proportion |
| 7 | Source files | Layered / project files complete and editable |
| 8 | Copyright | No third-party material; any AI-generated part declared |

**Handling failures in order**: first decide whether it is "does not meet the brief" or "the brief itself was unclear". The former requires revision; the latter means fixing the brief and bearing the cost — write this determination into the acceptance record so it does not repeat.

## 4 Revision rounds and disputes

| Situation | Handling |
|---|---|
| Revision rounds 1-2 | Within normal range; polish included in the brief |
| From round 3 | Re-check the brief for ambiguity first; if ambiguous, amend the brief and pay the increment |
| New request outside the brief | Quoted as additional work; not merged into the original order |
| Delivery clearly off-brief | Reject and require redo; this round does not count as a revision round |

## Worked Example

Outsourcing batch 2 (monster family variants) for the moonlit melon-field project, 2026-12-18.

| Asset | Unit effort | Copies | Person-days |
|---|---|---|---|
| Monster variant (boar family, normal / attack / hurt) | 0.75 | 3 | 2.25 |
| Scene tile set | 1.5 | 2 | 3.0 |
| Total | | 5 | 5.25 |

Quote: 5.25 person-days × day rate 1,200 CNY × (1 + 0.2 complete brief) = 7,560 CNY. Brief six parts complete: background three lines; style anchor pasted verbatim including taboos; delivery list with size 256×256 PNG alpha, orientation "single direction, code mirror"; acceptance criteria as above; collaboration rules two revision rounds with 48-hour feedback; copyright terms state work-for-hire ownership, portfolio use allowed after release, subcontracting forbidden.

Acceptance on delivery: items 1-8 ticked except item 3 (one variant has a faint white rim on the alpha edge) and item 6 (line weight 3px where the base image is 2px). Both are "does not meet the brief" → one revision round; re-delivered copies pass all eight.

## Common Misjudgments

1. Sending a one-line request with no acceptance criteria: acceptance becomes the vendor's call. Use the six-part brief and quantify each criterion.
2. Rewriting the style anchor inside the brief instead of pasting it: anchor fidelity drifts. Paste verbatim.
3. Quoting a flat package price: rework is absorbed by you without limit. Quote by effort with the rework factor stated.
4. Using the low rework factor for a vague brief: the estimate looks cheap and revisions explode. 0.5 or more when the brief is vague.
5. Accepting without the grayscale luminance check: wrong luminance passes on a bright monitor. Include item 5 in every acceptance.
6. Not distinguishing "off-brief" from "unclear brief": the wrong party pays and the same dispute repeats. Record the determination on the acceptance sheet.
7. Letting new requests merge into the original order: scope creep with no price. Quote them separately.
8. Skipping copyright terms (ownership, portfolio, subcontracting): disputes have no written basis. All three lines are mandatory.
